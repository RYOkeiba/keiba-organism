"""Evaluate completed-race replays and gate retrospective model generations."""
import argparse
import sys
import datetime as dt
import math
import json
from zoneinfo import ZoneInfo
from integrity import inspect, unique_index, valid_hash
import rollback
from pathlib import Path
from predictor import load, save, digest, probabilities, FEATURES, POLICY, DATA, OUTPUT, feature_rows, historical_policies, policy_for_date

EVAL = Path("data/evaluations.json")
GATES = Path("data/generations.json")

def scores(distribution, winners):
    p = {r["number"]: r["probability"] for r in distribution}
    if len(p)!=len(distribution) or not winners or not winners <= p.keys():
        raise ValueError("Invalid field or winner")
    if any(not math.isfinite(v) or v<0 or v>1 for v in p.values()) or not math.isclose(math.fsum(p.values()),1,abs_tol=1e-10):
        raise ValueError("Invalid probability distribution")
    target = 1/len(winners)
    return (math.fsum(-target*math.log(max(p[n],1e-15)) for n in winners),
            math.fsum((v-(target if n in winners else 0))**2 for n,v in p.items()))

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def checked(path):
    rows = load(path) if path.exists() else []
    for r in rows:
        if digest({k:v for k,v in r.items() if k!="sha256"}) != r.get("sha256"):
            raise ValueError("Ledger integrity failure: "+str(path))
    return rows

def append(rows, payload):
    rows.append(dict(payload,sha256=digest(payload)))

def run(*, evaluate_only=False):
    policy = load(POLICY)
    if policy.get("benchmark_mode")!="completed_races_only" or policy.get("real_money") is not False:
        raise ValueError("Historical benchmark only")
    archive = load(DATA)
    predictions = load(OUTPUT) if OUTPUT.exists() else []
    evaluations = load(EVAL) if EVAL.exists() else []
    if not all(isinstance(x,list) for x in (archive,predictions,evaluations)):
        raise ValueError("Invalid ledger JSON structure")
    races = unique_index(archive)
    prediction_index = unique_index(predictions)
    gates = checked(GATES)
    history = historical_policies(policy, [], gates)
    today = dt.datetime.now(ZoneInfo("Asia/Tokyo")).date()
    def eligible_prediction(p,race):
        try:
            date = dt.date.fromisoformat(race["date"])
            if date >= today or race.get("grade") not in ("G1","G2","G3"):
                return False
            rid = race["race_id"]
            if len(rid)!=12 or not rid.isdigit() or not 1<=int(rid[4:6])<=10:
                return False
            gen,cutoff,weights,_ = policy_for_date(history,date)
            return (valid_hash(p) and p["kind"]=="retrospective_benchmark" and p["date"]==race["date"]
                    and p["generation"]==gen and p["weights"]==weights
                    and p.get("effective_after_date")== (cutoff.isoformat() if cutoff else None)
                    and p["features"]==feature_rows(race["horses"])
                    and digest(p["features"])==p["input_sha256"]
                    and p["probabilities"]==probabilities(p["features"],weights))
        except (ValueError,TypeError,KeyError,AttributeError,OverflowError):
            return False
    seen = {e.get("race_id") for e in evaluations if isinstance(e,dict)}
    initial = len(evaluations)
    for p in prediction_index.values():
        if p["race_id"] in seen:
            continue
        race = races.get(p["race_id"])
        if not race or not eligible_prediction(p,race):
            continue
        winners = {h["number"] for h in race["horses"] if h.get("finish")==1}
        if not winners:
            continue
        ll,bs = scores(p["probabilities"],winners)
        append(evaluations,{"kind":"historical_evaluation","utc":now(),"race_id":p["race_id"],
            "date":p["date"],"generation":p["generation"],"prediction_sha256":p["sha256"],
            "winners":sorted(winners),"log_loss":ll,"brier_score":bs})
        seen.add(p["race_id"])
    if len(evaluations)!=initial or not EVAL.exists():
        save(EVAL,evaluations)
    report = inspect(archive,predictions,evaluations)
    if evaluate_only or not policy.get("promotion_enabled"):
        return
    # Each validation window is consumed once, even when a candidate fails.
    cutoff=max([policy.get("effective_after_date") or "0000-00-00"]+
               [g["validation_end"] for g in gates])
    lookup=prediction_index
    aligned=set(report["aligned"])
    eligible = []
    seen_eligible = set()
    for e in unique_index(evaluations).values():
        rid = e["race_id"]
        if rid not in aligned:
            continue
        race = races.get(rid)
        p = lookup.get(rid)
        if race is None or p is None or rid in seen_eligible:
            continue
        if e["date"] != race["date"] or p["date"] != race["date"]:
            continue
        if e["prediction_sha256"] != p["sha256"] or e["generation"] != p["generation"]:
            continue
        if not eligible_prediction(p,race):
            continue
        if set(e["winners"]) != {h["number"] for h in race["horses"] if h.get("finish")==1}:
            continue
        try:
            ll,bs = scores(p["probabilities"],set(e["winners"]))
            if not math.isclose(ll,e["log_loss"],rel_tol=1e-12,abs_tol=1e-12) or not math.isclose(bs,e["brier_score"],rel_tol=1e-12,abs_tol=1e-12):
                continue
        except (ValueError,TypeError,KeyError):
            continue
        eligible.append(e)
        seen_eligible.add(rid)
    report["eligible"] = [e["race_id"] for e in eligible]
    report["excluded_evaluation_ids"] = sorted(set(unique_index(evaluations))-set(report["eligible"]))
    rollback.audit({"kind":"historical_integrity","report":report})
    rows=sorted((e for e in eligible if e["date"]>cutoff and e["generation"]==policy["generation"]),
                key=lambda e:(e["date"],e["race_id"]))
    rules=policy["promotion_gate"]
    train_min=max(101,int(policy["minimum_shadow_races"]),int(rules["minimum_training_races"]))
    validation_min=max(101,int(policy["minimum_shadow_races"]),int(rules["minimum_validation_races"]))
    if len(rows)<train_min+validation_min:
        rollback.audit({"kind":"gate_deferred","reason":"insufficient_samples","eligible_count":len(rows)})
        return
    train_end=rows[train_min-1]["date"]
    train=[e for e in rows if e["date"]<=train_end]
    remaining=[e for e in rows if e["date"]>train_end]
    if len(remaining)<validation_min:
        rollback.audit({"kind":"gate_deferred","reason":"insufficient_disjoint_dates"})
        return
    validation_end=remaining[validation_min-1]["date"]
    validation=[e for e in remaining if e["date"]<=validation_end]
    base=policy["weights"]
    def mean_metrics(weights, window):
        values=[scores(probabilities(lookup[e["race_id"]]["features"],weights),set(e["winners"])) for e in window]
        return tuple(math.fsum(v[i] for v in values)/len(values) for i in (0,1))
    def mean_loss(weights,window):
        return mean_metrics(weights,window)[0]
    candidates=[dict(base,**{k:base[k]+delta}) for k in FEATURES for delta in (-.05,.05)]
    candidate=min(candidates,key=lambda w:mean_loss(w,train))
    old,old_brier=mean_metrics(base,validation)
    new,new_brier=mean_metrics(candidate,validation)
    temporal_leaks=int(not (cutoff < train_end < validation[0]["date"] <= validation_end))
    accepted=(old-new>=max(.01,float(policy["minimum_improvement"]),float(rules["minimum_log_loss_improvement"]))
              and new_brier-old_brier<=min(0,float(rules["maximum_brier_increase"]))
              and temporal_leaks==0 and int(rules["maximum_temporal_leaks"])==0
              and rules["require_disjoint_dates"] is True)
    append(gates,{"kind":"historical_generation_gate","utc":now(),"generation":policy["generation"],
        "candidate_generation":policy["generation"]+1,"training_end":train_end,
        "validation_start":validation[0]["date"],"validation_end":validation_end,
        "training_count":len(train),"validation_count":len(validation),
        "baseline_loss":old,"candidate_loss":new,"candidate_weights":candidate,
        "baseline_brier":old_brier,"candidate_brier":new_brier,"temporal_leaks":temporal_leaks,
        "decision":"accepted" if accepted else "rejected",
        "validation_prediction_hashes":[e["prediction_sha256"] for e in validation]})
    save(GATES,gates)
    if accepted:
        candidate_policy=dict(policy,weights=candidate,generation=policy["generation"]+1,effective_after_date=validation_end)
        evidence=dict(gates[-1],generation=candidate_policy["generation"],policy_sha256=digest(candidate_policy))
        rollback.checkpoint(candidate_policy,evidence)
        save(POLICY,candidate_policy)
    else:
        reason="metric_regression" if new>old or new_brier>old_brier else "validation_failed"
        rollback.restore(reason)

def main(argv=()):
    parser = argparse.ArgumentParser()
    parser.add_argument("--evaluate-only", action="store_true",
                        help="Record evaluations without mutating formal generation settings.")
    args = parser.parse_args(argv)
    try:
        run(evaluate_only=args.evaluate_only)
    except (OSError,ValueError,KeyError,TypeError,AttributeError,ArithmeticError) as exc:
        reason="json_error" if isinstance(exc,json.JSONDecodeError) else ("hash_error" if "integrity" in str(exc).lower() or "hash" in str(exc).lower() else "validation_failed")
        rollback.audit({"kind":"evaluation_error","reason":reason,"error":str(exc)})
        if not args.evaluate_only:
            rollback.restore(reason)
        raise

if __name__=="__main__":
    main(sys.argv[1:])
