"""Read-only integrity checks for completed-race research ledgers."""
import hashlib
import json
from collections import Counter

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()

def valid_hash(record):
    try:
        return record.get("sha256") == digest({k:v for k,v in record.items() if k != "sha256"})
    except (ValueError, TypeError, AttributeError):
        return False

def unique_index(rows):
    counts = Counter(r.get("race_id") for r in rows if isinstance(r,dict)
                     and isinstance(r.get("race_id"),str))
    return {r["race_id"]:r for r in rows if isinstance(r,dict)
            and isinstance(r.get("race_id"),str) and counts[r["race_id"]] == 1}

def inspect(races, predictions, evaluations):
    a,b,c = map(unique_index,(races,predictions,evaluations))
    aligned = []
    for rid in sorted(a.keys() & b.keys() & c.keys()):
        r,p,e = a[rid],b[rid],c[rid]
        if not valid_hash(p) or not valid_hash(e):
            continue
        if r.get("date") != p.get("date") or r.get("date") != e.get("date"):
            continue
        if e.get("prediction_sha256") != p.get("sha256") or e.get("generation") != p.get("generation"):
            continue
        aligned.append(rid)
    return {"aligned":aligned,"missing_predictions":sorted(a.keys()-b.keys()),
            "missing_evaluations":sorted((a.keys() & b.keys())-c.keys()),
            "orphan_predictions":sorted(b.keys()-a.keys()),
            "orphan_evaluations":sorted(c.keys()-a.keys()),
            "invalid_or_duplicate_counts":[len(races)-len(a),len(predictions)-len(b),len(evaluations)-len(c)]}
