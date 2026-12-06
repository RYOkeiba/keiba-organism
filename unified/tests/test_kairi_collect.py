from pathlib import Path
import tempfile
import unittest
from unified import core as c, kairi_collect as s
from unified.source import SourceError


ARTICLE="https://www.jra.go.jp/news/202612/120302.html"
NOTICE="https://www.jra.go.jp/news/202612/120401.html"
AT=c.stamp("2026-12-06T01:00:00+00:00")
TITLE="有馬記念ファン投票 第2回中間発表"
PAGE=f"""<h2>{TITLE}</h2><table><tr><th>順位</th><th>馬名</th><th>得票数</th></tr>
<tr><th scope=row>1</th><td>テスト競走馬</td><td>449,116</td></tr></table>"""
INDEX=f'''<title>2026年12月のニュース JRA</title><h1>2026年12月</h1><a href="{ARTICLE}">レース関連 {TITLE}</a>
<a href="https://outside.example/news/202612/120302.html">{TITLE}</a>
<a href="{NOTICE}">競走馬の引退式</a><a href="/news/202613/130302.html">{TITLE}</a>'''


class CollectionTests(unittest.TestCase):
    def test_included_sources_and_strict_time(self):
        self.assertEqual(dict(s.links(INDEX.replace(ARTICLE,"120302.html"),AT,"https://www.jra.go.jp/news/202612/")),{ARTICLE:"official_fan_vote",NOTICE:"retirement_notice_review"})
        r=s.observation(ARTICLE,"official_fan_vote",PAGE,AT)
        self.assertEqual(r["observed_html_rows"][0]["votes"],449116)
        self.assertFalse(s.eligible_before(r,AT))
        self.assertTrue(s.eligible_before(r,c.stamp("2026-12-06T01:00:01+00:00")))
        self.assertFalse(s.eligible_before(r,c.stamp("2026-12-04T02:00:00+00:00")))
        notice=s.observation(NOTICE,"retirement_notice_review","<h1>競走馬の引退式</h1>",AT)
        self.assertFalse(notice["feature_eligible"])
        self.assertFalse(s.eligible_before(notice,c.stamp("2026-12-07T01:00:00Z")))
        with self.assertRaises(SourceError):
            s.observation(ARTICLE,"official_fan_vote","<h1>Access denied</h1>",AT)

    def test_signed_collection_is_idempotent_and_denial_is_not_empty_success(self):
        def fetch(url):
            if url.endswith("/"):
                if "/202612/" in url:
                    return INDEX
                return "<h1>ニュース</h1>"
            return PAGE if url==ARTICLE else "<h1>競走馬の引退式</h1>"
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)
            s.collect(root,fetch,now=lambda:AT)
            before=(root/s.OBS).read_bytes()
            self.assertEqual(len(c.read_rows(root/s.OBS)),2)
            s.collect(root,fetch,now=lambda:AT)
            self.assertEqual((root/s.OBS).read_bytes(),before)
            def denied(url):
                raise SourceError("www.jra.go.jp HTTP 403")
            s.collect(root,denied,now=lambda:AT)
            report=c.verify(c.read_json(root/s.REPORT))
            self.assertEqual(report["collection"]["status"],"partial")
            self.assertEqual(report["collection"]["added"],0)
            self.assertNotIn("races",report["attention"])
            self.assertNotIn("verified_jockey_topics",report["attention"])
            self.assertEqual(report["attention"]["counts"]["unrated"],0)
            self.assertEqual((root/s.OBS).read_bytes(),before)


    def test_jockey_event_is_detected_without_an_odds_feed(self):
        notice="テスト騎手の騎乗再開について"
        html=f'<title>JRAニュース</title><a href="{NOTICE}">{notice}</a>'
        self.assertEqual(s.links(html,AT),[(NOTICE,"jockey_event_review")])
        row=s.observation(NOTICE,"jockey_event_review",f"<h1>{notice}</h1>",AT)
        self.assertFalse(row["feature_eligible"])
        self.assertFalse(s.eligible_before(row,AT+c.dt.timedelta(hours=1)))
        self.assertIsNone(s.kind("テスト騎手のコラム"))
