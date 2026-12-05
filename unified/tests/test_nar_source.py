from datetime import date
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
import unittest

from unified import nar

DAY=date(2026,12,5)
BASE="https://www.keiba.go.jp/KeibaWeb/TodayRaceInfo"
DATE="k_raceDate=2026%2F12%2F05"


def url(name,venue,number=None):
    return f"{BASE}/{name}?{DATE}&amp;k_babaCode={venue}"+(f"&amp;k_raceNo={number}" if number else "")


def meeting(numbers=(1,2),cancelled=None):
    items=[]
    for n in numbers:
        label="競走取止" if n==cancelled else ""
        card="" if label else f'<a href="{url("DebaTable",31,n)}">Ｃ３</a>'
        items.append(f'<tr class="data"><td>{n}R</td><td>1{n}:00</td><td>{label}</td><td>準重賞</td>'
                     f'<td>{card}</td><td>右1,400m</td><td>晴</td><td>良</td><td>3</td></tr>')
    return '<section class="raceTable"><table><tr><th>2026年12月5日（土） 高知競馬 当日メニュー</th></tr>'+ "".join(items)+"</table></section>"


def index(numbers=(1,2)):
    buttons="".join(f'<button onclick="location.href=\'{url("DebaTable",31,n)}\'">1{n}:00</button>' for n in numbers)
    return f'<a href="{url("RaceList",31)}">高知</a><a href="{url("RaceList",3)}">帯広ば</a>{buttons}'


def runner(number,frame,weight,body):
    frame_html=f'<td class="courseNum">{frame}</td>' if frame else ""
    body_html=f'<td class="odds_weight">{body}</td>' if body else ""
    return (f'<tr class="tBorder">{frame_html}<td class="horseNum">{number}</td>'
            f'<td><a class="horseName" href="../DataRoom/HorseMarkInfo?k_lineageLoginCode=31{number}">horse{number}</a></td>'
            f'<td><a href="../DataRoom/RiderMark?k_riderLicenseNo=51{number}">rider</a></td>'
            '<td class="odds_weight">10.2 (1人気)</td>'
            '<td><table><tr><td>1.5 失格 歴史成績</td></tr></table></td></tr>'
            f'<tr><td>☆ {weight:.1f}　1-2-1-5</td></tr><tr><td><a href="../DataRoom/TrainerMark?k_trainerLicenseNo=61{number}">trainer</a></td>'
            f'{body_html}</tr>')


def dispatch(contents):
    def fetch(link):
        path=urlsplit(link)
        query=parse_qs(path.query)
        assert query["k_raceDate"]==["2026/12/05"]
        return contents[path.path.rsplit("/",1)[-1]]
    return fetch


class NarSourceTests(unittest.TestCase):
    def setUp(self):
        self.card="<h4>2026年12月5日（土） 高　知　第1競走 11:00発走</h4><table><tbody>"+runner(1,1,56,"490 (+2)")+runner(2,None,54,"")+"</tbody></table>"
        self.outcome=('''<h4>2026年12月5日（土） 高　知　第1競走　競走成績</h4><section class="gradeTable"><table><tbody>
            <tr><th>着順</th><th>枠</th><th>馬番</th><th>馬名</th></tr>
            <tr><td>1</td><td>1</td><td>2</td><td>horse2</td><td>0.1</td></tr>
            <tr><td>2</td><td>1</td><td>1</td><td>horse1</td><td>5.6</td></tr>
            <tr><td>取消</td><td>2</td><td>3</td><td>horse3</td></tr>
            </tbody></table></section><h4>払戻金</h4>''')
        self.fetch=dispatch({"TodayRaceInfoTop":index(),"RaceList":meeting(cancelled=2),"DebaTable":self.card,"RaceMarkTable":self.outcome})
        self.rows=nar.plan(self.fetch,[DAY])

    def test_program_scope_clock_schema_and_cancellation(self):
        self.assertEqual([r["race_number"] for r in self.rows],[1,2])
        self.assertEqual(self.rows[0]["scheduled_start_utc"],"2026-12-05T02:00:00+00:00")
        self.assertEqual(self.rows[0]["venue_code"],"31")
        self.assertEqual(self.rows[0]["surface"],"dirt")
        self.assertEqual(self.rows[0]["grade"],"準重賞")
        self.assertEqual(self.rows[1]["status"],"cancelled")
        self.assertIsNone(nar.snapshot(lambda _:self.fail("cancelled race fetched"),self.rows[1]))

    def test_missing_last_race_unknown_index_and_http_failure_fail_closed(self):
        with self.assertRaisesRegex(ValueError,"contiguous"):
            nar.plan(dispatch({"TodayRaceInfoTop":index(),"RaceList":meeting((1,))}),[DAY])
        with self.assertRaisesRegex(ValueError,"venue links"):
            nar.plan(dispatch({"TodayRaceInfoTop":"<h1>error placeholder</h1>"}),[DAY])
        def limited(url):
            raise HTTPError(url,429,"fixture",None,None)
        with self.assertRaises(HTTPError):
            nar.plan(limited,[DAY])

    def test_future_unpublished_partial_and_explicit_no_flat(self):
        from datetime import timedelta
        previous=DAY-timedelta(days=1)
        cases=[
            ({"TodayRaceInfoTop":'<title>本日のレース情報</title>'}, "unpublished", 0),
            ({"TodayRaceInfoTop":index(),"RaceList":meeting((1,))}, "partial", 1),
            ({"TodayRaceInfoTop":f'<a href="{url("RaceList",3)}">帯広ば</a>'}, "no_meeting", 0),
            ({"TodayRaceInfoTop":index(),"RaceList":meeting()}, "published", 2),
        ]
        for fixture,state,count in cases:
            with self.subTest(state=state):
                result=nar.plan(dispatch(fixture),[DAY],today=previous)
                self.assertEqual(result.coverage,{str(DAY):state})
                self.assertEqual(len(result),count)

    def test_snapshot_whitelist_frame_rowspan_and_declared_input(self):
        actual=nar.snapshot(self.fetch,self.rows[0])
        self.assertEqual(actual[0],{"number":1,"frame":1,"weight_carried":56.0,"horse_weight":490,
            "horse_weight_diff":2,"horse_id":"311","jockey_id":"511","trainer_id":"611"})
        self.assertEqual(actual[1]["frame"],1)
        self.assertIsNone(actual[1]["horse_weight"])
        with self.assertRaisesRegex(ValueError,"official start time changed"):
            nar.snapshot(lambda _:self.card.replace("11:00発走","11:05発走"),self.rows[0])
        with self.assertRaisesRegex(ValueError,"unlabeled"):
            nar.snapshot(lambda _:self.card.replace('class="horseNum">2','class="horseNum">?'),self.rows[0])

    def test_result_only_confirmed_labels_and_explicit_pending(self):
        self.assertEqual(nar.result(self.fetch,self.rows[0]),{"finish":[{"number":1,"place":2},{"number":2,"place":1}]})
        with self.assertRaisesRegex(ValueError,"finalization not established"):
            nar.result(lambda _:self.outcome.replace("<h4>払戻金</h4>",""),self.rows[0])
        pending="<h4>2026年12月5日（土） 高知第1競走</h4><p>競走成績は未発表</p>"
        self.assertIsNone(nar.result(lambda _:pending,self.rows[0]))
        contested=self.outcome.replace("<td>2</td><td>1</td><td>1</td>","<td>1同着</td><td>1</td><td>1</td>")
        self.assertEqual(nar.result(lambda _:contested,self.rows[0])["finish"],[{"number":1,"place":1},{"number":2,"place":1}])
