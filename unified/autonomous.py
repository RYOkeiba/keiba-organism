"""Sealed historical bootstrap and prospective promotion for virtual predictions.

Drift is advisory. For a rollback review, verify the original and previous
activation receipts, reproduce both frozen feature/training digests against
the pinned ledger at their original cutoffs, compare only pre-sealed paired
post-activation results, and approve a separate rollback change. Keep prior
locks and trials intact and register a new epoch so quarantined trials cannot
be silently reused. This module never switches on a drift flag.
"""
from collections import defaultdict
import hashlib
from types import MappingProxyType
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
CANDIDATE_V4 = "race_relative_calibrated_v4"
# Append implementations; never remap an ID. Each domain runs one challenger
# against an incumbent epoch, avoiding simultaneous tests on the same window.
CHALLENGERS = MappingProxyType({CANDIDATE: "v3", CANDIDATE_V4: "v4"})
DRIFT_RACES = 100
DRIFT_DAYS = 10
REPORT = Path("ledger/autonomous_learning.json")
FORECAST = "learning_forecasts"
COMPARATORS = ("active", "uniform", "logistic")
VERSION = 3


class BootstrapInputs(tuple):
    """Tuple-compatible live inputs and access to immutable source receipts."""

    def __new__(cls, snapshots, results, state):
        obj = super().__new__(cls, (snapshots, paper.label_only(results)))
        obj.results = results
        obj.state = state
        obj._frozen = {}
        return obj

    def frozen(self, domain, activation, manifest):
        key = (domain, activation, None if manifest is None else manifest["sha256"])
        if key in self._frozen:
            return self._frozen[key]
        if manifest is None:
            # Existing signed activations recorded the feature digest but not
            # an explicit receipt manifest. Reconstruct the schedule as of the
            # original activation instead of using today's schedule flags.
            old = bootstrap(self.state, as_of=activation)
            result = tuple(old)
        else:
            def find(kind):
                refs = set(manifest[kind])
                rows = [r for r in self.state[kind] if r["sha256"] in refs]
                if (len(rows) != len(refs)
                    or any(r["domain"] != domain or c.stamp(r["captured_utc"]) >= activation for r in rows)):
                    raise ValueError("Promoted model lost its frozen source receipts")
                for r in rows:
                    c.verify(r)
                return rows

            snapshots, results = find("snapshots"), find("results")
            eligible = {c.race_version(row) for row in snapshots if row["pre_race_valid"] is True}
            if (len(eligible) != len(snapshots)
                or any(not r["finish"] or r.get("paper") is None or c.race_version(r) not in eligible for r in results)):
                raise ValueError("Invalid frozen source receipt linkage")
            result = snapshots, paper.label_only(results)
        self._frozen[key] = result
        return result


def bootstrap(state, *, as_of=None):
    """Read current AND old monthly partitions; never create a retroactive lock.

    core.inspect has already authenticated snapshot/result schemas, joins and
    timestamps. Only finalized, settled official rows are projected as labels.
    """
    def visible(row):
        return as_of is None or c.stamp(row["captured_utc"]) < as_of

    latest = {}
    for row in sorted(state["schedule"], key=lambda r: c.stamp(r["captured_utc"])):
        if visible(row):
            latest[c.race_key(row)] = row
    active = {c.race_version(r) for r in latest.values()
              if not r["cancelled"] and r.get("status") != "unconfirmed"}
    snapshots = [s for s in state["snapshots"] if s["pre_race_valid"] and c.race_version(s) in active and visible(s)]
    verified = {c.race_version(s) for s in snapshots}
    results = [r for r in state["results"] if r.get("paper") is not None
               and r["finish"] and c.race_version(r) in verified and visible(r)]
    return BootstrapInputs(snapshots, results, state)


def _registry(config):
    choices = tuple(CHALLENGERS)[:1] if config is None else config
    if not isinstance(choices, (list, tuple)) or not choices or (
        tuple(choices) != tuple(x for x in CHALLENGERS if x in choices)
    ):
        raise ValueError("Challenger registry must contain unique registered IDs in version order")
    return tuple(choices)


def _next_challenger(choices, active):
    order = (UNIFORM, *CHALLENGERS)
    return next((model for model in reversed(choices) if order.index(model) > order.index(active)), None)


def _hex(value):
    return isinstance(value, str) and len(value) == 64 and all(ch in "0123456789abcdef" for ch in value)


def _training_manifest(boot, domain):
    return c.signed({"schema_version": 1,
                     "snapshots": sorted(r["sha256"] for r in boot[0] if r["domain"] == domain),
                     "results": sorted(r["sha256"] for r in boot.results if r["domain"] == domain)})


def _check_training_manifest(row):
    c.verify(row)
    if (set(row) != {"schema_version", "snapshots", "results", "sha256"} or row["schema_version"] != 1
        or any(not isinstance(row[k], list) or len(row[k]) < WARMUP or not all(_hex(s) for s in row[k])
               or row[k] != sorted(set(row[k])) for k in ("snapshots", "results"))):
        raise ValueError("Invalid frozen training evidence manifest")


def _check_trial_seal(row):
    c.verify(row)
    keys = {"schema_version", "candidate", "incumbent", "epoch_utc", "sealed_utc", "pairs", "evaluation", "sha256"}
    if (set(row) != keys or row["schema_version"] != 1 or row["candidate"] not in CHALLENGERS
        or row["incumbent"] not in (UNIFORM, *CHALLENGERS)
        or _next_challenger((row["candidate"],), row["incumbent"]) != row["candidate"]
        or (row["incumbent"] == UNIFORM) != (row["epoch_utc"] is None)
        or row["epoch_utc"] is not None and not c.stamp(row["epoch_utc"]) < c.stamp(row["sealed_utc"])):
        raise ValueError("Invalid sealed promotion trial identity")
    c.stamp(row["sealed_utc"])
    pairs, e = row["pairs"], row["evaluation"]
    if (not isinstance(pairs, list) or len(pairs) < MIN_SCORED
        or any(not isinstance(pair, list) or len(pair) != 2 or not all(_hex(h) for h in pair) for pair in pairs)
        or len({pair[0] for pair in pairs}) != len(pairs) or len({pair[1] for pair in pairs}) != len(pairs)
        or not isinstance(e, dict) or e.get("paired_races") != len(pairs)
        or type(e.get("jst_days")) is not int or not 2 * BLOCK_DAYS <= e["jst_days"] <= len(pairs)
        or e.get("decision") not in ("held", "promoted") or e.get("decision") == "promoted" and not _passed(e)):
        raise ValueError("Invalid sealed promotion trial evidence")


def _passed(evidence):
    if (not isinstance(evidence,dict) or evidence.get("decision")!="promoted"
        or type(evidence.get("paired_races")) is not int or evidence["paired_races"]<MIN_SCORED
        or type(evidence.get("jst_days")) is not int or evidence["jst_days"]<2*BLOCK_DAYS
        or not isinstance(evidence.get("comparisons"),dict) or set(evidence["comparisons"])!=set(COMPARATORS)):
        return False
    for name in COMPARATORS:
        comparator=evidence["comparisons"][name]
        if not isinstance(comparator,dict):
            return False
        for metric in ("log_loss","brier"):
            m=comparator.get(metric)
            if not isinstance(m,dict) or not all(
                type(m.get(k)) in (int,float) and math.isfinite(m[k]) and m[k]<0 for k in ("upper","delta")
            ):
                return False
    return True


def _activation_history(d):
    old = d.get("activation_history")
    if old is not None:
        return list(old)
    if d.get("active_model", UNIFORM) == UNIFORM:
        return []
    return [{"model": d["active_model"], "prior_model": UNIFORM, "promoted_utc": d["promotion_utc"],
             "training_sha256": d["promotion_training_sha256"], "evidence": d["promotion_evidence"]}]


def previous(root):
    row = c.read_json(root/REPORT)
    if row is None:
        return None
    c.verify(row)
    if row.get("schema_version") not in (1, 2, VERSION) or set(row.get("domains", {})) != set(c.DOMAINS):
        raise ValueError("Unrecognized learning state")
    order = (UNIFORM, *CHALLENGERS)
    for d in row["domains"].values():
        active = d["active_model"]
        if active not in order or row["schema_version"] == 1 and active not in (UNIFORM, CANDIDATE):
            raise ValueError("Unregistered active model")
        last_model, last_time = UNIFORM, None
        if row["schema_version"] >= 2 and not isinstance(d.get("activation_history"), list):
            raise ValueError("Missing registered model activation history")
        if row["schema_version"] == VERSION and not isinstance(d.get("sealed_trials"), list):
            raise ValueError("Missing sealed promotion trials")
        trials = {}
        for seal in d.get("sealed_trials", ()):
            _check_trial_seal(seal)
            key = _trial_key(seal)
            if key in trials:
                raise ValueError("Duplicate sealed promotion trial")
            trials[key] = seal
        for receipt in _activation_history(d):
            model = receipt["model"]
            at = c.stamp(receipt["promoted_utc"])
            if (model not in CHALLENGERS or receipt["prior_model"] != last_model
                or order.index(model) <= order.index(last_model) or last_time is not None and at <= last_time
                or not _hex(receipt["training_sha256"]) or not _passed(receipt["evidence"])):
                raise ValueError("Invalid registered model activation history")
            if "cohort_sha256" in receipt["evidence"] and "training_manifest" not in receipt:
                raise ValueError("Model activation lacks its frozen training evidence")
            if "training_manifest" in receipt:
                _check_training_manifest(receipt["training_manifest"])
                seal = trials.get((model, last_model, c.iso(last_time) if last_time is not None else None))
                if (not seal or c.stamp(seal["sealed_utc"]) > at
                    or receipt["evidence"] != _sealed_evaluation(seal)):
                    raise ValueError("Model activation lacks its original sealed promotion trial")
            last_model,last_time = model,at
        epochs = {UNIFORM: None} | {r["model"]: c.iso(c.stamp(r["promoted_utc"])) for r in _activation_history(d)}
        if any(incumbent not in epochs or epoch != epochs[incumbent] for _,incumbent,epoch in trials):
            raise ValueError("Sealed promotion trial lacks its incumbent epoch")
        if active != last_model:
            raise ValueError("Active model has no promotion evidence")
        if active == UNIFORM:
            if any(d.get(key) is not None for key in ("promotion_utc", "promotion_training_sha256", "promotion_evidence")):
                raise ValueError("Unexpected uniform activation provenance")
        else:
            receipt = _activation_history(d)[-1]
            if (d["promotion_utc"],d["promotion_training_sha256"],d["promotion_evidence"]) != (
                receipt["promoted_utc"],receipt["training_sha256"],receipt["evidence"]
            ):
                raise ValueError("Active promotion receipt does not match its lineage")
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


def _fit_registered(model, train, target):
    if CHALLENGERS[model] == "v3":
        return _fit(train,target)
    return next(ml.fit_v4(train,[target],SEED))


def _training_identity(train, model=CANDIDATE):
    schema = CHALLENGERS[model]
    def payload(row,winner):
        key=[list(row["key"]),c.iso(row["cutoff"])]
        if schema == "v3":
            # Byte-identical digest to the original v1 promotion receipt.
            return [*key,row["features"],winner]
        return [*key,row["features_v4"],c.iso(row["label_available_utc"]),winner]
    return hashlib.sha256(c.canonical([payload(row,winner) for row,winner in
        sorted(train,key=lambda pair:(pair[0]["start"],pair[0]["key"]))]).encode()).hexdigest()


def infer(snapshot, boot, report, clock, *, registry=None):
    choices = _registry(registry)
    train, card = ml.live_training(snapshot, *boot)
    display = report["domains"][snapshot["domain"]] if report else None
    incumbent = display["active_model"] if display else UNIFORM
    challenger = _next_challenger(choices,incumbent)
    uniform = _model(UNIFORM, card, [1/len(card["runners"])]*len(card["runners"]), 0)
    models = {"baseline": uniform, "shadow": None}
    scoring = challenger or (incumbent if incumbent in CHALLENGERS else None)
    if not scoring:
        return models,None
    activation = c.stamp(display["promotion_utc"]) if incumbent != UNIFORM else None
    if activation is not None:
        if activation >= card["cutoff"]:
            raise ValueError("Model activation cannot affect an older snapshot")
        lineage = display.get("activation_history", ())
        manifest = lineage[-1].get("training_manifest") if lineage else None
        if manifest is not None and not isinstance(boot, BootstrapInputs):
            raise ValueError("Cannot resolve promoted model's frozen source receipts")
        inputs = boot.frozen(snapshot["domain"], activation, manifest) if isinstance(boot, BootstrapInputs) else boot
        frozen, _ = ml.live_training(snapshot, *inputs, frozen_at=activation)
        if len(frozen) < WARMUP or _training_identity(frozen,incumbent)!=display["promotion_training_sha256"]:
            raise ValueError("Promoted model lost its frozen fold")
        _, values = _fit_registered(incumbent,frozen,card)
        models["baseline"] = _model(incumbent,card,values,len(frozen))
    if len(train) < WARMUP:
        # The incumbent's authenticated fold is independent of the live
        # challenger/comparator sample. Never drop it or invent a comparison.
        return models, None
    b, x = _fit_registered(scoring,train,card) if challenger else _fit(train,card)
    logistic = _model(LOGISTIC, card, b, len(train))
    candidate = _model(challenger,card,x,len(train)) if challenger else models["baseline"]
    models["shadow"] = candidate if challenger else logistic
    sealed_at=clock()
    if not card["cutoff"] <= sealed_at < card["start"]:
        return models,None
    numbers = {str(r["number"]) for r in card["runners"]}
    extra = ({"trial_mode":"challenger" if challenger else "active_monitor",
              "epoch_utc":display["promotion_utc"] if activation is not None else None}
             if scoring != CANDIDATE else {})
    evidence = c.signed({**{k:snapshot[k] for k in ("domain","race_id","scheduled_start_utc")},
        "captured_utc":c.iso(sealed_at), "snapshot_sha256":snapshot["sha256"],
        "candidate_model":scoring, "active_model":incumbent,
        "training_count":len(train), "training_feature_sha256":_training_identity(train,scoring),
        "vectors":{name:_vector(model["probabilities"],numbers) for name,model in
                   {"uniform":uniform,"logistic":logistic,"candidate":candidate,"active":models["baseline"]}.items()},
        **extra})
    return models,evidence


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


def _drift(rows):
    """Alert only: two disjoint race-day windows, no automatic switch."""
    by_day=defaultdict(list)
    for _,_,day,scores in rows:
        by_day[day].append((day,scores["active"],scores["logistic"]))
    window, windows, dates = [], [], []
    for day in sorted(by_day,reverse=True):
        window.extend(by_day[day])
        dates.append(day)
        if len(window)>=DRIFT_RACES and len(dates)>=DRIFT_DAYS:
            # Negative adjusted upper bound for logistic minus the incumbent
            # proves the incumbent is worse. Two windows x two metrics.
            upper=ml._paired_bootstrap(window,count=2000,length=BLOCK_DAYS,seed=SEED,
                                       upper_quantile=1-.05/4)
            windows.append({"first_day":min(dates).isoformat(),"last_day":max(dates).isoformat(),
                            "races":len(window),"days":len(dates),"reference_minus_active_upper":upper,
                            "worse":upper is not None and all(v<0 for v in upper)})
            window,dates=[],[]
        if len(windows)==2:
            break
    status=("insufficient_drift_data" if len(windows)<2 else
            "operator_review_required" if all(w["worse"] for w in windows) else "regression_not_confirmed")
    return {"status":status,"windows":windows,"auto_rollback":False,
            "reference":LOGISTIC,"available_races":len(rows),"available_days":len(by_day)}


def _cohort_rows(rows):
    rows=sorted(rows,key=lambda row:(row[0],row[1]))
    window=[]
    dates=set()
    for row in rows:
        window.append(row); dates.add(row[2])
        if len(window)>=MIN_SCORED and len(dates)>=2*BLOCK_DAYS:
            break
    return window


def _trial_window(rows):
    window = _cohort_rows(rows)
    return {**_evaluate([(r[2], r[3]) for r in window]), "available_pairs": len(rows)}


def _trial_key(seal):
    epoch = seal["epoch_utc"]
    return seal["candidate"], seal["incumbent"], c.iso(c.stamp(epoch)) if epoch is not None else None


def _sealed_evaluation(seal):
    return {**seal["evaluation"], "cohort_sha256": seal["sha256"]}


def _seal_trial(key, rows, now):
    if len(rows) < MIN_SCORED or len({r[2] for r in rows}) < 2 * BLOCK_DAYS:
        return None
    window = _cohort_rows(rows)
    candidate, incumbent, epoch = key
    seal = c.signed({"schema_version": 1, "candidate": candidate, "incumbent": incumbent,
                     "epoch_utc": epoch, "sealed_utc": c.iso(now), "pairs": [list(r[4:6]) for r in window],
                     "evaluation": {**_evaluate([(r[2], r[3]) for r in window]), "available_pairs": len(rows)}})
    _check_trial_seal(seal)
    return seal


def _validate_forecast(row, now, snapshot_index, fixed, portfolio, epochs):
    v=c.race_version(row)
    snap=snapshot_index.get(row["snapshot_sha256"])
    active,shadow=fixed.get((v,"baseline")),fixed.get((v,"shadow"))
    start,lock=map(c.stamp,(row["scheduled_start_utc"],row["captured_utc"]))
    model,incumbent=row["candidate_model"],row["active_model"]
    trial=row.get("trial_mode")
    epoch=row.get("epoch_utc")
    base={"domain","race_id","scheduled_start_utc","sha256","captured_utc","snapshot_sha256","candidate_model",
          "active_model","training_count","training_feature_sha256","vectors"}
    if trial is None:
        legal=(set(row)==base and model==CANDIDATE and incumbent in {UNIFORM,CANDIDATE})
        trial="active_monitor" if model==incumbent else "challenger"
        if incumbent != UNIFORM:
            epoch=epochs.get(incumbent)
    else:
        legal=(set(row)==base|{"trial_mode","epoch_utc"} and model in CHALLENGERS
               and incumbent in (UNIFORM,*CHALLENGERS) and epoch==epochs.get(incumbent)
               and (incumbent==UNIFORM or epoch is not None and c.stamp(epoch)<lock)
               and ("active_monitor" if model==incumbent else "challenger")==trial
               and (model==incumbent or _next_challenger((model,),incumbent)==model))
    is_legacy="trial_mode" not in row
    shadow_vector="candidate" if trial=="challenger" else "logistic"
    if (not legal or not snap or not snap["pre_race_valid"] or c.race_version(snap)!=v
            or not c.stamp(snap["captured_utc"])<=lock<start or lock>now
            or not active or not shadow or active["model_id"]!=incumbent
            or shadow["model_id"]!=(model if shadow_vector=="candidate" else LOGISTIC)
            or any(t["snapshot_sha256"]!=snap["sha256"] or c.stamp(t["captured_utc"])!=lock
                   for t in (active,shadow))
            or type(row["training_count"]) is not int or row["training_count"]<WARMUP
            or set(row["vectors"])!={"candidate",*COMPARATORS} or not _hex(row["training_feature_sha256"])):
        raise ValueError("Invalid or orphaned learning forecast")
    field={str(r["number"]) for r in snap["runners"]}
    vectors=row["vectors"]
    for p in vectors.values():
        _vector(p,field)
    if any(mark["probability"]!=vectors[name][str(mark["number"])]
           for t,name in ((active,"active"),(shadow,shadow_vector)) for mark in t["marks"]):
        raise ValueError("Learning forecast disagrees with its paper lock")
    if any(not math.isclose(p,1/len(field),rel_tol=0,abs_tol=1e-12) for p in vectors["uniform"].values()):
        raise ValueError("Invalid uniform comparator")
    if not is_legacy:
        # New forecast receipts also bind the full vector, not only top marks.
        if (portfolio.get((v,"baseline"))!=vectors["active"]
            or portfolio.get((v,"shadow"))!=vectors[shadow_vector]
            or incumbent==UNIFORM and vectors["active"]!=vectors["uniform"]
            or trial=="active_monitor" and vectors["candidate"]!=vectors["active"]):
            raise ValueError("Learning forecast disagrees with the full sealed paper distribution")
    return v,snap,field,start,model,incumbent,epoch,trial


def refresh(root, state, now, *, enabled, registry=None):
    choices=_registry(registry)
    prior=previous(root)
    boot=bootstrap(state,as_of=now)
    snapshots,labels=boot
    point,versions,quality=ml.build_point_in_time_rows(snapshots,labels)
    results={(c.race_version(r),c.stamp(r["captured_utc"])):r["sha256"] for r in boot.results}
    snapshot_index={r["sha256"]:r for r in state["snapshots"]}
    fixed={(c.race_version(r),r["model_role"]):r for r in state["paper_tickets"] if "strategy_id" not in r}
    portfolio={(c.race_version(r),r["model_role"]):r["probabilities"] for r in state["paper_tickets"]
               if "strategy_id" in r and "probabilities" in r}
    old_domains=prior["domains"] if prior else {}
    epoch_by_domain={dom:{r["model"]:r["promoted_utc"] for r in _activation_history(old_domains.get(dom,{}))}
                     for dom in c.DOMAINS}
    trials,active_scores=defaultdict(list),defaultdict(list)
    seen=set()
    for row in c.all_rows(root,FORECAST):
        v,snap,field,start,model,incumbent,epoch,trial = _validate_forecast(
            row,now,snapshot_index,fixed,portfolio,epoch_by_domain[row["domain"]])
        if v in seen:
            raise ValueError("Duplicate learning forecast")
        seen.add(v)
        key=ml._key(row)
        outcome=ml._as_of(versions.get(key,[]),now)
        win=ml._winner(outcome,ml._snapshot(snap)) if outcome and outcome["start"]==start else None
        if win is not None:
            nums=sorted(field,key=int)
            scores={name:ml._score([p[n] for n in nums],nums.index(str(win))) for name,p in row["vectors"].items()}
            datum=(outcome["publication"],v,start.astimezone(c.JST).date(),scores)
            if trial=="challenger":
                epoch=c.iso(c.stamp(epoch)) if epoch is not None else None
                result_sha=results[(v,outcome["publication"])]
                trials[(row["domain"],model,incumbent,epoch)].append((*datum,row["sha256"],result_sha))
            if incumbent!=UNIFORM:
                active_scores[(row["domain"],incumbent,epoch)].append(datum)
    domains={}
    for domain in c.DOMAINS:
        old=old_domains.get(domain,{})
        active=old.get("active_model",UNIFORM)
        challenger=_next_challenger(choices,active)
        eligible=[]
        for card in point[domain.upper()]:
            outcome=ml._as_of(versions.get(card["key"],[]),now)
            winner=ml._winner(outcome,card)
            if winner is not None and card["start"]<now:
                eligible.append(({**card,"label_available_utc":outcome["publication"]},winner))
        readiness="training_ready" if len(eligible)>=WARMUP else "insufficient_training"
        # The warm-up check exercises the original learner without scoring.
        # The calibrated learner is only invoked on strictly future targets.
        train_digest=_training_identity(eligible)
        if readiness=="training_ready" and old.get("bootstrap_sha256")!=train_digest:
            _fit(eligible,eligible[-1][0])
        at=old.get("promotion_utc")
        receipt=old.get("promotion_evidence")
        frozen=old.get("promotion_training_sha256")
        history=_activation_history(old)
        domain_trials={k[1:]: v for k,v in trials.items() if k[0]==domain}
        sealed={_trial_key(x):x for x in old.get("sealed_trials",())}
        current=(challenger,active,c.iso(c.stamp(at)) if at is not None else None)
        rows=domain_trials.get(current,[])
        if challenger is not None and current not in sealed:
            seal=_seal_trial(current,rows,now)
            if seal is not None:
                sealed[current]=seal
        key_order=lambda k:(k[0],k[1],k[2] or "")
        def evaluate_key(key):
            selected=domain_trials.get(key,[])
            if key not in sealed:
                return _trial_window(selected)
            return {**_sealed_evaluation(sealed[key]),"available_pairs":len(selected)}
        trial_list=[{"candidate":key[0],"incumbent":key[1],"epoch_utc":key[2],
                     "evaluation":evaluate_key(key)}
                    for key in sorted(domain_trials.keys() | sealed.keys(),key=key_order)]
        paired=evaluate_key(current)
        if challenger is None:
            paired={**paired,"decision":"held","reason":"no_new_registered_challenger"}
        if paired["decision"]=="promoted":
            seal=sealed[current]
            if c.stamp(seal["sealed_utc"]) > now:
                raise ValueError("Promotion clock precedes its sealed trial")
            observed={r[4:6] for r in rows}
            if any(tuple(pair) not in observed for pair in seal["pairs"]):
                # Do not substitute a new race when a saved cohort member is
                # now out of policy. A new study/explicit recovery is required.
                paired={**paired,"decision":"held","reason":"sealed_cohort_needs_review"}
            elif enabled:
                if len(eligible)<WARMUP:
                    raise ValueError("Promotion cannot be frozen without eligible training evidence")
                prior_model=active
                active,at,receipt,frozen=challenger,c.iso(now),_sealed_evaluation(seal),_training_identity(eligible,challenger)
                manifest=_training_manifest(boot,domain)
                _check_training_manifest(manifest)
                history.append({"model":active,"prior_model":prior_model,"promoted_utc":at,
                                "training_sha256":frozen,"evidence":receipt,"training_manifest":manifest})
            else:
                paired={**paired,"decision":"held","reason":"promotion_disabled"}
        domains[domain]={"eligible_settled":len(eligible),"bootstrap_sha256":train_digest,
            "training_ready":readiness,"active_model":active,"candidate_model":challenger,
            "promotion_utc":at,"promotion_evidence":receipt,"promotion_training_sha256":frozen,
            "evaluation":paired,"trials":trial_list,"activation_history":history,
            "sealed_trials":[sealed[k] for k in sorted(sealed,key=key_order)],
            "drift":_drift(active_scores.get((domain,active,at),[])) if active!=UNIFORM else None}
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
             "no_new_registered_challenger":"新候補なし","promotion_disabled":"昇格無効",
             "sealed_cohort_needs_review":"固定済み比較対象の根拠に変更・要確認"}
    out=["","## 事前封印の実測採点（自律学習・昇格判定）",
         f"学習開始: 分野ごとに確定{WARMUP}件。昇格: 事前ロックした同一レース{MIN_SCORED}件・10開催日以上。"]
    for domain,d in report["domains"].items():
        e=d["evaluation"]
        readiness="学習済み" if d["training_ready"]=="training_ready" else "学習待ち"
        out.append(f"{domain.upper()}: 稼働モデル {d['active_model']}。適格学習 {d['eligible_settled']}件（{readiness}）、"
                   f"候補 {d['candidate_model'] or 'なし'}、比較 {e['paired_races']}件。{reasons[e['reason']]}。")
        for trial in d.get("trials",[]):
            if trial["candidate"]!=d["candidate_model"] or trial["incumbent"]!=d["active_model"]:
                out.append(f"前の試験: {trial['candidate']} 対 {trial['incumbent']}、"
                           f"{trial['evaluation']['paired_races']}件。")
        drift=d.get("drift")
        if drift:
            flags={"insufficient_drift_data":"標本不足","operator_review_required":"悪化の疑い・要監査",
                   "regression_not_confirmed":"悪化未確認"}
            out.append(f"昇格後監視: {flags[drift['status']]}（{drift['available_races']}件）。"
                       "自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。")
        for name in COMPARATORS:
            a,b=e["comparisons"][name]["log_loss"],e["comparisons"][name]["brier"]
            if a["candidate"] is not None:
                out.append(f"{name}: LogLoss {a['reference']:.5f} → {a['candidate']:.5f}、"
                           f"Brier {b['reference']:.5f} → {b['candidate']:.5f}")
    return out+[""]
