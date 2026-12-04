"""Evaluate completed-race replays and gate retrospective model generations."""
import datetime as dt
import math
from pathlib import Path
from predictor import load, save, digest, probabilities, FEATURES, POLICY, DATA, OUTPUT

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

def main():
    policy = load(POLICY)
    if policy.get("benchmark_mode")!="completed_races_only" or policy.get("real_money") is not False:
        raise ValueError("Historical benchmark only")
    races = {r["race_id"]:r for r in load(DATA)}
    predictions = checked(OUTPUT)
    evaluations = checked(EVAL)
    gates = checked(GATES)
    seen = {e["race_id"] for e in evaluations}
    for p in predictions:
        if p["race_id"] in seen:
            continue
        race = races.get(p["race_id"])
        if not race or race["date"]!=p["date"]:
            continue
        if p["kind"]!="retrospective_benchmark" or digest(p["features"])!=p["input_sha256"]:
            raise ValueError("Invalid replay provenance")
        if p["date"]>=dt.date.today().isoformat():
            continue
        winners = {h["number"] for h in race["horses"] if h.get("finish")==1}
        if not winners:
            continue
        ll,bs = scores(p["probabilities"],winners)
        append(evaluations,{"kind":"historical_evaluation","utc":now(),"race_id":p["race_id"],
            "date":p["date"],"generation":p["generation"],"prediction_sha256":p["sha256"],
            "winners":sorted(winners),"log_loss":ll,"brier_score":bs})
        seen.add(p["race_id"])
    save(EVAL,evaluations)
    if not policy.get("promotion_enabled"):
        return
    # Each validation window is consumed once, even when a candidate fails.
    cutoff=max([policy.get("effective_after_date") or "0000-00-00"]+
               [g["validation_end"] for g in gates])
    lookup={p["race_id"]:p for p in predictions}
    eligible = []
    seen_eligible = set()
    for e in evaluations:
        rid = e["race_id"]
        race = races.get(rid)
        p = lookup.get(rid)
        if race is None or p is None or rid in seen_eligible:
            continue
        if e["date"] != race["date"] or p["date"] != race["date"]:
            continue
        if e["prediction_sha256"] != p["sha256"] or e["generation"] != p["generation"]:
            continue
        if p.get("kind") != "retrospective_benchmark" or digest(p["features"]) != p["input_sha256"]:
            continue
        if set(e["winners"]) != {h["number"] for h in race["horses"] if h.get("finish")==1}:
            continue
        eligible.append(e)
        seen_eligible.add(rid)
    rows=sorted((e for e in eligible if e["date"]>cutoff and e["generation"]==policy["generation"]),
                key=lambda e:(e["date"],e["race_id"]))
    minimum=max(101,int(policy["minimum_shadow_races"]))
    if len(rows)<2*minimum:
        return
    train_end=rows[minimum-1]["date"]
    train=[e for e in rows if e["date"]<=train_end]
    remaining=[e for e in rows if e["date"]>train_end]
    if len(remaining)<minimum:
        return
    validation_end=remaining[minimum-1]["date"]
    validation=[e for e in remaining if e["date"]<=validation_end]
    base=policy["weights"]
    def mean_loss(weights, window):
        return math.fsum(scores(probabilities(lookup[e["race_id"]]["features"],weights),set(e["winners"]))[0] for e in window)/len(window)
    candidates=[dict(base,**{k:base[k]+delta}) for k in FEATURES for delta in (-.05,.05)]
    candidate=min(candidates,key=lambda w:mean_loss(w,train))
    old=mean_loss(base,validation)
    new=mean_loss(candidate,validation)
    accepted=old-new>=max(.01,float(policy["minimum_improvement"]))
    append(gates,{"kind":"historical_generation_gate","utc":now(),"generation":policy["generation"],
        "candidate_generation":policy["generation"]+1,"training_end":train_end,
        "validation_start":validation[0]["date"],"validation_end":validation_end,
        "training_count":len(train),"validation_count":len(validation),
        "baseline_loss":old,"candidate_loss":new,"candidate_weights":candidate,
        "decision":"accepted" if accepted else "rejected",
        "validation_prediction_hashes":[e["prediction_sha256"] for e in validation]})
    save(GATES,gates)
    if accepted:
        policy.update(weights=candidate,generation=policy["generation"]+1,effective_after_date=validation_end)
        save(POLICY,policy)

if __name__=="__main__":
    main()
