from datetime import timedelta
import unittest
from unified import core as c, kairi_jockey_topics as t


class JockeyTopicsTests(unittest.TestCase):
    def setUp(self):
        self.now=c.stamp("2026-12-06T03:30:00Z")
        self.start=c.iso(self.now+timedelta(minutes=30))
        self.race={"domain":"jra","venue_code":"06","race_number":7,
                   "race_id":"202606050207","scheduled_start_utc":self.start,"surface":"turf"}
        self.url=next(iter(t.REVIEWED))
        self.notice=c.signed({"domain":"jra","url":self.url,
                              "kind":"jockey_event_review","title":t.REVIEWED[self.url]["title"],
                              "captured_utc":c.iso(self.now-timedelta(minutes=5))})
        self.card=c.signed({**self.race,"pre_race_valid":True,"captured_utc":c.iso(self.now-timedelta(minutes=3)),
                            "runners":[{"number":1,"horse_name":"アスクデッドヒート","jockey_id":"5366"}]})

    def run_match(self, race=None, card=None, notice=None, now=None):
        race=race or self.race
        return t.verified_topics([race],{c.race_version(race):card or self.card},
                                 [notice or self.notice],now or self.now)

    @staticmethod
    def change(record, **changes):
        return c.signed({**{k:v for k,v in record.items() if k!="sha256"}, **changes})

    def test_exact_id_matches_without_market_or_features(self):
        topic,=self.run_match()
        self.assertEqual((topic["race_number"],topic["horse_number"],topic["source_sha256"]),
                         (7,1,self.notice["sha256"]))
        self.assertNotIn("tier",topic)
        self.assertNotIn("win_odds",topic)

    def test_rejects_past_cancelled_ambiguous_or_future_evidence(self):
        self.assertEqual(self.run_match(now=c.stamp(self.start)),[])
        self.assertEqual(self.run_match(race={**self.race,"cancelled":True}),[])
        r=[*self.card["runners"],{"number":2,"horse_name":"別の馬","jockey_id":"5366"}]
        self.assertEqual(self.run_match(card=self.change(self.card,runners=r)),[])
        self.assertEqual(self.run_match(notice=self.change(self.notice,captured_utc=self.start)),[])
        self.assertEqual(self.run_match(notice=self.change(self.notice,title="別のニュース")),[])
        far=self.now+timedelta(days=7)
        self.assertEqual(self.run_match(race={**self.race,"scheduled_start_utc":c.iso(far+timedelta(minutes=20))},now=far),[])
