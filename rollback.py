"""Policy-only recovery for retrospective research; never edits race ledgers."""
import datetime as dt
import json
import math
import os
from pathlib import Path
from integrity import digest

POLICY = Path("policy.json")
SNAPSHOT = Path("ledger/verified-policy.json")
AUDIT = Path("ledger/rollback.jsonl")
TRIGGERS = {"validation_failed", "metric_regression", "json_error", "hash_error"}

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)

def audit(event):
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(event, utc=dt.datetime.now(dt.timezone.utc).isoformat())
    payload["sha256"] = digest(payload)
    with AUDIT.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False, allow_nan=False)+"\n")
        f.flush()
        os.fsync(f.fileno())

def validate_policy(policy):
    if policy.get("real_money") is not False or policy.get("benchmark_mode") != "completed_races_only":
        raise ValueError("Not a retrospective research policy")
    if type(policy.get("generation")) is not int or policy["generation"] < 1:
        raise ValueError("Invalid generation")
    weights = policy["weights"]
    if set(weights) != {"frame", "number", "weight"} or not all(type(v) in (int,float) and math.isfinite(v) for v in weights.values()):
        raise ValueError("Invalid weights")
    cutoff = policy.get("effective_after_date")
    if policy["generation"] > 1 and not cutoff:
        raise ValueError("Missing cutoff")
    if cutoff is not None:
        dt.date.fromisoformat(cutoff)

def checkpoint(policy, evidence):
    """Caller supplies independently verified research gate evidence before activation."""
    validate_policy(policy)
    if evidence.get("decision") != "accepted" or evidence.get("generation") != policy["generation"]:
        raise ValueError("No accepted evidence for policy")
    if evidence.get("policy_sha256") != digest(policy):
        raise ValueError("Evidence does not bind policy")
    if evidence.get("training_count", 0) < 101 or evidence.get("validation_count", 0) < 101:
        raise ValueError("Insufficient samples")
    if evidence.get("temporal_leaks") != 0:
        raise ValueError("Unverified temporal integrity")
    if dt.date.fromisoformat(evidence["training_end"]) >= dt.date.fromisoformat(evidence["validation_start"]):
        raise ValueError("Overlapping windows")
    if policy.get("effective_after_date") != evidence.get("validation_end") or dt.date.fromisoformat(evidence["validation_start"]) > dt.date.fromisoformat(evidence["validation_end"]):
        raise ValueError("Invalid validation cutoff")
    metrics = [evidence[k] for k in ("baseline_loss","candidate_loss","baseline_brier","candidate_brier")]
    if not all(type(v) in (int,float) and math.isfinite(v) and v >= 0 for v in metrics):
        raise ValueError("Invalid metrics")
    old,new,old_brier,new_brier = metrics
    if old-new < .01 or new_brier > old_brier:
        raise ValueError("Research gate failed")
    record = {"policy":policy,"evidence":evidence}
    record["sha256"] = digest(record)
    atomic(SNAPSHOT,record)
    audit({"kind":"policy_checkpoint","generation":policy["generation"],"snapshot_sha256":record["sha256"]})

def restore(reason):
    if reason not in TRIGGERS:
        raise ValueError("Unknown rollback trigger")
    try:
        record = read(SNAPSHOT)
        if record.get("sha256") != digest({k:v for k,v in record.items() if k!="sha256"}):
            raise ValueError("Snapshot hash mismatch")
        policy = record["policy"]
        validate_policy(policy)
        if record["evidence"].get("policy_sha256") != digest(policy):
            raise ValueError("Snapshot policy binding mismatch")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        audit({"kind":"rollback_refused","reason":reason,"error":str(exc)})
        return False
    try:
        current = read(POLICY)
        previous = current.get("generation")
    except (OSError, ValueError, TypeError, AttributeError):
        previous = None
    audit({"kind":"rollback_pending","reason":reason,"previous_generation":previous,
           "restored_generation":policy["generation"],"snapshot_sha256":record["sha256"]})
    atomic(POLICY,policy)
    audit({"kind":"rollback_completed","reason":reason,"previous_generation":previous,
           "restored_generation":policy["generation"],"snapshot_sha256":record["sha256"]})
    return True

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("reason", choices=sorted(TRIGGERS))
    args = parser.parse_args()
    raise SystemExit(0 if restore(args.reason) else 1)
