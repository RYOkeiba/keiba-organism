import tempfile
import unittest
from pathlib import Path

from unified import core as c, kairi_attention as k, pre_race_win_odds as odds

START="2026-12-06T02:15:00+00:00"
AT=c.stamp("2026-12-06T02:00:00+00:00")
RACE={"domain":"jra","race_id":"sample","scheduled_start_utc":START,"surface":"dirt"}
RUNNERS=[{"number":n,"horse_id":str(n),"horse_name":"馬"+str(n)} for n in (1,2,3)]


class AttentionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        c.write_json(self.root/c.PLAN,c.signed({"races":[RACE,{**RACE,"domain":"nar"},
                      {**RACE,"race_id":"scratched","cancelled":True}]}))
        self.snap=c.signed({**RACE,"runners":RUNNERS,"pre_race_valid":True,"captured_utc":c.iso(AT)})
        self.receipt=odds.pre_start_record({**RACE,"pre_race_snapshot_window":[
            "2026-12-06T01:40:00+00:00","2026-12-06T02:10:00+00:00"]}, self.snap, AT,
            {"1":"8.0","2":"4.0","3":"2.0"})
        self.form=c.signed({**RACE,"snapshot_sha256":self.snap["sha256"],"captured_utc":c.iso(AT),
                            "vectors":{"logistic":{"1":.5,"2":.3,"3":.2}}})
        self.state={"snapshots":[self.snap],"pre_race_win_odds":[],"learning_forecasts":[]}

    def view(self, articles=(), at=AT):
        return k.evaluate(self.root,self.state,articles,at)

    def test_no_evidence_is_not_thirty_and_local_or_cancelled_is_excluded(self):
        a=self.view()
        self.assertEqual(len(a["races"]),1)
        self.assertIsNone(a["races"][0]["tier"])
        self.assertFalse(a["races"][0]["publishable"])
        self.assertEqual(self.view(at=c.stamp(START))["races"],[])

    def test_verified_topic_link_and_exact_horse_id(self):
        obs=c.signed({"domain":"jra","captured_utc":"2026-12-06T01:59:00+00:00",
          "url":"https://www.jra.go.jp/news/202612/120302.html","kind":"official_fan_vote",
          "feature_eligible":True,"observed_html_rows":[{"horse_name":"馬1","votes":80}]})
        link=c.signed({**{key:RACE[key] for key in ("domain","race_id","scheduled_start_utc")},
            "captured_utc":c.iso(AT),"snapshot_sha256":self.snap["sha256"],"horse_id":"1",
            "observation_sha256":obs["sha256"]})
        self.assertIsNone(self.view([obs])["races"][0]["tier"])
        c.append_rows(self.root/k.TOPICS,[link])
        self.assertEqual(self.view([obs])["races"][0]["tier"],30)
        with self.assertRaises(ValueError):
            self.view([obs],at=AT-c.dt.timedelta(seconds=1))

    def test_matched_rank_gap_yields_50_but_never_publishes(self):
        self.state.update(pre_race_win_odds=[self.receipt],learning_forecasts=[self.form])
        a=self.view()["races"][0]
        self.assertEqual(a["tier"],50)
        self.assertEqual(a["market_comparison"]["market_rank"],3)
        self.assertEqual(a["reasons"][0]["code"],"confirmed_rank_gap")
        self.assertEqual({b["code"] for b in a["blocked"]} & {"repeat_validation_pending","forward_validation_pending"},
                         {"repeat_validation_pending","forward_validation_pending"})
        self.assertFalse(a["publishable"])

    def test_uniform_and_wrong_time_never_score_fifty(self):
        base={key:value for key,value in self.form.items() if key!="sha256"}
        self.state["pre_race_win_odds"]=[self.receipt]
        self.state["learning_forecasts"]=[c.signed({**base,"vectors":{"logistic":dict.fromkeys("123",1/3)}})]
        self.assertIsNone(self.view()["races"][0]["tier"])
        self.state["learning_forecasts"]=[c.signed({**base,"captured_utc":"2026-12-06T02:02:00+00:00"})]
        result=self.view(at=AT+c.dt.timedelta(minutes=2))["races"][0]
        self.assertIn("comparison_window_missed",{b["code"] for b in result["blocked"]})
        self.assertIsNone(result["tier"])

    def test_partial_quote_fails_closed(self):
        self.state["pre_race_win_odds"]=[c.signed({**{k:v for k,v in self.receipt.items() if k!="sha256"},
                                                  "win_odds":{"1":"8.0","2":"4.0"}})]
        with self.assertRaises(ValueError):
            self.view()
