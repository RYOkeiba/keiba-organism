"""Retrospective probability calibration for completed archived races only."""
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
from zoneinfo import ZoneInfo

DATA = Path("data/races.json")
OUTPUT = Path("data/predictions.json")
POLICY = Path("policy.json")
FEATURES = ("frame", "number", "weight")

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)

def digest(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2,
                              allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def feature_rows(horses):
    rows = []
    for h in sorted(horses, key=lambda h: h["number"]):
        row = {"number": h["number"]}
        for name in FEATURES:
            value = h[name]
            if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
                raise ValueError("Missing or invalid archived feature: " + name)
            row[name] = float(value)
        rows.append(row)
    if len(rows) < 2 or len({r["number"] for r in rows}) != len(rows):
        raise ValueError("Invalid field")
    return rows

def probabilities(rows, weights):
    if set(weights) != set(FEATURES):
        raise ValueError("Unsupported feature configuration")
    if not all(math.isfinite(v) for v in weights.values()):
        raise ValueError("Nonfinite weights")
    means = {k: math.fsum(r[k] for r in rows)/len(rows) for k in FEATURES}
    scales = {k: math.sqrt(math.fsum((r[k]-means[k])**2 for r in rows)/len(rows)) or 1.0 for k in FEATURES}
    scores = [math.fsum(weights[k]*(r[k]-means[k])/scales[k] for k in FEATURES) for r in rows]
    peak = max(scores)
    exps = [math.exp(s-peak) for s in scores]
    total = math.fsum(exps)
    return [{"number": r["number"], "probability": e/total} for r,e in zip(rows,exps)]

def historical_policies(policy, records, gates):
    """Reconstruct simulated historical model availability, never publication time."""
    generation = policy["generation"]
    if type(generation) is not int or generation < 1:
        raise ValueError("Invalid active generation")
    if not isinstance(gates, list):
        raise ValueError("Invalid generation ledger")
    for gate in gates:
        if digest({k:v for k,v in gate.items() if k != "sha256"}) != gate.get("sha256"):
            raise ValueError("Generation ledger integrity failure")
    baseline = {k:0 for k in FEATURES}
    # Generation one is the fixed, outcome-independent uniform baseline.
    history = [(1, None, baseline, None)]
    for n in range(2, generation+1):
        matches = [g for g in gates if g.get("kind") == "historical_generation_gate"
                   and g.get("decision") == "accepted" and g.get("generation") == n-1
                   and g.get("candidate_generation") == n]
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous historical generation")
        gate = matches[0]
        cutoff = dt.date.fromisoformat(gate["validation_end"])
        train_end = dt.date.fromisoformat(gate["training_end"])
        val_start = dt.date.fromisoformat(gate["validation_start"])
        prior = history[-1][1]
        if not train_end < val_start <= cutoff or (prior is not None and train_end <= prior):
            raise ValueError("Invalid historical generation chronology")
        if gate["training_count"] < 101 or gate["validation_count"] < 101:
            raise ValueError("Insufficient historical gate evidence")
        weights = gate["candidate_weights"]
        if set(weights) != set(FEATURES) or not all(type(v) in (int,float) and math.isfinite(v) for v in weights.values()):
            raise ValueError("Invalid historical weights")
        history.append((n, cutoff, weights, gate["sha256"]))
    active = history[-1]
    if active[2] != policy["weights"] or (active[1].isoformat() if active[1] else None) != policy.get("effective_after_date"):
        raise ValueError("Active policy and historical gates disagree")
    for record in records:
        n = record["generation"]
        if type(n) is not int or n < 1:
            raise ValueError("Invalid existing generation")
        if n > generation:
            continue  # Preserve superseded records after policy rollback.
        entry = history[n-1]
        if record["weights"] != entry[2] or record.get("effective_after_date") != (entry[1].isoformat() if entry[1] else None):
            raise ValueError("Existing policy history mismatch")
        if entry[1] is not None and dt.date.fromisoformat(record["date"]) <= entry[1]:
            raise ValueError("Existing record violates historical cutoff")
    return history

def policy_for_date(history, date):
    return next(entry for entry in reversed(history) if entry[1] is None or date > entry[1])

def main():
    policy = load(POLICY)
    if policy.get("benchmark_mode") != "completed_races_only" or policy.get("real_money") is not False:
        raise ValueError("Retrospective research policy required")
    today = dt.datetime.now(ZoneInfo("Asia/Tokyo")).date()
    raw = load(DATA) if DATA.exists() else []
    if not isinstance(raw, list):
        print(canonical({"event":"invalid_archive","reason":"Expected list"}))
        raw = []
    races = []
    for r in raw:
        if not isinstance(r, dict) or not isinstance(r.get("race_id"), str) or not isinstance(r.get("date"), str) or not isinstance(r.get("horses"), list) or not all(isinstance(h, dict) for h in r["horses"]):
            print(canonical({"event":"skip_invalid_race"}))
            continue
        try:
            dt.date.fromisoformat(r["date"])
        except ValueError:
            print(canonical({"event":"skip_invalid_date","race_id":r["race_id"]}))
            continue
        races.append(r)
    races.sort(key=lambda r: (r["date"], r["race_id"]))
    records = load(OUTPUT) if OUTPUT.exists() else []
    seen = set()
    for record in records:
        payload = {k:v for k,v in record.items() if k != "sha256"}
        if digest(payload) != record.get("sha256") or record["race_id"] in seen:
            raise ValueError("Existing ledger integrity failure")
        seen.add(record["race_id"])
    gates_path = Path("data/generations.json")
    history = historical_policies(policy, records, load(gates_path) if gates_path.exists() else [])
    initial_count = len(records)
    errors = []
    for race in races:
        rid = race["race_id"]
        if rid in seen:
            continue
        date = dt.date.fromisoformat(race["date"])
        if date >= today or race.get("grade") not in ("G1","G2","G3"):
            continue
        if not (len(rid)==12 and rid.isdigit() and 1<=int(rid[4:6])<=10):
            continue
        generation, cutoff_date, weights, gate_hash = policy_for_date(history, date)
        cutoff = cutoff_date.isoformat() if cutoff_date else None
        # Archive completion is the scraper contract; do not inspect outcome fields.
        try:
            rows = feature_rows(race["horses"])
            distribution = probabilities(rows, weights)
        except (ValueError, KeyError, TypeError) as exc:
            errors.append({"race_id":rid,"error":str(exc)})
            continue
        payload = {"race_id":rid,"date":race["date"],
                   "kind":"retrospective_benchmark","generation":generation,
                   "effective_after_date":cutoff,"weights":weights,
                   "features":rows,"probabilities":distribution,
                   "input_sha256":digest(rows),
                   "policy_sha256":digest({"generation":generation,"effective_after_date":cutoff,"weights":weights,"gate_sha256":gate_hash}),
                   "generation_gate_sha256":gate_hash,
                   "provenance":"Historical archive fields; not certified pre-race snapshots",
                   "utc":dt.datetime.now(dt.timezone.utc).isoformat()}
        records.append(dict(payload,sha256=digest(payload)))
        seen.add(rid)
    if len(records) != initial_count or not OUTPUT.exists():
        save(OUTPUT, records)
    for e in errors:
        print(canonical(e))
    print(canonical({"event":"historical_replay_complete","processed":len(records)-initial_count,"archive_count":len(races),"skipped_invalid_features":len(errors)}))

if __name__ == "__main__":
    main()
