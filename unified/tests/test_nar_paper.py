import unittest
from unified import nar
from unified.paper import validate_official

RACE={'domain':'nar','venue_code':'20','race_number':9,'scheduled_start_jst':'2026-12-04T18:55:00+09:00'}
HEAD='<h4>2026年12月4日（金）　大　井　第9競走　競走成績</h4>'
LABELS={'単勝':[('1','200円'),('2','400円')],'複勝':[('1','150円'),('2','150円'),('3','180円')], '馬連複':[('2-1','1,230円')], 'ワイド':[('2-1','200円'),('3-1','290円'),('2-3','300円')], '三連複':[('2-1-3','380円')]}

def source(pools=LABELS, extra=''):
    result=''.join(f'<tr><td>{label}</td><td>1</td><td>{n}</td><td>horse</td></tr>' for n,label in [(1,'1同着'),(2,'1'),(3,'3'),(4,'取消'),(5,'失格')])
    frame=HEAD+'<section class="gradeTable"><table><tr><th>着順</th><th>枠</th><th>馬番</th><th>馬名</th></tr>'+result+'</table></section>'
    lines=[]
    for name,entries in pools.items():
        for i,(combination,amount) in enumerate(entries):
            label=f'<td class="title" rowspan="{len(entries)}">{name}</td>' if not i else ''
            lines.append(f'<tr>{label}<td class="a">{combination}</td><td class="refundMoney">{amount}</td></tr>')
    return frame+'<section class="newRefundTable"><h4>払戻金</h4><table>'+''.join(lines)+'</table></section>'+extra


class NarPaper(unittest.TestCase):
    def test_dead_heat_and_official_scratch(self):
        outcome=nar.result(lambda _:source(),RACE)
        self.assertEqual(outcome['finish'],[{'number':1,'place':1},{'number':2,'place':1},{'number':3,'place':3}])
        evidence=validate_official(outcome['paper'])
        self.assertEqual(evidence['payouts']['win'],[{'numbers':[1],'amount_jpy':200},{'numbers':[2],'amount_jpy':400}])
        self.assertEqual(evidence['payouts']['quinella'],[{'numbers':[1,2],'amount_jpy':1230}])
        self.assertTrue(all(nums==[4] for nums in evidence['refunds'].values()))

    def test_blank_rank_requires_exact_stopped_status_in_official_margin(self):
        html=source().replace("<th>馬名</th>","<th>馬名</th><th>着差</th>")
        html=html.replace("<td>horse</td>","<td>horse</td><td></td>")
        html=html.replace("<td>失格</td><td>1</td><td>5</td><td>horse</td><td></td>",
                          "<td></td><td>1</td><td>5</td><td>horse</td><td>中止</td>")
        outcome=nar.result(lambda _:html,RACE)
        self.assertEqual(outcome["finish"],[{"number":1,"place":1},{"number":2,"place":1},
                                            {"number":3,"place":3}])
        self.assertTrue(all(nums==[4] for nums in validate_official(outcome["paper"])["refunds"].values()))
        for malformed in (html.replace("<td>中止</td>","<td></td>"),
                          html.replace("<td>中止</td>","<td>中止見込</td>"),
                          html.replace("<td>中止</td>","<td>取消</td>"),
                          html.replace("<th>着差</th>","<th>備考</th>"),
                          html.replace("<td>中止</td>","<td>中止</td><td></td>"),
                          html.replace("<td>horse</td><td>中止</td>","<td>中止</td><td></td>")):
            with self.subTest(malformed=malformed), self.assertRaisesRegex(ValueError,"finishing label"):
                nar.result(lambda _:malformed,RACE)

    def test_void_results_are_not_assumed(self):
        void=nar.result(lambda _:source({**LABELS,'ワイド':[('全返還','')]}),RACE)['paper']
        self.assertEqual(validate_official(void)['void_types'],['wide'])
        for bad in [source(extra='<p>払戻金未確定</p>'), source({k:v for k,v in LABELS.items() if k!='ワイド'}), source({**LABELS,'単勝':[('特払','70円')]}), source().replace('rowspan="3">複勝','rowspan="4">複勝')]:
            self.assertIsNone(nar.result(lambda _:bad,RACE)['paper'])
        self.assertIsNone(nar.result(lambda _:source(extra='<p>競走成績未確定</p>'),RACE))
