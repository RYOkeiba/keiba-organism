"""Research-only read of prior winning margins from an official NAR card HTML."""
from collections import Counter
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import re

from . import nar
from .form_sources import nar_past

CLOCK = re.compile(r"\d{1,2}:[0-5]\d\.\d(?: \d(?:\d)?(?:-\d{1,2})*)?(?: \d{2}\.\d)?")
MARGIN = re.compile(r"(\d{1,2}\.\d) ([^\s].*)")
PAST_COLUMNS = 5
FINISH_CLOCK = re.compile(r"(\d{1,2}):([0-5]\d)\.(\d)")


def check_margin(card_tenths: int, horse_time: str, winner_time: str) -> bool:
    """Compare an already identity-matched official result in exact tenths."""
    def tenths(text):
        match = FINISH_CLOCK.fullmatch(nar.clean(text))
        if not match:
            raise ValueError("Missing or unrecognized official finish time")
        m, sec, tenth = map(int, match.groups())
        return 600 * m + 10 * sec + tenth

    diff = tenths(horse_time) - tenths(winner_time)
    if type(card_tenths) is not int or card_tenths < 0 or diff < 0:
        raise ValueError("Invalid finish-time gap")
    return diff == card_tenths


def project_group(group, target_day):
    """Do not guess table structure, previous dates, skipped runs or ambiguous times."""
    if len(group) != 5:
        return []
    card = nar.cells(group[0])[-PAST_COLUMNS:]
    times = nar.cells(group[3])[-PAST_COLUMNS:]
    margins = nar.cells(group[4])[-PAST_COLUMNS:]
    if not len(card) == len(times) == len(margins) == PAST_COLUMNS:
        return []
    if any(len(list(cell.find("div", "raceInfo"))) > 1 for cell in card):
        return []
    out = []
    dated = Counter()
    venues = {name: code for code, name in nar.VENUES.items() if code != "03"}
    for cell, clock, margin in zip(card, times, margins, strict=True):
        known = nar_past(cell, target_day, venues)
        if len(known) != 1:
            continue
        fact = known[0]
        dated[fact["date"]] += 1
        cleaned = nar.clean(clock.text())
        if not CLOCK.fullmatch(cleaned):
            continue
        match = MARGIN.fullmatch(nar.clean(margin.text()))
        if not match or not re.search(r"[ぁ-んァ-ン一-龯]", match[2]):
            continue
        # A winning runner's own gap to the race winner is by definition zero.
        delta = Decimal(0) if fact["place"] == 1 else Decimal(match[1])
        if not 0 <= delta <= 30:
            continue
        out.append({**fact, "margin_to_winner_tenths": int(delta * 10)})
    return sorted((r for r in out if dated[r["date"]] == 1), key=lambda r: r["date"], reverse=True)


def inspect_card(html: str, day: date, venue: str, race_number: int):
    root = nar.Tree(html).root
    nar._header(root, day, venue, race_number)
    header = any(nar.squeezed(x.text()) == "1着馬とのタイム差1着馬名" for x in root.find("td","rBorder"))
    if not header:
        raise ValueError("Official winning-margin column not attested")
    candidates = []
    for table in root.find("table"):
        groups = {}
        current = None
        for row in nar.rows(table):
            xs = nar.cells(row)
            nums = [nar.clean(x.text()) for x in xs if x.has("horseNum")]
            if nums:
                current = None
                if len(nums) == 1 and nums[0].isascii() and nums[0].isdigit() and any(row.find("a", "horseName")):
                    current = int(nums[0])
                    if current in groups:
                        raise ValueError("Repeated horse number")
                    groups[current] = [row]
            elif current is not None:
                groups[current].append(row)
        if groups:
            candidates.append(groups)
    if len(candidates) != 1:
        raise ValueError("Ambiguous official runner table")
    horses = {n: project_group(group, day) for n, group in sorted(candidates[0].items())}
    return {"research_only": True, "card_runners": len(horses),
            "runners_with_margin": sum(bool(rows) for rows in horses.values()),
            "past_runs_with_margin": sum(map(len, horses.values())), "runners": horses}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("day", type=date.fromisoformat)
    parser.add_argument("venue_code")
    parser.add_argument("race", type=int)
    args = parser.parse_args()
    print(json.dumps(inspect_card(args.html.read_text(encoding="utf-8"), args.day, args.venue_code, args.race),
                     ensure_ascii=False, indent=2, allow_nan=False))
