"""Sealed historical bootstrap and prospective promotion for virtual predictions."""
from collections import defaultdict
import hashlib
import math
from pathlib import Path

from . import core as c, learning as ml, paper

WARMUP = 10
MIN_SCORED = 300
BLOCK_DAYS = 5
SEED = 20261205
UNIFORM = "uniform_no_training_v1"
LOGISTIC = "strong_logistic_c010_v2"
CANDIDATE = "regularized_blend_challenger_v3"
# A different model or new experiment must register a new immutable identifier.
REPORT = Path("ledger/autonomous_learning.json")
FORECAST = "learning_forecasts"
COMPARATORS = ("active", "uniform", "logistic")
VERSION = 1


def bootstrap(state):
    """Read current AND old monthly partitions; never create a retroactive lock.

    core.inspect has already authenticated snapshot/result schemas, joins and
    timestamps. Only finalized, settled official rows are projected as labels.
    """
    latest = {}
    for row in sorted(state["schedule"], key=lambda r: c.stamp(r["captured_utc"])):
        latest[c.race_key(row)] = row
    active = {c.race_version(r) for r in latest.values()
              if not r["cancelled"] and r.get("status") != "unconfirmed"}
    snapshots = [s for s in state["snapshots"] if s["pre_race_valid"] and c.race_version(s) in active]
    verified = {c.race_version(s) for s in snapshots}
    labels = paper.label_only([r for r in state["results"] if r.get("paper") is not None
                               and r["finish"] and c.race_version(r) in verified])
    return snapshots, labels


def previous(root):
    row = c.read_json(root/REPORT)
    if row is None:
        return None
    c.verify(row)
    if row.get("schema_version") != VERSION or set(row.get("domains", {})) != set(c.DOMAINS):
        raise ValueError("Unrecognized learning state")
    for d in row["domains"].values():
        if d["active_model"] not in {UNIFORM, CANDIDATE}:
            raise ValueError("Unregistered active model")
        if d["active_model"] == CANDIDATE:
            e=d["promotion_evidence"]
            if (not isinstance(e,dict) or e.get("decision")!="promoted"
                    or e.get("paired_races",0)<MIN_SCORED or e.get("jst_days",0)<2*BLOCK_DAYS
                    or not d["promotion_utc"] or not isinstance(d.get("promotion_training_sha256"),str)
                    or len(d["promotion_training_sha256"])!=64 or set(e.get("comparisons",{}))!=set(COMPARATORS)
                    or any(not all(type(m.get(k)) in (int,float) and math.isfinite(m[k]) and m[k]<0
                                   for k in ("upper","delta"))
                           for name in COMPARATORS for metric in ("log_loss","brier")
                           for m in [e["comparisons"][name].get(metric,{})])):
                raise ValueError("Active model has no promotion evidence")
            c.stamp(d["promotion_utc"])
        elif d["promotion_utc"] is not None or d["promotion_evidence"] is not None:
            raise ValueError("Unexpected uniform activation provenance")
    return row


def _model(model_id, card, values, n):
    numbers = [str(r["number"]) for r in card["runners"]]
    probs = dict(zip(numbers, values, strict=True))
    _vector(probs, set(numbers))
    return {"model_id": model_id, "probabilities": probs, "training_count": n}


def _vector(probs, field):
    if (not isinstance(probs, dict) or set(probs) != field or
        any(type(v) not in (float,int) or not math.isfinite(v) or not 0 < v < 1 for v in probs.values()) or
        not math.isclose(math.fsum(probs.values()), 1., rel_tol=0, abs_tol=1e-9)):
        raise ValueError("Missing, non-finite or unnormalized probability")
    return probs


def _fit(train, target):
    return next(ml._fit_fold(train, [target], SEED, challenger_model=ml.DIAGNOSTIC_SHADOW,
                            regularization=0.10))


def _training_identity(train):
    return hashlib.sha256(c.canonical([
        [list(row["key"]),c.iso(row["cutoff"]),row["features"],winner] for row,winner in
        sorted(train,key=lambda pair:(pair[0]["start"],pair[0]["key"]))
    ]).encode()).hexdigest()


def infer(snapshot, boot, report, clock):
    train, card = ml.live_training(snapshot, *boot)
    display = report["domains"][snapshot["domain"]] if report else None
    uniform = _model(UNIFORM, card, [1/len(card["runners"])]*len(card["runners"]), 0)
    models = {"baseline": uniform, "shadow": None}
    if len(train) < WARMUP:
        if display and display["active_model"] != UNIFORM:
            raise ValueError("Promoted model lost its training evidence")
        return models, None
    b, x = _fit(train, card)
    logistic = _model(LOGISTIC, card, b, len(train))
    candidate = _model(CANDIDATE, card, x, len(train))
    if display and display["active_model"] == CANDIDATE:
        activation = c.stamp(display["promotion_utc"])
        if activation >= card["cutoff"]:
            raise ValueError("Model activation cannot affect an older snapshot")
        frozen, _ = ml.live_training(snapshot, *boot, frozen_at=activation)
        if len(frozen) < WARMUP or _training_identity(frozen)!=display["promotion_training_sha256"]:
            raise ValueError("Promoted model lost its frozen fold")
        _, values = _fit(frozen, card)
        models = {"baseline": _model(CANDIDATE,card,values,len(frozen)), "shadow": logistic}
    else:
        models["shadow"] = candidate
    sealed_at=clock()
    if not card["cutoff"] <= sealed_at < card["start"]:
        return models, None
    numbers = {str(r["number"]) for r in card["runners"]}
    evidence = c.signed({**{k:snapshot[k] for k in ("domain","race_id","scheduled_start_utc")},
        "captured_utc":c.iso(sealed_at), "snapshot_sha256":snapshot["sha256"],
        "candidate_model":CANDIDATE, "active_model":models["baseline"]["model_id"],
        "training_count":len(train),
        "training_feature_sha256":_training_identity(train),
        "vectors":{name:_vector(model["probabilities"],numbers) for name,model in
                   {"uniform":uniform,"logistic":logistic,"candidate":candidate,"active":models["baseline"]}.items()}})
    return models, evidence


def _evaluate(rows):
    n=len(rows)
    days=len({day for day,_ in rows})
    metrics={}
    adequate=n>=MIN_SCORED and days>=2*BLOCK_DAYS
    passed=adequate
    for reference in COMPARATORS:
        pairs=[(day,scored[reference],scored["candidate"]) for day,scored in rows]
        bounds=(ml._paired_bootstrap(pairs,count=2000,length=BLOCK_DAYS,seed=SEED,
                 upper_quantile=1-.05/(2*len(COMPARATORS))) if adequate else None)
        metrics[reference]={}
        for i,name in enumerate(("log_loss","brier")):
            baseline=math.fsum(b[i] for _,b,_ in pairs)/n if n else None
            candidate=math.fsum(x[i] for _,_,x in pairs)/n if n else None
            delta=math.fsum(x[i]-b[i] for _,b,x in pairs)/n if n else None
            upper=bounds[i] if bounds else None
            metrics[reference][name]={"reference":baseline,"candidate":candidate,"delta":delta,"upper":upper}
            passed=passed and delta is not None and upper is not None and delta<0 and upper<0
    reason=("promotion_gate_passed" if passed else "paired_improvement_not_established" if adequate else
            "insufficient_paired_races" if n<MIN_SCORED else "insufficient_race_days")
    return {"paired_races":n,"jst_days":days,"decision":"promoted" if passed else "held","reason":reason,
            "comparisons":metrics}


def refresh(root, state, now, *, enabled):
    prior=previous(root)
    snapshots, labels=bootstrap(state)
    point, versions, quality=ml.build_point_in_time_rows(snapshots,labels)
    snapshot_index={r["sha256"]:r for r in state["snapshots"]}
    fixed={(c.race_version(r),r["model_role"]):r for r in state["paper_tickets"] if "strategy_id" not in r}
    scored=defaultdict(list)
    seen=set()
    for row in c.all_rows(root,FORECAST):
        v=c.race_version(row)
        snap=snapshot_index.get(row["snapshot_sha256"])
        active=fixed.get((v,"baseline"))
        shadow=fixed.get((v,"shadow"))
        start=c.stamp(row["scheduled_start_utc"])
        lock=c.stamp(row["captured_utc"])
        if (v in seen or not snap or not snap["pre_race_valid"] or c.race_version(snap)!=v
                or not c.stamp(snap["captured_utc"])<=lock<start or lock>now
                or not active or not shadow or row["candidate_model"]!=CANDIDATE
                or row["active_model"] not in {UNIFORM,CANDIDATE}
                or active["model_id"]!=row["active_model"] or c.stamp(active["captured_utc"])!=lock
                or shadow["model_id"]!=(CANDIDATE if row["active_model"]==UNIFORM else LOGISTIC)
                or shadow["snapshot_sha256"]!=snap["sha256"] or active["snapshot_sha256"]!=snap["sha256"]
                or c.stamp(shadow["captured_utc"])!=lock
                or type(row["training_count"]) is not int or row["training_count"]<WARMUP
                or set(row["vectors"])!={"candidate",*COMPARATORS}
                or not isinstance(row["training_feature_sha256"],str)
                or len(row["training_feature_sha256"])!=64
                or any(ch not in "0123456789abcdef" for ch in row["training_feature_sha256"])):
            raise ValueError("Invalid or orphaned learning forecast")
        seen.add(v)
        field={str(r["number"]) for r in snap["runners"]}
        for p in row["vectors"].values():
            _vector(p,field)
        if any(mark["probability"]!=row["vectors"][name][str(mark["number"])]
               for t,name in ((active,"active"),(shadow,"candidate" if row["active_model"]==UNIFORM else "logistic"))
               for mark in t["marks"]):
            raise ValueError("Learning forecast disagrees with its paper lock")
        if any(not math.isclose(p,1/len(field),rel_tol=0,abs_tol=1e-12) for p in row["vectors"]["uniform"].values()):
            raise ValueError("Invalid uniform comparator")
        key=ml._key(row)
        outcome=ml._as_of(versions.get(key,[]),now)
        win=ml._winner(outcome,ml._snapshot(snap)) if outcome and outcome["start"]==start else None
        if win is not None:
            nums=sorted(field,key=int)
            scores={name:ml._score([p[n] for n in nums],nums.index(str(win))) for name,p in row["vectors"].items()}
            scored[(row["domain"],row["active_model"])].append(
                (outcome["publication"],v,start.astimezone(c.JST).date(),scores))
    domains={}
    for domain in c.DOMAINS:
        old=prior["domains"][domain] if prior else {}
        active=old.get("active_model",UNIFORM)
        eligible=[]
        for card in point[domain.upper()]:
            winner=ml._winner(ml._as_of(versions.get(card["key"],[]),now),card)
            if winner is not None and card["start"]<now:
                eligible.append((card,winner))
        readiness="training_ready" if len(eligible)>=WARMUP else "insufficient_training"
        # Validate the current warm fit without scoring any in-sample prediction.
        train_digest=_training_identity(eligible)
        if readiness=="training_ready" and old.get("bootstrap_sha256")!=train_digest:
            _fit(eligible,eligible[-1][0])
        # Prespecified one-shot holdout. Ordering is when official labels became
        # available, not when races were scheduled. No repeated tests until a
        # favorable result happens to appear.
        current=sorted(scored[domain,active],key=lambda item:(item[0],item[1]))
        window=[]
        dates=set()
        for _,_,day,scores in current:
            window.append((day,scores)); dates.add(day)
            if len(window)>=MIN_SCORED and len(dates)>=2*BLOCK_DAYS:
                break
        paired=_evaluate(window)
        paired["available_pairs"]=len(current)
        stamp=old.get("promotion_utc")
        receipt=old.get("promotion_evidence")
        frozen=old.get("promotion_training_sha256")
        if paired["decision"]=="promoted":
            if enabled and active==UNIFORM:
                active,stamp,receipt,frozen=CANDIDATE,c.iso(now),paired,train_digest
            else:
                paired={**paired,"decision":"held","reason":"no_new_registered_challenger" if enabled else "promotion_disabled"}
        domains[domain]={"eligible_settled":len(eligible),"bootstrap_sha256":train_digest,
            "training_ready":readiness,"active_model":active,"candidate_model":CANDIDATE,
            "promotion_utc":stamp,"promotion_evidence":receipt,"promotion_training_sha256":frozen,"evaluation":paired}
    payload={"schema_version":VERSION,"auto_promote":"gated" if enabled else False,
             "training_min":WARMUP,"evaluation_min":MIN_SCORED,"quality":quality,"domains":domains}
    body=c.signed(payload)
    if prior==body:
        return False
    c.write_json(root/REPORT,body)
    return True


def monitor_lines(root):
    report=previous(root)
    if report is None:
        return []
    reasons={"insufficient_paired_races":"比較件数不足","insufficient_race_days":"開催日数不足",
             "paired_improvement_not_established":"改善未証明・見送り","promotion_gate_passed":"昇格条件合格",
             "no_new_registered_challenger":"新候補なし","promotion_disabled":"昇格無効"}
    out=["","## 自律学習・昇格判定（仮想予想のみ）",
         f"学習開始: 分野ごとに確定{WARMUP}件。昇格: 事前ロックした同一レース{MIN_SCORED}件・10開催日以上。"]
    for domain,d in report["domains"].items():
        e=d["evaluation"]
        readiness="学習済み" if d["training_ready"]=="training_ready" else "学習待ち"
        out.append(f"{domain.upper()}: 稼働モデル {d['active_model']}。適格学習 {d['eligible_settled']}件（{readiness}）、"
                   f"候補 {d['candidate_model']}、比較 {e['paired_races']}件。{reasons[e['reason']]}。")
        for name in COMPARATORS:
            a,b=e["comparisons"][name]["log_loss"],e["comparisons"][name]["brier"]
            if a["candidate"] is not None:
                out.append(f"{name}: LogLoss {a['reference']:.5f} → {a['candidate']:.5f}、"
                           f"Brier {b['reference']:.5f} → {b['candidate']:.5f}")
    return out+[""]
