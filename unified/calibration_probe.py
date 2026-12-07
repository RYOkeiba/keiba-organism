"""Read-only v4 calibration probe. Never emits or adopts a live forecast."""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime
import json
import math
from pathlib import Path

from . import core as c, paper, pre_race_win_odds as odds

MODEL = "race_relative_calibrated_v4"
STRATEGY = "S1_equal_5types"
TEMPERATURE = 1.20  # Fixed extra softening; do not choose after seeing results.
REFERENCE_RACES = 300
REFERENCE_DAYS = 10


def softened(p):
    q = {k: v ** (1 / TEMPERATURE) for k, v in p.items()}
    total = math.fsum(q.values())
    return {k: v / total for k, v in q.items()}


def rank(p):
    return sorted(p, key=lambda n: (-p[n], int(n)))


def score(p, win):
    order = rank(p)
    return (-math.log(p[win]), math.fsum((v - (k == win)) ** 2 for k, v in p.items()),
            int(order[0] == win), int(win in order[:3]))


def distinct(rows, key):
    out = {}
    for row in rows:
        k = key(row)
        if k in out:
            raise ValueError(f"Ambiguous input: {k}")
        out[k] = row
    return out


def report(state, as_of: datetime, since: date | None = None):
    snapshots = distinct(state["snapshots"], lambda r: r["sha256"])
    results = distinct(state["effective_results"], c.race_version)
    quotes = distinct(state.get("pre_race_win_odds", ()), lambda r: r["snapshot_sha256"])
    eligible = distinct((r for r in state["paper_tickets"] if r["model_id"] == MODEL
                         and r["model_role"] == "shadow" and r.get("strategy_id") == STRATEGY),
                        c.race_version)
    by_domain = {d: defaultdict(list) for d in c.DOMAINS}
    exclusions = {d: Counter() for d in c.DOMAINS}
    visible_counts = Counter()
    for version, ticket in eligible.items():
        domain = ticket["domain"]
        start, locked = map(c.stamp, (ticket["scheduled_start_utc"], ticket["captured_utc"]))
        day = start.astimezone(c.JST).date()
        if start >= as_of or since and day < since:
            continue
        visible_counts[domain] += 1
        snap = snapshots.get(ticket["snapshot_sha256"])
        result = results.get(version)
        skipped = exclusions[domain]
        if (not snap or snap["pre_race_valid"] is not True or c.race_version(snap) != version
                or not c.stamp(snap["captured_utc"]) <= locked < start):
            skipped["unverified_preoff"] += 1
            continue
        if (not result or result.get("paper") is None
                or not start < c.stamp(result["captured_utc"]) <= as_of):
            skipped["no_final_result_as_of"] += 1
            continue
        field = {str(r["number"]) for r in snap["runners"]}
        finish = {str(r["number"]): r["place"] for r in result["finish"]}
        winners = [n for n, pos in finish.items() if pos == 1]
        if not finish and result["paper"].get("void_types") and paper.all_pools_void(result["paper"]):
            skipped["official_void"] += 1
            continue
        if len(winners) != 1:
            skipped["dead_heat" if winners else "no_confirmed_winner"] += 1
            continue
        if set(finish) != field:
            refunds = {str(n) for n in result["paper"].get("refunds", {}).get("win", ())}
            reason = "refunded_runner" if set(finish) < field and field - set(finish) <= refunds else "field_mismatch"
            skipped[reason] += 1
            continue
        p = ticket.get("probabilities", {})
        if (set(p) != field
                or any(type(v) not in (float, int) or not math.isfinite(v) or not 0 < v < 1
                       for v in p.values())
                or not math.isclose(math.fsum(p.values()), 1, abs_tol=1e-9, rel_tol=0)):
            skipped["unverified_probability_vector"] += 1
            continue
        w = winners[0]
        q = softened(p)
        if rank(q) != rank(p):
            raise ValueError("Unexpected rank change under positive temperature")
        rows = {"v4": score(p, w), "v4_softened": score(q, w)}
        quote = quotes.get(ticket["snapshot_sha256"])
        if quote and c.stamp(quote["captured_utc"]) <= locked:
            odds.validate_record(quote, snap)
            inverse = {k: 1 / float(v) for k, v in quote["win_odds"].items()}
            total = math.fsum(inverse.values())
            rows["market"] = score({k: v / total for k, v in inverse.items()}, w)
        by_domain[domain][day].append(rows)

    def summary(pairs, names):
        if not pairs:
            return {"races": 0, "race_days": 0, "metrics": None}
        out = {}
        labels = ("log_loss", "brier", "top1_rate", "top3_rate")
        for name in names:
            out[name] = {label: round(math.fsum(r[name][i] for _, r in pairs) / len(pairs), 6)
                         for i, label in enumerate(labels)}
        return {"races": len(pairs), "race_days": len({d for d, _ in pairs}), "metrics": out}

    groups = {}
    for domain, days in by_domain.items():
        rows = [(day, row) for day, runs in sorted(days.items()) for row in runs]
        paired = [(day, row) for day, row in rows if "market" in row]
        names = ("v4", "v4_softened")
        groups[domain] = {
            "forecast_receipts": visible_counts[domain],
            "overall": summary(rows, names),
            "market_matched": summary(paired, (*names, "market")),
            "by_jst_day": {day.isoformat(): summary([(day, r) for r in runs], names)
                           for day, runs in sorted(days.items())},
            "excluded": dict(exclusions[domain]),
            "below_reference_sample": len(rows) < REFERENCE_RACES or len(days) < REFERENCE_DAYS,
        }
    return {"as_of": c.iso(as_of), "since_jst": str(since) if since else None,
            "candidate_temperature_multiplier": TEMPERATURE, "production_changes": False,
            "historical_probe_not_adoption_evidence": True, "domains": groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("unified"))
    parser.add_argument("--as-of", type=c.stamp, required=True)
    parser.add_argument("--since-jst", type=date.fromisoformat)
    args = parser.parse_args()
    print(json.dumps(report(c.inspect(args.root), args.as_of, args.since_jst),
                     indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
