"""Record the research heartbeat and register isolated shadow experiments."""
import datetime as dt
import hashlib
import json
import os
import re
from pathlib import Path

import monitor
import research


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def record_evaluation(summary, root, run, attempt, now):
    """Use distinct current-generation IDs, with no credit for the initial baseline."""
    path = root / research.HISTORY_PATH
    history = research.load_evaluation_history(path)
    for entry in history:
        if (str(entry.get("run_id")), str(entry.get("attempt"))) == (run, attempt):
            return entry, history

    generation = summary["generation"]
    # IDs are credited at most once, even if a row was temporarily ineligible.
    prior = [entry for entry in history if entry.get("generation") == generation
             and isinstance(entry.get("eligible_ids"), list)
             and all(isinstance(rid, str) for rid in entry["eligible_ids"])]
    current = set(summary["current_generation_ids"])
    seen = {rid for entry in prior for rid in entry["eligible_ids"]}
    baseline = not prior
    new = sorted(current - seen) if not baseline else []
    comparable = (not baseline and set(prior[-1]["eligible_ids"]) <= current
                  and summary["current_log_loss"] is not None
                  and summary["current_brier_score"] is not None)
    row = {
        "utc": now, "run_id": run, "attempt": attempt, "generation": generation,
        "eligible_ids": sorted(current), "eligible_count": len(current),
        "new_evaluated_ids": new, "new_evaluated_count": len(new),
        "baseline": baseline, "metric_comparison_valid": comparable,
        "log_loss": summary["current_log_loss"],
        "brier_score": summary["current_brier_score"],
    }
    research.append_evaluation_history(path, row)
    return row, history + [row]


def main():
    root = monitor.ROOT
    ledger = root / "ledger"
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    # GHA uses numeric identifiers; local runs need a distinct explicit namespace.
    run = os.environ.get("GITHUB_RUN_ID", "local")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    if not re.fullmatch(r"(?:[0-9]+|local)", run) or not re.fullmatch(r"[0-9]+", attempt):
        raise ValueError("Invalid heartbeat run or attempt")
    path = ledger / f"{run}-{attempt}.json"
    if path.exists():
        return

    summary = monitor.collect_status(include_research=False)
    row, history = record_evaluation(summary, root, run, attempt, now)
    stagnation = research.current_stagnation(history, summary["generation"])
    candidate_id = None
    if (row["metric_comparison_valid"] and row["new_evaluated_count"] > 0
            and row["generation"] == summary["generation"] and stagnation["stagnant"]):
        # The feature and delta are fixed in advance, not fitted to any outcomes.
        experiment = research.build_candidate_experiment(
            ["weight"], {"weight": 0.05}, "historical_archive_registered_features")
        candidate_id = research.save_candidate_record(
            experiment, root / research.CANDIDATES_PATH)["candidate_id"]

    policy = json.loads((root / "policy.json").read_text(encoding="utf-8"))
    try:
        cursor = json.loads((ledger / "scraper-cursor.json").read_text(encoding="utf-8"))
        if not isinstance(cursor, dict):
            cursor = {}
    except (OSError, ValueError):
        cursor = {}

    operational = summary["all_ids_aligned"]
    blocker = "" if operational else "Historical archive and evaluation coverage incomplete"
    warning = "Historical archive is not independently verified; no certified pre-race snapshots"
    event = {
        "utc": now, "run": run, "attempt": attempt, "commit": os.environ.get("GITHUB_SHA"),
        "kind": "heartbeat", "source_status": "historical_archive_not_independently_verified",
        "predictions": summary["prediction_count"], "evaluations": summary["evaluation_count"],
        "eligible_evaluations": summary["eligible_count"], "isolated_ids": summary["isolated_count"],
        "new_evaluated_count": row["new_evaluated_count"], "research_stagnation": stagnation,
        "shadow_candidate_id": candidate_id, "generation": summary["generation"],
        "blocker": blocker, "archive_batch": cursor, "provenance_warning": warning,
        "policy_sha256": hashlib.sha256(canonical(policy).encode()).hexdigest(),
    }
    event_bytes = (json.dumps(event, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    events = 0
    for existing in ledger.glob("*.json"):
        try:
            item = json.loads(existing.read_text(encoding="utf-8"))
            events += isinstance(item, dict) and item.get("kind") == "heartbeat"
        except (OSError, ValueError):
            continue
    status = {
        "last_heartbeat": now, "recorded_runs": events + 1, "complete": False,
        "race_cycle_operational": operational, "generation": summary["generation"],
        "blocker": blocker, "archive_batch": cursor, "provenance_warning": warning,
        "eligible_evaluations": summary["eligible_count"], "isolated_ids": summary["isolated_count"],
        "new_evaluated_count": row["new_evaluated_count"], "shadow_candidate_id": candidate_id,
    }
    research.atomic_write_text(root / "status.json", json.dumps(status, indent=2) + "\n")
    # Write last: a retry can complete status/candidate publication without counting the run twice.
    research.atomic_write_text(path, event_bytes)


if __name__ == "__main__":
    main()
