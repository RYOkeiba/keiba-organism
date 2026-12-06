"""Research-only, sealed pre-race market benchmark; never emits tickets."""
from collections import defaultdict
from fractions import Fraction
import math

from . import core as c
from . import pre_race_win_odds as quotes

MODEL = "market_win_odds_v1"
STRATEGY = "S1_equal_5types"  # Supplies the unchanged, signed full forecast vector.


def _market(receipt, snapshot):
    quotes.validate_record(receipt, snapshot)
    runners = {r["number"]: r for r in snapshot["runners"]}
    odds = {int(n): Fraction(v) for n, v in receipt["win_odds"].items()}
    inverse = {n: 1 / v for n, v in odds.items()}
    total = sum(inverse.values())
    order = sorted(odds, key=lambda n: (odds[n], n))
    rows = []
    for n in order:
        rows.append({"number": n, "horse_name": runners[n].get("horse_name"),
                     "frame": runners[n].get("frame"),
                     "rank": 1 + sum(v < odds[n] for v in odds.values()),
                     "win_odds": receipt["win_odds"][str(n)], "probability": float(inverse[n] / total)})
    return {"model_id": MODEL, "captured_utc": receipt["captured_utc"],
            "receipt_sha256": receipt["sha256"], "runners": rows}


def _score(probs, winner):
    return (-math.log(probs[winner]),
            math.fsum((p - (n == winner)) ** 2 for n, p in probs.items()))


def report(state, visible_versions, snapshots, results):
    market, observations = {}, defaultdict(list)
    snapshots_index = {r["sha256"]: r for r in snapshots.values()
                       if r.get("pre_race_valid") is True}
    for receipt in state.get("pre_race_win_odds", ()):
        snap = snapshots_index.get(receipt["snapshot_sha256"])
        version = c.race_version(receipt)
        if snap is not None and version in visible_versions:
            market[version] = _market(receipt, snap)

    for row in state["paper_tickets"]:
        if row.get("strategy_id") != STRATEGY or row.get("model_id") == "uniform_no_training_v1":
            continue
        version = c.race_version(row)
        odds, result = market.get(version), results.get(version)
        if not odds or not result or snapshots[version]["sha256"] != row.get("snapshot_sha256"):
            continue
        start = c.stamp(row["scheduled_start_utc"])
        if not c.stamp(odds["captured_utc"]) <= c.stamp(row["captured_utc"]) < start < c.stamp(result["captured_utc"]):
            continue
        prices = {r["number"]: r["probability"] for r in odds["runners"]}
        finish = result.get("finish", ())
        winners = [r["number"] for r in finish if r["place"] == 1]
        vector = row.get("probabilities") or {}
        if (len(winners) != 1 or set(prices) != {r["number"] for r in finish}
                or any(str(n) not in vector for n in prices) or len(vector) != len(prices)):
            continue  # Exclude changed fields, incomplete results and dead heats.
        prediction = {n: vector[str(n)] for n in prices}
        if (not all(type(x) in (int, float) and math.isfinite(x) and 0 < x < 1 for x in prediction.values())
                or not math.isclose(sum(prediction.values()), 1., abs_tol=1e-9)
                or max(prediction.values())-min(prediction.values()) <= 1e-12):
            continue
        key = (row["domain"], row["model_role"], row["model_id"])
        observations[key].append((start.astimezone(c.JST).date(), _score(prices, winners[0]),
                                  _score(prediction, winners[0])))

    groups = []
    for (domain, role, model_id), scores in sorted(observations.items()):
        groups.append({"domain": domain, "model_role": role, "model_id": model_id,
                       "paired_races": len(scores), "race_days": len({v[0] for v in scores}),
                       "metrics": {name: {"market": math.fsum(x[1][i] for x in scores)/len(scores),
                           "friday": math.fsum(x[2][i] for x in scores)/len(scores),
                           "delta": math.fsum(x[2][i]-x[1][i] for x in scores)/len(scores)}
                           for i, name in enumerate(("log_loss", "brier"))}})
    return market, {"model_id":MODEL,"races":len(market),"groups":groups}
