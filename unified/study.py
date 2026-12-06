"""Settled-data diagnostics; never read live forecast probabilities or promote."""
import argparse
from collections import defaultdict
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import random
import re

from . import autonomous, core as c, learning as ml

MIN_EVAL = 30
MIN_DAYS = 8
MIN_TRAIN = 20
BLOCK = 3
BOOT = 500
SEED = 20261205
INSUFFICIENT = "判定なし（標本不足）"
GROUPS = ("frame_draw", "weight_body", "entity_history", "relative_form")
EXPERIMENTS = {
    "distance_course": ("racing", "form_course_distance"),
    "draw_surface_distance": ("racing", "draw_context"),
    "rest_interval": ("racing", "form_rest"),
    "temperature": ("ml", "temperature"),
    "conditional_choice": ("ml", "conditional"),
    "stronger_shrinkage": ("ml", "shrinkage"),
}
BASE = "study_isolated_v1"
STUDY_RESERVATION_DAY = dt.date(2026, 12, 6)
TRANSFER = "cross_dirt_v1"
TRANSFER_LOCAL = "local_dirt_control"
TRANSFER_FIELDS = (
    "field_size", "distance", "distance_missing", "carried_vs_field",
    "weight_carried_race_z", "weight_carried_race_rank", "weight_carried_missing",
    "form_missing", "form_days_since", "form_distance_change", "form_distance_missing",
)


def is_reserved(race):
    """Preassigned by stable race ID before any result is known."""
    if c.stamp(race["scheduled_start_utc"]).astimezone(c.JST).date() < STUDY_RESERVATION_DAY:
        return False
    key = c.race_key(race)
    return int(_digest([BASE, *key]), 16) % 5 == 0


def _digest(value):
    return hashlib.sha256(c.canonical(value).encode()).hexdigest()


def _feature_group(key):
    if key.startswith(("relative_", "within_", "form_", "v4_", "frame_per_runner", "draw_x_", "surface_distance")) or key.endswith(("_z", "_rank")):
        return "relative_form"
    if key.startswith(("number_", "frame", "draw")):
        return "frame_draw"
    if key.startswith(("weight_", "horse_weight", "carried_")):
        return "weight_body"
    if key.startswith(("horse_", "trainer_", "jockey_")):
        return "entity_history"
    return None


def settled_dataset(root, state=None):
    """Join validated seals, results and settlements; discard forecasted races.

    Exclude by stable race ID, not only by start revision. This exclusion
    applies to training, histories, calibration, ablation and hypothesis tests.
    Captured-but-not-settled cards cannot become retrospective study inputs.
    """
    state = state if state is not None else c.inspect(root)
    excluded = {c.race_key(r) for r in c.all_rows(root, autonomous.FORECAST)}
    settled = {c.race_version(r) for r in state["paper_settlements"]}
    snapshots, labels = autonomous.bootstrap(state)
    label_rows = {c.race_version(r): r for r in labels}
    cards = [r for r in snapshots if c.race_key(r) not in excluded
             and c.race_version(r) in settled and c.race_version(r) in label_rows
             and (is_reserved(r) or c.stamp(r["scheduled_start_utc"]).astimezone(c.JST).date()
                  < STUDY_RESERVATION_DAY)]
    # Only captured/settled official outcomes after the target's race may
    # label it; build_point_in_time_rows applies strict as-of availability
    # when the same outcome appears in a later race's historical features.
    labels = [label_rows[c.race_version(r)] for r in cards]
    receipts = {c.race_version(r): r["sha256"] for r in state["results"]}
    identity = sorted((r["sha256"], receipts[c.race_version(r)]) for r in cards)
    return cards, labels, _digest(identity), len(excluded)


def _info(card):
    dist = card["distance"]
    bucket = "unknown" if dist is None else str((int(dist) // 400) * 400) + "m帯"
    n = len(card["runners"])
    return {"venue": card["venue_code"] or "unknown",
            "surface": card["surface"] or "unknown", "distance_bucket": bucket,
            "grade": card["grade"] or "unknown",
            "field_size": "2–8" if n <= 8 else ("9–12" if n <= 12 else "13+")}


def _design(card, option):
    fs = card.get("features_v4", card["features"])
    if option == TRANSFER:
        # Only comparable numeric race/card features cross domain boundaries.
        # Domain-specific offsets and feature effects can depart from the shared ones.
        rows = []
        for features in fs:
            common = {key: features[key] for key in TRANSFER_FIELDS if key in features}
            market = card["key"][0]
            rows.append({**common, "market": market,
                         **{f"{market}:{key}": value for key, value in common.items()}})
        return rows
    if option.startswith("omit:"):
        group = option.split(":", 1)[1]
        return [{k: v for k, v in row.items() if _feature_group(k) != group} for row in fs]
    if option == "form_course_distance":
        dist = card.get("distance")
        return [{**row, "hyp_course_x_dist": float(row.get("form_same_course", 0))
                 * float(row.get("form_distance_change", 0)) / (dist or 1000)} for row in fs]
    if option == "draw_context":
        context = _info(card)
        t = f"hyp_draw:{context['surface']}:{context['distance_bucket']}"
        return [{**row, t: float(row.get("number_fraction", 0))} for row in fs]
    if option == "form_rest":
        return [{**row, "hyp_rest_curve": math.log1p(max(0, float(row.get("form_days_since", 0))))}
                for row in fs]
    if option == "shrinkage":
        out = []
        for row in fs:
            copy = dict(row)
            for role in ("horse", "jockey", "trainer"):
                size = math.expm1(float(row.get(f"{role}_starts_log", 0)))
                for name, mean in (("win_rate", .125), ("top3_rate", .375)):
                    key = f"{role}_{name}"
                    if key in row:
                        copy[key] = (float(row[key]) * (size + 8) + 8 * mean) / (size + 16)
            out.append(copy)
        return out
    return fs


def _one_model(train, tests, option, *, temperature=1., race_weights=None):
    """Fit study controls immediately before a fold; never pass test labels."""
    import numpy as np
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from threadpoolctl import threadpool_limits

    vectorizer = DictVectorizer(sparse=False)
    raw = vectorizer.fit_transform([f for card, _ in train for f in _design(card, option)])
    scaler = StandardScaler().fit(raw)
    x = scaler.transform(raw)
    y = np.array([int(r["number"] == winner) for card, winner in train for r in card["runners"]])
    bounds = np.cumsum([0, *[len(card["runners"]) for card, _ in train]])
    if race_weights is None:
        race_weights = [1.] * len(train)
    weights = [weight / len(card["runners"])
               for (card, _), weight in zip(train, race_weights, strict=True) for _ in card["runners"]]
    with threadpool_limits(limits=1):
        if option == "conditional":
            from scipy.optimize import minimize
            from scipy.special import logsumexp

            def objective(w):
                z = x @ w
                total = np.dot(w, w) * .25
                grad = w * .5
                for left, right in zip(bounds[:-1], bounds[1:]):
                    u = z[left:right]
                    log_den = logsumexp(u)
                    t = y[left:right]
                    total += log_den - np.dot(t, u)
                    grad += x[left:right].T @ (np.exp(u - log_den) - t)
                return total, grad
            fit = minimize(objective, np.zeros(x.shape[1]), method="L-BFGS-B",
                           jac=True, options={"maxiter": 300})
            if not fit.success:
                raise ValueError("Study conditional model did not converge")
            pred = lambda z: np.exp(z @ fit.x - np.max(z @ fit.x))
        else:
            fit = LogisticRegression(C=.10, max_iter=400, random_state=SEED)
            fit.fit(x, y, sample_weight=weights)
            pred = lambda z: fit.predict_proba(z)[:, 1]
        answer = []
        for card in tests:
            z = scaler.transform(vectorizer.transform(_design(card, option)))
            p = ml._probabilities(pred(z))
            answer.append(ml._probabilities([q ** (1 / temperature) for q in p]))
        return answer


def _predict(train, tests, option):
    if option != "temperature":
        return _one_model(train, tests, option)
    # One chronologically later, genuinely unseen calibration block. Results
    # are already known before the outer prediction boundary; never fit a
    # temperature against the test fold or after a sealed live prediction.
    days = sorted({card["day"] for card, _ in train})
    if len(days) < 5:
        return _one_model(train, tests, BASE)
    pivot = days[-max(2, len(days)//5)]
    calibration = [(card, winner) for card, winner in train if card["day"] >= pivot]
    cutoff = min(card["cutoff"] for card, _ in calibration)
    earlier = [(card, winner) for card, winner in train if card["day"] < pivot
               and card["study_label_at"] < cutoff]
    if len(earlier) < MIN_TRAIN or len(calibration) < 10:
        return _one_model(train, tests, BASE)
    vectors = _one_model(earlier, [card for card, _ in calibration], BASE)
    candidates = (.7, .85, 1., 1.15, 1.4, 1.8)
    def loss(temp):
        values = []
        for (card, winner), probs in zip(calibration, vectors, strict=True):
            ix = next(i for i, runner in enumerate(card["runners"]) if runner["number"] == winner)
            p = ml._probabilities([q ** (1/temp) for q in probs])
            values.append(-math.log(p[ix]))
        return (math.fsum(values), abs(temp-1), temp)
    temperature = min(candidates, key=loss)
    return _one_model(train, tests, BASE, temperature=temperature)


def walk_forward(cards, versions, options, as_of, *, predict=_predict,
                 other_training=(), minimum_other=0):
    """Use frozen weekly folds. Training labels must predate the entire fold."""
    dated = defaultdict(list)
    ready = []
    for card in cards:
        result = ml._as_of(versions.get(card["key"], []), as_of)
        winner = ml._winner(result, card)
        if winner is None:
            continue
        row = {**card, "study_label_at": result["publication"]}
        ready.append((row, winner))
        monday = row["day"] - dt.timedelta(days=row["day"].weekday())
        dated[monday].append((row, winner))
    out = []
    train_candidates = [card for card, _ in ready] + list(other_training)
    for monday, fold in sorted(dated.items()):
        start = min(card["cutoff"] for card, _ in fold)
        train = []
        for card in train_candidates:
            if card["day"] < monday and card["cutoff"] < start:
                available = ml._as_of(versions.get(card["key"], []), start)
                winner = ml._winner(available, card)
                if winner is not None:
                    train.append(({**card, "study_label_at": available["publication"]}, winner))
        target = fold[0][0]["key"][0]
        same = sum(card["key"][0] == target for card, _ in train)
        if same < MIN_TRAIN or len(train) - same < minimum_other:
            continue
        tests = [card for card, _ in fold]
        outputs = {variant: predict(train, tests, variant) for variant in options}
        for i, (card, winner) in enumerate(fold):
            ix = next(j for j, r in enumerate(card["runners"]) if r["number"] == winner)
            vectors = {name: value[i] for name, value in outputs.items()}
            if any(len(v) != len(card["runners"]) or any(not 0 < p < 1 for p in v)
                   or abs(math.fsum(v)-1.) > 1e-9 for v in vectors.values()):
                raise ValueError("Invalid study probabilities")
            out.append({"card": card, "index": ix, "p": vectors})
    return out


def _dirt_predict(train, tests, option):
    target = tests[0]["key"][0]
    own = [pair for pair in train if pair[0]["key"][0] == target]
    source = [pair for pair in train if pair[0]["key"][0] != target]
    if option == TRANSFER_LOCAL:
        return _one_model(own, tests, TRANSFER)
    # Source evidence cannot dominate simply because it has more races.
    source_weight = len(own) / (2. * len(source))
    return _one_model(own + source, tests, TRANSFER,
                      race_weights=[2./3.] * len(own) + [2.*source_weight/3.] * len(source))


def dirt_transfer(points, versions, as_of):
    """Non-promotable retrospective comparison in the independent Study cohort."""
    dirt = {domain: [card for card in cards if card.get("surface") == "dirt"]
            for domain, cards in points.items()}
    report = {}
    for domain, cards in dirt.items():
        source = [card for key, rows in dirt.items() if key != domain for card in rows]
        rows = walk_forward(cards, versions, (TRANSFER, TRANSFER_LOCAL), as_of,
                            predict=_dirt_predict, other_training=source, minimum_other=MIN_TRAIN)
        # Direction and both metrics are fixed before scoring. No deployment
        # decisions use these diagnostics, even if all intervals favor transfer.
        stats = statistics(rows, TRANSFER, TRANSFER_LOCAL, tail=.05 / 8)
        stats.update(eligible_dirt=len(cards), source_dirt=len(source),
                     promotion_eligible=False, comparison=TRANSFER+" − "+TRANSFER_LOCAL)
        report[domain] = stats
    return report


def _score(row, option):
    return ml._score(row["p"][option], row["index"])


def _calibration(rows, option):
    # ECE = top-label ECE, one equally weighted observation per race.
    # The Brier decomposition operates on every win-vs-field probability.
    groups = defaultdict(list)
    ece = defaultdict(list)
    for row in rows:
        p = row["p"][option]
        best = max(range(len(p)), key=p.__getitem__)
        ece[min(int(p[best]*10), 9)].append((p[best], best == row["index"]))
        for i, v in enumerate(p):
            groups[min(int(v*10), 9)].append((v, i == row["index"]))
    def means(values):
        return (math.fsum(p for p, _ in values) / len(values),
                sum(y for _, y in values) / len(values))
    # Division by races (not runners) matches multiclass sum-Brier units.
    q = len(rows) / sum(len(v) for v in groups.values())
    unc = math.fsum(len(v) * q * (1-q) for v in groups.values()) / len(rows)
    rel = res = 0.
    for vals in groups.values():
        p, o = means(vals)
        rel += len(vals) * (p-o)**2 / len(rows)
        res += len(vals) * (o-q)**2 / len(rows)
    return {
        "ece_top_label": math.fsum(len(v)*abs(p-o) for v in ece.values()
                                    for p,o in [means(v)])/len(rows),
        "reliability": rel, "resolution": res, "uncertainty": unc,
        # Binning retains a within-bin residual if probabilities differ.
        "binning_residual": math.fsum(_score(r,option)[1] for r in rows)/len(rows)
                            - (rel-res+unc),
        "bin_count": 10,
    }


def _blocks(rows, values, *, count=BOOT):
    groups = defaultdict(list)
    for row,v in zip(rows,values,strict=True):
        groups[row["card"]["day"]].append(v)
    bins = [groups[d] for d in sorted(groups)]
    n = len(bins)
    rng = random.Random(SEED)
    for _ in range(count):
        days = []
        while len(days) < n:
            start = rng.randrange(n)
            days.extend((start+j)%n for j in range(min(n-len(days),BLOCK)))
        yield [v for i in days for v in bins[i]]


def _mean(values):
    return math.fsum(values)/len(values)


def _interval(replications, tail=.025):
    items = sorted(replications)
    n = len(items)-1
    return [items[math.floor(n*tail)], items[math.ceil(n*(1-tail))]]


def _sufficient(rows):
    return len(rows) >= MIN_EVAL and len({r["card"]["day"] for r in rows}) >= MIN_DAYS


def _missing(cards):
    features = [f for card in cards for f in _design(card, BASE)]
    return {k:_mean([int(bool(f.get(k, 1))) for f in features])
            for k in sorted({k for f in features for k in f if "missing" in k})}


def statistics(rows, option=BASE, reference=None, *, tail=.025, with_calibration=False):
    n = len(rows)
    available = {r["card"]["day"] for r in rows}
    missing = _missing([r["card"] for r in rows])
    out = {"races": n, "race_days": len(available), "status":"診断" if _sufficient(rows) else INSUFFICIENT,
           "feature_missing_rate": missing, "metrics": None, "calibration": None}
    if not _sufficient(rows):
        return out
    vals = [_score(r,option) for r in rows]
    if reference:
        vals = [tuple(a-b for a,b in zip(a,_score(r,reference),strict=True))
                for r,a in zip(rows,vals,strict=True)]
    simulations = list(_blocks(rows,vals))
    out["metrics"] = {name:{"mean":_mean([x[i] for x in vals]),
                            "interval":_interval([_mean([x[i] for x in s]) for s in simulations],tail)}
                      for i,name in enumerate(("log_loss","brier"))}
    if with_calibration:
        details = _calibration(rows,option)
        calibration_draws = [_calibration(s,option) for s in _blocks(rows,rows,count=180)]
        details["intervals_95"] = {name:_interval([s[name] for s in calibration_draws])
             for name in ("ece_top_label","reliability","resolution","uncertainty","binning_residual")}
        out["calibration"] = details
    return out


def load_queue(root):
    queue_path = root/"ledger/research_queue.json"
    queue = c.read_json(queue_path)
    if not isinstance(queue,dict) or set(queue)!={"schema_version","hypotheses"} or queue["schema_version"]!=1:
        raise ValueError("Missing or unsupported study preregistration queue")
    last = None
    seen = set()
    for h in queue["hypotheses"]:
        if set(h)!={"id","category","source","slice","registered_at","assessment_period","replication_period",
                    "expected","rejection","min_effect"}:
            raise ValueError("Unexpected preregistration fields")
        code = h["id"]
        if code not in EXPERIMENTS or code in seen:
            raise ValueError("Study experiment is not implemented or duplicate")
        category,_ = EXPERIMENTS[code]
        if category==last or category!=h["category"]:
            raise ValueError("Study hypotheses must alternate racing and ML")
        last = category
        seen.add(code)
        try:
            a,b=map(dt.date.fromisoformat,h["assessment_period"])
            x,y=map(dt.date.fromisoformat,h["replication_period"])
        except (TypeError,ValueError) as exc:
            raise ValueError("Malformed out-of-sample periods") from exc
        if not (c.stamp(h["registered_at"]).astimezone(c.JST).date() < a <= b < x <= y):
            raise ValueError("Study registration and replication must precede/disjoin validation")
        if h["expected"] != {"log_loss":"lower","brier":"lower"}:
            raise ValueError("Study comparisons must improve both scores")
        if not isinstance(h["min_effect"],dict) or set(h["min_effect"])!={"log_loss","brier"} or any(
             type(x) not in (int,float) or not math.isfinite(x) or x<=0 for x in h["min_effect"].values()):
            raise ValueError("Study minimum improvements must be positive")
        if (not isinstance(h["slice"],dict) or set(h["slice"])-{"venue","surface","distance_bucket","grade","field_size"}
                or any(not isinstance(v,str) for v in h["slice"].values())):
            raise ValueError("Bad preregistered slice")
        if any(not isinstance(h[k],str) or not h[k].strip() for k in ("source","rejection")):
            raise ValueError("Missing preregistration context")
    return queue


def _has_form(row, key):
    fs = _design(row["card"],BASE)
    if key=="form_course_distance":
        return any(f.get("form_same_course",0)>0 and f.get("form_distance_missing",1)==0 for f in fs)
    if key=="form_rest":
        return any(f.get("form_starts",0)>0 and f.get("form_days_since",0)>0 for f in fs)
    return True


def hypothesis_verdict(h, rows, as_of, family_n):
    op = EXPERIMENTS[h["id"]][1]
    limit = as_of.astimezone(c.JST).date()
    result = {"id":h["id"],"category":h["category"],"status":"registered","source":h["source"],
              "assessment_period":h["assessment_period"],"replication_period":h["replication_period"],
              "slice":h["slice"],"assessment":None,"replication":None}
    if limit <= dt.date.fromisoformat(h["assessment_period"][1]):
        return result
    allowed = [r for r in rows if all(_info(r["card"])[k]==v for k,v in h["slice"].items()) and _has_form(r,op)]
    # Correct across both metrics, both periods and each registered hypothesis
    # (per domain). Diagnostic intervals are intentionally not decision gates.
    tail=.05/(4*max(family_n,1))
    for field in ("assessment","replication"):
        left,right=map(dt.date.fromisoformat,h[field+"_period"])
        if limit<=right:
            result["status"]="awaiting_replication"
            return result
        cohort=[r for r in allowed if left<=r["card"]["day"]<=right]
        result[field]=statistics(cohort,op,BASE,tail=tail)
    evidence=[result[field]["metrics"] for field in ("assessment","replication")]
    if not all(evidence):
        result["status"]=INSUFFICIENT
    elif all(all(m[k]["mean"]<=-h["min_effect"][k] and m[k]["interval"][1]<0
                 for k in ("log_loss","brier")) for m in evidence):
        result["status"]="pr_ready"
    else:
        result["status"]="not_replicated"
    return result


def diagnose(cards, labels, queue, as_of, digest, excluded, source_sha):
    # Deliberately fail closed if the captured outcome lies beyond the analysis
    # timestamp, never substituting scheduled times for official observations.
    visible = [l for l in labels if c.stamp(l["captured_utc"])<as_of]
    points, versions, quality = ml.build_point_in_time_rows(cards,visible)
    report = {"schema_version":1,"study_only":True,"promotion_eligible":False,
              "settled_dataset_sha256":digest,"source_commit":source_sha,"as_of_utc":c.iso(as_of),
              "sealed_races_excluded":excluded,"candidate_captured_races":len(cards),
              "research_queue_sha256":_digest(queue),"quality":quality,"domains":{}}
    report["dirt_transfer"] = dirt_transfer(points, versions, as_of)
    today=as_of.astimezone(c.JST).date()
    options=[BASE,*["omit:"+x for x in GROUPS],
             *[EXPERIMENTS[h["id"]][1] for h in queue["hypotheses"]
               if today > dt.date.fromisoformat(h["assessment_period"][1])]]
    for domain, values in points.items():
        rows = walk_forward(values,versions,options,as_of)
        eligible=[card for card in values if ml._winner(ml._as_of(versions.get(card["key"],[]),as_of),card) is not None]
        result={"eligible_settled_races":len(eligible),"eligible_feature_missing_rate":_missing(eligible),
                "scored":statistics(rows,with_calibration=True),
                "ablation":{}, "slices":{}, "hypotheses":[]}
        for group in GROUPS:
            stats=statistics(rows,"omit:"+group,BASE)
            usable=any(_feature_group(key)==group for r in rows for f in _design(r["card"],BASE) for key in f)
            if not usable and _sufficient(rows):
                stats.update(status="判定なし（対象特徴なし）",metrics=None)
            result["ablation"][group]=stats
        by=defaultdict(list)
        for row in rows:
            for k,v in _info(row["card"]).items():
                by[k,v].append(row)
        result["slices"]={k:{} for k in ("venue","surface","distance_bucket","grade","field_size")}
        eligible_slices=defaultdict(int)
        for card in eligible:
            for k,v in _info(card).items():
                eligible_slices[k,v]+=1
        for (k,v), count in sorted(eligible_slices.items()):
            result["slices"][k][v]=statistics(by[k,v]) | {"eligible":count}
        result["hypotheses"]=[hypothesis_verdict(h,rows,as_of,len(queue["hypotheses"])) for h in queue["hypotheses"]]
        report["domains"][domain]=result
    return report


def markdown(report):
    lines=["# 事後の定量診断研究", "",
           "研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。",
           "",f"入力コミット: `{report['source_commit'] or 'local'}`",
           f"対象データSHA-256: `{report['settled_dataset_sha256']}`",
           f"候補取得・精算件数: {report['candidate_captured_races']} ／ 封印済み除外: {report['sealed_races_excluded']}",
           f"判定最低条件: {MIN_EVAL}R・{MIN_DAYS}開催日／過去学習{MIN_TRAIN}R。", ""]
    def metrics(row):
        if not row["metrics"]:
            return row["status"]
        return " / ".join(f"{k} {v['mean']:.6f} [{v['interval'][0]:.6f}, {v['interval'][1]:.6f}]"
                          for k,v in row["metrics"].items())
    if report.get("dirt_transfer"):
        lines.extend(["## 中央・地方ダートの相互学習（研究のみ）", "",
          "相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。"])
        for domain, v in report["dirt_transfer"].items():
            lines.append(f"- {domain}: 対象 {v['eligible_dirt']}R・相手側 {v['source_dirt']}R・比較 {v['races']}R／{v['race_days']}開催日: {metrics(v)}")
        lines.append("")
    for domain, d in report["domains"].items():
        s=d["scored"]
        lines.extend([f"## {domain}",
                      f"候補適格{d['eligible_settled_races']}R・時系列採点{s['races']}R／{s['race_days']}開催日: {metrics(s)}"])
        cal=s["calibration"]
        if cal:
            lines.append("較正: " + " / ".join(f"{k} {v:.6f}" for k,v in cal.items() if isinstance(v,float)))
        if d["eligible_feature_missing_rate"]:
            lines.append("適格カードの欠損率: " + " / ".join(f"{k} {v:.1%}" for k,v in d["eligible_feature_missing_rate"].items()))
        lines.extend(["","### 特徴群を外したとの差（除外−全特徴）", *[f"- {k}: {metrics(v)}"
                     for k,v in d["ablation"].items()],"","### 発走前区分別",""])
        for k,b in d["slices"].items():
            for v,s in b.items():
                lines.append(f"- {k}/{v}: 適格{s['eligible']}R・採点{s['races']}R（{s['race_days']}開催日）: {metrics(s)}")
        lines.extend(["","### 事前登録の競馬・AI仮説",""])
        for h in d["hypotheses"]:
            lines.append(f"- {h['id']}: {h['status']}（評価 {'〜'.join(h['assessment_period'])}、再現 {'〜'.join(h['replication_period'])}）")
            for field in ("assessment","replication"):
                if h[field]:
                    lines.append(f"  - {field}: {h[field]['races']}R: {metrics(h[field])}")
        lines.append("")
    return "\n".join(lines)+"\n"


def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("unified"))
    p.add_argument("--output",type=Path)
    p.add_argument("--previous-digest",default="")
    p.add_argument("--source-sha",default="")
    p.add_argument("--digest-only",action="store_true")
    args=p.parse_args(argv)
    if args.source_sha and not re.fullmatch(r"[0-9a-f]{40}",args.source_sha):
        p.error("invalid source SHA")
    if args.previous_digest and not re.fullmatch(r"[0-9a-f]{64}",args.previous_digest):
        p.error("invalid previous digest")
    cards,labels,digest,excluded=settled_dataset(args.root)
    if args.digest_only:
        print(digest)
        return
    if not args.output:
        p.error("--output is required outside --digest-only")
    output = args.output.resolve()
    root = args.root.resolve()
    if output == root or output.is_relative_to(root) or root.is_relative_to(output):
        p.error("study output must be isolated from live data")
    if args.previous_digest == digest:
        print(json.dumps({"status":"unchanged","settled_dataset_sha256":digest}))
        return
    queue=load_queue(root)
    value=c.signed(diagnose(cards,labels,queue,c.now(),digest,excluded,args.source_sha))
    c.write_json(output/"ledger/study_report.json",value)
    c.atomic(output/"STUDY_REPORT.md",markdown(value).encode())
    print(json.dumps({"status":"written","settled_dataset_sha256":digest}))


if __name__=="__main__":
    main()
