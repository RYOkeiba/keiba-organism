"""Run prospective-safe JRA-only K.A.I.R.I. diagnostics; never publish picks."""
from collections import defaultdict
import math
from pathlib import Path
from . import core as c, jra, kairi, learning as ml, study

BINDINGS = Path("kairi_data/event_races.jsonl")
BASE = "form_control"
VOTE = "with_pre_race_fan_vote"


def join_vote(card, snapshot, bindings, observations):
    """Use only the latest prior official observation for an exact bound race."""
    from .kairi_collect import eligible_before
    if not snapshot or c.race_version(snapshot) not in bindings:
        return None
    binding=bindings[c.race_version(snapshot)]
    cutoff=card["cutoff"]
    if c.stamp(binding["captured_utc"])>=cutoff:
        return None
    # An announcement is never attached to a different year's race or to
    # another card with the same horse name.
    candidates=[r for r in observations if r.get("event")==binding["event"]
                and str(card["day"].year)==r.get("declared_day_jst","")[:4]
                and eligible_before(r,cutoff)]
    if not candidates:
        return None
    record=max(candidates,key=lambda r:c.stamp(r["captured_utc"]))
    votes={r["horse_name"]: r["votes"] for r in record["observed_html_rows"]}
    by_number={r["number"]:jra.clean(r.get("horse_name")) for r in snapshot["runners"]}
    if not set(by_number.values()) & votes.keys():
        return None
    return {n: math.log1p(votes.get(name,0)) if name in votes else None
            for n,name in by_number.items()}


def model(train, tests, option):
    # Baseline and candidate share all modeling choices except one feature.
    def project(card):
        if option!=VOTE:
            return card
        votes=card.get("kairi_vote") or {}
        rows=[]
        for runner,row in zip(card["runners"],card["features_v4"],strict=True):
            value=votes.get(runner["number"])
            rows.append({**row,"kairi_fan_vote_seen":int(value is not None),
                         "kairi_fan_votes_log":0. if value is None else value})
        return {**card,"features_v4":rows}
    return study._one_model([(project(a),w) for a,w in train],
                            [project(a) for a in tests],study.BASE)


def evaluate(root, state, intake, observations, as_of):
    """Generate one pre-registered candidate, compare on a separate Study cohort."""
    base={"model_id":"kairi_jra_fan_vote_v1","stage":"waiting_for_market",
          "eligible_tagged_races":0,"paired_races":0,"race_days":0,"metrics":None,
          "research_adoption":False}
    if intake["signed_quote_races"]==0:
        return base
    items=c.read_rows(root/BINDINGS)
    bindings={}
    for r in items:
        c.verify(r)
        version=c.race_version(r)
        if r["domain"]!="jra" or r["event"] not in ("有馬記念","宝塚記念") or version in bindings:
            raise ValueError("Invalid, duplicate, or non-JRA K.A.I.R.I. event binding")
        bindings[version]=r
    if not bindings:
        return {**base,"stage":"waiting_for_verified_event_links"}
    # This is the separate Study cohort, never the main live promotion holdout.
    raw, labels, _, _=study.settled_dataset(root,state)
    raw=[r for r in raw if r["domain"]=="jra"]
    labels=[r for r in labels if r["domain"]=="jra" and c.stamp(r["captured_utc"])<as_of]
    points, versions, _=ml.build_point_in_time_rows(raw,labels)
    snapshots={ml._key(r):r for r in raw}
    quote_by_key={ml._key(x):x for x in state[kairi.odds.PARTITION] if x["domain"]=="jra"}
    cards=[]
    for card in points["JRA"]:
        snap=snapshots.get(card["key"])
        vote=join_vote(card,snap,bindings,observations)
        cards.append({**card,"kairi_vote":vote,"kairi_snapshot":snap and snap["sha256"]})
    tagged=sum(card["kairi_vote"] is not None for card in cards)
    if not tagged:
        return {**base,"stage":"waiting_for_pre_race_vote_matches"}
    # Using an as-of older fold here is diagnostic, not a historical claim of
    # a forecast being publicly stamped then. Never use for auto promotion.
    vector_rows=study.walk_forward(cards,versions,(BASE,VOTE),as_of,predict=model)
    chosen=[]
    for row in vector_rows:
        card=row["card"]
        receipt=quote_by_key.get(card["key"])
        if (not card["kairi_vote"] or not receipt or receipt["snapshot_sha256"]!=card["kairi_snapshot"]
                or c.stamp(receipt["captured_utc"])>card["cutoff"]):
            continue
        winner=ml._as_of(versions.get(card["key"],[]),as_of)
        field={r["number"] for r in card["runners"]}
        if (not winner or set(winner.get("places") or {})!=field or
                len([n for n,p in winner["places"].items() if p==1])!=1):
            continue
        prices=[1/float(receipt["win_odds"][str(r["number"])]) for r in card["runners"]]
        chosen.append({**row,"p":{**row["p"],"market":ml._probabilities(prices)}})
    days=len({r["card"]["day"] for r in chosen})
    out={**base,"eligible_tagged_races":tagged,"paired_races":len(chosen),"race_days":days}
    if len(chosen)<kairi.DIAGNOSTIC_RACES or days<kairi.DIAGNOSTIC_DAYS:
        return {**out,"stage":"insufficient_diagnostic_sample"}
    return {**out,"stage":"paired_retrospective_diagnostic","metrics":{
        "vs_form":study.statistics(chosen,VOTE,BASE),
        "vs_market":study.statistics(chosen,VOTE,"market")}}
