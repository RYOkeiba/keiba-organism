"""Read-only Actions scheduler gates and machine-readable pulse records."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

REPO = "RYOkeiba/keiba-organism"
UPSTREAM = ".github/workflows/metabolism.yml"
RUNNER = ".github/workflows/unified_runner.yml"
CRON = "7,22,37,52 * * * *"
ACTIVE = {"queued", "requested", "waiting", "pending", "in_progress"}


def stamp(value):
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt.astimezone(timezone.utc) if dt.tzinfo is not None else None
    except (AttributeError, TypeError, ValueError):
        return None


def positive_id(x):
    return type(x) is int and x > 0


def source_gate(name, payload, attempt, now):
    """Classify authenticated GitHub event metadata without mutating any data."""
    if name == "schedule":
        if payload.get("schedule") != CRON:
            return {"source": "unexpected_schedule", "allowed": False, "reason": "cron_mismatch"}
        return {"source": "native_schedule" if attempt == 1 else "schedule_rerun",
                "allowed": True, "reason": "primary"}
    if name == "workflow_dispatch":
        return {"source": "manual_dispatch", "allowed": True, "reason": "manual"}
    base = {"source": "workflow_run_fallback", "allowed": False}
    up = payload.get("workflow_run", {})
    if name != "workflow_run" or not isinstance(up, dict):
        return {**base, "reason": "unsupported_event"}
    parent = up.get("head_repository") or {}
    when = stamp(up.get("updated_at"))
    if (payload.get("action") != "completed" or up.get("path") != UPSTREAM
            or not isinstance(parent, dict) or parent.get("full_name") != REPO
            or up.get("head_branch") != "main" or up.get("conclusion") != "success"
            or up.get("status") != "completed" or up.get("event") not in {"push", "schedule"}
            or not positive_id(up.get("id")) or up.get("run_attempt") != 1 or attempt != 1
            or when is None or not timedelta(0) <= now - when <= timedelta(minutes=25)):
        return {**base, "reason": "untrusted_or_expired_upstream"}
    return {**base, "allowed": True, "reason": "eligible_upstream",
            "upstream_run_id": up["id"], "upstream_event": up["event"]}


def rate_gate(decision, history, now, run_number, entered_runner):
    """Limit fallback only. Native and manual pulses are never suppressed here."""
    if not decision["allowed"] or decision["source"] != "workflow_run_fallback":
        return decision
    if not isinstance(history, list) or not positive_id(run_number):
        return {**decision, "allowed": False, "reason": "fallback_history_unavailable"}
    checks = 0
    for row in history:
        if not isinstance(row, dict) or row.get("path") != RUNNER or row.get("head_branch") != "main":
            continue
        serial, runid = row.get("run_number"), row.get("id")
        created = stamp(row.get("created_at"))
        if not positive_id(serial) or not positive_id(runid) or serial >= run_number or created is None:
            continue
        age = now - created
        if not timedelta(0) <= age <= timedelta(minutes=32):
            continue
        event, status, result = row.get("event"), row.get("status"), row.get("conclusion")
        if event == "schedule" and (status in ACTIVE or result == "success"):
            return {**decision, "allowed": False, "reason": "recent_native_schedule"}
        if (event == "workflow_dispatch" and age <= timedelta(minutes=10)
                and (status in ACTIVE or result == "success")):
            return {**decision, "allowed": False, "reason": "recent_manual_run"}
        if event == "workflow_run" and age <= timedelta(minutes=25):
            if status in ACTIVE:
                return {**decision, "allowed": False, "reason": "earlier_fallback_pending"}
            if status == "completed" and result in {"success", "failure", "cancelled", "timed_out"}:
                attempt = row.get("run_attempt")
                if not positive_id(attempt) or checks >= 8:
                    return {**decision, "allowed": False, "reason": "fallback_history_uncertain"}
                checks += 1
                try:
                    entered = entered_runner(runid, attempt)
                except (OSError, ValueError, subprocess.SubprocessError):
                    return {**decision, "allowed": False, "reason": "fallback_history_uncertain"}
                if entered:
                    return {**decision, "allowed": False, "reason": "fallback_rate_cap"}
    return {**decision, "reason": "fallback_authorized"}


def overlap_peer(decision, history, now, run_number):
    """Identify overlapping origins; the serialized writer must recheck due work.

    A peer's success is not proof that a newly due capture was handled. Never
    suppress a whole pulse here, especially while that peer may still fail.
    """
    events={"native_schedule":"workflow_dispatch","manual_dispatch":"schedule"}
    alternate=events.get(decision.get("source"))
    if not decision.get("allowed") or alternate is None or not isinstance(history,list):
        return None
    eligible=[]
    for row in history:
        if (not isinstance(row,dict) or row.get("path")!=RUNNER or row.get("head_branch")!="main"
                or row.get("event")!=alternate or row.get("run_attempt")!=1
                or not positive_id(row.get("run_number")) or row["run_number"]>=run_number
                or not positive_id(row.get("id"))):
            continue
        created=stamp(row.get("created_at"))
        if (created is not None and timedelta(0)<=now-created<=timedelta(minutes=6)
                and (row.get("status") in ACTIVE or row.get("conclusion")=="success")):
            eligible.append((created,row["id"]))
    return max(eligible)[1] if eligible else None


def gh_json(endpoint):
    out = subprocess.run(["gh", "api", endpoint], check=True, capture_output=True, timeout=12)
    return json.loads(out.stdout)


def entered_runner(runid, attempt):
    doc = gh_json(f"repos/{REPO}/actions/runs/{runid}/attempts/{attempt}/jobs?per_page=30")
    jobs = doc.get("jobs") if isinstance(doc, dict) else None
    if not isinstance(jobs, list):
        raise ValueError("unavailable jobs")
    return any(isinstance(j, dict) and j.get("name") == "runner" and j.get("conclusion") != "skipped" for j in jobs)


def main():
    mode = sys.argv[1] if len(sys.argv) == 2 else None
    now = datetime.now(timezone.utc)
    attempt = int(os.environ.get("GITHUB_RUN_ATTEMPT", "0"))
    number = int(os.environ.get("GITHUB_RUN_NUMBER", "0"))
    runid = int(os.environ.get("GITHUB_RUN_ID", "0"))
    if mode == "gate":
        if os.environ.get("GITHUB_REPOSITORY") != REPO or os.environ.get("GITHUB_REF") != "refs/heads/main":
            raise ValueError("pulse is not running on the trusted default branch")
        payload = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        decision = source_gate(os.environ["GITHUB_EVENT_NAME"], payload, attempt, now)
        history = None
        if decision["allowed"] and decision["source"] in {"workflow_run_fallback","native_schedule","manual_dispatch"}:
            try:
                doc = gh_json(f"repos/{REPO}/actions/workflows/unified_runner.yml/runs?branch=main&per_page=80")
                history = doc.get("workflow_runs") if isinstance(doc, dict) else None
            except (OSError, ValueError, subprocess.SubprocessError):
                pass
            decision = rate_gate(decision, history, now, number, entered_runner)
        peer=overlap_peer(decision,history,now,number)
        record = {"schema_version": 1, "github_event": os.environ["GITHUB_EVENT_NAME"], **decision,"overlap_peer_id":peer}
        lines = ["allowed=" + ("yes" if decision["allowed"] else "no"), "source=" + decision["source"]]
        if peer:
            lines.append(f"overlap={peer}")
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as out:
            out.write("\n".join(lines) + "\n")
    elif mode == "finish":
        record = {"schema_version": 1, "github_event": os.environ["GITHUB_EVENT_NAME"],
                  "source": os.environ["PULSE_SOURCE"], "due": os.environ["PULSE_DUE"],
                  "runtime_step": os.environ["PULSE_RUNTIME"],
                  "publish_step": os.environ["PULSE_PUBLISH"],
                  "capture_push_sha": os.getenv("CAPTURE_PUSH_SHA") or None,
                  "capture_push_confirmed_utc": os.getenv("CAPTURE_PUSH_CONFIRMED_UTC") or None,
                  "settle_push_sha": os.getenv("SETTLE_PUSH_SHA") or None,
                  "overlap_peer_id": os.getenv("OVERLAP_PEER") or None,
                  "redundant_overlap": os.getenv("REDUNDANT_OVERLAP") == "yes"}
    else:
        raise ValueError("usage: python -m unified.scheduler_health gate|finish")
    record |= {"run_id": runid, "attempt": attempt, "recorded_utc": now.isoformat()}
    encoded = json.dumps(record, ensure_ascii=True, sort_keys=True, allow_nan=False)
    print(encoded)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as out:
        out.write(f"### Unified scheduler heartbeat ({mode})\n\n```json\n{encoded}\n```\n")
    (Path(os.environ["RUNNER_TEMP"]) / f"unified-scheduler-{mode}.json").write_text(
        encoded + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
