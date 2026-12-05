import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unified.core import signed
from unified.study_view import lines, stale, PREFIX


class StudyViewTests(unittest.TestCase):
    def test_status_uses_source_and_counts_without_exposing_raw_report(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            (root/"ledger").mkdir()
            path = root/"ledger/study_report.json"
            md = root/"MONITOR.md"
            self.assertFalse(stale(root,md))
            path.write_text(json.dumps(signed({"study_only":True,"promotion_eligible":False,"source_commit":"1"*40, "settled_dataset_sha256":"a"*64,
                "candidate_captured_races":14, "sealed_races_excluded":2,
                "domains":{"JRA":{"eligible_settled_races":12,"scored":{"races":1,"race_days":1},
                "hypotheses":[{"id":"fixture","status":"pr_ready","payload":"should not be rendered"}]}}})))
            body = "\n".join(lines(root))
            self.assertIn("候補取得 14 R",body)
            self.assertIn("適格精算 12 R",body)
            self.assertNotIn("should not be rendered",body)
            self.assertTrue(stale(root,md))
            md.write_text(PREFIX+"a"*64,encoding="utf-8")
            self.assertFalse(stale(root,md))
