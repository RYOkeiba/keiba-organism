"""Official JRA calendar and public JRADB card/result reads for flat races."""
from datetime import datetime, timezone, timedelta
import json
import re
import unicodedata
from urllib.parse import parse_qs, urljoin, urlsplit

from bs4 import BeautifulSoup

from .source import SourceError
from .pre_race_win_odds import inspect_active_quotes
from .form_sources import jra_past

JST = timezone(timedelta(hours=9))
BASE = "https://www.jra.go.jp"
D, S = "/JRADB/accessD.html", "/JRADB/accessS.html"
VENUES = dict(zip(("札幌", "函館", "福島", "新潟", "東京", "中山", "中京", "京都", "阪神", "小倉"),
                  (f"{n:02d}" for n in range(1, 11))))
ACTION = re.compile(r"""doAction\(\s*['"](/JRADB/access[DS]\.html)['"]\s*,\s*['"]([A-Za-z0-9]+/[A-Fa-f0-9]{2})['"]""")
MEET = re.compile(r"([1-9]\d*)回(" + "|".join(VENUES) + r")([1-9]\d*)日")
CNAME_RACE = re.compile(r"pw01([ds])de\d{2}(\d{2})(\d{4})(\d{2})(\d{2})(\d{2})(\d{8})/[0-9A-Fa-f]{2}\Z")
CNAME_MEET = re.compile(r"pw01drl\d{2}(\d{2})(\d{4})(\d{2})(\d{2})(\d{8})/[0-9A-Fa-f]{2}\Z")


def clean(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value or ""))


def txt(node):
    return clean(node.get_text(" ", strip=True)) if node else ""


def dom(html):
    if not isinstance(html, str) or not html.strip():
        raise SourceError("Missing JRA HTML")
    return BeautifulSoup(html, "html.parser")


def number(node):
    t = txt(node)
    m = re.fullmatch(r"(\d+)(?:レース|R)?", t, re.ASCII)
    if not m:
        img = node.find("img") if node else None
        m = re.fullmatch(r"(\d+)レース(?:選択)?", clean(img.get("alt")) if img else "", re.ASCII)
    if not m or not 1 <= int(m[1]) <= 12:
        raise SourceError("Unsupported JRA race number")
    return int(m[1])


def start(day, node):
    m = re.search(r"(\d{1,2})時(\d{2})分", txt(node))
    if not m:
        raise SourceError("Missing JRA starting time")
    try:
        return datetime(day.year, day.month, day.day, int(m[1]), int(m[2]), tzinfo=JST)
    except ValueError as e:
        raise SourceError("Invalid JRA starting time") from e


def surface(value, conditions):
    if "障害" in conditions or "障害" in value or re.search(r"(?:J[･・.]?G|障芝|障ダ)", conditions):
        return None
    if value.startswith(("(", "コース:")):
        value = value.removeprefix("コース:").removeprefix("(")
    if value.startswith("芝"):
        return "turf"
    if value.startswith("ダ"):
        return "dirt"
    raise SourceError("Unsupported JRA race surface")


def distance(node):
    m = re.fullmatch(r"([0-9,]+)(?:m|メートル)?", txt(node))
    if not m or not 600 <= int(m[1].replace(",", "")) <= 5000:
        raise SourceError("Missing or invalid JRA distance")
    return int(m[1].replace(",", ""))


def grade(node, fallback="ungraded"):
    text = txt(node)
    for img in node.select("img[alt]") if node else ():
        text += " " + clean(img["alt"])
    m = re.search(r"(?:^|[^A-Z0-9])G(III|II|I|[123])(?![A-Z0-9])", text)
    if m:
        return "G" + {"I": "1", "II": "2", "III": "3"}.get(m[1], m[1])
    if re.search(r"\(L\)|リステッド", text):
        return "L"
    return fallback


def key_day(day):
    return day.strftime("%Y%m%d")


def program(day):
    return f"{BASE}/keiba/calendar{day.year}/{day.year}/{day.month:02d}/{day:%m%d}.html"


def calendar(fetch, year, month):
    # First-party JSON consumed by JRA's official racing-calendar cal.js.
    try:
        raw = json.loads(fetch(f"{BASE}/keiba/common/calendar/json/{year}{month:02d}.json"))
        if not isinstance(raw, list) or len(raw) != 1 or int(raw[0]["month"]) != month:
            raise ValueError
        output = {}
        for item in raw[0]["data"]:
            day = int(item["date"])
            datetime(year, month, day)
            if day in output or not isinstance(item["info"], list):
                raise ValueError
            courses = set()
            for info in item["info"]:
                for r in info.get("race", []):
                    m = re.fullmatch(r"\d+回(" + "|".join(VENUES) + r")", clean(r["name"]))
                    if not m:
                        raise ValueError
                    courses.add(VENUES[m[1]])
            output[day] = courses
        if not output or not any(output.values()):
            raise ValueError
        return output
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        raise SourceError(f"Incomplete or unknown JRA calendar {year}-{month:02d}") from e


def race_row(day, venue, meeting, meeting_day, n, grade_value, surf, dist, at):
    return {
        "domain": "jra", "venue_code": venue, "race_number": n,
        "race_id": f"{day.year}{venue}{meeting:02d}{meeting_day:02d}{n:02d}",
        "grade": grade_value, "surface": surf, "distance": dist,
        "scheduled_start_jst": at.isoformat(),
        "scheduled_start_utc": at.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
    }


def expected_program(html, day, expected, *, allow_missing=False):
    soup = dom(html)
    day_text = f"{day.year}年{day.month}月{day.day}日"
    if not any(day_text in txt(x) and "競馬番組" in txt(x) for x in soup.select("h1")):
        raise SourceError("Mismatched JRA program date")
    out = {}
    for table in soup.select("#program_list table"):
        cap = MEET.search(txt(table.find("caption")))
        if cap is None:
            raise SourceError("JRA program table without venue header")
        meeting, venue, meeting_day = int(cap[1]), VENUES[cap[2]], int(cap[3])
        if venue in out:
            raise SourceError("Duplicate JRA program venue")
        rows = {}
        for tr in table.select("tbody > tr"):
            n = number(tr.select_one("th.num"))
            if n in rows:
                raise SourceError("Duplicate JRA program race")
            name = tr.select_one("td.name")
            surf = surface(txt(tr.select_one(".race_cond .type")), txt(name))
            rows[n] = None if surf is None else race_row(
                day, venue, meeting, meeting_day, n, grade(name),
                surf, distance(tr.select_one(".race_cond .dist")), start(day, tr.select_one("td.time")))
        if set(rows) != set(range(1, 13)):
            raise SourceError("JRA program missing one or more numbered races")
        out[venue] = rows
    if not set(out) <= expected or (not allow_missing and set(out) != expected):
        raise SourceError("JRA program venues do not match official calendar")
    return out


def action(node, path):
    if not node:
        return None
    m = ACTION.search(node.get("onclick", ""))
    return m[2] if m and m[1] == path else None


def read_form(fetch, path, token):
    method = getattr(fetch, "post_form", None)
    if not callable(method):
        raise SourceError("JRA public card selection requires read-only post_form support")
    return method(BASE + path, {"CNAME": token})


def card_menu(fetch):
    soup = dom(fetch(BASE + "/keiba/index.html"))
    tokens = {action(a, D) for a in soup.select("a[onclick]") if txt(a) == "出馬表"}
    tokens = {x for x in tokens if x and re.fullmatch(r"pw01dli00/[A-Fa-f0-9]{2}", x)}
    if len(tokens) != 1:
        raise SourceError("JRA official card menu token unavailable")
    soup = dom(read_form(fetch, D, tokens.pop()))
    if not any("出馬表開催選択" in txt(h) for h in soup.select("h1")):
        raise SourceError("JRA official card menu not delivered")
    out = {}
    for a in soup.select("a[onclick]"):
        token = action(a, D)
        m = CNAME_MEET.fullmatch(token or "")
        if m:
            k = m[5], m[1]
            if k in out and out[k] != token:
                raise SourceError("Conflicting JRA venue selection")
            out[k] = token
    if not out:
        raise SourceError("JRA official card menu has no dated venue selections")
    return out


def locator(href, path, identity):
    if not href:
        return None
    url = urlsplit(urljoin(BASE, href))
    if url.scheme != "https" or url.netloc != "www.jra.go.jp" or url.path != path or url.fragment:
        return None
    q = parse_qs(url.query)
    if set(q) != {"CNAME"} or len(q["CNAME"]) != 1:
        return None
    m = CNAME_RACE.fullmatch(q["CNAME"][0])
    if not m or m[1] != ("d" if path == D else "s"):
        return None
    if (m[2], int(m[3]), int(m[4]), int(m[5]), int(m[6]), m[7]) != identity:
        return None
    return url.geturl()


def row_identity(day, venue, meeting, meeting_day, n):
    return venue, day.year, meeting, meeting_day, n, key_day(day)


def meeting_rows(fetch, day, venue, token, expected, *, headcounts=None):
    m = CNAME_MEET.fullmatch(token)
    if not m or (m[1], int(m[2]), m[5]) != (venue, day.year, key_day(day)):
        raise SourceError("Unqualified JRA venue selection")
    meeting, meeting_day = int(m[3]), int(m[4])
    date_text = f"{day.year}年{day.month}月{day.day}日"
    venue_text = str(meeting) + "回" + next(v for v in VENUES if VENUES[v] == venue) + str(meeting_day) + "日"
    soup = dom(read_form(fetch, D, token))
    if not any("出馬表レース選択" in txt(h) and date_text in txt(h) and venue_text in txt(h) for h in soup.select("h1")):
        raise SourceError("Wrong JRA meeting selection response")
    out = {}
    for tr in soup.select("tr"):
        cell = tr.select_one(":scope > th.race_num[scope=row]")
        if not cell:
            continue
        n = number(cell)
        if n in out or n not in expected:
            raise SourceError("Duplicate or unknown JRA live race number")
        condition = tr.select_one("td.race_name")
        course = txt(tr.select_one("td.dist .course"))
        if "中止" in txt(condition) or "取りやめ" in txt(tr.select_one("td.change")):
            scheduled = expected[n]
            out[n] = {**scheduled, "cancelled": True} if scheduled is not None else None
            continue
        surf = surface(course, txt(condition))
        if surf is None:
            out[n] = None
            continue
        at = start(day, tr.select_one("td.time"))
        current = race_row(day, venue, meeting, meeting_day, n, grade(condition, expected[n]["grade"] if expected[n] else "ungraded"),
                           surf, distance(tr.select_one("td.dist .dist")), at)
        identity = row_identity(day, venue, meeting, meeting_day, n)
        a = (tr.select_one("td.syutsuba a[href]") or cell.select_one("a[href]"))
        card = locator(a.get("href") if a else None, D, identity)
        if card is None:
            raise SourceError("Missing exact JRA card URL within live timetable")
        current["card_url"] = card
        if headcounts is not None:
            count = re.fullmatch(r"([1-9][0-9]?)頭", txt(tr.select_one("td.dist .num")))
            if not count or not 2 <= int(count[1]) <= 30:
                raise SourceError("Official JRA field count not published")
            headcounts[n] = int(count[1])
        a = tr.select_one("td.result a[href]")
        result = locator(a.get("href") if a else None, S, identity)
        if a and not result and a.get("href") == "#":
            result_token = action(a, S)
            if result_token:
                result = locator(f"{S}?CNAME={result_token}", S, identity)
        if result:
            current["result_url"] = result
        out[n] = current
    if set(out) != set(expected):
        raise SourceError("Official JRA live meeting incomplete")
    return out


class Plan(list):
    def __init__(self, races, coverage):
        super().__init__(races)
        self.coverage = coverage


def plan(fetch, days):
    dates = sorted(set(days))
    calendars, expected, coverage = {}, {}, {}
    for day in dates:
        month = day.year, day.month
        if month not in calendars:
            calendars[month] = calendar(fetch, *month)
        venues = calendars[month].get(day.day, set())
        if venues:
            expected[day] = venues
        else:
            coverage[day.isoformat()] = "no_meeting"
    if not expected:
        return Plan([], coverage)
    tokens = card_menu(fetch)
    visible = {day for day, _ in tokens}
    planned = []
    for day, venues in sorted(expected.items()):
        todays = key_day(day)
        live_published = todays in visible
        day_tokens = {venue: tokens[(todays, venue)] for venue in venues if (todays, venue) in tokens}
        # Calendar-published planned times remain usable before declarations open.
        if live_published and (set(day_tokens) != set(venues) or
                               {venue for key, venue in tokens if key == todays} != set(venues)):
            raise SourceError("Official JRA live venue coverage differs from calendar")
        try:
            markup = fetch(program(day))
        except SourceError as exc:
            # The independent official calendar attests the meeting, not a zero.
            if not live_published and "HTTP 404" in str(exc):
                coverage[day.isoformat()] = "unpublished"
                continue
            raise
        program_rows = expected_program(markup, day, venues, allow_missing=not live_published)
        coverage[day.isoformat()] = ("published" if set(program_rows) == venues else
                                     "partial" if program_rows else "unpublished")
        for venue, races in program_rows.items():
            day_rows = meeting_rows(fetch, day, venue, day_tokens[venue], races) if venue in day_tokens else races
            planned.extend(r for r in day_rows.values() if r is not None)
    return Plan(sorted(planned, key=lambda row: (row["scheduled_start_utc"], row["race_id"])), coverage)


def race_context(race):
    start_jst = datetime.fromisoformat(race["scheduled_start_jst"]).astimezone(JST)
    day, rid = start_jst.date(), race["race_id"]
    m = re.fullmatch(r"(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})", rid)
    if not m or (int(m[1]), m[2], int(m[5])) != (day.year, race["venue_code"], race["race_number"]):
        raise SourceError("Invalid official JRA race identity")
    return day, m[2], int(m[3]), int(m[4]), int(m[5]), start_jst


def current_timetable(fetch, race, card_html=None, *, headcounts=None):
    day, venue, meeting, meeting_day, n, _ = race_context(race)
    token = None
    if card_html:
        for a in card_html.select("a[onclick]"):
            found = action(a, D)
            m = CNAME_MEET.fullmatch(found or "")
            if m and (m[1], int(m[2]), int(m[3]), int(m[4]), m[5]) == (
                venue, day.year, meeting, meeting_day, key_day(day)):
                token = found
                break
    if token is None:
        token = card_menu(fetch).get((key_day(day), venue))
    if token is None:
        return None
    all_venues = calendar(fetch, day.year, day.month).get(day.day, set())
    if venue not in all_venues:
        raise SourceError("JRA calendar no longer attests this meeting")
    expected = expected_program(fetch(program(day)), day, all_venues)[venue]
    return meeting_rows(fetch, day, venue, token, expected, headcounts=headcounts).get(n)


def verify_page(soup, race, table_selector, page_type):
    day, venue, meeting, meeting_day, n, at = race_context(race)
    venue_text = str(meeting) + "回" + next(v for v in VENUES if VENUES[v] == venue) + str(meeting_day) + "日"
    date_text = f"{day.year}年{day.month}月{day.day}日"
    titles = [txt(h) for h in soup.select("h1")]
    if not any(page_type in h and date_text in h and venue_text in h and
               re.search(fr"(?<!\d){n}レース", h) for h in titles):
        raise SourceError("JRA page identity differs from requested race")
    table = soup.select_one(table_selector)
    if not table:
        raise SourceError("Expected JRA race table not available")
    header = table.select_one("caption .race_header")
    if header is None or start(day, header.select_one(".date_line .time")) != at:
        raise SourceError("Official JRA start revision changed")
    course = txt(header.select_one(".race_title .course"))
    condition = txt(header.select_one(".race_title"))
    values = re.search(r"([0-9,]+)メートル\(([^)]+)\)", course)
    if not values or int(values[1].replace(",", "")) != race["distance"] or surface(values[2], condition) != race["surface"]:
        raise SourceError("Official JRA course revision changed")
    return table


def entity(node, pattern):
    if not node:
        return None
    for a in node.select("a"):
        m = re.search(pattern, (a.get("href") or "") + " " + (a.get("onclick") or ""))
        if m:
            return m[1]
    return None


def skipped(node):
    return bool(re.fullmatch(r"(?:取消|出走取消|競走除外|除外|競走中止|中止|失格|競走失格)", txt(node)))


def runner_rows(table, declared_count=None, *, form_day=None):
    out, seen = [], set()
    for tr in table.select(":scope > tbody > tr"):
        n = txt(tr.select_one(":scope > td.num"))
        if not re.fullmatch(r"[1-9][0-9]?", n) or int(n) in seen:
            raise SourceError("Partial or duplicate JRA card runner row")
        n = int(n)
        seen.add(n)
        horse, jockey = tr.select_one(":scope > td.horse"), tr.select_one(":scope > td.jockey")
        if horse is None or jockey is None:
            raise SourceError("Missing current JRA horse or jockey cell")
        status = horse.select_one(".odds,.status,.cancel")
        if skipped(status) or any(skipped(x) for x in horse.select(".odds *, .status *, .cancel *")):
            continue
        frame_img = tr.select_one(":scope > td.waku img[alt]")
        frame = re.match(r"枠([1-8])", clean(frame_img["alt"])) if frame_img else None
        w = re.fullmatch(r"(\d{2}(?:\.\d+)?)kg", txt(jockey.select_one("p.weight")))
        if not frame or not w:
            raise SourceError("JRA declarations not numbered or partial")
        body = horse.select_one(".result_line .horse_weight, .result_line .h_weight, .result_line .weight")
        measure = re.fullmatch(r"(\d{3})(?:kg)?(?:\(([+-]?\d+|前計不|計不|-{1,2}|初出走)\))?", txt(body))
        name_node = horse.select_one(".name_line .name")
        horse_name = " ".join(name_node.get_text(" ", strip=True).split()) if name_node else ""
        out.append({"number": n, "frame": int(frame[1]), "weight_carried": float(w[1]),
                    "horse_name": horse_name if 0 < len(horse_name) <= 100 else None,
                    "horse_weight": int(measure[1]) if measure else None,
                    "horse_weight_diff": int(measure[2]) if measure and re.fullmatch(r"[+-]?\d+", measure[2] or "") else None,
                    "horse_id": entity(horse.select_one(".name_line .name"), r"pw01dud\d{2}(\d{10})/"),
                    "jockey_id": entity(jockey.select_one("p.jockey"), r"pw04kmk\d{2}(\d{4})/"),
                    "trainer_id": entity(horse.select_one("p.trainer"), r"pw05cmk\d{2}(\d{4})/")})
        if form_day is not None:
            history = jra_past(tr, form_day, VENUES)
            if history:
                out[-1]["past_form"] = history
    if (len(out) < 2 or seen != set(range(1, max(seen, default=0) + 1)) or
            declared_count is not None and declared_count not in (len(seen), len(out))):
        raise SourceError("Incomplete JRA active or numbered runner field")
    return out


def snapshot(fetch, race, *, include_form=False, odds_sink=None, odds_diagnostics_sink=None):
    day, venue, meeting, meeting_day, n, _ = race_context(race)
    card = race.get("card_url")
    if not card:
        live = current_timetable(fetch, race)
        if not live or not live.get("card_url") or live.get("cancelled"):
            return None
        card = live["card_url"]
    if not locator(card, D, row_identity(day, venue, meeting, meeting_day, n)):
        raise SourceError("Untrusted JRA card URL")
    page = dom(fetch(card))
    table = verify_page(page, race, "#syutsuba > table", "出馬表")
    heads = {}
    live = current_timetable(fetch, race, page, headcounts=heads)
    if not live or live.get("cancelled"):
        return None
    if live.get("card_url") != card or live["scheduled_start_jst"] != race["scheduled_start_jst"]:
        raise SourceError("JRA card changed before runner snapshot")
    runners = runner_rows(table, heads[n], form_day=day if include_form else None)
    if any(not row.get("horse_name") for row in runners):
        raise SourceError("Missing horse_name in live JRA card")
    if odds_sink is not None or odds_diagnostics_sink is not None:
        observed = []
        for tr in table.select(":scope > tbody > tr"):
            number = txt(tr.select_one(":scope > td.num"))
            if number.isascii() and number.isdecimal():
                cells = tr.select(":scope > td.horse .name_line .odds")
                observed.extend((int(number), " ".join(cell.get_text(" ", strip=True).split()))
                                for cell in cells)
        values, diagnostics = inspect_active_quotes((r["number"] for r in runners), observed)
        if odds_sink is not None:
            odds_sink(values)
        if odds_diagnostics_sink is not None:
            odds_diagnostics_sink(diagnostics)
    return runners


def snapshot_live(fetch, race, *, odds_sink=None, odds_diagnostics_sink=None):
    return snapshot(fetch, race, include_form=True, odds_sink=odds_sink,
                    odds_diagnostics_sink=odds_diagnostics_sink)


# Exact JRA result labels in the race-local final payout unit, not odds.
PAPER_TYPES = {
    "win": ("win", "単勝", 1), "place": ("place", "複勝", 1),
    "quinella": ("umaren", "馬連", 2), "wide": ("wide", "ワイド", 2),
    "trio": ("trio", "3連複", 3),
}
PAPER_VOID = frozenset(("返還", "全額返還", "発売なし", "発売せず", "発売なし(返還)"))


def paper_dividends(page, seen, finish, scratches):
    """Use confirmed JRA dividends only; unknown/partial tables stay unset."""
    units = page.select(".refund_unit:not(.restoration)")
    if len(units) != 1:
        return None
    unit = units[0]
    ranked = {row["number"]: row["place"] for row in finish}
    all_payouts, void = {}, []
    for kind, (css, label, arity) in PAPER_TYPES.items():
        matches = unit.select(f"li.{css} > dl")
        if len(matches) != 1 or txt(matches[0].select_one(":scope > dt")) != label:
            return None
        body = matches[0].select_one(":scope > dd")
        if body is None:
            return None
        status=txt(body)
        if status in PAPER_VOID:
            if not finish and kind=="win" and status not in {"返還","全額返還"}:
                return None  # Never assume a no-finisher refund from an unsold WIN label.
            void.append(kind)
            all_payouts[kind] = []
            continue
        rows = body.select(":scope > .line")
        if not rows:
            return None
        payouts = {}
        for line in rows:
            ns = txt(line.select_one(":scope > .num"))
            ns = ns.replace("−", "-").replace("―", "-").replace("ー", "-")
            if not re.fullmatch(r"[1-9][0-9]?(?:-[1-9][0-9]?){%d}" % (arity - 1), ns):
                return None
            numbers = tuple(sorted(int(n) for n in ns.split("-")))
            pay_match = re.fullmatch(r"([1-9][0-9]*|[1-9][0-9]{0,2}(?:,[0-9]{3})+)円",
                                    txt(line.select_one(":scope > .yen")))
            if (not pay_match or len(set(numbers)) != arity or numbers in payouts or
                    any(n not in ranked or ranked[n] > (1 if kind == "win" else 2 if kind == "quinella" else 3)
                        for n in numbers)):
                return None
            amount = int(pay_match[1].replace(",", ""))
            if amount < 100 or amount % 10 != 0:
                return None
            payouts[numbers] = amount
        if kind == "win" and set(payouts) != {(n,) for n, place in ranked.items() if place == 1}:
            return None
        # Check minimally complete ordinary dividends; official table determines
        # the winning groups and amounts for ties and unusual field sizes.
        if len(set(ranked.values())) == len(ranked):
            ordinary = {"win": {1}, "place": {2, 3}, "quinella": {1}, "wide": {3}, "trio": {1}}
            # A race with a depleted finish can still have officially payable
            # pools. Never infer a refund: unsupported combinations must have
            # their own explicit void in the official table above.
            if len(ranked)==1:
                ordinary["place"]={1}
            elif len(ranked)==2:
                ordinary["wide"]={1}
            if len(payouts) not in ordinary[kind]:
                return None
            if kind == "place" and sorted(ranked[ns[0]] for ns in payouts) != list(range(1, len(payouts) + 1)):
                return None
        all_payouts[kind] = [{"numbers": list(ns), "amount_jpy": payouts[ns]} for ns in sorted(payouts)]
    restores = page.select(".refund_unit.restoration")
    if len(restores) > 1:
        return None
    refunds = set()
    if restores:
        body = restores[0].select_one("dl > dd")
        original = txt(body).replace("､", ",").replace("、", ",")
        if not original:
            return None
        m = re.fullmatch(
            r"(?:返還馬番(?P<horses>[1-9][0-9]?番(?:[,・]?[1-9][0-9]?番)*))?"
            r"(?:(?:返還同枠|返還枠番)[1-8]枠(?:[,・]?[1-8]枠)*)*",
            original,
        )
        if not m:
            return None
        horses = [int(n) for n in re.findall(r"([1-9][0-9]?)番", m["horses"] or "")]
        refunds = set(horses)
        if len(horses) != len(refunds) or not refunds <= seen - ranked.keys():
            return None
    if scratches != refunds:
        return None
    return {"payouts": all_payouts, "refunds": {kind: sorted(refunds) for kind in PAPER_TYPES}, "void_types": sorted(void)}


def result(fetch, race):
    day, venue, meeting, meeting_day, n, _ = race_context(race)
    ident = row_identity(day, venue, meeting, meeting_day, n)
    url = race.get("result_url")
    if not url:
        card = race.get("card_url")
        if card and not locator(card, D, ident):
            raise SourceError("Untrusted JRA card URL")
        # Read the official card's exact meeting-selection action. That selection
        # publishes a result link only when JRA has it; we never synthesize its token.
        live = current_timetable(fetch, race, dom(fetch(card)) if card else None)
        if not live or not live.get("result_url") or live.get("cancelled"):
            return None
        url = live["result_url"]
    if not locator(url, S, ident):
        raise SourceError("Untrusted JRA result URL")
    page = dom(fetch(url))
    table = verify_page(page, race, "#race_result .race_result_unit > table", "レース結果")
    if "審議中" in txt(table.select_one("caption")) or "未確定" in txt(table.select_one("caption")):
        return None
    finish, seen, scratches = [], set(), set()
    for tr in table.select(":scope > tbody > tr"):
        n, place = txt(tr.select_one(":scope > td.num")), tr.select_one(":scope > td.place")
        if not re.fullmatch(r"[1-9][0-9]?", n) or int(n) in seen:
            raise SourceError("Missing or duplicate JRA result identity")
        seen.add(int(n))
        if skipped(place):
            if txt(place) in ("取消", "出走取消", "競走除外", "除外"):
                scratches.add(int(n))
            continue
        m = re.fullmatch(r"([1-9][0-9]?)(?:\(同着\)|同着)?", txt(place))
        if not m:
            raise SourceError("Unrecognized or provisional JRA finish")
        finish.append({"number": int(n), "place": int(m[1])})
    if not seen or set(seen) != set(range(1, max(seen, default=0) + 1)):
        raise SourceError("Partial JRA results")
    ordered = sorted(x["place"] for x in finish)
    if any(p != i and (i == 1 or p != ordered[i-2]) for i, p in enumerate(ordered, 1)):
        raise SourceError("Non-contiguous or unconfirmed JRA result places")
    dividends=paper_dividends(page,seen,finish,scratches)
    if not finish:
        from .paper import all_pools_void
        if not all_pools_void(dividends):
            return None  # Keep incomplete or provisional tables pending.
    if len(finish)==1 and (dividends is None or not dividends["payouts"]["win"]
                           or not {"quinella","wide","trio"}<=set(dividends["void_types"])):
        return None  # Do not learn or settle a lone finish from incomplete evidence.
    return {"finish":finish,"paper":dividends}
