"""Strict parsing helpers for a separate pre-race, paper-only quote channel."""
import re
import unicodedata

_QUOTE = re.compile(r"([1-9][0-9]{0,4}[.][0-9])(?:\s*[(（]\s*[1-9][0-9]?\s*(?:番\s*)?人気\s*[)）]|\s+[1-9][0-9]?\s*(?:番\s*)?人気)?\Z")


def quote(text):
    """Recognize an exact current win quote, never scrape arbitrary decimals."""
    found = _QUOTE.fullmatch(" ".join(unicodedata.normalize("NFKC", text or "").split()))
    return found[1] if found else None


def inspect_active_quotes(active_numbers, observed):
    """Return the same strict receipt candidates, plus bounded diagnostic counts."""
    active = set(active_numbers)
    quotes = {}
    seen = set()
    invalid = duplicate = 0
    for number, raw in observed:
        if number not in active:
            continue
        if number in seen:
            duplicate += 1
        seen.add(number)
        value = quote(raw)
        if value is None:
            invalid += 1
        else:
            quotes[str(number)] = value
    missing = len(active-seen)
    reason = ("too_few_active_quotes" if len(active)<2 else "duplicate_quote" if duplicate
              else "unrecognized_quote" if invalid else "missing_quote" if missing else "complete")
    return (quotes if reason == "complete" else None,
            {"reason":reason, "active":len(active), "accepted":len(quotes),
             "missing":missing, "unrecognized":invalid, "duplicate":duplicate})


def all_active_quotes(active_numbers, observed):
    """Do not publish a partial, duplicate or ambiguous field."""
    return inspect_active_quotes(active_numbers, observed)[0]


def pre_start_record(race, snapshot, seen_at, odds):
    from . import core as c
    if not odds or snapshot.get("pre_race_valid") is not True or c.race_version(race) != c.race_version(snapshot):
        return None
    start = c.stamp(race["scheduled_start_utc"])
    time = c.stamp(snapshot["captured_utc"])
    low, high = map(c.stamp, race["pre_race_snapshot_window"])
    if not low<=seen_at<=time<=high<start:
        return None
    if any(type(k) is not str or not k.isdecimal() or not k.isascii() or quote(v)!=v for k,v in odds.items()):
        return None
    if {str(x["number"]) for x in snapshot["runners"]} != set(odds):
        return None
    return c.signed({"source":"official_card_win_odds", "domain":snapshot["domain"],
                     "race_id":snapshot["race_id"],"scheduled_start_utc":c.iso(start),
                     "captured_utc":c.iso(seen_at),"snapshot_sha256":snapshot["sha256"],
                     "win_odds":odds})


PARTITION = "pre_race_win_odds"
STRATEGY = "S6_equalized_win"
ALLOCATION = "win_odds_equalized_v1"


def validate_record(record, snapshot):
    from . import core as c
    c.verify(record)
    if not isinstance(record.get("win_odds"), dict):
        raise ValueError("Missing official pre-race win odds")
    start = c.stamp(snapshot["scheduled_start_utc"])
    task = dict(snapshot, pre_race_snapshot_window=c.capture_window(snapshot["domain"], start))
    expected = pre_start_record(task, snapshot, c.stamp(record["captured_utc"]), record["win_odds"])
    if expected != record:
        raise ValueError("Orphan, late, or malformed win-odds receipt")
    return record


def s6_lock(snapshot, control, odds):
    """Virtual dutching of the same non-uniform forecast's marked horses."""
    from fractions import Fraction
    from . import core as c
    validate_record(odds, snapshot)
    if (control is None or control.get("snapshot_sha256") != snapshot["sha256"]
            or c.stamp(control["captured_utc"]) < c.stamp(odds["captured_utc"])):
        return None
    marks = control["marks"]
    if len(marks)<2 or max(m["probability"] for m in marks)-min(m["probability"] for m in marks)<=1e-12:
        return None
    # Put one 100-yen unit on every marked horse then apportion the rest
    # by reciprocal quote. All tickets are positive and sum to 10,000.
    numbers = [m["number"] for m in marks]
    weights = [1/Fraction(odds["win_odds"][str(n)]) for n in numbers]
    total = sum(weights)
    shares = [(100-len(numbers))*w/total for w in weights]
    units = [int(x) for x in shares]
    for i in sorted(range(len(shares)),key=lambda i:(-(shares[i]-units[i]),numbers[i]))[:100-len(numbers)-sum(units)]:
        units[i] += 1
    common = {k:v for k,v in control.items() if k not in {"sha256","tickets"}}
    stakes = [{"kind":"win","numbers":[n],"stake_jpy":100*(u+1)} for n,u in zip(numbers,units,strict=True)]
    return c.signed({**common,"strategy_id":STRATEGY,"allowed_budget_jpy":10_000,"unspent_cash_jpy":0,
                     "allocation_reason":"発走前の単勝オッズで印の馬の見込み払戻を近づける仮想配分。",
                     "diagnostics":{"regime":"odds_only","allocation_version":ALLOCATION},
                     "odds_sha256":odds["sha256"],"tickets":stakes})
