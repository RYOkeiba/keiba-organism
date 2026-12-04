"""Collect completed Japanese graded race records for retrospective research."""
import argparse
import datetime as dt
import json
import logging
import re
import time
import unicodedata
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

BASE = "https://db.netkeiba.com"
DATA = Path("data/races.json")
LOG = Path("ledger/scraper-errors.jsonl")
FAILED = Path("ledger/scraper-failed.json")
SESSION = requests.Session()
SESSION.headers["User-Agent"] = "HistoricalSportsStatisticsResearch/1.0"
TODAY = dt.datetime.now(ZoneInfo("Asia/Tokyo")).date()
CURSOR = Path("ledger/scraper-cursor.json")
DEADLINE = float("inf")
REQUESTS = 0
MAX_REQUESTS = 60

class BatchLimit(Exception):
    pass

def error(url, exc):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    record = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(),
              "url": url, "error": str(exc)}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    logging.error("%s: %s", url, exc)

def fetch(url, params=None):
    global REQUESTS
    for attempt in range(2):
        if REQUESTS >= MAX_REQUESTS or time.monotonic() + 16 >= DEADLINE:
            raise BatchLimit("Request or time budget reached")
        REQUESTS += 1
        time.sleep(1.5)
        try:
            r = SESSION.get(url, params=params, timeout=(4, 10))
            if r.status_code in (401, 403):
                raise PermissionError("Source denied access")
            r.raise_for_status()
            return BeautifulSoup(r.content, "html.parser", from_encoding="euc-jp")
        except PermissionError:
            raise
        except requests.RequestException as exc:
            if attempt == 1 or (isinstance(exc, requests.HTTPError) and exc.response is not None and exc.response.status_code in (400, 404, 410)):
                raise
            time.sleep(2 ** attempt)

def norm(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value))

def grade_of(name):
    m = re.search(r"\(G(III|II|I|[123])\)", norm(name), re.I)
    return None if not m else "G" + {"I":"1","II":"2","III":"3"}.get(m[1].upper(),m[1])

def discover(year, month, start_page=1):
    seen = set()
    yielded = set()
    for page in range(start_page, 101):
        params = [("pid","race_list"),("yf",year),("mf",month),
                  ("yt",year),("mt",month),("sort","date"),
                  ("list",100),("page",page)]
        params += [("jyo[]",f"{i:02}") for i in range(1,11)]
        params += [("grade[]",str(i)) for i in range(1,4)]
        soup = fetch(BASE + "/race/list.html", params)
        table = soup.select_one("table.race_table_01")
        if table is None:
            raise ValueError("Archive result table missing")
        rows = table.select("tr")
        ids = set()
        for row in rows:
            cells = row.find_all("td")
            if not cells:
                continue
            date_match = re.search(r"\d{4}/\d{1,2}/\d{1,2}",cells[0].get_text())
            if not date_match:
                continue
            date = dt.datetime.strptime(date_match[0], "%Y/%m/%d").date()
            for a in row.select("a[href]"):
                m = re.search(r"/race/(\d{12})/?(?:$|\?)", a["href"])
                if not m or not 1 <= int(m[1][4:6]) <= 10:
                    continue
                ids.add(m[1])
                grade = grade_of(a.get_text()) or grade_of(a.parent.get_text()) or grade_of(row.get_text())
                if grade and date < TODAY and date.year == year and date.month == month and m[1] not in yielded:
                    yielded.add(m[1])
                    yield m[1], date, grade, page
        if not ids or ids <= seen :
            break
        seen.update(ids)
        yield None, None, None, page + 1

def parse(rid, date, grade):
    if date >= TODAY or grade not in ("G1", "G2", "G3") or not re.fullmatch(r"\d{12}", rid) or not 1 <= int(rid[4:6]) <= 10:
        raise ValueError("Not an eligible historical JRA race")
    url = BASE + "/race/" + rid + "/"
    soup = fetch(url)
    title = soup.select_one(".data_intro h1") or soup.select_one("h1")
    if not title or grade_of(title.get_text()) != grade:
        raise ValueError("Grade verification failed")
    table = soup.select_one("table.race_table_01")
    if table is None:
        raise ValueError("Result table missing")
    header = next((row for row in table.select("tr") if {"着順","馬番","馬名"} <= {norm(cell.get_text()) for cell in row.find_all(["th","td"], recursive=False)}), None)
    if header is None:
        raise ValueError("Result header missing")
    headers = []
    for cell in header.find_all(["th","td"], recursive=False):
        headers.extend([norm(cell.get_text())] * int(cell.get("colspan",1)))
    fields = {"finish":"着順","frame":"枠番","number":"馬番",
              "name":"馬名","weight":"斤量","jockey":"騎手","odds":"単勝"}
    indexes = {key:headers.index(label) for key,label in fields.items() if label in headers}
    required = ("finish", "number", "name")
    if not all(k in indexes for k in required):
        raise ValueError("Required result columns missing")
    horses = []
    for row in header.find_all_next("tr"):
        if row.find_parent("table") != table:
            break
        cells = row.find_all("td", recursive=False)
        if not cells or row.find("th"):
            continue
        if len(cells) <= max(indexes[k] for k in required):
            continue
        if any(int(cell.get("colspan", 1)) != 1 for cell in cells[:max(indexes[k] for k in required)+1]):
            continue
        values = {k:cells[indexes[k]].get_text(" ",strip=True) if k in indexes and indexes[k] < len(cells) else "" for k in fields}
        finish = norm(values["finish"])
        def integer(v):
            return int(norm(v)) if norm(v).isdigit() else None
        def decimal(v):
            return float(norm(v)) if re.fullmatch(r"\d+(?:\.\d+)?",norm(v)) else None
        if finish in ("取消", "除外", "取止", "取", "除", "競走除外", "出走取消") or not values["name"]:
            continue
        if integer(values["number"]) is None:
            continue
        if not finish.isdigit() and finish not in ("中止", "失格", "中", "失"):
            continue
        horses.append({"name":values["name"],"frame":integer(values["frame"]),
                       "number":integer(values["number"]),"weight":decimal(values["weight"]),
                       "jockey":values["jockey"],"final_win_odds":decimal(values["odds"]),
                       "finish":integer(finish),"finish_status":finish})
    if len(horses) < 2 or not any(h["finish"] == 1 for h in horses):
        raise ValueError("No confirmed winner")
    if len({h["number"] for h in horses}) != len(horses) or any(h["number"] is None for h in horses):
        raise ValueError("Invalid horse identifiers")
    return {"race_id":rid,"date":date.isoformat(),"race_name":title.get_text(strip=True),
            "grade":grade,"horses":horses,"source":url,
            "odds_provenance":"Final archived odds; no pre-race timestamp verified",
            "retrieved_at":dt.datetime.now(dt.timezone.utc).isoformat()}

def main():
    global DEADLINE, MAX_REQUESTS
    parser = argparse.ArgumentParser()
    parser.add_argument("--year", type=int, default=None)
    parser.add_argument("--start-year", type=int, default=max(1986, TODAY.year-4))
    parser.add_argument("--month", type=int, choices=range(1,13))
    parser.add_argument("--max-seconds", type=int, default=240)
    parser.add_argument("--max-requests", type=int, default=60)
    args = parser.parse_args()
    DEADLINE = time.monotonic() + max(30, min(args.max_seconds, 600))
    MAX_REQUESTS = max(2, min(args.max_requests, 120))
    first = args.year if args.year is not None else args.start_year
    last = args.year if args.year is not None else TODAY.year
    if not 1986 <= first <= last <= TODAY.year:
        parser.error("Choose a valid historical year range from 1986 onward")
    races = {r["race_id"]:r for r in json.loads(DATA.read_text(encoding="utf-8"))} if DATA.exists() else {}
    attempted = set()
    failed = json.loads(FAILED.read_text(encoding="utf-8")) if FAILED.exists() else {}
    # Retry previously rejected records once after parser upgrades.
    retry_before = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7)
    def recently_failed(entry):
        try:
            return entry.get("parser_version") == 3 and dt.datetime.fromisoformat(entry["utc"]) > retry_before
        except (ValueError, KeyError, TypeError, AttributeError):
            return False
    failed = {k:v for k,v in failed.items() if recently_failed(v)}
    def remember_failure(rid, exc):
        error(rid, exc)
        failed[rid] = {"parser_version": 3, "error": str(exc), "utc": dt.datetime.now(dt.timezone.utc).isoformat()}
        FAILED.parent.mkdir(parents=True, exist_ok=True)
        tmp = FAILED.with_suffix(".tmp")
        tmp.write_text(json.dumps(failed, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(FAILED)
    months = [(y,m) for y in range(first,last+1) for m in ([args.month] if args.month else range(1,13)) if dt.date(y,m,1)<TODAY]
    scope = [first,last,args.month]
    if args.year is None and args.month is None:
        months.sort(reverse=True)
        scope.append("recent_first_v1")
    try:
        cursor = json.loads(CURSOR.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cursor = {}
    index = 0
    page = 1
    if isinstance(cursor,dict) and cursor.get("scope")==scope and months:
        index = int(cursor.get("index",0)) % len(months)
        page = max(1,min(100,int(cursor.get("page",1))))
    initial = len(races)
    def persist():
        DATA.parent.mkdir(parents=True,exist_ok=True)
        tmp = DATA.with_suffix(".tmp")
        tmp.write_text(json.dumps(sorted(races.values(),key=lambda r:(r["date"],r["race_id"])),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        tmp.replace(DATA)
        CURSOR.parent.mkdir(parents=True,exist_ok=True)
        temp = CURSOR.with_suffix(".tmp")
        temp.write_text(json.dumps({"scope":scope,"index":index,"page":page,"requests":REQUESTS,"added":len(races)-initial,"utc":dt.datetime.now(dt.timezone.utc).isoformat()},indent=2)+"\n",encoding="utf-8")
        temp.replace(CURSOR)
    try:
        for _ in range(len(months)):
            year,month = months[index]
            try:
                for rid,date,grade,next_page in discover(year,month,page):
                    page = min(next_page,100)
                    if rid is None:
                        persist()
                        continue
                    if rid in races or rid in attempted or rid in failed:
                        continue
                    attempted.add(rid)
                    try:
                        races[rid] = parse(rid,date,grade)
                        persist()
                    except PermissionError:
                        raise
                    except (requests.RequestException, ValueError) as exc:
                        remember_failure(rid,exc)
            except PermissionError as exc:
                error(BASE,exc)
                break
            except (requests.RequestException, ValueError) as exc:
                error(f"{year}-{month:02}",exc)
            index = (index+1)%len(months)
            page = 1
            persist()
    except BatchLimit as exc:
        logging.info("%s; continuing from month index %s page %s next run",exc,index,page)
    finally:
        persist()
    print(json.dumps({"event":"archive_batch","requests":REQUESTS,"added":len(races)-initial,"total":len(races),"next_month_index":index,"next_page":page}))
    if not races:
        error("archive", "No completed graded races collected; empty archive saved")
        return

if __name__ == "__main__":
    main()
