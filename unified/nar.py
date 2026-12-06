"""Official NAR public program, pre-race whitelist, and separate full result adapter."""

from datetime import date, datetime, time, timezone
from html.parser import HTMLParser
import re
import unicodedata
from urllib.parse import parse_qs, urlencode, urlsplit
from zoneinfo import ZoneInfo

from .form_sources import nar_past

from .source import SourceError
from .pre_race_win_odds import inspect_active_quotes

HOST = "www.keiba.go.jp"
BASE = f"https://{HOST}/KeibaWeb/TodayRaceInfo/"
JST = ZoneInfo("Asia/Tokyo")
VENUES = {
    "03": "帯広", "10": "盛岡", "11": "水沢", "18": "浦和", "19": "船橋", "20": "大井",
    "21": "川崎", "22": "金沢", "23": "笠松", "24": "名古屋", "27": "園田",
    "28": "姫路", "31": "高知", "32": "佐賀", "36": "門別",
}
_VOID = set("area base br col embed hr img input link meta param source track wbr".split())


def clean(value):
    return " ".join(unicodedata.normalize("NFKC", value).split())


def squeezed(value):
    return re.sub(r"\s+", "", clean(value))


class Node:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []

    def text(self):
        if self.tag in ("script", "style"):
            return ""
        if self.tag == "img":
            return self.attrs.get("alt") or ""
        if self.tag == "br":
            return " "
        return "".join(x.text() if isinstance(x, Node) else x for x in self.children)

    def has(self, cls):
        return cls in (self.attrs.get("class") or "").split()

    def find(self, tag, cls=None):
        for node in self.children:
            if isinstance(node, Node):
                if node.tag == tag and (cls is None or node.has(cls)):
                    yield node
                yield from node.find(tag, cls)


class Tree(HTMLParser):
    def __init__(self, html):
        if not isinstance(html, str) or not html.strip():
            raise ValueError("empty official NAR response")
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in _VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def rows(node):
    """Only direct table rows, excluding nested previous-form and career tables."""
    for child in node.children:
        if not isinstance(child, Node):
            continue
        if child.tag == "tr":
            yield child
        elif child.tag in ("tbody", "thead", "tfoot"):
            yield from rows(child)


def cells(row):
    return [child for child in row.children if isinstance(child, Node) and child.tag in ("td", "th")]


def _iso(day):
    return day.strftime("%Y/%m/%d")


def _jp(day):
    return f"{day.year}年{day.month}月{day.day}日"


def _url(page, day, venue=None, num=None):
    args = {"k_raceDate": _iso(day)}
    if venue is not None:
        args["k_babaCode"] = str(int(venue))
    if num is not None:
        args["k_raceNo"] = str(num)
    return BASE + page + "?" + urlencode(args)


def _route(anchor, page, day):
    href = urlsplit(anchor.attrs.get("href") or "")
    if href.netloc and (href.scheme not in ("","https") or href.netloc != HOST):
        return None
    if href.path.rsplit("/",1)[-1] != page:
        return None
    args = parse_qs(href.query)
    if args.get("k_raceDate") != [_iso(day)]:
        return None
    ids = args.get("k_babaCode", [])
    if len(ids) != 1 or not re.fullmatch(r"[0-9]{1,2}", ids[0]):
        return None
    return ids[0].zfill(2), args.get("k_raceNo", [])


def _venue_codes(root, day, *, future=False):
    venues = set()
    for anchor in root.find("a"):
        found = _route(anchor,"RaceList",day)
        if found is not None:
            venues.add(found[0])
    if venues - set(VENUES):
        raise ValueError(f"{day}: unknown official NAR venue code")
    if not venues:
        # Failure, placeholder or mismatched date is not a confirmed zero.
        text=squeezed(root.text())
        explicit = re.search(re.escape(_jp(day))+r".{0,90}(?:開催はありません|開催がありません|開催予定はありません)", text)
        if not explicit:
            if future and any("本日のレース情報" in squeezed(node.text()) for node in root.find("title")):
                return None
            raise ValueError(f"{day}: dated official NAR venue links not available")
    return sorted(venues - {"03"})


def _expected_max(root, day, venue):
    """Independent current-day button list catches a trailing missing program row."""
    expected=[]
    for button in root.find("button"):
        js=button.attrs.get("onclick") or ""
        url=re.fullmatch(r"\s*location\.href=['\"]([^'\"]+)['\"];?\s*",js)
        if not url:
            continue
        stub=Node("a", [("href",url[1])])
        for page in ("DebaTable","RaceMarkTable"):
            match=_route(stub,page,day)
            if match and match[0]==venue and len(match[1])==1 and re.fullmatch(r"[1-9]|1[0-2]",match[1][0]):
                expected.append(int(match[1][0]))
    return max(expected,default=None)


def _header(root, day, venue, number, t=None):
    prefix=rf"{re.escape(_jp(day))}(?:\([^)]*\))?{re.escape(VENUES[venue])}(?:ナ|競馬場)?第{number}競走"
    candidates = [squeezed(h.text()) for h in root.find("h4") if re.search(prefix,squeezed(h.text()))]
    if len(candidates) != 1:
        raise ValueError(f"{day} {venue} {number}: official race identity missing")
    if t is not None and f"{t:%H:%M}発走" not in candidates[0]:
        raise ValueError("official start time changed or missing; re-intake before using card")
    return candidates[0]


def _surface(fetch, day, venue, n, course):
    if "芝" in course:
        return "turf"
    if "ダート" in course or re.search(r"(?:^|[（(・])ダ(?:[）)・]|$)",course):
        return "dirt"
    if venue != "10":
        # NAR's official course guide: only Morioka has a turf course.
        return "dirt"
    # Morioka cannot be inferred from direction/distance; ask the exact card.
    root=Tree(fetch(_url("DebaTable",day,venue,n))).root
    _header(root,day,venue,n)
    data=[clean(x.text()) for x in root.find("ul","dataArea")]
    tracks=[re.search(r"(芝|ダート)\s*[0-9,]+\s*m",x) for x in data]
    found={m[1] for m in tracks if m}
    if len(found)!=1:
        raise ValueError("mixed-surface Morioka card did not establish surface")
    return "turf" if found.pop()=="芝" else "dirt"


def _grade(*values):
    text=" ".join(values)
    hit=re.search(r"(?i)(Jpn|G)\s*([1-3]|III|II|I)(?![0-9A-Za-z])",text)
    if hit:
        label="Jpn" if hit[1].casefold()=="jpn" else "G"
        level={"I":"1","II":"2","III":"3"}.get(hit[2].upper(),hit[2])
        return label+level
    return next((x for x in ("リステッド","準重賞","重賞") if x in text),"unclassified")


def _cancel_from_notice(root, day, venue):
    # Only an explicit, dated, venue-matched announcement on the race programme.
    venue_title=re.escape(VENUES[venue])
    label=rf"{re.escape(_jp(day))}(?:\([^)]*\))?{venue_title}競馬当日メニュー"
    tables=[tab for section in root.find("section","raceTable") for table in section.find("table")
            if (tab:=list(rows(table))) and re.search(label,squeezed(tab[0].text()))]
    if len(tables)!=1:
        return None
    d=rf"(?:{re.escape(_jp(day))}|0?{day.month}/0?{day.day})(?:\([^)]*\))?"
    match=rf"{d}の{venue_title}競馬第([1-9]|1[0-2])競走以降は[、,].{{0,90}}(?:取り止め|取止め|中止)となりました[。.]?"
    notices={int(m[1]) for sec in root.find("section","earlyWarning")
             for block in sec.find("div","message") if (m:=re.fullmatch(match,squeezed(block.text())))}
    return next(iter(notices)) if len(notices)==1 else None


def announced_cancellation_start(fetch, day, venue):
    if venue not in VENUES or venue=="03":
        return None
    return _cancel_from_notice(Tree(fetch(_url("RaceList",day,venue))).root,day,venue)


def _program(fetch, day, venue, expected_max=None, *, future=False):
    url=_url("RaceList",day,venue)
    root=Tree(fetch(url)).root
    expected=rf"{re.escape(_jp(day))}(?:\([^)]*\))?{re.escape(VENUES[venue])}競馬当日メニュー"
    matches=[]
    for section in root.find("section","raceTable"):
        for table in section.find("table"):
            tab=list(rows(table))
            if tab and re.search(expected,squeezed(tab[0].text())):
                matches.append(tab)
    if len(matches)!=1:
        if not matches and future:
            text=squeezed(root.text())
            official=any("当日メニュー" in squeezed(node.text()) for node in root.find("title"))
            if official and re.search(r"(?:データ|情報|出馬表|番組).{0,18}(?:ありません|未発表|未掲載|掲載されていません)",text):
                return [],False
        raise ValueError(f"{day} {venue}: official program date/venue table missing")
    announced_cancel=_cancel_from_notice(root,day,venue)
    answer=[]
    seen=set()
    skipped=False
    for item in matches[0]:
        c=cells(item)
        if not c:
            continue
        m=re.fullmatch(r"([1-9]|1[0-2])R",squeezed(c[0].text()))
        if not m:
            if item.has("data"):
                raise ValueError(f"{day} {venue}: unlabeled official schedule row")
            continue
        n=int(m[1])
        if n in seen or len(c)<9:
            raise ValueError(f"{day} {venue} {n}: incomplete or duplicate schedule row")
        seen.add(n)
        cancelled=(announced_cancel is not None and n>=announced_cancel) or any(re.search(r"(?:競走|開催)?取(?:り)?止(?:め)?|開催中止",clean(x.text())) for x in c[1:6])
        if "障害" in clean(c[3].text()) or "障害" in clean(c[5].text()):
            continue
        match=re.fullmatch(r"([01]?\d|2[0-3]):([0-5]\d)",clean(c[1].text()))
        course=clean(c[5].text())
        dist=re.search(r"([0-9][0-9,]*)\s*m",course)
        route=[_route(a,"DebaTable",day) for a in c[4].find("a")]
        card_link_ok=(venue,[str(n)]) in route
        # A future timetable can be exact before the official card link activates.
        # Never accept an explicitly conflicting link or use a future card as data.
        if (not match or not dist or not 600<=int(dist[1].replace(",",""))<=5000
                or (not cancelled and not card_link_ok and not (future and not route))):
            if future:
                skipped=True
                continue
            raise ValueError(f"{day} {venue} {n}: official time/course/card missing; keep prior plan")
        post=datetime.combine(day,time(int(match[1]),int(match[2])),JST)
        answer.append({"domain":"nar","venue_code":venue,"race_number":n,
                       "race_id":f"nar-{day:%Y%m%d}-{venue}-{n:02d}",
                       "grade":_grade(clean(c[3].text()),clean(c[4].text())),
                       "surface":_surface(fetch,day,venue,n,course),"distance":int(dist[1].replace(",","")),
                       "scheduled_start_jst":post.isoformat(),"scheduled_start_utc":post.astimezone(timezone.utc).isoformat(),
                       "source_url":url,"card_url":_url("DebaTable",day,venue,n),
                       "result_url":_url("RaceMarkTable",day,venue,n),"cancelled":bool(cancelled),
                       **({"status":"cancelled"} if cancelled else {})})
    complete=bool(seen) and sorted(seen)==list(range(1,max(seen)+1)) and (expected_max is None or max(seen)==expected_max) and not skipped
    if not complete and not future:
        raise ValueError(f"{day} {venue}: no complete contiguous official program")
    return answer,complete


class PlanRows(list):
    """List contract with date-scoped coverage. Coverage must be persisted separately."""
    def __init__(self):
        super().__init__()
        self.coverage={}


def plan(fetch, days, *, today=None):
    result_rows=PlanRows()
    reference=today or datetime.now(JST).date()
    for day in sorted(set(days)):
        if type(day) is not date:
            raise ValueError("NAR plan day must be a JST calendar date")
        future=day>reference
        root=Tree(fetch(_url("TodayRaceInfoTop",day))).root
        venues=_venue_codes(root,day,future=future)
        if venues is None:
            result_rows.coverage[str(day)]="unpublished"
            continue
        if not venues:
            result_rows.coverage[str(day)]="no_meeting"
            continue
        day_rows=[]
        complete=True
        for venue in venues:
            races,verified=_program(fetch,day,venue,_expected_max(root,day,venue),future=future)
            day_rows.extend(races)
            complete=complete and verified
        result_rows.extend(day_rows)
        result_rows.coverage[str(day)]="published" if complete else "partial" if day_rows else "unpublished"
    return result_rows


def _identity(race):
    if race.get("domain")!="nar" or race.get("venue_code") not in set(VENUES)-{"03"}:
        raise ValueError("not an official flat NAR race")
    tz=datetime.fromisoformat(race["scheduled_start_jst"])
    if tz.utcoffset() is None:
        raise ValueError("missing announced time zone")
    post=tz.astimezone(JST)
    n=race["race_number"]
    if type(n) is not int or not 1<=n<=12:
        raise ValueError("invalid official NAR race number")
    return post.date(),race["venue_code"],n,post


def _id(nodes, key):
    found=set()
    for row in nodes:
        for link in row.find("a"):
            href=urlsplit(link.attrs.get("href") or "")
            if href.netloc and href.netloc!=HOST:
                continue
            value=parse_qs(href.query).get(key,[])
            if len(value)==1 and re.fullmatch(r"[0-9]{1,16}",value[0]):
                found.add(value[0])
    return next(iter(found)) if len(found)==1 else None


def _card_group(group, frame, number):
    front=cells(group[0])
    current=[clean(x.text()) for x in front if x.has("odds_weight") or x.has("horseNum") or x.has("changeInfo")]
    if any(re.search(r"出走取消|競走除外|発走除外",x) for x in current) or group[0].has("cancel"):
        return None
    weights=[]
    body=[]
    for row in group[1:]:
        for cell in cells(row):
            label=clean(cell.text())
            if cell.has("odds_weight"):
                if re.search(r"出走取消|競走除外|発走除外",label):
                    return None
                match=re.fullmatch(r"([2-7]\d\d)\s*(?:\(\s*([+-]?\d+)\s*\))?",label)
                if match:
                    body.append((int(match[1]),int(match[2]) if match[2] is not None else None))
                continue
            match=re.fullmatch(r"[◆◇☆△▲★永]*\s*(\d{2}\.\d)(?:\s+(?:\d+-\d+-\d+-\d+|初騎乗|初))?",label)
            if match and 35<=float(match[1])<=85:
                weights.append(float(match[1]))
    if len(set(weights))!=1 or len(set(body))>1:
        raise ValueError(f"unverified official NAR pre-race weights for {number}")
    horse_weight,change=body[0] if body else (None,None)
    names=[clean(a.text()) for a in group[0].find("a","horseName") if clean(a.text())]
    return {**({"horse_name":names[0]} if len(names)==1 else {}),"number":number,"frame":frame,"weight_carried":weights[0],"horse_weight":horse_weight,
            "horse_weight_diff":change,"horse_id":_id(group[:1],"k_lineageLoginCode"),
            "jockey_id":_id(group[:1],"k_riderLicenseNo"),"trainer_id":_id(group,"k_trainerLicenseNo")}


def snapshot(fetch, race, *, include_form=False, odds_sink=None, odds_diagnostics_sink=None):
    if race.get("cancelled"):
        return None
    day,venue,n,post=_identity(race)
    root=Tree(fetch(_url("DebaTable",day,venue,n))).root
    _header(root,day,venue,n,post)
    candidates=[]
    for table in root.find("table"):
        tab=list(rows(table))
        if any(any(c.has("horseNum") and re.fullmatch(r"[0-9]{1,2}",clean(c.text())) for c in cells(row)) for row in tab):
            candidates.append(tab)
    if len(candidates)!=1:
        raise ValueError("official NAR declared-runner table missing or ambiguous")
    grouped=[]
    frame=None
    for row in candidates[0]:
        c=cells(row)
        bib=[x for x in c if x.has("horseNum") and re.fullmatch(r"[0-9]{1,2}",clean(x.text()))]
        if bib:
            frames=[clean(x.text()) for x in c if x.has("courseNum")]
            if frames:
                if len(frames)!=1 or not re.fullmatch(r"[1-8]",frames[0]):
                    raise ValueError("unrecognized official NAR frame")
                frame=int(frames[0])
            if frame is None or len(bib)!=1 or not any(row.find("a","horseName")):
                raise ValueError("unlabeled NAR declared runner")
            grouped.append((frame,int(clean(bib[0].text())),[row]))
        elif any(row.find("a","horseName")):
            raise ValueError("unlabeled NAR declared runner")
        elif grouped:
            grouped[-1][2].append(row)
    nums=[number for _,number,_ in grouped]
    if not nums or sorted(nums)!=list(range(1,max(nums)+1)) or max(nums)>30:
        raise ValueError("incomplete official declared NAR field")
    order=[]
    for f,b,group in grouped:
        current=_card_group(group,f,b)
        if current is not None:
            if include_form:
                history = nar_past(group[0], day, {name:code for code,name in VENUES.items() if code!="03"})
                if history:
                    current["past_form"] = history
            order.append(current)
    if len(order)<2:
        raise ValueError("too few verified NAR declarations")
    if any(not row.get("horse_name") for row in order):
        raise SourceError("Missing horse_name in live NAR card")
    if odds_sink is not None or odds_diagnostics_sink is not None:
        observed=[]
        for _, number, group in grouped:
            odds_cells=[x for x in cells(group[0]) if x.has("odds_weight")]
            observed.extend((number, cell.text()) for cell in odds_cells)
        values, diagnostics = inspect_active_quotes((r["number"] for r in order), observed)
        if odds_sink is not None:
            odds_sink(values)
        if odds_diagnostics_sink is not None:
            odds_diagnostics_sink(diagnostics)
    return sorted(order,key=lambda x:x["number"])


def snapshot_live(fetch, race, *, odds_sink=None, odds_diagnostics_sink=None):
    return snapshot(fetch, race, include_form=True, odds_sink=odds_sink,
                    odds_diagnostics_sink=odds_diagnostics_sink)


_NAR_POOLS={"単勝":("win",1),"複勝":("place",1),"馬連複":("quinella",2),
            "馬連":("quinella",2),"馬複":("quinella",2),"ワイド":("wide",2),"三連複":("trio",3)}
_NAR_SCRATCH={"取消","出走取消","除外","競走除外","発走除外"}
_NAR_VOID={"不成立","全返還","全額返還","発売なし","発売無し","発売せず","発売中止"}


def _nar_paper(root, finished, scratched):
    """Read official payout groups, including rowspan ties/multi-place."""
    text=squeezed(root.text())
    if re.search(r"払戻金(?:は|が|:)?(?:暫定|未確定|未発表|未掲載)|仮確定|審議中",text):
        return None
    sections=list(root.find("section","newRefundTable"))
    if len(sections)!=1 or not any(squeezed(h.text())=="払戻金" for h in sections[0].find("h4")):
        return None
    pools,void={},[]
    starters={r["number"] for r in finished}
    for table in sections[0].find("table"):
        pool=None
        remaining=0
        for row in rows(table):
            cells_here=cells(row)
            if not cells_here or all(x.tag=="th" for x in cells_here):
                continue
            labels=[x for x in cells_here if x.has("title")]
            if labels:
                if len(labels)!=1 or remaining:
                    raise ValueError("unlabeled or truncated NAR payout group")
                label=labels[0]
                pool=_NAR_POOLS.get(squeezed(label.text()))
                span=label.attrs.get("rowspan","1")
                if not re.fullmatch(r"[1-9][0-9]?",span):
                    raise ValueError("invalid NAR payout row span")
                remaining=int(span)
                if pool:
                    kind,_=pool
                    if kind in pools:
                        raise ValueError("duplicate NAR payout group")
                    pools[kind]=[]
                cells_here=[x for x in cells_here if x is not label]
            elif not remaining:
                raise ValueError("unlabeled NAR payout child")
            if pool:
                kind,arity=pool
                tokens=[squeezed(x.text()) for x in cells_here]
                if any(t in _NAR_VOID for t in tokens):
                    if remaining!=1 or pools[kind] or any(re.search(r"[0-9]",t) for t in tokens):
                        raise ValueError("ambiguous NAR pool void")
                    void.append(kind)
                else:
                    values=[squeezed(x.text()) for x in cells_here if x.has("refundMoney")]
                    combos=[squeezed(x.text()) for x in cells_here if x.has("a") or x.has("d")]
                    if len(values)!=1 or len(combos)!=1:
                        raise ValueError("missing NAR official payout amount/combination")
                    amount=re.fullmatch(r"([1-9][0-9]*|[1-9][0-9]{0,2}(?:,[0-9]{3})+)円",values[0])
                    parts=re.split(r"[-−‐‑]",combos[0])
                    if not amount or len(parts)!=arity or any(not re.fullmatch(r"[1-9]|[12][0-9]|30",v) for v in parts):
                        raise ValueError("unrepresentable NAR official payout")
                    nums=sorted(map(int,parts))
                    if len(set(nums))!=arity or not set(nums)<=starters or kind in void or any(e["numbers"]==nums for e in pools[kind]):
                        raise ValueError("invalid or duplicate NAR official winning combination")
                    pools[kind].append({"numbers":nums,"amount_jpy":int(amount[1].replace(",",""))})
            remaining-=1
        if remaining:
            raise ValueError("incomplete NAR payout table")
    expected={kind for kind,_ in _NAR_POOLS.values()}
    if set(pools)!=expected or any(not payouts and kind not in void for kind,payouts in pools.items()):
        return None
    for entries in pools.values():
        entries.sort(key=lambda x:x["numbers"])
    return {"payouts":pools,"refunds":{kind:sorted(scratched) for kind in sorted(expected)},"void_types":sorted(void)}



def result(fetch,race):
    if race.get("cancelled"):
        return None
    day,venue,n,_=_identity(race)
    root=Tree(fetch(_url("RaceMarkTable",day,venue,n))).root
    _header(root,day,venue,n)
    sections=list(root.find("section","gradeTable"))
    if not sections:
        if re.search(r"(?:競走成績|結果)(?:は|が)?(?:未確定|未発表|未掲載|ありません|確定しておりません)",
                     squeezed(root.text())):
            return None
        raise ValueError("official NAR result unavailable or incomplete")
    if len(sections)!=1:
        raise ValueError("official NAR result table ambiguous")
    if re.search(r"(?:競走成績|着順|結果)(?:は|が|:)?(?:暫定|未確定)|仮確定|審議中",squeezed(root.text())):
        return None
    tables=list(sections[0].find("table"))
    if len(tables)!=1:
        raise ValueError("ambiguous NAR result table")
    tab=list(rows(tables[0]))
    headers=[squeezed(x.text()) for x in cells(tab[0])] if tab else []
    if not {"着順","馬番"} <= set(headers):
        raise ValueError("unlabeled NAR result columns")
    # In official RaceMarkTable a stopped runner can have an empty rank
    # cell, with the explicit status in the margin column (not a scratch).
    margin_col=headers.index("着差") if headers.count("着差")==1 else None
    all_numbers=[]
    finished=[]
    scratched=set()
    for row in tab[1:]:
        c=cells(row)
        if len(c)<4:
            raise ValueError("incomplete NAR official result row")
        label,horse=map(lambda i:squeezed(c[i].text()),(0,2))
        if not re.fullmatch(r"[1-9]|[12][0-9]|30",horse):
            raise ValueError("unlabeled NAR result number")
        number=int(horse)
        all_numbers.append(number)
        place=re.fullmatch(r"([1-9]|[12][0-9]|30)(?:着|同着)?",label)
        if place:
            finished.append({"number":number,"place":int(place[1])})
        elif label in _NAR_SCRATCH:
            scratched.add(number)
        elif (not label and margin_col is not None and len(c)==len(headers)
              and squeezed(c[margin_col].text())=="中止"):
            continue
        elif label not in {"中止","競走中止","失格","棄権"}:
            raise ValueError("unrecognized NAR finishing label")
    if (not all_numbers or sorted(all_numbers)!=list(range(1,max(all_numbers)+1))
            or not any(r["place"]==1 for r in finished)):
        raise ValueError("incomplete NAR results; no unique declared field or winner")
    try:
        paper=_nar_paper(root,finished,scratched)
    except ValueError:
        paper=None
    return {"finish":sorted(finished,key=lambda r:r["number"]),"paper":paper}
