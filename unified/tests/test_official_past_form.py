from datetime import date
import unittest

from unified.form_sources import jra_past, nar_past
from unified.jra import dom
from unified.nar import Tree


DAY = date(2026, 12, 5)


class OfficialFormTests(unittest.TestCase):
    def test_jra_projects_only_dated_prior_form(self):
        row = dom("""<table><tr><td class="horse"><div class="place">1着</div></td>
          <td class="past"><div class="date_line"><b class="date">2026年11月22日</b><b class="rc">中山</b></div>
          <div class="place_line"><b class="place">2着</b><div class="pop">1番人気</div></div>
          <div class="info_line2"><b class="dist">1,200芝</b><b class="time">1:08.0</b></div><div class="f3">33.1</div></td>
          <td class="past"><div class="date_line"><b class="date">2026年12月5日</b><b class="rc">中山</b></div>
          <div class="place_line"><b class="place">1着</b></div><div class="info_line2"><b class="dist">1200芝</b></div></td></tr></table>""").tr
        self.assertEqual(jra_past(row, DAY, {"中山":"06"}),
                         [{"date":"2026-11-22","place":2,"distance":1200,"surface":"turf","venue_code":"06"}])

    def test_nar_projects_only_past_rank_and_rejects_future_or_ambiguous_date(self):
        row = next(Tree("""<tr><td class="result">全 100勝</td>
          <td><div class="raceInfo"><span class="pastRank">2</span>26.11.22　稍重　12頭<br>高知　右1400　10番</div></td>
          <td><div class="raceInfo"><span class="pastRank">1</span>26.12.06　良　9頭<br>高知　右1400　1番</div></td>
          <td><div class="raceInfo"><span class="pastRank">3</span>26.11.10　良　9頭<br>園田　右1400　1番</div></td>
          <td><div class="raceInfo"><span class="pastRank">5</span>26.11.10　良　9頭<br>園田　右1400　1番</div></td></tr>""").root.find("tr"))
        self.assertEqual(nar_past(row, DAY, {"高知":"31","園田":"27"}),
                         [{"date":"2026-11-22","place":2,"distance":1400,"surface":"dirt","venue_code":"31"}])
