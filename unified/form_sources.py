"""Project explicitly dated prior results from official pre-race cards only.

No current-race rows, career aggregates, odds, times or sectionals are read.
Prior results must strictly predate the card's local race day. Ambiguous
same-date rows are removed instead of guessed. This module makes no requests.
"""
from collections import Counter
from datetime import date
import re
import unicodedata


def _compact(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value or ""))


def _date(year, month, day, before):
    try:
        value = date(int(year), int(month), int(day))
    except ValueError:
        return None
    return value if value < before else None


def _project(day, place, distance, surface, venue):
    return {
        "date": day.isoformat(),
        "place": place if place and 1 <= place <= 30 else None,
        "distance": distance if distance and 400 <= distance <= 6000 else None,
        "surface": surface,
        "venue_code": venue,
    }


def _unique(rows):
    dates = Counter(x["date"] for x in rows)
    return sorted((x for x in rows if dates[x["date"]] == 1),
                  key=lambda x: x["date"], reverse=True)[:8]


def jra_past(tr, before, venues):
    def txt(cell, sel):
        node = cell.select_one(sel)
        return _compact(node.get_text(" ", strip=True) if node else "")

    rows = []
    for cell in tr.select(":scope > td.past"):
        parsed = re.fullmatch(r"(\d{4})年(\d{1,2})月(\d{1,2})日", txt(cell, ".date_line .date"))
        if parsed is None or not (day := _date(*parsed.groups(), before)):
            continue
        place = re.fullmatch(r"(\d{1,2})着", txt(cell, ".place_line .place"))
        dist = re.fullmatch(r"([\d,]{3,5})(芝|ダート|ダ)", txt(cell, ".info_line2 .dist"))
        if not place or not dist:
            continue
        rows.append(_project(day, int(place[1]), int(dist[1].replace(",", "")),
                             "turf" if dist[2] == "芝" else "dirt", venues.get(txt(cell, ".date_line .rc"))))
    return _unique(rows)


def nar_past(row, before, venues):
    rows = []
    for box in row.find("div", "raceInfo"):
        ranks = list(box.find("span", "pastRank"))
        if len(ranks) != 1:
            continue
        rank = _compact(ranks[0].text())
        # The official card renders these exact two lines, not a live outcome.
        m = re.fullmatch(re.escape(rank) + r"(\d{2})\.(\d{1,2})\.(\d{1,2})(?:良|稍重|重|不良)\d{1,2}頭"
                         r"([^\d芝ダ左右]+)(芝|ダート|ダ)?[左右]([\d,]+)\d{1,2}番", _compact(box.text()))
        if not m or not re.fullmatch(r"\d{1,2}", rank):
            continue
        # Require the course / distance and horse-number separator from the
        # actual markup, rather than an ambiguous concatenated digit split.
        spacing = " ".join(unicodedata.normalize("NFKC", box.text()).split())
        course = re.search(r"([^0-9 ]+)\s+(芝|ダート|ダ)?[左右]([\d,]+)\s+\d{1,2}番$", spacing)
        if not course:
            continue
        year = before.year - before.year % 100 + int(m[1])
        if year > before.year:
            year -= 100
        if year < before.year - 20 or not (day := _date(year, m[2], m[3], before)):
            continue
        name = course[1]
        surface = "turf" if course[2] == "芝" else "dirt" if course[2] or name in venues else None
        rows.append(_project(day, int(rank), int(course[3].replace(",", "")), surface, venues.get(name)))
    return _unique(rows)
