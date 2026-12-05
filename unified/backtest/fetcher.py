"""Historical fetcher: reuses unified.nar / unified.jra parsers.

Transport uses `requests` because the stdlib opener in this environment drops
chunked keiba.go.jp responses (IncompleteRead); unified.source.Fetch still
enforces the host allowlist, request budget and rate interval.
NAR venue discovery for past dates probes known flat venue codes directly
(nar.plan's TodayRaceInfoTop only links current dates). JRA uses jra.plan
unchanged and its failure is reported, never masked.
All stored records: backtest_only=true, pre_race_valid=false.
"""
import datetime as dt, io, json, time
from pathlib import Path
from ..source import Fetch
from .. import nar as nar_mod
from ..core import VENUES as CORE_VENUES

def requests_opener(req, timeout=12):
    import requests
    from urllib.error import HTTPError
    r = requests.request("POST" if req.data else "GET", req.full_url, data=req.data,
                         headers={"User-Agent": "HistoricalFlatRaceResearch (read-only)"}, timeout=timeout)
    r.headers.get_content_charset = lambda: "utf-8"
    if r.status_code >= 400: raise HTTPError(req.full_url, r.status_code, "http", None, None)
    class Resp:
        def __init__(s): s._buf = io.BytesIO(r.content)
        def read(s, n=-1): return s._buf.read(n)
        def geturl(s): return r.url
        @property
        def headers(s): return r.headers
        def __enter__(s): return s
        def __exit__(s, *a): pass
    return Resp()

def make_fetch(cap=100000, interval=0.45):
    return Fetch(batch_cap=cap, minimum_interval=interval, opener=requests_opener)

def fetch_nar_day(fetch, day, venues=None):
    venues = venues or sorted(CORE_VENUES["nar"])
    races, errors = [], []
    for venue in venues:
        try: rows, _complete = nar_mod._program(fetch, day, venue)
        except Exception as e: errors.append(f"{venue}:{type(e).__name__}"); continue
        races.extend(rows)
    return races, errors

def fetch_race(fetch, race):
    from .. import nar as m
    runners = m.snapshot(fetch, race)
    if runners is None: return None, "no_snapshot"
    res = m.result(fetch, race)
    if res is None: return None, "no_result"
    winners = [x["number"] for x in res["finish"] if x["place"] == 1]
    if len(winners) != 1: return None, "no_unique_winner"
    rec = {k: race[k] for k in ("domain","venue_code","race_number","race_id","grade","surface",
                                "distance","scheduled_start_utc","scheduled_start_jst")}
    rec.update({"runners": runners, "backtest_only": True, "pre_race_valid": False,
                "retrospective_capture": True, "source": "keiba.go.jp via unified.nar parsers"})
    return (rec, {"winner": winners[0], "places": {x["number"]: x["place"] for x in res["finish"]}}), None

def load_partitioned(root: Path):
    records, labels = [], {}
    if not root.exists(): return records, labels
    for p in sorted(root.rglob("*.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.strip(): continue
            row = json.loads(line); labels[row["race_id"]] = row.pop("label"); records.append(row)
    return records, labels

def append_partition(root: Path, domain, record, winner):
    day = record["scheduled_start_jst"][:7]
    p = root / domain / day; p.mkdir(parents=True, exist_ok=True)
    f = p / "races.jsonl"
    with f.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({**record, "label": winner}, ensure_ascii=False, sort_keys=True) + "\n")
