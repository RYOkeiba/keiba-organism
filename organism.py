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
    event = {"utc": now, "run": run, "attempt": attempt,
             "commit": os.environ.get("GITHUB_SHA"), "kind": "heartbeat",
             "source_status": policy["source_status"], "predictions": 0,
             "evaluations": 0, "generation": None,
             "blocker": "Official data adapter and publication evidence not validated",
             "policy_sha256": hashlib.sha256(canonical(policy).encode()).hexdigest()}
    path = root / (run + "-" + attempt + ".json")
    if path.exists():
        return
    with path.open("x", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False, indent=2) + "\n")
    events = [json.loads(p.read_text()) for p in root.glob("*.json")]
    status = {"last_heartbeat": now, "recorded_runs": len(events),
              "complete": False, "race_cycle_operational": False,
              "generation": None, "blocker": event["blocker"]}
    Path("status.json").write_text(json.dumps(status, indent=2) + "\n")
    Path("MONITOR.md").write_text("# Research monitor\n\n"
        + "\n".join("- " + k + ": " + str(v) for k,v in status.items()) + "\n")

if __name__ == "__main__":
    main()
