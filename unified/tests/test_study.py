from contextlib import redirect_stdout
import datetime as dt
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from unified import core as c, study
from unified.tests.test_learning import snapshot, result, ts


class StudyTests(unittest.TestCase):
    def test_digest_is_deterministic_and_sealed_races_are_never_reused(self):
        cards = [c.signed(snapshot(rid, 100, 85, "jra")) for rid in ("open", "held", "unsettled")]
        labs = [c.signed({**result(rid, 100, 140, "jra"), "paper":{}}) for rid in ("open","held","unsettled")]
        state = {"snapshots":cards, "results":labs, "paper_settlements":[cards[0],cards[1]],
                 "schedule":[dict(row,cancelled=False,status="scheduled") for row in cards]}
        # Fixture pre-dates explicit hash-based future reservations.
        with patch.object(study, "STUDY_RESERVATION_DAY", dt.date(2030,1,1)), patch.object(study.c,"all_rows",return_value=[cards[1]]):
            x=study.settled_dataset(Path("."),state)
            self.assertEqual([r["race_id"] for r in x[0]], ["open"])
            self.assertEqual([r["race_id"] for r in x[1]], ["open"])
            self.assertNotIn("paper", x[1][0])
            self.assertEqual(x[3], 1)
            state["snapshots"].reverse()
            self.assertEqual(study.settled_dataset(Path("."),state)[2], x[2])
            # Adding a genuine new settlement affects the digest.
            state["paper_settlements"].append(cards[0])
            self.assertNotEqual(study.settled_dataset(Path("."),state)[2],x[2])

    def test_reservation_is_version_independent_and_never_backfills_legacy(self):
        future={"domain":"jra","race_id":"foo","scheduled_start_utc":"2026-12-06T04:00:00Z"}
        later={**future,"scheduled_start_utc":"2026-12-06T05:00:00Z"}
        prior={**future,"scheduled_start_utc":"2026-12-05T04:00:00Z"}
        self.assertEqual(study.is_reserved(future),study.is_reserved(later))
        self.assertFalse(study.is_reserved(prior))
        count=sum(study.is_reserved({**future,"race_id":str(i)}) for i in range(500))
        self.assertTrue(70 < count < 135,count)

    def test_hash_skip_writes_no_output(self):
        with tempfile.TemporaryDirectory() as tmp,              patch.object(study, "settled_dataset",return_value=([],[], "a"*64,0)),              patch.object(study, "diagnose", side_effect=AssertionError("must skip same digest")):
            output=Path(tmp)/"outputs"
            buf=io.StringIO()
            with redirect_stdout(buf):
                study.main(["--root",str(Path(tmp)/"src"),"--output",str(output),"--previous-digest","a"*64])
            self.assertEqual(json.loads(buf.getvalue())["status"],"unchanged")
            self.assertFalse(output.exists())

    def test_fold_has_strict_past_training_label_availability(self):
        cards = []
        versions = {}
        for i in range(35):
            day=dt.date(2026,10,1)+dt.timedelta(days=i)
            start=dt.datetime.combine(day,dt.time(11),dt.timezone.utc)
            key=("JRA",str(i))
            cards.append({"key":key,"start":start,"day":day,
                          "cutoff":start-dt.timedelta(minutes=10),
                          "runners":[{"number":1},{"number":2}],
                          "features":[{"frame":1},{"frame":2}]})
            versions[key]=[{"start":start,"publication":start+dt.timedelta(minutes=40),
                            "places":{1:1,2:2}}]
        versions[cards[0]["key"]][0]["publication"]=cards[-1]["cutoff"] # never usable in scored folds
        observed=[]
        def predict(train, tests, opt):
            first=min(card["cutoff"] for card in tests)
            self.assertTrue(all(card["study_label_at"] < first for card,winner in train))
            self.assertNotIn(cards[0]["key"],{card["key"] for card,winner in train})
            self.assertTrue(all("places" not in card and "finish" not in card for card in tests))
            observed.extend(tests)
            return [[.8,.2] for _ in tests]
        out=study.walk_forward(cards,versions,[study.BASE],cards[-1]["start"]+dt.timedelta(hours=2),predict=predict)
        self.assertGreater(len(out), 0)
        self.assertEqual(len(out),len(observed))
        self.assertEqual(study.statistics(out)["status"],study.INSUFFICIENT)

    def test_calibration_matches_brier_on_constant_bins(self):
        rows=[{"card":{},"p":{"q":[.8,.2]},"index":0},
              {"card":{},"p":{"q":[.8,.2]},"index":1}]
        a=study._calibration(rows,"q")
        self.assertAlmostEqual(a["ece_top_label"],.3)
        self.assertAlmostEqual(a["reliability"],.18)
        self.assertAlmostEqual(a["resolution"],0.)
        self.assertAlmostEqual(a["uncertainty"],.5)
        self.assertAlmostEqual(a["binning_residual"],0.)

    def test_hypotheses_require_disjoint_replicated_gains(self):
        q=study.load_queue(Path(study.__file__).parent)
        self.assertEqual([h["category"] for h in q["hypotheses"]], ["racing","ml"]*3)
        h=q["hypotheses"][1] # isolated temperature
        rows=[]
        base=dt.date.fromisoformat(h["assessment_period"][0])
        replay=dt.date.fromisoformat(h["replication_period"][0])
        for first in (base,replay):
            for i in range(32):
                rows.append({"card":{"day":first+dt.timedelta(days=i%8),
                                     "distance":1600,"venue_code":"01","grade":"ungraded","surface":"turf",
                                     "runners":[{"number":1},{"number":2}],
                                     "features":[{"frame":1},{"frame":2}]},
                             "index":0,"p":{study.BASE:[.55,.45],"temperature":[.9,.1]}})
        during=c.stamp("2027-01-19T00:00:00Z")
        later=c.stamp("2027-03-01T00:00:00Z")
        self.assertEqual(study.hypothesis_verdict(h,rows,during,6)["status"],"awaiting_replication")
        self.assertEqual(study.hypothesis_verdict(h,rows,later,6)["status"],"pr_ready")
        self.assertEqual(study.hypothesis_verdict(h,rows[:32],later,6)["status"],study.INSUFFICIENT)
        for r in rows[32:]: r["p"]["temperature"]=[.2,.8]
        self.assertEqual(study.hypothesis_verdict(h,rows,later,6)["status"],"not_replicated")

    def test_small_samples_still_report_counts_and_no_claim(self):
        report=study.diagnose([],[],{"hypotheses":[]},c.now(),"x",5,None)
        self.assertEqual(report["sealed_races_excluded"],5)
        self.assertFalse(report["promotion_eligible"])
        self.assertEqual(report["domains"]["JRA"]["scored"]["status"],study.INSUFFICIENT)
        self.assertIsNone(report["domains"]["JRA"]["scored"]["metrics"])
