"""Read-only K.A.I.R.I. case study. No forecast, ranking adjustment, or settlement."""
from datetime import date, datetime
import json
import math
from pathlib import Path
from typing import Mapping

STUDY = Path(__file__).with_name("kairi_data") / "umamusume_study.json"


def historical_report(path: Path = STUDY) -> dict:
    study = json.loads(path.read_text(encoding="utf-8"))
    case = study["daring_tact"]
    split = date.fromisoformat(case["announcement_date_jst"])
    groups: dict[str, list[dict]] = {"before": [], "after": []}
    seen: set[tuple[str, str]] = set()
    for row in case["sample"]:
        day = date.fromisoformat(row["date"])
        key = (row["date"], row["race"])
        if (key in seen or day == split or not 1 <= row["rank"] <= row["field"]
                or not 1 <= row["finish"] <= row["field"]):
            raise ValueError("Ambiguous or malformed historical observation")
        seen.add(key)
        groups["before" if day < split else "after"].append(row)
    return {
        "mode": "descriptive_only", "source": case["race_history_source"],
        "official_win_rank_and_finish": groups,
        "matched_counterfactual": None, "causal_conclusion": None,
        "prospective": study["forever_young"]["candidate_race"],
    }


def prestart_market_proxy(
    active_runners: set[str], win_odds: Mapping[str, float],
    source_at: datetime, observed_at: datetime, start_at: datetime,
) -> dict[str, float]:
    """Normalize inverse odds; a market proxy, not exact ticket counts."""
    if any(t.utcoffset() is None for t in (source_at, observed_at, start_at)):
        raise ValueError("Time zone required")
    if not source_at <= observed_at < start_at:
        raise ValueError("Not a verified pre-start observation")
    if len(active_runners) < 2 or set(win_odds) != active_runners:
        raise ValueError("Incomplete or mismatched field")
    if any(type(v) not in (int, float) or not math.isfinite(v) or v < 1
           for v in win_odds.values()):
        raise ValueError("Invalid win odds")
    weights = {r: 1 / v for r, v in win_odds.items()}
    total = math.fsum(weights.values())
    return {r: v / total for r, v in weights.items()}


if __name__ == "__main__":
    print(json.dumps(historical_report(), ensure_ascii=False, indent=2, allow_nan=False))
