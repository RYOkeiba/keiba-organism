import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unified import core as c, kairi_evolve as e


class EvolutionTests(unittest.TestCase):
    def test_event_and_timestamp_control_and_unknown_horse(self):
        snap={"domain":"jra","race_id":"exact","scheduled_start_utc":"2026-12-27T06:40:00Z",
              "runners":[{"number":1,"horse_name":"テスト馬"},{"number":2,"horse_name":"対象外"}]}
        card={"day":dt.date(2026,12,27),"cutoff":c.stamp("2026-12-27T06:05:00Z")}
        key=c.race_version(snap)
        binding={"event":"有馬記念","captured_utc":"2026-12-26T06:05:00Z"}
        vote={"event":"有馬記念","kind":"official_fan_vote","domain":"jra",
              "feature_eligible":True,"declared_day_jst":"2026-12-10",
              "observed_html_rows":[{"horse_name":"テスト馬","votes":400}]}
        before=c.signed({**vote,"captured_utc":"2026-12-26T07:00:00Z"})
        after=c.signed({**vote,"captured_utc":"2026-12-27T06:05:00Z",
                        "observed_html_rows":[{"horse_name":"対象外","votes":999}]})
        self.assertIsNone(e.join_vote(card,snap,{},[before]))
        self.assertIsNone(e.join_vote(card,snap,{key:binding},[after]))
        joined=e.join_vote(card,snap,{key:binding},[before,after])
        self.assertGreater(joined[1],0)
        self.assertIsNone(joined[2])
        with TemporaryDirectory() as tmp:
            info=e.evaluate(Path(tmp),{},{"signed_quote_races":0},[before],card["cutoff"])
            self.assertEqual(info["stage"],"waiting_for_market")
            self.assertIsNone(info["metrics"])
            self.assertFalse(info["research_adoption"])
