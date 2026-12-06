import unittest
from unified.dashboard_data import verified_ticket_payouts
from unified.paper import KINDS


class TestTicketPayouts(unittest.TestCase):
    def test_requires_exact_result_and_reconciles_refunds_and_multiple_hits(self):
        official={"payouts": {k: [] for k in KINDS}, "refunds": {k: [] for k in KINDS}, "void_types": []}
        official["payouts"]["place"]=[{"numbers":[2],"amount_jpy":160},{"numbers":[5],"amount_jpy":320}]
        official["refunds"]["place"]=[4]
        result=dict(sha256="official-A",paper=official)
        tickets=[{"kind":"place","numbers":[2],"stake_jpy":300},{"kind":"place","numbers":[5],"stake_jpy":100},
                 {"kind":"place","numbers":[4],"stake_jpy":200},{"kind":"place","numbers":[1],"stake_jpy":300}]
        official["void_types"]=[k for k in KINDS if k!="place"]
        recorded={"result_sha256":"official-A","outcomes":[dict(kind="place",stake_jpy=900,refund_jpy=200,payout_jpy=800,hits=2,tickets=4)]}
        rows=verified_ticket_payouts(tickets,recorded,result)
        self.assertEqual([(r["numbers"],r["payout_jpy"]) for r in rows],[([2],480),([5],320)])
        self.assertIsNone(verified_ticket_payouts(tickets,recorded,{**result,"sha256":"official-B"}))
        recorded["outcomes"][0]["payout_jpy"]=801
        self.assertIsNone(verified_ticket_payouts(tickets,recorded,result))
