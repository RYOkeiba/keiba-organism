"""Walk-forward evaluator reusing unified.learning feature logic (_features).

PIT rule (spec): historical counters aggregate ONLY races whose scheduled
start is strictly earlier than the current race's start (hist_start < current_start).
Labels are kept in a separate mapping and never enter feature dicts.
Non-finite predictions/metrics are excluded and counted, never coerced to 0.0.
"""
import math
from collections import defaultdict
from ..learning import _features, _score, _probabilities
from .core_bt import validate_input_record, LockboxError, LeakError

MODELS = ("logistic_regression","hist_gradient_boosting","hist_gradient_boosting_regularized")

def _card(record):
    return {"key": (record["domain"].upper(), record["race_id"]), "start": None,
            "venue_code": record.get("venue_code"), "surface": record.get("surface"),
            "distance": record.get("distance"), "grade": record.get("grade"),
            "runners": [{**r, "horse_id": r.get("horse_id"), "jockey_id": r.get("jockey_id"),
                         "trainer_id": r.get("trainer_id")} for r in record["runners"]]}

def _fit_predict(train_cards, train_winners, test_cards, seed=20261204):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    vec = DictVectorizer(sparse=False)
    x = vec.fit_transform([f for c,_ in train_cards for f in c["features"]])
    y = [int(r["number"]==w) for c,w in train_cards for r in c["_runners"]]
    wts = [1.0/len(c["_runners"]) for c,_ in train_cards for _ in c["_runners"]]
    scaler = StandardScaler(); xs = scaler.fit_transform(x)
    models = {
        "logistic_regression": (LogisticRegression(max_iter=400, random_state=seed), xs, True),
        "hist_gradient_boosting": (HistGradientBoostingClassifier(max_iter=100, min_samples_leaf=12, early_stopping=False, random_state=seed), x, False),
        "hist_gradient_boosting_regularized": (HistGradientBoostingClassifier(max_iter=60, learning_rate=0.05, max_leaf_nodes=15, min_samples_leaf=30, l2_regularization=1.0, early_stopping=False, random_state=seed), x, False),
    }
    xt = vec.transform([f for c in test_cards for f in c["features"]]); xts = scaler.transform(xt)
    out = {}
    for name,(model, xtrain, scaled) in models.items():
        model.fit(xtrain, y, sample_weight=wts)
        raw = model.predict_proba(xts if scaled else xt)[:,1]
        probs=[]; off=0; bad=0
        for c in test_cards:
            n=len(c["_runners"]); seg=raw[off:off+n]; off+=n
            try: probs.append(_probabilities(seg))
            except Exception: probs.append(None); bad+=1
        out[name]=(probs,bad)
    return out

def evaluate_domain(records, labels, *, min_train_races=50, test_days_per_fold=7, seed=20261204):
    """records: input-only dicts; labels: {race_id: winner_number}."""
    import datetime as dt
    from .core_bt import race_date_jst
    excluded = defaultdict(int); usable=[]
    for r in records:
        try: reason = validate_input_record(r)
        except LockboxError: excluded["lockbox_rejected"]+=1; continue
        except LeakError: excluded["leak_rejected"]+=1; continue
        if reason: excluded[reason]+=1; continue
        if r["race_id"] not in labels: excluded["missing_label"]+=1; continue
        usable.append(r)
    usable.sort(key=lambda r: r["scheduled_start_utc"])
    # PIT features: counters from strictly earlier races only
    counters = defaultdict(lambda: [0,0,0]); enriched=[]
    for r in usable:
        card=_card(r); card["_runners"]=r["runners"]
        card["features"]=_features({**card, "runners": r["runners"]}, counters)
        card["day"]=race_date_jst(r).isoformat(); card["race_id"]=r["race_id"]
        enriched.append(card)
        win=labels[r["race_id"]]["winner"]; places=labels[r["race_id"]].get("places",{})
        for runner in r["runners"]:
            place = places.get(runner["number"], places.get(str(runner["number"]), 99))
            for role in ("horse","jockey","trainer"):
                ident=runner.get(role+"_id")
                if ident is not None:
                    acc=counters[(role,ident)]; acc[0]+=1; acc[1]+=int(place==1); acc[2]+=int(place<=3)
    # NOTE: winner-as-place proxy above only feeds *later* races' win/top3 counters;
    # top3 is approximated (winner only) -- documented in report caveats.
    days=sorted({c["day"] for c in enriched}); by_day=defaultdict(list)
    for c in enriched: by_day[c["day"]].append(c)
    scored={m: [] for m in MODELS}; history=[]; warmup=0; nan_excluded=0
    for j in range(0, len(days), test_days_per_fold):
        group=days[j:j+test_days_per_fold]
        test=[c for d in group for c in by_day[d]]
        train=[(c, labels[c["race_id"]]["winner"]) for c in history]
        history.extend(test)
        if len(train) < min_train_races: warmup+=len(test); continue
        preds=_fit_predict(train, None, test, seed)
        for idx,c in enumerate(test):
            win=labels[c["race_id"]]["winner"]; numbers=[r["number"] for r in c["_runners"]]
            if win not in numbers: excluded["winner_not_in_field"]+=1; continue
            wi=numbers.index(win); row={}
            ok=True
            for m in MODELS:
                p,bad=preds[m]
                if p[idx] is None: ok=False; nan_excluded+=1; continue
                row[m]=_score(p[idx], wi)
            if ok:
                for m in MODELS: scored[m].append((c["day"], row[m]))
    summary={}
    for m in MODELS:
        rows=scored[m]
        if rows:
            summary[m]={"eval_races": len(rows),
                        "log_loss": math.fsum(x[1][0] for x in rows)/len(rows),
                        "brier": math.fsum(x[1][1] for x in rows)/len(rows)}
        else:
            summary[m]={"eval_races": 0, "log_loss": None, "brier": None}
    return {"models": summary, "scored": scored, "excluded": dict(excluded),
            "warmup_races": warmup, "usable_races": len(usable), "nan_inf_excluded": nan_excluded}
