"""Publish a minimal forecast/result view. Keep the research monitor out of the feed."""
import datetime as dt
import html
import json
import math
from pathlib import Path
from . import core as c

START_DAY = dt.date(2026, 12, 6)
FEED = Path("docs/race-live.json")
PAGE = Path("docs/race-live.html")
ARCHIVE = Path("docs/race-archive")
CANONICAL = "https://ryokeiba.github.io/keiba-organism/race-live.html"
MARKS = "◎○▲△★"


def project(dashboard, previous=None, *, day=None):
    now = c.stamp(dashboard["generated_at"])
    current = now.astimezone(c.JST).date()
    day = day or max(current, START_DAY)
    prior = {r["id"]:r for r in (previous or {}).get("races", [])}
    out = []
    for race in dashboard["races"]:
        start = c.stamp(race["scheduled_start_utc"])
        if start.astimezone(c.JST).date() != day:
            continue
        key = f'{race["domain"]}:{race["race_id"]}:{c.iso(start)}'
        posted = prior.get(key, {}).get("prediction") if race["status"] != "cancelled" else None
        if posted is None and current >= START_DAY and now < start-dt.timedelta(seconds=45) and race["status"] == "locked" and race.get("pre_race_valid") is True:
            for p in race.get("portfolios", []):
                if p.get("strategy_id") != "fixed100" or p.get("forecast_status") != "published" or "uniform_no_training" in p.get("model_id",""):
                    continue
                locked = c.stamp(p["captured_utc"])
                ms = p.get("marks", [])
                probs = [m["probability"] for m in ms]
                if (not c.stamp(race["pre_race_snapshot_window"][0]) <= locked <= now
                    or len(ms)<2 or max(probs)-min(probs)<=1e-12
                    or not all(math.isfinite(q) and 0<=q<=1 for q in probs)
                    or not all(m.get("mark") in MARKS and m.get("horse_name") for m in ms)):
                    continue
                posted={"recorded":locked.astimezone(c.JST).isoformat(timespec="seconds"),
                        "compiled":now.astimezone(c.JST).isoformat(timespec="seconds"),
                        "marks":[{"mark":m["mark"],"number":m["number"],"name":m["horse_name"]} for m in ms]}
                break
        finish = []
        if race.get("result_sha256") and race.get("result_captured_utc") and c.stamp(race["result_captured_utc"]) >= start+dt.timedelta(minutes=30):
            finish = [{"place":r["place"],"number":r["number"],"name":r.get("horse_name", "")} for r in race["top_finish"]]
        out.append({"id":key,"domain":race["domain"],"venue":race["venue"],"number":race["race_no"],
                    "start":start.astimezone(c.JST).isoformat(timespec="minutes"),
                    "cancelled":race["status"]=="cancelled","prediction":posted,"finish":finish})
    return {"date":day.isoformat(),"updated":now.astimezone(c.JST).isoformat(timespec="seconds"),"races":out}


def render(feed):
    esc = lambda v: html.escape(str(v), quote=True)
    day=dt.date.fromisoformat(feed["date"])
    title=f"{day.month}月{day.day}日 中央・地方競馬の予想速報と結果"
    updated=esc(feed["updated"][11:16])
    cards=[]
    for r in feed["races"]:
        p=r["prediction"]
        result=r["finish"]
        group="中央競馬" if r["domain"]=="jra" else "地方競馬"
        phase="中止・取消" if r["cancelled"] else "結果確定" if result else "予想あり" if p else "予想未発表"
        header=f'<p class="tag">{group} · {esc(phase)}</p><h2>{esc(r["venue"])} {esc(r["number"])}R <time datetime="{esc(r["start"])}">{esc(r["start"][11:16])}</time></h2>'
        prediction=""
        if p:
            marks="".join(f'<li><b>{esc(m["mark"])} {esc(m["number"])}</b> {esc(m["name"])}</li>' for m in p["marks"])
            prediction=f'<p class="muted">発走前の記録 <time datetime="{esc(p["recorded"])}">{esc(p["recorded"][11:16])}</time></p><ol class="picks">{marks}</ol>'
        elif not r["cancelled"]:
            prediction='<p class="muted">発走前に公開できた予想はありません。</p>' if result else '<p class="muted">予想未発表</p>'
        result_html=""
        if result:
            top="".join(f'<li><b>{esc(f["place"])}着</b> {esc(f["number"])} {esc(f["name"])}</li>' for f in result)
            match=" · ◎が1着" if p and any(f["place"]==1 and f["number"]==p["marks"][0]["number"] for f in result) else " · ◎は1着なし" if p else ""
            result_html=f'<div class="result"><h3>公式上位結果{match}</h3><ol>{top}</ol></div>'
        cards.append(f'<article data-group="{esc(r["domain"])}">{header}{prediction}{result_html}</article>')
    venues="、".join(dict.fromkeys(r["venue"] for r in feed["races"]))
    note=f'{title}。{venues}などの発走時刻、発走前の予想印と公式上位結果を掲載。'
    content="".join(cards) or "<p>掲載対象のレースはまだありません。</p>"
    return f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | 競馬研究速報</title><meta name="description" content="{esc(note)}">
<link rel="canonical" href="{CANONICAL}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(note)}"><meta property="og:type" content="website">
<style>
:root{{font:16px/1.55 system-ui,sans-serif;color:#111b29;background:#f4f6fa;font-variant-numeric:tabular-nums}}
body{{margin:0}}header,main,footer{{max-width:62rem;margin:auto;padding:1rem}}header{{padding-top:1.5rem}}h1{{font-size:clamp(1.55rem,5vw,2.6rem);line-height:1.2;margin:.22rem 0 .8rem}}
.hint,.muted{{color:#46556a}}.badge,.tag{{font-weight:650;color:#1b5570;margin:0}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:.85rem}}
article{{background:white;border:1px solid #d7dfeb;border-radius:.9rem;padding:1rem}}h2{{font-size:1.24rem;display:flex;justify-content:space-between;gap:.5rem;margin:.2rem 0 .5rem}}h2 time{{color:#1b5570}}
ol{{list-style:none;margin:.3rem 0;padding:0}}li{{padding:.28rem 0;border-bottom:1px solid #e9edf4;overflow-wrap:anywhere}}
.result{{border-top:2px solid #9ad5cd;margin-top:.65rem}}h3{{font-size:1rem;margin:.55rem 0 .2rem}}nav{{display:flex;gap:.5rem;flex-wrap:wrap;margin:.5rem 0 1rem}}
button{{min-height:44px;background:white;border:1px solid #698095;border-radius:1.5rem;padding:.4rem 1rem;color:#122435;font:inherit}}button[aria-pressed=true]{{background:#163c54;color:white}}[hidden]{{display:none!important}}
</style></head><body>
<header><p class="badge">競馬研究速報 · 日本時間</p><h1>{esc(title)}</h1><p>{esc(venues) or "番組待ち"} · {len(feed["races"])}レース · <span id="updated">更新 {updated}</span></p>
<p class="hint">発走前に記録できた印と公式結果をそのまま掲載。発走前に記録した予想のみを掲載します。研究用で、購入を勧めるものではありません。</p></header>
<main><nav aria-label="開催区分"><button type="button" data-filter="all" aria-pressed="true">すべて</button><button type="button" data-filter="jra" aria-pressed="false">中央</button><button type="button" data-filter="nar" aria-pressed="false">地方</button></nav><div class="cards">{content}</div></main>
<footer><p id="fresh" aria-live="polite">データ反映には数分かかることがあります。</p></footer>
<script>
let selected="all";
const filter=()=>document.querySelectorAll("article[data-group]").forEach(a=>a.hidden=selected!=="all"&&a.dataset.group!==selected);
document.querySelectorAll("button[data-filter]").forEach(b=>b.addEventListener("click",()=>{{selected=b.dataset.filter;document.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));filter();}}));
async function refresh(){{
if(document.hidden)return;
try{{const bust="?refresh="+Date.now();
const request=(url)=>fetch(url+bust,{{cache:"no-store",credentials:"omit"}});
let r=await request("https://raw.githubusercontent.com/RYOkeiba/keiba-organism/main/unified/docs/race-live.html").catch(()=>null);
if(!r?.ok)r=await request(location.pathname);
if(!r.ok)throw new Error("refresh");
const doc=new DOMParser().parseFromString(await r.text(),"text/html");
const next=doc.querySelector(".cards");
if(!next||!doc.querySelector("header"))throw new Error("missing view");
if(next.innerHTML!==document.querySelector(".cards").innerHTML){{
document.querySelector(".cards").replaceChildren(...next.children);filter();}}
document.querySelector("header").replaceWith(doc.querySelector("header"));
document.title=doc.title;document.querySelector("#fresh").textContent="データ反映には数分かかることがあります。";
}}catch{{document.querySelector("#fresh").textContent="更新できませんでした。最後に読めた内容を表示しています。";}}
}}
setInterval(refresh,45000);document.addEventListener("visibilitychange",refresh);
</script></body></html>"""


def _save_feed(path, feed):
    c.atomic(path,(json.dumps(feed,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n").encode())


def publish(root, dashboard):
    previous=c.read_json(root/FEED, {})
    feed=project(dashboard,previous)
    _save_feed(root/FEED,feed)
    c.atomic(root/PAGE,render(feed).encode())
    # Preserve the same allowlisted public view by race day. Earlier cards can
    # gain officially confirmed results, never first-time post-start marks.
    directory=root/ARCHIVE
    current=dt.date.fromisoformat(feed["date"])
    now=c.stamp(dashboard["generated_at"]).astimezone(c.JST).date()
    if feed["races"] and current<=now:
        _save_feed(directory/(feed["date"]+".json"),feed)
    for offset in range(1,8):
        day=current-dt.timedelta(days=offset)
        if day<START_DAY:
            break
        path=directory/(day.isoformat()+".json")
        old_feed=previous if previous.get("date")==day.isoformat() else c.read_json(path,{})
        if not old_feed.get("races"):
            continue
        revised=project(dashboard,old_feed,day=day)
        latest={r["id"]:r for r in revised["races"]}
        # A race can age out of the live horizon; absence is not removal.
        existing={r["id"]:r for r in old_feed["races"]}
        existing.update(latest)
        revised["races"]=sorted(existing.values(),key=lambda r:(r["start"],r["domain"],r["id"]))
        if not path.exists() or revised["races"]!=old_feed["races"]:
            _save_feed(path,revised)
    dates=sorted((p.stem for p in directory.glob("20??-??-??.json")),reverse=True)
    archive_index={"days":dates}
    if dates and c.read_json(directory/"index.json",{})!=archive_index:
        _save_feed(directory/"index.json",archive_index)
