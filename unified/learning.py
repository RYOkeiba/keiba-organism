"""Audit-only JRA/NAR archived walk-forward evaluation. No operational promotion.

evaluate() returns JRA and NAR records with status, coverage, metrics, gate and
predictions, plus schema_version and production_promotion=false. Null represents
unavailable metrics. Prediction rows are reconstructed offline, not live claims.
"""

from bisect import bisect_left
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import math
import random

from .form import validate_past_form

UTC = timezone.utc
JST = timezone(timedelta(hours=9))
DOMAINS = ("JRA", "NAR")
EPS = 1e-12
FINAL_STATES = frozenset(("final", "official", "confirmed", "確定"))
NONLIVE_FLAGS = ("backtest_only", "retrospective_capture")
LIVE_SHADOW = "hist_gradient_boosting_shadow_v1"
DIAGNOSTIC_SHADOW = "regularized_blend_shadow_v2"


def _datetime(value):
    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    if isinstance(value, datetime) and value.tzinfo is not None and value.utcoffset() is not None:
        return value.astimezone(UTC)
    return None


def _iso(value):
    return value.isoformat().replace("+00:00", "Z") if value is not None else None


def _text(value):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        return None
    value = str(value).strip()
    return value if 0 < len(value) <= 96 else None


def _number(value, lower, upper):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        return None
    try:
        result = float(value)
    except (ValueError, OverflowError):
        return None
    return result if math.isfinite(result) and lower <= result <= upper else None


def _key(record):
    domain = _text(record.get("domain"))
    domain = {"LOCAL": "NAR"}.get(domain.upper(), domain.upper()) if domain else None
    race_id = _text(record.get("race_id"))
    return (domain, race_id) if domain in DOMAINS and race_id else None


def _snapshot(value):
    if (not isinstance(value, dict) or value.get("pre_race_valid") is not True or
            any(value.get(flag) is True for flag in NONLIVE_FLAGS)):
        return None
    key = _key(value)
    start, capture = map(_datetime, (value.get("scheduled_start_utc"), value.get("captured_utc")))
    if key is None or start is None or capture is None or not capture < start:
        return None
    raw = value.get("runners")
    if not isinstance(raw, (list, tuple)) or not 2 <= len(raw) <= 30:
        return None
    runners = {}
    for runner in raw:
        if not isinstance(runner, dict):
            return None
        n = runner.get("number")
        if type(n) is not int or not 1 <= n <= 30 or n in runners:
            return None
        form = validate_past_form(runner["past_form"], capture) if "past_form" in runner else None
        runners[n] = {
            "number": n,
            "frame": _number(runner.get("frame"), 1, 8),
            "weight_carried": _number(runner.get("weight_carried"), 35, 90),
            "horse_weight": _number(runner.get("horse_weight"), 100, 1000),
            "horse_weight_diff": _number(runner.get("horse_weight_diff"), -150, 150),
            **{role + "_id": _text(runner.get(role + "_id")) for role in ("horse", "jockey", "trainer")},
        }
        if form is not None:
            runners[n]["past_form"] = form
    return {
        "key": key, "start": start, "cutoff": capture,
        "venue_code": _text(value.get("venue_code")), "surface": _text(value.get("surface")),
        "distance": _number(value.get("distance"), 400, 6000), "grade": _text(value.get("grade")),
        "runners": [runners[n] for n in sorted(runners)],
    }


def _result(value):
    if not isinstance(value, dict):
        return None
    if any(str(key).lower() in {"paper","payout","payouts","odds","final_odds","refunds",
                               "return_yen","payout_jpy","refunded_jpy","settlement"} for key in value):
        raise ValueError("label-only result schema required; payout evidence is not a label")
    # The trusted live caller projects only official result rows from core.inspect.
    # Explicitly marked retrospective, pending, cancelled, or provisional records
    # from a direct evaluator call must not masquerade as captured official labels.
    if (any(value.get(flag) is True for flag in NONLIVE_FLAGS) or value.get("official_confirmed") is False
            or value.get("provisional") is True or value.get("cancelled") is True
            or any(field in value and (not isinstance(value[field], str) or value[field] not in FINAL_STATES)
                   for field in ("status", "final_status"))):
        return None
    key = _key(value)
    start, capture = map(_datetime, (value.get("scheduled_start_utc"), value.get("captured_utc")))
    if key is None or start is None or capture is None or not start < capture:
        return None
    finish = value.get("finish")
    if not isinstance(finish, (list, tuple)) or not 1 <= len(finish) <= 30:
        return None
    places = {}
    for row in finish:
        if not isinstance(row, dict):
            return None
        if set(row)!={"number","place"}:
            raise ValueError("label-only finish rows cannot carry extra fields")
        number, place = row.get("number"), row.get("place")
        if type(number) is not int or type(place) is not int or not 1 <= number <= 30 or not 1 <= place <= 30 or number in places:
            return None
        places[number] = place
    if not any(place == 1 for place in places.values()):
        return None
    # Capture is the conservative availability bound, never the scheduled
    # start, estimated finish, or an unverified provider publication string.
    return {"key": key, "start": start, "publication": capture, "places": places}


def _unambiguous(rows, normalize, time_key):
    by_key = defaultdict(dict)
    ignored = 0
    for value in rows:
        row = normalize(value)
        if row is None:
            ignored += 1
            continue
        versions = by_key[row["key"]]
        t = row[time_key]
        if t not in versions:
            versions[t] = row
        elif versions[t] != row:
            versions[t] = None
    return by_key, ignored


def _history_facts(card, result):
    if card is None or result.get("places") is None or card["start"] != result["start"]:
        return ()
    out = []
    for runner in card["runners"]:
        place = result["places"].get(runner["number"])
        if place is None:
            continue  # Declared-but-absent runners are not credited as historical starters.
        for role in ("horse", "jockey", "trainer"):
            identity = runner[role + "_id"]
            if identity is not None:
                out.append(((role, identity), int(place == 1), int(place <= 3)))
    return out


def _features(card, counters):
    weights = [r["weight_carried"] for r in card["runners"] if r["weight_carried"] is not None]
    field_mean = math.fsum(weights) / len(weights) if weights else None
    out = []
    for runner in card["runners"]:
        f = {
            "venue": card["venue_code"] or "unknown", "surface": card["surface"] or "unknown",
            "grade": card["grade"] or "unknown", "field_size": len(card["runners"]),
            "number_fraction": runner["number"] / len(card["runners"]),
        }
        for name, value, scale in (
            ("distance", card["distance"], 1000), ("frame", runner["frame"], 8),
            ("weight_carried", runner["weight_carried"], 60), ("horse_weight", runner["horse_weight"], 500),
            ("horse_weight_diff", runner["horse_weight_diff"], 15),
        ):
            f[name] = value / scale if value is not None else 0.0
            f[name + "_missing"] = int(value is None)
        f["carried_vs_field"] = runner["weight_carried"] - field_mean if runner["weight_carried"] is not None and field_mean is not None else 0.0
        for role in ("horse", "jockey", "trainer"):
            identity = runner[role + "_id"]
            starts, wins, top3 = counters.get((role, identity), (0, 0, 0))
            f[role + "_starts_log"] = math.log1p(starts)
            f[role + "_win_rate"] = (wins + 1) / (starts + 8)
            f[role + "_top3_rate"] = (top3 + 3) / (starts + 8)
            f[role + "_id_missing"] = int(identity is None)
        out.append(f)
    return out



def distance_bucket(distance):
    """Fixed before observation; shared by model and the diagnostic slices."""
    if distance is None:
        return "unknown"
    if distance < 1400:
        return "sprint"
    if distance < 1700:
        return "mile"
    if distance < 2200:
        return "middle"
    return "long"


def _race_relative(values):
    present = sorted(v for v in values if v is not None)
    n = len(present)
    if not n:
        return [(0., 0.)] * len(values)
    avg = math.fsum(present) / n
    sd = math.sqrt(math.fsum((v - avg) ** 2 for v in present) / n)
    def relative(v):
        if v is None:
            return 0., 0.
        lo = bisect_left(present, v)
        hi = lo + present.count(v) - 1
        return ((v - avg) / sd if sd > EPS else 0.,
                (lo + hi) / (2 * (n - 1)) - .5 if n > 1 else 0.)
    return [relative(v) for v in values]


def _features_v4(card, counters, legacy):
    # Copy each row: the sealed v3 feature digest is never altered.
    rows = [dict(f) for f in legacy]
    runners = card["runners"]
    size = len(runners)
    bucket = distance_bucket(card["distance"])
    for name in ("number", "frame", "weight_carried", "horse_weight", "horse_weight_diff"):
        for row, (z, rank) in zip(rows, _race_relative([r[name] for r in runners]), strict=True):
            row[name + "_race_z"] = z
            row[name + "_race_rank"] = rank
    for row, runner in zip(rows, runners, strict=True):
        row["surface_distance"] = f'{row["surface"]}:{bucket}'
        row["frame_per_runner"] = (runner["frame"] or 0.) / size
        for role in ("horse", "jockey", "trainer"):
            identity = runner[role + "_id"]
            starts, wins, top3 = counters.get((role, identity), (0, 0, 0))
            # Fixed Beta priors, with twice the pseudo-count mass of the old rates.
            row[role + "_win_rate"] = (wins + 2.) / (starts + 16.)
            row[role + "_top3_rate"] = (top3 + 6.) / (starts + 16.)
        form = runner.get("past_form", [])
        recent = form[0] if form else None
        today = card["cutoff"].astimezone(JST).date()
        row["form_missing"] = int(not form)
        row["form_starts"] = len(form)
        row["form_days_since"] = (min((today - date.fromisoformat(recent["date"])).days, 365) / 365.
                                   if recent else 0.)
        last_dist = recent["distance"] if recent else None
        row["form_distance_change"] = (card["distance"] - last_dist) / 1000. if last_dist and card["distance"] else 0.
        row["form_distance_missing"] = int(not last_dist or card["distance"] is None)
        places = [r["place"] for r in form if r["place"] is not None]
        row["form_finish_missing"] = int(not places)
        row["form_top3"] = (sum(p <= 3 for p in places) + 3.) / (len(places) + 8.)
        row["form_last_finish"] = (recent["place"] or 0) / 30. if recent else 0.
        row["form_same_surface"] = sum(x["surface"] == card["surface"] for x in form if x["surface"] is not None)
        row["form_same_course"] = sum(x["surface"] == card["surface"] and x["venue_code"] == card["venue_code"]
                                      for x in form if x["venue_code"] and x["surface"])
        # Course context only helps a conditional linear model through interaction.
        row[f"draw_x_{row['surface_distance']}"] = row["number_race_rank"]
        row[f"form_course_x_{row['surface_distance']}"] = row["form_same_course"]
    return rows


def build_point_in_time_rows(snapshots, results):
    """Select latest unambiguous pre-start card; build local-only as-of history.

    Historical outcome revisions take effect strictly after their publication
    timestamp. A result also needs an identified pre-race card and a strictly
    previous scheduled start before it may affect participant history. A
    conflicting simultaneous revision invalidates only the affected as-of
    interval, from that capture until a later unambiguous observation.
    """
    cards, invalid_cards = _unambiguous(snapshots, _snapshot, "cutoff")
    finalized, invalid_results = _unambiguous(results, _result, "publication")
    selected = {}
    for key, revisions in cards.items():
        card = revisions[max(revisions)]
        if card is not None and len({v["start"] for v in revisions.values() if v is not None}) == 1:
            selected[key] = card
    result_rows = {}
    conflicted_results = 0
    for key, revisions in finalized.items():
        if key not in selected:
            continue
        events = []
        for available, r in sorted(revisions.items()):
            if r is None:
                conflicted_results += 1
                events.append({"key": key, "start": selected[key]["start"],
                               "publication": available, "places": None})
            elif r["start"] == selected[key]["start"]:
                events.append(r)
        if events:
            result_rows[key] = events
    rows = {domain: [] for domain in DOMAINS}
    for domain in DOMAINS:
        counters = defaultdict(lambda: [0, 0, 0])
        applied = {}
        events = sorted((r["publication"], key, r) for key, rs in result_rows.items() if key[0] == domain for r in rs)
        offset = 0
        domain_cards = sorted((v for key, v in selected.items() if key[0] == domain), key=lambda v: (v["cutoff"], v["key"]))
        for card in domain_cards:
            while offset < len(events) and events[offset][0] < card["cutoff"]:
                _, key, revision = events[offset]
                offset += 1
                if not revision["start"] < card["cutoff"]:
                    continue
                old = applied.get(key, ())
                new = _history_facts(selected[key], revision)
                for facts, sign in ((old, -1), (new, 1)):
                    for role_key, win, top3 in facts:
                        acc = counters[role_key]
                        acc[0] += sign
                        acc[1] += sign * win
                        acc[2] += sign * top3
                applied[key] = new
            values = _features(card, counters)
            rows[domain].append({**card, "features": values, "features_v4": _features_v4(card, counters, values),
                                 "day": card["start"].astimezone(JST).date(),
                                 "history_available_through": events[offset - 1][0] if offset else None})
    return rows, result_rows, {"invalid_snapshot_rows": invalid_cards, "invalid_result_rows": invalid_results,
                               "ambiguous_snapshot_races": len(cards) - len(selected),
                               "conflicting_result_timestamps": conflicted_results}


def _winner(result, card):
    if result is None or result.get("places") is None:
        return None
    winners = [n for n, place in result["places"].items() if place == 1]
    field = {r["number"] for r in card["runners"]}
    return winners[0] if len(winners) == 1 and winners[0] in field else None


def _as_of(versions, cutoff):
    pos = bisect_left(versions, cutoff, key=lambda r: r["publication"])
    return versions[pos - 1] if pos else None


def _probabilities(scores):
    values = [max(EPS, min(1.0 - EPS, float(x))) for x in scores if math.isfinite(float(x))]
    if len(scores) != len(values) or len(values) < 2:
        raise ValueError("model supplied nonfinite or incomplete race probabilities")
    total = math.fsum(values)
    return [x / total for x in values]


def _score(probs, win):
    return -math.log(probs[win]), math.fsum((p - int(i == win)) ** 2 for i, p in enumerate(probs))


def _paired_bootstrap(scored, *, count, length, seed, upper_quantile=0.95):
    # All races on a date move together. Resample contiguous blocks of race days,
    # with wrap-around; sampling retains race-weighted paired differences.
    by_day = defaultdict(list)
    for day, b, c in scored:
        by_day[day].append((c[0] - b[0], c[1] - b[1]))
    totals = [(len(rows), math.fsum(x[0] for x in rows), math.fsum(x[1] for x in rows))
              for _, rows in sorted(by_day.items())]
    days = len(totals)
    if days < 2 * length:
        return None
    rng = random.Random(seed)
    samples = [[], []]
    for _ in range(count):
        picked = []
        while len(picked) < days:
            start = rng.randrange(days)
            picked.extend(totals[(start + offset) % days] for offset in range(min(length, days - len(picked))))
        n = sum(row[0] for row in picked)
        for i in range(2):
            samples[i].append(math.fsum(row[i + 1] for row in picked) / n)
    # Deliberately choose the higher empirical quantile.
    return [sorted(items)[min(count - 1, math.ceil((count - 1) * upper_quantile))] for items in samples]


def _fit_fold(train, tests, seed, *, challenger_model=LIVE_SHADOW, regularization=1.0):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from threadpoolctl import threadpool_limits

    vec = DictVectorizer(sparse=False)
    all_train = [f for card, _ in train for f in card["features"]]
    labels = [int(r["number"] == winner) for card, winner in train for r in card["runners"]]
    weights = [1.0 / len(card["runners"]) for card, _ in train for _ in card["runners"]]
    x = vec.fit_transform(all_train)
    scaler = StandardScaler()
    xs = scaler.fit_transform(x)
    logistic = LogisticRegression(C=regularization, max_iter=400, random_state=seed)
    if challenger_model == DIAGNOSTIC_SHADOW:
        tree = HistGradientBoostingClassifier(max_iter=100, learning_rate=0.04, max_leaf_nodes=7,
                                              min_samples_leaf=45, l2_regularization=3.0,
                                              early_stopping=False, random_state=seed)
    else:
        tree = HistGradientBoostingClassifier(max_iter=100, min_samples_leaf=12,
                                              early_stopping=False, random_state=seed)
    all_tests = [f for card in tests for f in card["features"]]
    xt = vec.transform(all_tests)
    with threadpool_limits(limits=1):
        logistic.fit(xs, labels, sample_weight=weights)
        tree.fit(x, labels, sample_weight=weights)
        base = logistic.predict_proba(scaler.transform(xt))[:, 1]
        challenger = tree.predict_proba(xt)[:, 1]
    offset = 0
    for card in tests:
        size = len(card["runners"])
        b = _probabilities(base[offset:offset + size])
        c = _probabilities(challenger[offset:offset + size])
        if challenger_model == DIAGNOSTIC_SHADOW:
            # Fixed conservative mixture on already normalized same-race vectors;
            # never optimized on holdout results and not the live paper model.
            c = [0.75 * base_p + 0.25 * tree_p for base_p, tree_p in zip(b, c, strict=True)]
        yield b, c
        offset += size


V4_SHADOW = "race_relative_calibrated_v4"
TEMPERATURE_GRID = (0.75, .85, .95, 1., 1.1, 1.25, 1.5, 1.8, 2.2)
CALIBRATION_MIN_RACES = 12
CALIBRATION_MIN_DAYS = 2
CALIBRATION_MAX_DAYS = 3


def _softmax(logits, temperature):
    if not 0 < temperature or not all(math.isfinite(v) for v in logits) or len(logits) < 2:
        raise ValueError("Invalid race-conditional scores")
    peak = max(logits)
    shifted = [max(EPS, math.exp((s - peak) / temperature)) for s in logits]
    total = math.fsum(shifted)
    return [u / total for u in shifted]


def _fit_v4_raw(train, tests, seed):
    """Train a ridge-penalized conditional logit on grouped choices.

    A small tree gets strictly bounded weight and only activates when the
    training sample has enough *races*, not merely enough runner rows.
    """
    import numpy as np
    from scipy.optimize import minimize
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.preprocessing import StandardScaler
    from threadpoolctl import threadpool_limits

    vec = DictVectorizer(sparse=False)
    train_rows = [f for card, _ in train for f in card["features_v4"]]
    test_rows = [f for card in tests for f in card["features_v4"]]
    lengths = np.asarray([len(card["runners"]) for card, _ in train])
    starts = np.r_[0, np.cumsum(lengths)[:-1]]
    winners = np.asarray([int(start) + next(i for i, r in enumerate(card["runners"]) if r["number"] == win)
                          for start, (card, win) in zip(starts, train, strict=True)])
    raw = vec.fit_transform(train_rows)
    test_raw = vec.transform(test_rows)
    if raw.shape[0] != int(lengths.sum()) or test_raw.shape[0] != sum(len(card["runners"]) for card in tests):
        raise ValueError("Features and race memberships do not align")
    scaler = StandardScaler()
    x = scaler.fit_transform(raw)
    xt = scaler.transform(test_raw)
    y = np.zeros(x.shape[0], dtype=float)
    y[winners] = 1.
    ridge = .16
    groups = len(train)
    def objective(beta):
        scores = x @ beta
        offsets = np.maximum.reduceat(scores, starts)
        exps = np.exp(scores - np.repeat(offsets, lengths))
        denoms = np.add.reduceat(exps, starts)
        residual = exps / np.repeat(denoms, lengths) - y
        loss = np.mean(offsets + np.log(denoms) - scores[winners]) + ridge/2 * (beta @ beta)
        grad = (x.T @ residual) / groups + ridge * beta
        return loss, grad

    with threadpool_limits(limits=1):
        fit = minimize(objective, np.zeros(x.shape[1]), jac=True, method="L-BFGS-B",
                       options={"maxiter": 120, "ftol": 1e-9})
        if not fit.success or not np.isfinite(fit.x).all():
            raise ValueError("Conditional race model fit did not converge")
        scores = xt @ fit.x
        tree_predictions = None
        weight = 0.
        if groups >= 24:
            # Keep at least several runners per leaf while avoiding 45-runner
            # under-splitting in moderately small samples.
            tree = HistGradientBoostingClassifier(
                max_iter=65, learning_rate=.045, max_leaf_nodes=5,
                min_samples_leaf=max(6, min(32, int(math.sqrt(raw.shape[0])))),
                max_depth=3, l2_regularization=4., early_stopping=False, random_state=seed)
            tree.fit(raw, y, sample_weight=1. / np.repeat(lengths, lengths))
            tree_predictions = tree.predict_proba(test_raw)[:, 1]
            weight = min(.2, groups / 600.)
    offset = 0
    out = []
    for card in tests:
        n = len(card["runners"])
        p = _softmax(scores[offset:offset+n], 1.)
        if tree_predictions is not None:
            tree_p = _probabilities(tree_predictions[offset:offset+n])
            p = [(1. - weight) * a + weight * b for a, b in zip(p, tree_p, strict=True)]
        out.append([math.log(max(EPS, q)) for q in p])
        offset += n
    return out


def _calibration_folds(train):
    days = sorted({card["day"] for card, _ in train})
    for day in days[-CALIBRATION_MAX_DAYS:]:
        held = [(c, w) for c, w in train if c["day"] == day and c.get("label_available_utc") is not None]
        if not held:
            continue
        cutoff = min(c["cutoff"] for c, _ in held)
        past = [(c, w) for c, w in train if c["day"] < day and c["start"] < cutoff and c["cutoff"] < cutoff
                and c.get("label_available_utc") is not None and c["label_available_utc"] < cutoff]
        if len(past) >= 10:
            yield past, held


def _calibrate_v4(train, seed):
    oof = []
    folds = list(_calibration_folds(train))
    if len(folds) < CALIBRATION_MIN_DAYS or sum(len(held) for _, held in folds) < CALIBRATION_MIN_RACES:
        return 1.
    for past, held in folds:
        cards = [c for c, _ in held]
        for scores, (card, winner) in zip(_fit_v4_raw(past, cards, seed), held, strict=True):
            idx = next(i for i, r in enumerate(card["runners"]) if r["number"] == winner)
            oof.append((scores, idx))
    def key(t):
        return (math.fsum(-math.log(_softmax(r, t)[i]) for r, i in oof), abs(math.log(t)), t)
    return min(TEMPERATURE_GRID, key=key)


def fit_v4(train, tests, seed, *, reference_vectors=None):
    """Yield historical C=.10 logistic references and v4 race probability vectors.

    The point-in-time caller provides official label observation times. Each
    label must already be available at the earliest target card. The optional
    reference can be passed by the registry only when obtained from the exact
    same fold, to avoid recomputing the immutable comparator.
    """
    train = [({**c, "label_available_utc": _datetime(c.get("label_available_utc"))}, w)
             for c, w in train]
    tests = list(tests)
    if not train or not tests:
        return
    cutoff = min(c["cutoff"] for c in tests)
    test_keys = {c["key"] for c in tests}
    domains = {c["key"][0] for c in tests}
    if len(domains) != 1 or any(c["key"] in test_keys or c["key"][0] not in domains or
            c["label_available_utc"] is None or
            not c["cutoff"] < c["start"] < c["label_available_utc"] < cutoff or
            w not in {r["number"] for r in c["runners"]}
            for c, w in train):
        raise ValueError("v4 fit received a non-prior, cross-domain, or unproven label")
    if any(not c["cutoff"] < c["start"] for c in tests):
        raise ValueError("v4 target card is not pre-race")
    if reference_vectors is None:
        reference_vectors = (b for b, _ in _fit_fold(train, tests, seed, challenger_model=DIAGNOSTIC_SHADOW,
                                                       regularization=.10))
    temp = _calibrate_v4(train, seed)
    for ref, scores in zip(reference_vectors, _fit_v4_raw(train, tests, seed), strict=True):
        yield ref, _softmax(scores, temp)


def _summarize(scored, *, min_gate_races, bootstrap_reps, bootstrap_block_days, seed):
    n = len(scored)
    day_count = len({row[0] for row in scored})
    names = ("log_loss", "brier")
    upper = (_paired_bootstrap(scored, count=bootstrap_reps, length=bootstrap_block_days, seed=seed)
             if n >= min_gate_races else None)
    metrics = {}
    for i, name in enumerate(names):
        a = math.fsum(b[i] for _, b, _ in scored) / n if n else None
        b = math.fsum(c[i] for _, _, c in scored) / n if n else None
        diff = math.fsum(c[i] - b[i] for _, b, c in scored) / n if n else None
        metrics[name] = {"baseline": a, "challenger": b, "paired_delta": diff,
                         "upper_95": upper[i] if upper is not None else None}
    eligible = (n >= min_gate_races and upper is not None and
                all(metrics[name]["paired_delta"] < 0 and metrics[name]["upper_95"] < 0 for name in names))
    reason = ("requires_at_least_300_scored_races" if n < min_gate_races else
              "insufficient_race_day_blocks" if upper is None else
              "both_scored_losses_and_upper_bounds_improve" if eligible else "paired_improvement_not_established")
    return metrics, {"shadow_candidate": eligible, "reason": reason, "min_races": min_gate_races,
                     "scored_races": n, "scored_days": day_count, "block_days": bootstrap_block_days,
                     "bootstrap_reps": bootstrap_reps, "production_promotion": False}


def evaluate(snapshots, results, *, seed=20261205, min_train_races=50, test_days_per_fold=14,
             min_gate_races=300, bootstrap_reps=1000, bootstrap_block_days=5,
             challenger_model=LIVE_SHADOW):
    """Evaluate isolated domains (JRA, NAR). Labels in each train fit must be
    finalized before the first held-out snapshot. Tied/missing winners are not
    scored. The 300-race minimum cannot be lowered. The opt-in regularized
    blend is descriptive-only and cannot offer a promotion recommendation.
    No external writes.
    """
    if challenger_model not in (LIVE_SHADOW, DIAGNOSTIC_SHADOW):
        raise ValueError("unsupported shadow candidate")
    settings = (seed, min_train_races, test_days_per_fold, min_gate_races, bootstrap_reps, bootstrap_block_days)
    if any(type(v) is not int for v in settings) or not 0 <= seed <= 2**32 - 1 or min(settings[1:]) < 1:
        raise ValueError("invalid walk-forward configuration")
    if bootstrap_reps < 200:
        raise ValueError("at least 200 bootstrap replications required")
    min_gate_races = max(300, min_gate_races)
    rows, results_as_of, quality = build_point_in_time_rows(snapshots, results)
    report = {"schema_version": 1, "input_quality": quality, "production_promotion": False}
    if challenger_model == DIAGNOSTIC_SHADOW:
        report["diagnostic_only_challenger"] = challenger_model
    for domain in DOMAINS:
        cards = rows[domain]
        days = sorted({x["day"] for x in cards})
        grouped = defaultdict(list)
        for card in cards:
            grouped[card["day"]].append(card)
        scored, predictions = [], []
        history = []
        warmup = 0
        folds = 0
        for j in range(0, len(days), test_days_per_fold):
            group = days[j:j + test_days_per_fold]
            test = [card for d in group for card in sorted(grouped[d], key=lambda c: (c["start"], c["key"]))]
            train_cutoff = min(card["cutoff"] for card in test)
            train = []
            for card in history:
                label = _as_of(results_as_of.get(card["key"], []), train_cutoff)
                winner = _winner(label, card)
                if winner is not None and card["start"] < train_cutoff:
                    train.append(({**card, "label_available_utc": label["publication"]}, winner))
            history.extend(test)
            if len(train) < min_train_races:
                warmup += len(test)
                continue
            folds += 1
            for card, (b, c) in zip(test, _fit_fold(train, test, seed, challenger_model=challenger_model), strict=True):
                versions = results_as_of.get(card["key"], [])
                final = versions[-1] if versions else None
                winner = _winner(final, card)
                numbers = [r["number"] for r in card["runners"]]
                payload = json.dumps(card["features"], sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
                predictions.append({
                    "domain": domain, "race_id": card["key"][1],
                    "scheduled_start_utc": _iso(card["start"]), "feature_cutoff_utc": _iso(card["cutoff"]),
                    "history_available_through_utc": _iso(card["history_available_through"]),
                    "feature_sha256": hashlib.sha256(payload.encode()).hexdigest(),
                    "training_label_cutoff_utc": _iso(train_cutoff), "n_training_races": len(train),
                    "provenance": "offline_walk_forward_reconstruction", "pre_start_publication_verified": False,
                    "baseline_probabilities": {str(n): p for n, p in zip(numbers, b, strict=True)},
                    "challenger_probabilities": {str(n): p for n, p in zip(numbers, c, strict=True)},
                })
                if winner is not None and final is not None:
                    idx = numbers.index(winner)
                    scored.append((card["day"], _score(b, idx), _score(c, idx)))
        metrics, gate = _summarize(scored, min_gate_races=min_gate_races, bootstrap_reps=bootstrap_reps,
                                   bootstrap_block_days=bootstrap_block_days, seed=seed)
        if challenger_model == DIAGNOSTIC_SHADOW:
            gate["unregistered_diagnostic_threshold_met"] = gate["shadow_candidate"]
            gate.update(shadow_candidate=False, reason="diagnostic_only_requires_preregistration")
        report[domain] = {"status": "evaluated" if scored else "insufficient_data",
                          "coverage": {"pre_race_cards": len(cards), "predicted_races": len(predictions),
                                       "scored_races": len(scored), "warmup_races": warmup, "folds": folds},
                          "metrics": metrics, "gate": gate, "predictions": predictions}
    return report


def live_training(snapshot, snapshots, label_results, *, seed=20261205, frozen_at=None):
    """Build a point-in-time training fold from independently verified inputs."""
    if type(seed) is not int or not 0 <= seed <= 2**32 - 1:
        raise ValueError("invalid live prediction seed")
    target = _snapshot(snapshot)
    if target is None:
        raise ValueError("live prediction requires a valid pre-start snapshot")
    permitted={"domain","race_id","captured_utc","scheduled_start_utc","finish"}
    projected=[]
    for result in label_results:
        if (not isinstance(result,dict) or set(result)!=permitted
                or not isinstance(result["finish"],(list,tuple))
                or any(not isinstance(row,dict) or set(row)!={"number","place"} for row in result["finish"])):
            raise ValueError("label-only result schema required; payout or other fields are forbidden")
        clean=_result(result)
        if clean is None:
            raise ValueError("invalid finalized label-only result")
        if clean["key"]!=target["key"] and clean["key"][0]==target["key"][0] and (
            clean["start"]<target["cutoff"] and clean["publication"]<target["cutoff"]
        ):
            projected.append(result)
    history=[]
    for value in snapshots:
        past=_snapshot(value)
        if past is not None and past["key"]!=target["key"] and past["key"][0]==target["key"][0] and (
            past["start"]<target["cutoff"] and past["cutoff"]<target["cutoff"]
        ):
            history.append(value)
    rows,versions,_=build_point_in_time_rows([*history,snapshot],projected)
    by_key={row["key"]:row for row in rows[target["key"][0]]}
    live=by_key.pop(target["key"])
    train=[]
    for card in sorted(by_key.values(),key=lambda row:(row["start"],row["key"])):
        cutoff=min(live["cutoff"],frozen_at) if frozen_at is not None else live["cutoff"]
        label=_as_of(versions.get(card["key"],[]),cutoff)
        winner=_winner(label,card)
        if winner is not None and card["start"]<cutoff and card["cutoff"]<cutoff:
            train.append(({**card,"label_available_utc":label["publication"]},winner))
    return train, live


def predict_live(snapshot, snapshots, label_results, *, seed=20261205):
    """Legacy research comparison; unified autonomous inference is separate."""
    train,live=live_training(snapshot,snapshots,label_results,seed=seed)
    numbers=[str(row["number"]) for row in live["runners"]]
    def model(identifier,values,count):
        return {"model_id":identifier,"probabilities":dict(zip(numbers,values,strict=True)),
                "training_count":count}
    if len(train)<50:
        return {"baseline":model("uniform_no_training_v1",[1.0/len(numbers)]*len(numbers),0),"shadow":None}
    baseline,shadow=next(_fit_fold(train,[live],seed))
    return {"baseline":model("logistic_point_in_time_v1",baseline,len(train)),
            "shadow":model("hist_gradient_boosting_shadow_v1",shadow,len(train))}
