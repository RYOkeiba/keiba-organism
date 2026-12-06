import unittest
from unified import core as c, kairi
from unified import pre_race_win_odds as q


class KairiTests(unittest.TestCase):
    def test_only_verified_jra_quotes_with_complete_official_result_are_eligible(self):
        tasks, receipts, results = [], [], []
        for domain in ("jra", "nar"):
            base = {"domain":domain,"race_id":"sample","scheduled_start_utc":"2026-12-06T04:00:00Z"}
            task = base | {"pre_race_snapshot_window":["2026-12-06T03:25:00Z","2026-12-06T03:55:00Z"]}
            snap = c.signed(base | {"runners":[{"number":1},{"number":2}],
                     "pre_race_valid":True,"captured_utc":"2026-12-06T03:40:00Z"})
            tasks.append(snap)
            receipts.append(q.pre_start_record(task,snap,c.stamp(snap["captured_utc"]),{"1":"2.0","2":"3.0"}))
            results.append(base | {"captured_utc":"2026-12-06T04:40:00Z","finish":[{"number":1,"place":1},{"number":2,"place":2}]})
        state={"snapshots":tasks, "results":results, q.PARTITION:receipts}
        report=kairi.intake(state)
        self.assertEqual((report["domain"],report["signed_quote_races"],report["paired_races"]),("jra",1,1))
        self.assertFalse(report["production_promotion"])
        self.assertEqual(kairi.intake(state | {q.PARTITION:receipts[1:]})["status"],"waiting_for_verified_pre_race_odds")
        self.assertEqual(kairi.intake(state | {"results":results[1:]})["paired_races"],0)
