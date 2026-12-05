from itertools import product
import unittest
from unified.equal_return import equalize_win


class EqualizedReturnTests(unittest.TestCase):
    def test_equalized_returns_use_full_virtual_budget(self):
        result = equalize_win([(1, "2.0"), (5, "4.0")])
        self.assertEqual(result.stakes, ((1, 6700), (5, 3300)))
        self.assertEqual(result.indicative_returns, ((1, 13400), (5, 13200)))
        self.assertEqual(result.min_indicative_return, 13200)

    def test_integer_solution_matches_brute_force(self):
        for factors in product((110, 160, 230, 610), repeat=3):
            plan = equalize_win([(i + 1, str(f / 100)) for i, f in enumerate(factors)], budget_jpy=1300)
            maximum = max(min(x*a, y*b, (13-x-y)*c)
                          for a,b,c in [factors] for x in range(1,12) for y in range(1,13-x))
            self.assertEqual(plan.min_indicative_return, maximum)
            self.assertEqual(sum(y for _, y in plan.stakes), 1300)

    def test_low_composite_odds_do_not_guarantee_profit(self):
        plan = equalize_win([(1, "1.4"), (2, "2.8")])
        self.assertLess(plan.composite_odds, 1)
        self.assertLess(plan.min_indicative_return, 10_000)

    def test_bad_odds_are_not_imputed(self):
        for odds in [None, "nan", "inf", "-1", "1.01", True]:
            with self.subTest(odds=odds), self.assertRaises(ValueError):
                equalize_win([(1, odds), (2, "4.0")])
        with self.assertRaises(ValueError):
            equalize_win([(1, "4.0"), (1, "2.0")])
