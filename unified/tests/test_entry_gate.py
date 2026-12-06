import tempfile
import unittest
from pathlib import Path

from unified import budget, core as c, entry_gate as g, paper


def fixture(i=1, probs=(.29,.22,.19,.16,.14), date="2026-12-05"):
    race=dict(domain="jra",race_id=f"2026050501{i:02}",venue_code="05",
              surface="turf",distance=1600,race_number=i,grade="ungraded",
              scheduled_start_utc=f"{date}T05:00:00+00:00")
    start=c.stamp(race["scheduled_start_utc"])
    tick=start-c.dt.timedelta(minutes=25)
    snapshot=c.signed(c.base_record(race,tick)|{"pre_race_valid":True,"runners":[
        {"number":n,"horse_name":f"馬{n}"} for n in range(1,6)]})
    tickets=paper.budget_locks(snapshot,"v4","shadow",{str(n):p for n,p in enumerate(probs,1)},20,tick)
    return snapshot,tickets,tick


class EntryGateTests(unittest.TestCase):
    def test_mirror_and_first_comparison_then_pass_then_qualified(self):
        used=set()
        for i,probs,status in [(1,(.29,.22,.19,.16,.14),"comparison"),(2,(.29,.22,.19,.16,.14),"pass"),(3,(.40,.20,.15,.13,.12),"qualified")]:
            snap,tickets,tick=fixture(i,probs)
            for n,ticket in enumerate(tickets,1):
                row=g.decision(ticket,snap,used,tick)
                self.assertEqual((f"G{n}",status,ticket["sha256"]),(row["g_id"],row["status"],row["ticket_sha256"]))
                self.assertEqual(sum(z["stake_jpy"] for z in ticket["tickets"]),10000)
        self.assertEqual(len(used),5)

    def test_reject_late_uniform_and_orphan(self):
        snap,tickets,tick=fixture()
        t=tickets[0]
        self.assertIsNone(g.decision(t,snap,set(),c.stamp(t["scheduled_start_utc"])))
        self.assertIsNone(g.decision(t,snap|{"sha256":"not-snapshot"},set(),tick))
        uniform=c.signed({**t,"model_id":"uniform_no_training_v1"})
        self.assertIsNone(g.decision(uniform,snap,set(),tick))

    def test_live_append_replay_and_paid_are_separate(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            s,ts,tick=fixture()
            future,ft,next_tick=fixture(2,date="2026-12-07")
            pending,pt,_=fixture(3,date="2026-12-07")
            paid=c.signed(c.base_record(future,c.stamp(future["scheduled_start_utc"])+c.dt.timedelta(minutes=45))|
                {"paper":{"payouts":{k:[] for k in paper.KINDS},"refunds":{k:[] for k in paper.KINDS},"void_types":list(paper.KINDS)}})
            s_pay=paper.settle(ft[0],paid)
            selected=g.decision(ft[0],future,set(),next_tick)
            g_pay=g.settle(selected,s_pay)
            c.append_rows(root/g.DECISIONS,[selected]);c.append_rows(root/g.SETTLEMENTS,[g_pay])
            state=dict(snapshots=[s,future,pending],paper_tickets=ts+ft+pt,paper_settlements=[s_pay])
            payload=g.report(root,state)
            self.assertEqual([x["mode"] for x in payload],["replay"]*5+["live"])
            self.assertEqual(payload[-1]["settlement"],{"stake_jpy":10000,"payout_jpy":0,"refund_jpy":10000,"hits":0})
            self.assertEqual(g_pay["outcomes"],s_pay["outcomes"])
            self.assertIsNone(g.settle(selected|{"status":"pass"},s_pay))
            before=(root/g.DECISIONS).read_bytes()
            g.report(root,state)
            self.assertEqual(before,(root/g.DECISIONS).read_bytes())
            c.append_rows(root/g.SETTLEMENTS,[c.signed({**{k:v for k,v in g_pay.items() if k!="sha256"},"source_settlement_sha256":"invalid"})])
            with self.assertRaises(ValueError):
                g.report(root,state)


if __name__=="__main__":
    unittest.main()
