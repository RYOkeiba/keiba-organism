import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import paper_dashboard


class DashboardPublicationTests(unittest.TestCase):
    def test_render_only_embeds_exact_export_and_preserves_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            protected = root / paper_dashboard.SUMMARY
            protected.parent.mkdir()
            protected.write_bytes(b"existing bytes")
            state = {k: [] for k in ("schedule", "snapshots", "results", "paper_tickets", "paper_settlements")}
            with patch.object(paper_dashboard, "input_commit", return_value="a"*40):
                paper_dashboard.publish_paper(root, {"races": []}, state, write_summary=False)
            self.assertEqual(protected.read_bytes(), b"existing bytes")
            rendered = (root / paper_dashboard.HTML).read_text(encoding="utf-8")
            bundle = (root / paper_dashboard.DATA).read_text(encoding="utf-8")
            embedded = re.search(r'<script\b[^>]*id="dashboard-data"[^>]*>(.*?)</script>',
                                 rendered, flags=re.DOTALL)
            self.assertIsNotNone(embedded)
            self.assertEqual(json.loads(embedded[1]), json.loads(bundle))
            self.assertIn("予想", (root / paper_dashboard.MD).read_text(encoding="utf-8"))
            self.assertIn("精算済みの仮想買い目はまだありません。", rendered)

    def test_uniform_fallback_hides_ranks_and_tickets(self):
        row={"model_id":"uniform_no_training_v1","marks":[{"mark":"◎","number":1}],
             "tickets":[{"kind":"win","numbers":[1],"stake_jpy":100}]}
        self.assertEqual(paper_dashboard.marks(row),"予想保留：全頭同率")
        self.assertEqual(paper_dashboard.amounts(row),"—")
