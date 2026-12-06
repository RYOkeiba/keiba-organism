"""Isolated NAR official CSV probe; never writes release or primary racing data."""
import csv
import hashlib
import io
import json
import re
import argparse
import os
import tempfile
from urllib import request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zipfile import ZipFile

from . import core

ROOT = Path(__file__).resolve().parent
MAX_ZIP = 5_000_000
ENDPOINT = "https://www.keiba.go.jp/KeibaWeb/DataDownload/{}DataDownload?type=daily"

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


JST = timezone(timedelta(hours=9))
VENUES = {"門別":"36","盛岡":"10","水沢":"11","浦和":"18","船橋":"19","大井":"20",
          "川崎":"21","金沢":"22","笠松":"23","名古屋":"24","園田":"27","姫路":"28","高知":"31","佐賀":"32"}
POST = ("着順","タイム","着差","上がり3F")
PAYOUT = {
    "win": [(["単勝組番"],"単勝払戻金（円）")],
    "place": [([f"複勝組番{i}"],f"複勝払戻金{i}（円）") for i in range(1,4)],
    "quinella": [(["馬複組番1","馬複組番2"],"馬複払戻金（円）")],
    "wide": [([f"ワイド組番{i}馬番1",f"ワイド組番{i}馬番2"],f"ワイド払戻金{i}（円）") for i in range(1,4)],
    "trio": [([f"３連複組番馬番{i}" for i in range(1,4)],"３連複払戻金（円）")],
}
PAID = {c for groups in PAYOUT.values() for numbers,amount in groups for c in [*numbers,amount]}

def market_pairs(rows,kind):
    out=set()
    for row in rows:
        for numbers,amount in PAYOUT[kind]:
            parts=[row[c].strip() for c in numbers+[amount]]
            if not any(parts): continue
            if not all(x.isascii() and x.isdigit() and int(x)>0 for x in parts):
                return None  # Unsupported special payout or incomplete row: not verified.
            nums=tuple(sorted(map(int,parts[:-1])))
            if len(set(nums))!=len(nums): return None
            out.add((nums,int(parts[-1])))
    return out


def stamp(s):
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None: raise ValueError("Timezone required")
    return dt

def read_csv(path, member, required):
    with ZipFile(path) as z:
        if z.namelist().count(member) != 1 or z.getinfo(member).file_size > 10_000_000:
            raise ValueError("Unexpected CSV archive")
        reader = csv.DictReader(io.StringIO(z.read(member).decode("utf-8-sig")))
        columns = reader.fieldnames or []
        if len(columns) != len(set(columns)) or not set(required) <= set(columns):
            raise ValueError("Missing or duplicate CSV headers")
        out=[]
        for row in reader:
            if None in row or None in row.values(): raise ValueError("Malformed CSV row")
            out.append(row)
        return out

def version(r):
    return r["race_id"], stamp(r["scheduled_start_utc"])

def key(row, date):
    if row["競走年月日"] != date or row["競馬場"] not in VENUES: return None
    n=int(row["レース番号"])
    if not 1<=n<=12: raise ValueError("Bad race number")
    return f"nar-{date}-{VENUES[row['競馬場']]}-{n:02d}"

def positive(raw):
    try:
        n=Decimal(raw)
    except InvalidOperation:
        return False
    return n.is_finite() and n>0

def compare(datadir):
    root=Path(datadir)
    receipts={}
    for label in ("Race","Odds"):
        downloaded=stamp((root/f"{label}.retrieved").read_text().strip())
        hdr=(root/f"{label}.headers").read_text()
        m=re.search(r'filename="(\d{8})_(\d+)_(race|odds)\.zip"',hdr,re.I)
        if not m or m[3].lower()!=label.lower(): raise ValueError("Unverified official archive name")
        published=datetime.fromtimestamp(int(m[2]),timezone.utc)
        if published>downloaded or downloaded-published>timedelta(minutes=10): raise ValueError("Archive is future-dated or stale")
        receipts[label]=(downloaded,m[1],published,hashlib.sha256((root/f"{label}.zip").read_bytes()).hexdigest())
    at,date,_,_=receipts["Race"]
    odds_at,odds_day,*_=receipts["Odds"]
    if date!=odds_day or date!=at.astimezone(JST).strftime("%Y%m%d"): raise ValueError("Archive and receipt race day differ")
    ids={"競馬場","競走年月日","レース番号"}
    cards=read_csv(root/"Race.zip",f"{date}_horselist.csv",ids|{"馬番","馬名","人気"}|set(POST))
    schedule=read_csv(root/"Race.zip",f"{date}_racelist.csv",ids|{"発走時刻","頭数"})
    pays=read_csv(root/"Race.zip",f"{date}_payback.csv",ids|set(PAID))
    quotes=read_csv(root/"Odds.zip",f"{date}_odds.csv",ids|{"賭式","番号1","番号2","番号3","オッズ"})
    def group(rows):
        out=defaultdict(list)
        for x in rows:
            if (k:=key(x,date)) is not None: out[k].append(x)
        return out
    cs,sc,ps,qs=map(group,(cards,schedule,pays,quotes))
    def jsonlines(n): return [json.loads(l) for l in (root/f"{n}.jsonl").read_text().splitlines()]
    snaps={version(s):s for s in jsonlines("snapshots") if s.get("pre_race_valid") is True}
    official={version(s):s for s in jsonlines("results")}
    plans=[r for r in json.loads((root/"plan.json").read_text())["races"] if r["domain"]=="nar"
           and r["race_id"].startswith(f"nar-{date}-") and not r["cancelled"]]
    rows=[]
    for r in plans:
        rid, start=version(r)
        starts=sc[rid]
        if len(starts)!=1 or starts[0]["発走時刻"].zfill(4)!=start.astimezone(JST).strftime("%H%M"):
            rows.append({"race_id":rid,"schedule_match":False});continue
        win=qs[rid]
        just_win={int(q["番号1"]) for q in win if q["賭式"]=="単勝" and q["番号1"].isdigit() and positive(q["オッズ"])}
        horse={int(h["馬番"]):h["馬名"].strip() for h in cs[rid] if h["馬番"].isdigit()}
        card_complete=bool(horse) and len(horse)==len(cs[rid])==int(starts[0]["頭数"] or 0) and all(horse.values())
        pre_ok=at<start and card_complete and not any(h[c].strip() for h in cs[rid] for c in POST)
        lock_in=pre_ok and stamp(r["pre_race_snapshot_window"][0])<=at<=stamp(r["pre_race_snapshot_window"][1])
        snap=snaps.get((rid,start)); main_horse={h["number"]:h["horse_name"].strip() for h in snap.get("runners",[])} if snap else None
        payout_rows=ps[rid] if at>=start else []
        result=official.get((rid,start))
        def values(kind):
            return {(tuple(sorted(o["numbers"])),o["amount_jpy"]) for o in (result.get("paper") or {}).get("payouts",{}).get(kind,[])}
        flat_payout_checks={kind:market_pairs(payout_rows,kind)==values(kind) for kind in PAYOUT} if payout_rows and (result or {}).get("paper") else None
        rows.append(dict(race_id=rid,schedule_match=True,card_rows=len(horse),complete_card=card_complete,
                         prospective_card=pre_ok,in_primary_window=lock_in,
                         win_odds_rows=len(just_win) if odds_at<start else None,odds_cover_listed_card=odds_at<start and just_win==set(horse),
                         main_capture_utc=snap["captured_utc"] if snap else None,card_matches_primary=horse==main_horse if pre_ok and snap else None,
                         csv_payout_rows=len(payout_rows),official_payout_combinations_and_amounts_match=flat_payout_checks))
    return {"purpose":"read_only_shadow_no_training_no_settlement","received_jst":{k:v[0].astimezone(JST).isoformat() for k,v in receipts.items()},
            "archive_sha256":{k:v[3] for k,v in receipts.items()},"planned_flat":len(plans),
            "csv_flat":len(sc),"rows":rows,"refunds_verified":False}
def collect(destination, label, *, opener, clock):
    if label not in {"Race", "Odds"}:
        raise ValueError("Unapproved NAR file type")
    url = ENDPOINT.format(label)
    req = request.Request(url, headers={"Accept": "application/zip", "User-Agent": "keiba-organism-csv-probe/1"})
    with opener.open(req, timeout=15) as response:
        if response.status != 200 or response.geturl() != url or response.headers.get_content_type() != "application/zip":
            raise ValueError("Unexpected NAR download response")
        content = response.read(MAX_ZIP + 1)
        received = clock()
        if len(content) > MAX_ZIP or not content.startswith(b"PK"):
            raise ValueError("Invalid or oversized NAR ZIP")
        (destination/f"{label}.zip").write_bytes(content)
        (destination/f"{label}.headers").write_text(str(response.headers), encoding="utf-8")
        (destination/f"{label}.retrieved").write_text(received.isoformat(), encoding="utf-8")


def report(j):
    rows = j["rows"]
    earlier = []
    for r in rows:
        if r.get("in_primary_window") and r.get("card_matches_primary") is True:
            primary = stamp(r["main_capture_utc"])
            observed = stamp(j["received_jst"]["Race"])
            earlier.append((primary-observed).total_seconds())
    payouts = [x["official_payout_combinations_and_amounts_match"] for x in rows
               if x.get("official_payout_combinations_and_amounts_match") is not None]
    return {
        "mode": j["purpose"], "received_jst": j["received_jst"],
        **{k:j[k] for k in ("planned_flat","csv_flat","refunds_verified")},
        "scheduled_match": sum(r.get("schedule_match") is True for r in rows),
        "complete_prospective_cards": sum(r.get("prospective_card") is True for r in rows),
        "cards_observed_in_capture_window": sum(r.get("in_primary_window") is True for r in rows),
        "complete_prestart_win_odds": sum(r.get("odds_cover_listed_card") is True for r in rows),
        "prospective_card_agreements": sum(r.get("card_matches_primary") is True for r in rows),
        "prospective_card_disagreements": sum(r.get("card_matches_primary") is False for r in rows),
        "matched_in_window_earlier_than_primary": sum(x>0 for x in earlier),
        "matched_in_window_no_earlier": sum(x<=0 for x in earlier),
        "payout_markets_compared": len(payouts)*len(PAYOUT),
        "payout_markets_matching": sum(sum(v.values()) for v in payouts),
        "races_with_csv_payouts": sum(bool(r.get("csv_payout_rows")) for r in rows),
    }


def run(root=ROOT):
    plan = core.validated_plan(root)
    state = core.inspect(root)
    opener = request.build_opener(NoRedirect())
    with tempfile.TemporaryDirectory(prefix="unified-nar-csv-") as directory:
        tmp = Path(directory)
        for key in ("Race", "Odds"):
            collect(tmp, key, opener=opener, clock=lambda: datetime.now(timezone.utc))
        (tmp/"plan.json").write_text(json.dumps(plan), encoding="utf-8")
        for key in ("snapshots","results"):
            values = [r for r in state[key] if r["domain"] == "nar"]
            (tmp/f"{key}.jsonl").write_text("".join(json.dumps(r)+"\n" for r in values), encoding="utf-8")
        return report(compare(tmp))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, help="Read previously collected files without any network access")
    args = parser.parse_args()
    value = report(compare(args.fixture)) if args.fixture else run()
    result = json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)
    print(result)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as out:
            out.write("### NAR CSV read-only probe\n\n```json\n"+result+"\n```\n")


if __name__=="__main__":
    main()
