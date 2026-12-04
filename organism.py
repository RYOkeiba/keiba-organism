"""Research heartbeat and auditable status; no fabricated race data."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def main():
    root = Path("ledger")
    root.mkdir(exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    run = os.environ.get("GITHUB_RUN_ID", "local")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    policy = json.loads(Path("policy.json").read_text())
    def records(name):
        try:
            value = json.loads(Path(name).read_text(encoding="utf-8"))
            return value if isinstance(value, list) else []
        except (OSError, ValueError):
            return []
    races = records("data/races.json")
    predictions = records("data/predictions.json")
    evaluations = records("data/evaluations.json")
    race_ids = {r.get("race_id") for r in races if isinstance(r, dict)}
    pred_ids = {r.get("race_id") for r in predictions if isinstance(r, dict)}
    eval_ids = {r.get("race_id") for r in evaluations if isinstance(r, dict)}
    operational = bool(race_ids) and race_ids == pred_ids == eval_ids and None not in race_ids
    blocker = "" if operational else "Historical archive and evaluation coverage incomplete"
    try:
        cursor = json.loads((root / "scraper-cursor.json").read_text(encoding="utf-8"))
        if not isinstance(cursor, dict):
            cursor = {}
    except (OSError, ValueError):
        cursor = {}
    event = {"utc": now, "run": run, "attempt": attempt,
             "commit": os.environ.get("GITHUB_SHA"), "kind": "heartbeat",
             "source_status": "historical_archive_not_independently_verified", "predictions": len(predictions),
             "evaluations": len(evaluations), "generation": policy.get("generation"),
             "blocker": blocker,
             "archive_batch": cursor,
             "provenance_warning": "Historical archive is not independently verified; no certified pre-race snapshots",
             "policy_sha256": hashlib.sha256(canonical(policy).encode()).hexdigest()}
    path = root / (run + "-" + attempt + ".json")
    if path.exists():
        return
    with path.open("x", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False, indent=2) + "\n")
    events = []
    for p in root.glob("*.json"):
        try:
            item = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(item, dict) and item.get("kind") == "heartbeat":
                events.append(item)
        except (OSError, ValueError):
            continue
    status = {"last_heartbeat": now, "recorded_runs": len(events),
              "complete": False, "race_cycle_operational": operational,
              "generation": policy.get("generation"), "blocker": event["blocker"],
              "archive_batch": cursor,
              "provenance_warning": event["provenance_warning"]}
    Path("status.json").write_text(json.dumps(status, indent=2) + "\n")
    Path("MONITOR.md").write_text("# Research monitor\n\n"
        + "\n".join("- " + k + ": " + str(v) for k,v in status.items()) + "\n")

if __name__ == "__main__":
    main()
