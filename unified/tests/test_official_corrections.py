"""Isolated corrections: append-only evidence, no live sources or ledgers."""
from copy import deepcopy
import datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from unified import core as c, correction_preview, jra, paper, pipeline
from unified.tests.test_jra_paper import table
from unified.tests.test_paper_flow import RUNNERS, FINISH, EVIDENCE
from unified.tests.test_pipeline import START, Provider, race


class ZeroFinish(unittest.TestCase):
    def test_jra_requires_complete_official_refund_table_and_nonempty_confirmed_runners(self):
        fields={"win":"全額返還","place":"返還","wide":"発売なし","trio":"発売なし","quinella":"返還"}
        finish_html='<table><tbody><tr><td class="num">1</td><td class="place">競走中止</td></tr></tbody></table>'
        def outcome(html, evidence):
            with patch.object(jra,"race_context",return_value=(None,None,None,None,1,None)), \
                 patch.object(jra,"row_identity"), patch.object(jra,"locator",return_value=True), \
                 patch.object(jra,"verify_page",return_value=jra.dom(html).table):
                return jra.result(lambda _:str(table(edits=evidence)),{"result_url":"official"})
        final=outcome(finish_html,fields)
        self.assertEqual(final["finish"],[])
        self.assertTrue(paper.all_pools_void(final["paper"]))
        self.assertIsNone(outcome(finish_html,{**fields,"trio":[]}))
        self.assertIsNone(outcome(finish_html,{**fields,"win":"発売なし"}))
        self.assertIsNone(outcome(finish_html.replace("<table>","<table><caption>未確定</caption>"),fields))
        with self.assertRaisesRegex(jra.SourceError,"Partial JRA results"):
            outcome("<table><tbody></tbody></table>",fields)


class Corrections(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        provider=Provider([race("jra")])
        provider.runners=RUNNERS
        provider.result=lambda *_:{"finish":FINISH,"paper":EVIDENCE}
        sources={"jra":provider,"nar":Provider([])}
        before=START-dt.timedelta(minutes=20)
        self.after=START+dt.timedelta(minutes=35)
        for phase,at in (("plan",before),("run",before),("settle",self.after)):
            pipeline.transaction(self.root,phase,sources,None,lambda:at,raise_errors=True)
        self.state=c.inspect(self.root)
        self.previous=self.state["results"][0]
        self.tickets=self.state["paper_tickets"]
        self.replacement=self.changed(self.previous,450,minute=10)
        self.initial=paper.correction(self.previous,self.replacement,self.tickets)
        self.path=c.partition(self.root,self.initial,"paper_corrections")

    def changed(self, row, price, *, minute):
        payload={k:deepcopy(v) for k,v in row.items() if k!="sha256"}
        payload["paper"]["payouts"]["win"][0]["amount_jpy"]=price
        payload["captured_utc"]=c.iso(self.after+dt.timedelta(minutes=minute))
        return c.signed(payload)

    def test_deltas_are_one_projection_and_original_bytes_never_change(self):
        prior={k:c.partition(self.root,self.previous,k).read_bytes() for k in ("results","paper_settlements","paper_tickets")}
        c.append_rows(self.path,[self.initial])
        prefix=self.path.read_bytes()
        c.append_rows(self.path,[self.initial])  # retry, not another payment
        self.assertEqual(self.path.read_bytes(),prefix)
        state=c.inspect(self.root)
        self.assertEqual(state["paper_settlements"],self.state["paper_settlements"])
        self.assertEqual(state["paper_corrections"],[self.initial])
        self.assertEqual(state["effective_results"],[self.replacement])
        fixed=next(t for t in self.tickets if "strategy_id" not in t)
        delta=next(d for d in self.initial["deltas"] if d["ticket_sha256"]==fixed["sha256"])
        self.assertEqual(delta["outcomes"][0],{"kind":"win","delta_refund_jpy":0,"delta_payout_jpy":200,"delta_hits":0})
        later=self.changed(self.replacement,125,minute=15)
        c.append_rows(self.path,[paper.correction(self.replacement,later,self.tickets)])
        self.assertTrue(self.path.read_bytes().startswith(prefix))
        state=c.inspect(self.root)
        self.assertEqual(state["effective_results"],[later])
        self.assertEqual(state["effective_paper_settlements"],
                         [paper.settle(t,later) for s in state["paper_settlements"] for t in self.tickets
                          if t["sha256"]==s["ticket_sha256"]])
        for k,value in prior.items():
            self.assertEqual(c.partition(self.root,self.previous,k).read_bytes(),value)

    def test_missing_ticket_delta_is_rejected_even_if_resigned(self):
        row={k:v for k,v in self.initial.items() if k!="sha256"}
        row["deltas"]=row["deltas"][:-1]
        c.append_rows(self.path,[c.signed(row)])
        with self.assertRaisesRegex(ValueError,"incomplete official correction"):
            c.inspect(self.root)

    def test_official_preview_is_read_only_and_rejects_disagreement(self):
        from unittest.mock import Mock
        version=c.race_version(self.previous)
        at=self.after+dt.timedelta(minutes=11)
        original={k:self.previous[k] for k in ("finish","paper")}
        changed={k:self.replacement[k] for k in ("finish","paper")}
        p=Mock()
        p.result.side_effect=[changed,changed]
        report=correction_preview.preview(self.root,version,self.previous["sha256"],p,object,lambda:at)
        self.assertEqual(report["status"],"preview_only")
        self.assertEqual(report["correction"]["supersedes_result_sha256"],self.previous["sha256"])
        self.assertEqual(len(report["correction"]["deltas"]),len(self.tickets))
        self.assertFalse(self.path.exists())
        p.result.side_effect=[original,original]
        self.assertEqual(correction_preview.preview(self.root,version,self.previous["sha256"],p,object,lambda:at)["status"],"unchanged")
        p.result.side_effect=[changed,original]
        with self.assertRaisesRegex(ValueError,"disagree"):
            correction_preview.preview(self.root,version,self.previous["sha256"],p,object,lambda:at)
        with self.assertRaisesRegex(ValueError,"predecessor"):
            correction_preview.preview(self.root,version,"0"*64,p,object,lambda:at)
        self.assertFalse(self.path.exists())

    def test_stale_parent_and_no_op_rejected(self):
        with self.assertRaisesRegex(ValueError,"no change"):
            paper.correction(self.previous,self.changed(self.previous,250,minute=10),self.tickets)
        c.append_rows(self.path,[self.initial,paper.correction(
            self.previous,self.changed(self.previous,800,minute=20),self.tickets)])
        with self.assertRaisesRegex(ValueError,"altered"):
            c.inspect(self.root)
