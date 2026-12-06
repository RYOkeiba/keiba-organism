"""Paper-only JRA dividend parsing, independent of feature ingestion."""
import unittest

from unified import jra


def row(numbers, price):
    return f'<div class="line"><div class="num">{numbers}</div><div class="yen">{price}円</div></div>'


def table(*, edits=None, restoration="", first_tie=False):
    entries = {
        "win": [("2", "540")] if not first_tie else [("2", "290"), ("15", "400")],
        "place": [("2", "340"), ("15", "1,060"), ("6", "380")],
        "quinella": [("15-2", "6,110")],
        "wide": [("15-2", "1,470"), ("6-2", "430"), ("15-6", "1,430")],
        "trio": [("15-6-2", "7,820")],
    }
    entries.update(edits or {})
    html = '<div class="refund_unit mt15"><ul>'
    for k, (css, label, _) in jra.PAPER_TYPES.items():
        if k in entries:
            values = entries[k]
            lines = values if isinstance(values, str) else "".join(row(*r) for r in values)
            html += f'<li class="{css}"><dl><dt>{label}</dt><dd>{lines}</dd></dl></li>'
    html += "</ul></div>"
    if restoration:
        html += ('<div class="refund_unit restoration"><ul><li><dl><dt>返還</dt>'
                 f'<dd><p><strong>{restoration}</strong></p></dd></dl></li></ul></div>')
    return jra.dom(html)


def finish(ranks=(1, 2, 3)):
    return [{"number":n,"place":p} for n,p in zip((2,15,6),ranks)]


class TestPaperJra(unittest.TestCase):
    def test_known_official_scratch_and_exact_combo(self):
        result = jra.paper_dividends(table(restoration="返還馬番　12番　返還同枠　6枠"), {2,6,12,15}, finish(), {12})
        self.assertEqual(result["refunds"], {kind:[12] for kind in jra.PAPER_TYPES})
        self.assertEqual(result["payouts"]["trio"], [{"numbers":[2,6,15],"amount_jpy":7820}])
        self.assertEqual(result["payouts"]["quinella"], [{"numbers":[2,15],"amount_jpy":6110}])
        self.assertEqual(result["void_types"], [])

    def test_dead_heat_preserves_official_multiple_prices(self):
        result = jra.paper_dividends(table(first_tie=True), {2,6,15}, finish((1,1,3)), set())
        self.assertEqual(result["payouts"]["win"], [
            {"numbers":[2],"amount_jpy":290},{"numbers":[15],"amount_jpy":400},
        ])

    def test_incomplete_dead_heat_win_does_not_settle(self):
        incomplete = table(first_tie=True, edits={"win":[("2","290")]})
        self.assertIsNone(jra.paper_dividends(incomplete, {2,6,15}, finish((1,1,3)), set()))

    def test_explicit_void_does_not_become_a_loss(self):
        edits = {"place":[("2","100"),("15","110")],"wide":"全額返還","trio":"返還"}
        result = jra.paper_dividends(table(edits=edits), {2,15}, finish((1,2)), set())
        self.assertEqual(result["void_types"], ["trio","wide"])
        self.assertEqual(result["payouts"]["wide"], [])

    def test_one_finisher_can_pay_place_and_two_can_pay_one_wide(self):
        one={"place":[("2","120")],"quinella":"全額返還","wide":"全額返還","trio":"返還"}
        solo=jra.paper_dividends(table(edits=one),{2,6,15},finish((1,)),set())
        self.assertEqual(solo["payouts"]["place"],[{"numbers":[2],"amount_jpy":120}])
        self.assertEqual(solo["void_types"],["quinella","trio","wide"])
        two={"place":[("2","120"),("15","150")],"wide":[("15-2","210")],"trio":"返還"}
        pair=jra.paper_dividends(table(edits=two),{2,6,15},finish((1,2)),set())
        self.assertEqual(pair["payouts"]["wide"],[{"numbers":[2,15],"amount_jpy":210}])
        self.assertIsNone(jra.paper_dividends(table(edits={**one,"wide":[]}),{2,6,15},finish((1,)),set()))

    def test_missing_ambiguous_payouts_fail_closed(self):
        for edits in ({"wide":[]}, {"wide":[("2-6","430")]}, {"wide":[("2-2","430")]},
                      {"wide":[("2-6","430"),("6-2","440")]}, {"win":[("2","70")]},
                      {"win":"特払い"}, {"win":[("6","100")]}):
            with self.subTest(edits=edits):
                self.assertIsNone(jra.paper_dividends(table(edits=edits), {2,6,15}, finish(), set()))

    def test_scratch_without_exact_refund_document_not_lost(self):
        for note in ("", "返還馬番　6番　返還同枠　6枠", "返還同枠　6枠", "返還馬番　12番?"):
            with self.subTest(note=note):
                self.assertIsNone(jra.paper_dividends(table(restoration=note), {2,6,12,15}, finish(), {12}))


if __name__ == "__main__":
    unittest.main()
