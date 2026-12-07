from datetime import date
import unittest

from unified import form_margin_probe as p, nar


def group(rank="5", day="26.11.10", clock="1:07.4 7-9 41.1", margin="3.8 スレイヤーウィップ"):
    def row(*values):
        return "<tr>" + "".join(f"<td>{v}</td>" for v in values) + "</tr>"
    box = f'<div class="raceInfo"><span class="pastRank">{rank}</span>{day} 稍重 12頭<br>門別 右1000 5番</div>'
    empty = ("",) * 4
    html = "<table>" + "".join([row(box, *empty), row(*("",)*5), row(*("",)*5),
                                row(clock, *empty), row(margin, *empty)]) + "</table>"
    return list(nar.rows(next(nar.Tree(html).root.find("table"))))


class MarginTests(unittest.TestCase):
    day = date(2026, 12, 7)

    def test_anchored_tenths_and_distance(self):
        r, = p.project_group(group(), self.day)
        self.assertEqual((r["margin_to_winner_tenths"], r["distance"]), (38, 1000))

    def test_winner_not_margin_to_second(self):
        r, = p.project_group(group(rank="1", margin="0.4 サンプル"), self.day)
        self.assertEqual(r["margin_to_winner_tenths"], 0)

    def test_reject_same_day_missing_and_text(self):
        for kw in ({"day": "26.12.07"}, {"day": "26.12.08"}, {"rank": "中止"},
                   {"margin": "3.8"}, {"clock": "取消"}, {"margin": "7-9 41.1"}):
            with self.subTest(kw=kw):
                self.assertEqual(p.project_group(group(**kw), self.day), [])

    def test_exact_tenth_against_official_time(self):
        self.assertTrue(p.check_margin(38, "1:07.4", "1:03.6"))
        self.assertFalse(p.check_margin(37, "1:07.4", "1:03.6"))
        self.assertTrue(p.check_margin(0, "1:03.6", "1:03.6"))
        with self.assertRaises(ValueError):
            p.check_margin(0, "取消", "1:03.6")

    def test_reject_wrong_row_count(self):
        self.assertEqual(p.project_group(group()[:-1], self.day), [])
