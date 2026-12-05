import datetime as dt
import json
import unittest

from unified import jra
from unified.source import SourceError


DAY = dt.date(2026, 12, 5)
D0 = "pw01dli00/F3"
MEET = "pw01drl00062026050120261205/CF"


def card_url(n):
    return f"{jra.D}?CNAME=pw01dde010620260501{n:02}20261205/1A"


def result_url(n):
    return f"{jra.S}?CNAME=pw01sde010620260501{n:02}20261205/2A"


def programs():
    header = '<h1>2026年12月5日（土曜） 競馬番組</h1><div id="program_list">'
    rows = ""
    for n in range(1, 13):
        race_class = "障害3歳以上オープン" if n == 2 else "未勝利"
        rows += (f'<tr><th class="num">{n}レース</th><td class="name"><p>{race_class}</p>'
                 '<p class="race_cond"><span class="dist">1,600</span><span class="type">（芝）</span></p>'
                 '<td class="time">10時10分</td></tr>')
    return header + '<table><caption>5回中山1日</caption><tbody>' + rows + "</tbody></table></div>"


def live_program(omit=0, published=False):
    rows = ""
    for n in range(1, 13):
        if n == omit:
            continue
        race_class = "障害3歳以上オープン" if n == 2 else "未勝利"
        result = f'<a href="{result_url(n)}">レース結果</a>' if published else '未確定'
        rows += (f'<tr><th scope="row" class="race_num"><a href="{card_url(n)}"><img alt="{n}レース"></a></th>'
                 '<td class="time">10時11分</td>'
                 f'<td class="race_name">{race_class}</td><td class="dist"><span class="course">芝</span>'
                 '<span class="dist">1,600<span>m</span></span><span class="num">2頭</span></td>'
                 f'<td class="syutsuba"><a href="{card_url(n)}">出馬表</a></td><td class="result">{result}</td></tr>')
    return ('<h1>出馬表 レース選択 2026年12月5日（土曜） 5回中山1日</h1>'
            '<table><tbody>' + rows + '</tbody></table>')


def cap():
    return ('<caption><div class="race_header"><div class="date_line"><div class="time">発走時刻：10時11分</div></div>'
            '<div class="race_title"><div class="course">コース：1,600メートル（芝・右）</div></div></div></caption>')


def card_body():
    racerows = ''.join(f'''
<tr><td class="waku"><img alt="枠{n}"></td><td class="num">{n}</td>
<td class="horse"><div class="name_line"><div class="name"><a href="/JRADB/accessU.html?CNAME=pw01dud00202312345{n}/AB">馬</a></div>
<div class="odds">99.0</div></div><div class="result_line"><div class="weight">491kg(+3)</div></div>
<p class="trainer"><a onclick="return doAction('/JRADB/accessC.html','pw05cmk001180/13');">調教師</a></p></td>
<td class="jockey"><p class="weight">55.0kg</p><p class="jockey"><a onclick="return doAction('/JRADB/accessK.html','pw04kmk001115/9F');">騎手</a></p></td>
<td class="past"><p class="h_weight">390kg</p></td></tr>''' for n in (1, 2))
    return ('<h1>出馬表2026年12月5日（土曜）5回中山1日 1レース</h1>'
            f'<a onclick="return doAction(\'{jra.D}\',\'{MEET}\');">レース選択へ戻る</a>'
            '<div id="syutsuba"><table>' + cap() + '<tbody>' + racerows + '</tbody></table></div>')


def final_body():
    return ('<h1>レース結果2026年12月5日（土曜）5回中山1日 1レース</h1>'
            '<div id="race_result"><div class="race_result_unit"><table>' + cap() +
            '<tbody><tr><td class="place">1</td><td class="num">2</td></tr>'
            '<tr><td class="place">2</td><td class="num">1</td></tr></tbody></table></div></div>')


class Fetch:
    def __init__(self, *, published=False, late=False, missing_timetable=False, partial=False):
        self.published = published
        self.late = late
        self.missing_timetable = missing_timetable
        self.partial = partial

    def __call__(self, url):
        if "/json/202612.json" in url:
            return json.dumps([{"month":"12","data":[{"date":"5","info":[{"race":[{"name":"5回中山"}]}]}]}])
        if url.endswith("/1205.html"):
            if self.missing_timetable:
                raise SourceError("www.jra.go.jp HTTP 404")
            return programs()
        if url.endswith("/keiba/index.html"):
            return f'<a onclick="doAction(\'{jra.D}\',\'{D0}\');">出馬表</a>'
        if url.endswith(card_url(1)):
            return card_body()
        if url.endswith(result_url(1)):
            return final_body()
        raise AssertionError(url)

    def post_form(self, url, params):
        assert url == jra.BASE + jra.D
        if params == {"CNAME": D0}:
            normal = f'<a onclick="return doAction(\'{jra.D}\',\'{MEET}\');">5回中山1日</a>'
            future = normal.replace("20261205/CF", "20261212/AE")
            return "<h1>出馬表 開催選択</h1>" + (future if self.late else normal)
        if params == {"CNAME": MEET}:
            return live_program(omit=12 if self.partial else 0, published=self.published)
        raise AssertionError(params)


class TestJra(unittest.TestCase):
    def test_plan_flat_and_actual_revision(self):
        r = jra.plan(Fetch(), [DAY, DAY + dt.timedelta(days=2)])
        self.assertEqual(len(r), 11)
        self.assertEqual(r.coverage, {"2026-12-05":"published", "2026-12-07":"no_meeting"})
        self.assertNotIn(2, {x["race_number"] for x in r})
        self.assertEqual(r[0]["scheduled_start_jst"], "2026-12-05T10:11:00+09:00")
        self.assertEqual(r[0]["scheduled_start_utc"], "2026-12-05T01:11:00Z")
        self.assertTrue(r[0]["card_url"].startswith(jra.BASE + jra.D))

    def test_future_unpublished_does_not_become_zero(self):
        r = jra.plan(Fetch(late=True, missing_timetable=True), [DAY])
        self.assertFalse(r)
        self.assertEqual(r.coverage, {"2026-12-05":"unpublished"})
        with self.assertRaises(SourceError):
            jra.plan(Fetch(missing_timetable=True), [DAY])

    def test_partial_visible_meeting_fails(self):
        with self.assertRaisesRegex(SourceError, "live meeting incomplete"):
            jra.plan(Fetch(partial=True), [DAY])

    def test_capture_feature_allowlist(self):
        f = Fetch()
        first = jra.plan(f, [DAY])[0]
        rows = jra.snapshot(f, first)
        self.assertEqual(rows[0], {"number":1,"frame":1,"weight_carried":55.0,
                                   "horse_weight":491,"horse_weight_diff":3,
                                   "horse_name":"馬","horse_id":"2023123451","jockey_id":"1115","trainer_id":"1180"})
        self.assertNotIn("odds", rows[0])
        with self.assertRaisesRegex(SourceError, "revision"):
            jra.snapshot(f, {**first, "scheduled_start_jst":"2026-12-05T10:10:00+09:00"})

    def test_truncated_but_contiguous_card_is_rejected(self):
        f = Fetch()
        first = jra.plan(f, [DAY])[0]

        class Incomplete(Fetch):
            def post_form(self, url, params):
                page = super().post_form(url, params)
                return page.replace('class="num">2頭', 'class="num">3頭')

        with self.assertRaisesRegex(SourceError, "Incomplete JRA active or numbered"):
            jra.snapshot(Incomplete(), first)

    def test_result_follows_published_link_only(self):
        first = jra.plan(Fetch(), [DAY])[0]
        self.assertIsNone(jra.result(Fetch(), first))
        self.assertEqual(jra.result(Fetch(published=True), first),
                         {"finish":[{"number":2,"place":1},{"number":1,"place":2}],"paper":None})
        with self.assertRaisesRegex(SourceError, "Untrusted"):
            jra.result(Fetch(published=True), {**first,"result_url":"https://invalid.test/a"})


if __name__ == "__main__":
    unittest.main()
