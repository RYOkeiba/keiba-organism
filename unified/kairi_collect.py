"""Timestamped official JRA observations, isolated from production predictions."""
import argparse
import datetime as dt
import hashlib
from pathlib import Path
import re
from urllib.parse import urljoin, urlsplit
from . import core as c, jra, kairi
from .source import Fetch, SourceError

OBS = Path("kairi_data/observations.jsonl")
REPORT = Path("kairi_data/status.json")
INDEX = "https://www.jra.go.jp/news/"
ARTICLE = re.compile(r"/news/(20[0-9]{2})([01][0-9])/([01][0-9])([0-3][0-9])[0-9]{2}\.html")
EVENTS = ("有馬記念", "宝塚記念")
CATEGORIES = ("official_fan_vote", "retirement_notice_review", "race_change_notice_review",
              "jockey_event_review")


def official_article(url):
    u=urlsplit(url)
    m=ARTICLE.fullmatch(u.path)
    if u.scheme!="https" or u.netloc!="www.jra.go.jp" or u.query or u.fragment or not m or m[2]!=m[3]:
        return None
    try:
        return dt.date(int(m[1]),int(m[2]),int(m[4]))
    except ValueError:
        return None


def kind(text):
    if any(text.startswith(e+"ファン投票") for e in EVENTS):
        if "中間発表" in text or "最終結果" in text:
            return CATEGORIES[0]
    if any(s in text for s in ("引退式","引退レース")):
        return CATEGORIES[1]
    if any(s in text for s in ("取消・変更","騎手変更")):
        return CATEGORIES[2]
    if "騎手" in text and any(word in text for word in ("騎乗再開", "復帰", "初騎乗", "短期免許")):
        return CATEGORIES[3]
    return None


def links(html, at, page_url=INDEX):
    soup=jra.dom(html)
    if "ニュース" not in jra.txt(soup.title) and not any("ニュース" in jra.txt(x) for x in soup.select("h1,h2")):
        raise SourceError("JRA news index not recognized")
    today=at.astimezone(c.JST).date()
    out={}
    for a in soup.select("a[href]"):
        label=jra.txt(a.select_one(".txt")) or re.sub(r"^(?:レース関連|イベント関連|ピックアップ|その他)+","",jra.txt(a))
        expected=kind(label)
        url=urljoin(page_url,a["href"])
        day=official_article(url)
        if expected and day and 0 <= (today-day).days <= 45:
            out[url]=expected
    return sorted(out.items(),reverse=True)[:24]


def vote_rows(soup):
    options=[]
    for table in soup.select("table"):
        if not {"順位","馬名","得票数"} <= {jra.txt(x) for x in table.select("th")}:
            continue
        rows=[]
        for tr in table.select("tr"):
            cols=[jra.txt(x) for x in tr.find_all(["td","th"],recursive=False)]
            if not cols or cols[0]=="順位":
                continue
            if (len(cols)<3 or not re.fullmatch(r"[1-9][0-9]{0,2}",cols[0])
                    or not 1<=len(cols[1])<=48 or not re.fullmatch(r"(?:[1-9][0-9]*)(?:,[0-9]{3})*",cols[2])):
                raise SourceError("Unexpected fan-vote row")
            rows.append({"rank":int(cols[0]),"horse_name":cols[1],"votes":int(cols[2].replace(",",""))})
        if not 1<=len(rows)<=200 or len({r["horse_name"] for r in rows})!=len(rows):
            raise SourceError("Incomplete or ambiguous JRA fan-vote table")
        options.append(rows)
    if len(options)!=1:
        raise SourceError("JRA fan-vote table is not unique")
    return options[0]


def observation(url, expected, html, at):
    day=official_article(url)
    if not day or day>at.astimezone(c.JST).date():
        raise SourceError("Unknown or future JRA news date")
    soup=jra.dom(html)
    titles=[jra.txt(x) for x in soup.select("h1") if kind(jra.txt(x))==expected]
    if not titles:
        titles=[jra.txt(x) for x in soup.select("h2") if kind(jra.txt(x))==expected]
    if len(titles)!=1:
        raise SourceError("JRA article does not match selected category")
    title=titles[0]
    payload={"domain":"jra","kind":expected,"url":url,"declared_day_jst":day.isoformat(),
             "title":title,"feature_eligible":False}
    if expected==CATEGORIES[0]:
        event=next((e for e in EVENTS if title.startswith(e)),None)
        if not event:
            raise SourceError("JRA vote race identity unavailable")
        payload.update(event=event,observed_html_rows=vote_rows(soup),
                       scope="published_html_rows_only",feature_eligible=True)
    # Review notices are not considered signed claims about individual horses.
    payload["content_sha256"]=hashlib.sha256(c.canonical(payload).encode()).hexdigest()
    return c.signed({**payload,"captured_utc":c.iso(at)})


def eligible_before(row, cutoff):
    c.verify(row)
    return (row["domain"]=="jra" and row["kind"]==CATEGORIES[0]
            and row.get("feature_eligible") is True and c.stamp(row["captured_utc"])<cutoff)


def collect(root, fetch, now=c.now):
    start=now()
    prior=c.read_rows(root/OBS)
    for row in prior:
        c.verify(row)
    seen={(r["url"],r["content_sha256"]) for r in prior}
    indexed, failures, added=[],[],[]
    day=start.astimezone(c.JST).date()
    for month in sorted({day.strftime("%Y%m"),(day-dt.timedelta(days=14)).strftime("%Y%m")},reverse=True):
        url=INDEX+month+"/"
        try:
            indexed.extend(links(fetch(url),start,url))
        except SourceError as e:
            failures.append({"kind":"index","url":url,"reason":str(e)[:180]})
            if "HTTP 429" in str(e):
                indexed=[]
                break
    for url, expected in sorted(set(indexed),reverse=True)[:16]:
        try:
            row=observation(url,expected,fetch(url),now())
        except SourceError as e:
            failures.append({"kind":expected,"url":url,"reason":str(e)[:180]})
            if "HTTP 429" in str(e):
                break
            continue
        key=(url,row["content_sha256"])
        if key not in seen:
            seen.add(key);added.append(row)
    state=c.inspect(root)
    intake=kairi.intake(state)
    if added:
        c.append_rows(root/OBS,added)
    counts={v:sum(r["kind"]==v for r in prior+added) for v in CATEGORIES}
    status={"status":"partial" if failures else "ok","known":counts,"added":len(added),"errors":failures}
    from . import kairi_attention, kairi_evolve
    evaluated_at=now()
    experiment=kairi_evolve.evaluate(root,state,intake,prior+added,evaluated_at)
    attention=kairi_attention.evaluate(root,state,prior+added,evaluated_at)
    c.write_json(root/REPORT,c.signed({"domain":"jra","created_utc":c.iso(evaluated_at),
                                     "collection":status,"intake":intake,"experiment":experiment,"attention":{k:v for k,v in attention.items() if k not in {"races","verified_jockey_topics"}}}))
    return status


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path("unified"))
    args=p.parse_args(argv)
    print(collect(args.root,Fetch(minimum_interval=1.5,batch_cap=26)))


if __name__=="__main__":
    main()
