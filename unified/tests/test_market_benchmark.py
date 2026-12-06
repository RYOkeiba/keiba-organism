import unittest

from unified import core as c
from unified import market_benchmark as m
from unified import pre_race_win_odds as q


class MarketTests(unittest.TestCase):
    def test_signed_odds_ranking_and_paired_scores_only(self):
        task = {
            "domain":"jra","race_id":"x","scheduled_start_utc":"2026-12-06T01:00:00+00:00",
            "pre_race_snapshot_window":["2026-12-06T00:25:00+00:00","2026-12-06T00:55:00+00:00"]}
        version_fields = {k:task[k] for k in ("domain","race_id","scheduled_start_utc")}
        snap = c.signed(version_fields | {"captured_utc":"2026-12-06T00:35:00+00:00","pre_race_valid":True,
                     "runners":[{"number":n,"frame":n,"horse_name":str(n)} for n in (1,2,3)]})
        odds = q.pre_start_record(task,snap,c.stamp(snap["captured_utc"]),{"1":"4.0","2":"2.0","3":"2.0"})
        v = c.race_version(snap)
        f = version_fields | {"snapshot_sha256":snap["sha256"],"captured_utc":snap["captured_utc"],
                  "model_role":"shadow","model_id":"v4","strategy_id":m.STRATEGY,
                  "probabilities":{"1":.6,"2":.2,"3":.2}}
        result = {"captured_utc":"2026-12-06T01:04:00+00:00",
                   "finish":[{"number":1,"place":1},{"number":2,"place":2},{"number":3,"place":3}]}
        def get(outcome=result, forecast=f, receipts=(odds,)):
            return m.report({"pre_race_win_odds":receipts,"paper_tickets":[forecast]},
                            {v},{v:snap},{v:outcome})
        ranks, comp = get()
        self.assertEqual([(x["number"],x["rank"]) for x in ranks[v]["runners"]],[(2,1),(3,1),(1,3)])
        self.assertAlmostEqual(sum(x["probability"] for x in ranks[v]["runners"]),1)
        cohort, = comp["groups"]
        self.assertEqual((cohort["paired_races"],cohort["race_days"]),(1,1))
        self.assertLess(cohort["metrics"]["log_loss"]["delta"],0)
        self.assertLess(cohort["metrics"]["brier"]["delta"],0)
        self.assertEqual(get(result | {"finish":result["finish"][:-1]})[1]["groups"],[])
        self.assertEqual(get(forecast=f | {"captured_utc":task["scheduled_start_utc"]})[1]["groups"],[])
        self.assertEqual(get(receipts=())[1],{"model_id":m.MODEL,"races":0,"groups":[]})
        with self.assertRaises(ValueError):
            get(receipts=(odds | {"win_odds":{"1":"100.0","2":"1.1","3":"1.1"}},))
