"""Read-only intake gate for K.A.I.R.I., the JRA-only research track."""
import argparse
import json
from pathlib import Path

from . import core as c
from . import pre_race_win_odds as odds

NAME = "K.A.I.R.I."
BASE = "kairi_jra_form_control_v1"
# Candidates are registered before measurement. One proposed change per version.
CANDIDATES = (
    ("kairi_jra_fan_vote_v1", "official_fan_vote", "ファン得票率を別特徴として検証"),
    ("kairi_jra_farewell_v1", "official_retirement_notice", "発走前に公式確認できた引退予告を別検証"),
    ("kairi_jra_rider_reputation_v1", "timestamped_jockey_change", "騎手の実績差と知名度の差を分けて検証"),
)
DIAGNOSTIC_RACES, DIAGNOSTIC_DAYS = 30, 8
RESEARCH_GATE_RACES, RESEARCH_GATE_DAYS = 300, 10


def intake(state):
    """Count single-winner JRA races with a signed, contemporaneous full-field quote."""
    snapshots = {r["sha256"]: r for r in state["snapshots"]
                 if r["domain"] == "jra" and r.get("pre_race_valid") is True}
    results = {c.race_version(r): r for r in state["results"] if r["domain"] == "jra"}
    quoted, ready = set(), {}
    for row in state.get(odds.PARTITION, ()):
        if row["domain"] != "jra":
            continue
        snap = snapshots.get(row["snapshot_sha256"])
        if snap is None:
            raise ValueError("JRA market receipt is not linked to a valid snapshot")
        odds.validate_record(row, snap)
        version = c.race_version(row)
        if version in quoted:
            raise ValueError("Multiple JRA market receipts for the same race version")
        quoted.add(version)
        result = results.get(version)
        start = c.stamp(row["scheduled_start_utc"])
        if (result is None or c.stamp(result["captured_utc"]) <= start
                or len([x for x in result["finish"] if x["place"] == 1]) != 1
                or set(row["win_odds"]) != {str(x["number"]) for x in result["finish"]}):
            continue
        ready[c.race_key(row)] = start.astimezone(c.JST).date()
    days = len(set(ready.values()))
    if not quoted:
        status = "waiting_for_verified_pre_race_odds"
    elif len(ready) < DIAGNOSTIC_RACES or days < DIAGNOSTIC_DAYS:
        status = "insufficient_paired_results"
    else:
        status = "ready_to_design_pairwise_diagnostics"
    return {"name":NAME, "domain":"jra", "base":BASE, "status":status,
            "signed_quote_races":len({v[:2] for v in quoted}),
            "paired_races":len(ready), "jst_days":days, "live_predictions":False,
            "candidate_templates":[{"id":tag,"required_source":source,"hypothesis":hypothesis}
                                   for tag,source,hypothesis in CANDIDATES],
            "diagnostic_gate":{"races":DIAGNOSTIC_RACES,"days":DIAGNOSTIC_DAYS},
            "research_promotion_gate":{"races":RESEARCH_GATE_RACES,"days":RESEARCH_GATE_DAYS},
            "production_promotion":False}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path("unified"))
    args=p.parse_args(argv)
    print(json.dumps(intake(c.inspect(args.root)),ensure_ascii=False,sort_keys=True))


if __name__ == "__main__":
    main()
