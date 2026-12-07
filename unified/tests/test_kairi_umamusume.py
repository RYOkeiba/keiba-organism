from datetime import datetime, timedelta, timezone
import unittest

from unified.kairi_umamusume import historical_report, prestart_market_proxy


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2026, 12, 29, 6, 40, tzinfo=timezone.utc)
        self.seen = self.start - timedelta(minutes=15)
        self.runners = {"1", "2"}

    def test_historical_facts_do_not_claim_causality(self):
        report = historical_report()
        rows = report["official_win_rank_and_finish"]
        self.assertEqual([r["rank"] for r in rows["before"]], [5, 4])
        self.assertEqual([r["rank"] for r in rows["after"]], [1, 1, 5])
        self.assertIsNone(report["causal_conclusion"])
        self.assertEqual(report["prospective"]["status"], "awaiting_official_entry")

    def test_prestart_proxy_normalized(self):
        actual = prestart_market_proxy(self.runners, {"1": 2, "2": 6}, self.seen,
                                       self.seen, self.start)
        self.assertAlmostEqual(actual["1"], .75)
        self.assertAlmostEqual(sum(actual.values()), 1.)

    def test_final_or_time_unknown_is_not_prestart(self):
        for source, seen in ((self.seen, self.start), (self.start, self.seen),
                             (self.seen.replace(tzinfo=None), self.seen)):
            with self.subTest(source=source, seen=seen), self.assertRaises(ValueError):
                prestart_market_proxy(self.runners, {"1": 2, "2": 6}, source, seen, self.start)

    def test_incomplete_or_invalid_odds(self):
        for odds in ({"1": 2}, {"1": 2, "3": 6}, {"1": float("nan"), "2": 2}):
            with self.subTest(odds=odds), self.assertRaises(ValueError):
                prestart_market_proxy(self.runners, odds, self.seen, self.seen, self.start)
