"""One bounded early read of official results, for the public race feed only."""
import datetime as dt
from pathlib import Path
from urllib.error import HTTPError, URLError

from . import core as c, paper
from .source import SourceError

CACHE = Path("ledger/public_result_preview.json")
FAST_START = dt.date(2026, 12, 7)
FIRST = dt.timedelta(minutes=12)
MAX_PER_PULSE = 8


def _day(at):
    return at.astimezone(c.JST).date()


def _active(plan, day):
    return {c.race_version(r): r for r in plan["races"]
            if not r["cancelled"] and r.get("status") != "unconfirmed"
            and _day(c.stamp(r["scheduled_start_utc"])) == day}


def _read(root, day):
    cached = c.read_json(root / CACHE, {})
    if not cached:
        return {}
    c.verify(cached)
    if cached["date"] != day.isoformat():
        return {}
    values = {c.race_version(r): r for r in cached["rows"]}
    if len(values) != len(cached["rows"]):
        raise ValueError("Duplicate early result race")
    return values


def due(root, plan, results, at):
    day = _day(at)
    if day < FAST_START:
        return []
    done = _read(root, day).keys() | {c.race_version(r) for r in results}
    return sorted((r for key, r in _active(plan, day).items() if key not in done
                   and c.stamp(r["scheduled_start_utc"]) + FIRST <= at
                   < c.stamp(r["result_fetch_after"])),
                  key=lambda r: (r["scheduled_start_utc"], *c.race_key(r)))


def collect(root, plan, results, at, clock, sources, fetch, *, limited_venues=()):
    candidates = due(root, plan, results, at)
    if not candidates:
        return False
    day = _day(at)
    records = _read(root, day)
    blocked = set(limited_venues)
    count = 0
    for race in candidates:
        venue = (race["domain"], race["venue_code"])
        before = clock()
        # Do not let the early check duplicate a now-due formal request.
        if (venue in blocked or _day(before) != day or before < at
                or before >= c.stamp(race["result_fetch_after"])):
            continue
        if count >= MAX_PER_PULSE:
            break
        count += 1
        version = c.race_version(race)
        status, finish = "not_ready", []
        try:
            answer = sources[race["domain"]].result(fetch, race)
            if answer and answer.get("paper") is not None and answer.get("finish"):
                official = paper.validate_official(answer["paper"])
                if not paper.all_pools_void(official):
                    ranked = c.validate_finish(answer["finish"])
                    finish = sorted((row for row in ranked if row["place"] <= 3),
                                    key=lambda row: (row["place"], row["number"]))
                    winners={r["number"] for r in ranked if r["place"]==1}
                    paid={r["numbers"][0] for r in official["payouts"]["win"]}
                    if winners==paid:
                        status = "verified"
        except (SourceError, ValueError, URLError, TimeoutError) as error:
            code = error.code if isinstance(error, HTTPError) else None
            status = "source_error"
            if code in (403, 429) or any(f"HTTP {n}" in str(error) for n in (403, 429)):
                blocked.add(venue)
        observed = clock()
        if observed < before:
            raise ValueError("Untrustworthy early result observation time")
        if observed >= c.stamp(race["result_fetch_after"]):
            continue
        records[version] = dict(zip(("domain", "race_id", "scheduled_start_utc"), version)) | {
            "captured_utc": c.iso(observed), "status": status, "finish": finish if status == "verified" else []}
    if not count:
        return False
    # Diagnostics and public top finish only; never save amounts, tickets or provisional ranks.
    payload = c.signed({"date": day.isoformat(), "rows": [records[key] for key in sorted(records)]})
    previous = c.read_json(root / CACHE, {})
    if previous == payload:
        return False
    c.write_json(root / CACHE, payload)
    return True


def visible(root, plan, at):
    day = _day(at)
    active = _active(plan, day)
    out = {}
    for key, row in _read(root, day).items():
        if key not in active or row["status"] != "verified":
            continue
        timestamp = c.stamp(row["captured_utc"])
        if not (c.stamp(key[2]) + FIRST <= timestamp
                < c.stamp(active[key]["result_fetch_after"]) and timestamp <= at):
            continue
        out[key] = sorted(c.validate_finish(row["finish"]), key=lambda r: (r["place"], r["number"]))
    return out
