import math
import unittest

from unified import calibration_probe as p, core as c


class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.now = c.stamp("2026-12-07T02:00:00+00:00")
        race = {"domain": "nar", "race_id": "sample", "scheduled_start_utc": "2026-12-06T05:00:00Z"}
        self.snapshot = {**race, "sha256": "a", "pre_race_valid": True,
                         "captured_utc": "2026-12-06T04:40:00Z",
                         "runners": [{"number": i} for i in (1, 2, 3)]}
        self.ticket = {**race, "captured_utc": "2026-12-06T04:40:05Z", "snapshot_sha256": "a",
                       "model_id": p.MODEL, "model_role": "shadow", "strategy_id": p.STRATEGY,
                       "probabilities": {"1": .8, "2": .1, "3": .1}}
        self.result = {**race, "captured_utc": "2026-12-06T05:32:00Z", "paper": {},
                       "finish": [{"number": n, "place": pos} for pos, n in enumerate((2, 1, 3), 1)]}

    def report(self, **extra):
        state = {"snapshots": [self.snapshot], "paper_tickets": [self.ticket],
                 "effective_results": [self.result]}
        return p.report(state | extra, self.now)["domains"]["nar"]

    def test_order_and_sum(self):
        q = p.softened({"2": .1, "1": .8, "3": .1})
        self.assertEqual(p.rank(q), ["1", "2", "3"])
        self.assertTrue(math.isclose(sum(q.values()), 1))
        self.assertLess(q["1"], .8)

    def test_partial_market_does_not_change_model_denominator(self):
        r = self.report()
        self.assertEqual(r["overall"]["races"], 1)
        self.assertEqual(r["market_matched"]["races"], 0)
        m = r["overall"]["metrics"]
        self.assertLess(m["v4_softened"]["log_loss"], m["v4"]["log_loss"])
        self.assertEqual(m["v4_softened"]["top1_rate"], m["v4"]["top1_rate"])

    def test_future_and_late_excluded(self):
        self.result["captured_utc"] = "2026-12-07T03:00:00Z"
        self.assertEqual(self.report()["excluded"], {"no_final_result_as_of": 1})
        self.ticket["captured_utc"] = self.result["scheduled_start_utc"]
        self.assertEqual(self.report()["excluded"], {"unverified_preoff": 1})

    def test_tied_winner_is_excluded(self):
        self.result["finish"][1]["place"] = 1
        self.assertEqual(self.report()["excluded"], {"dead_heat": 1})

    def test_refund_is_counted_separately(self):
        self.result["finish"].pop()
        self.result["paper"]["refunds"] = {"win": [3]}
        r = self.report()
        self.assertEqual(r["excluded"], {"refunded_runner": 1})
        self.assertEqual(r["forecast_receipts"], 1)

    def test_ambiguous_receipts_fail_closed(self):
        with self.assertRaises(ValueError):
            self.report(paper_tickets=[self.ticket, self.ticket])
