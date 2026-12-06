import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import dashboard_app, persist_safe_replay as p


class SafeReplayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        cwd = Path.cwd()
        self.addCleanup(os.chdir, cwd)
        os.chdir(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.data = Path("unified/data/jra/2026-12/results.jsonl")
        self.view = Path(p.PAPER_HTML)
        self.write(self.data, "old row\n")
        self.write(self.view, dashboard_app.render({"rows": 1}, fallback_html="<p>旧</p>"))
        self.base = self.commit("initial")
        self.write(self.data, "old row\nverified settlement\n")
        self.write(self.view, dashboard_app.render({"rows": 2}, fallback_html="<p>新</p>"))
        self.candidate = self.commit("local audited settlement")
        self.git("switch", "--detach", self.base)

    @staticmethod
    def write(path, contents):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")

    @staticmethod
    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    def commit(self, message):
        self.git("add", ".")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def trusted_preview(self):
        assets = Path("unified/dashboard_assets")
        shutil.copytree(dashboard_app._ASSETS, assets)
        css = assets / "app.css"
        css.write_text(css.read_text(encoding="utf-8")+"\n.new-room { display: block; }\n", encoding="utf-8")
        mock = patch.object(dashboard_app, "_ASSETS", assets)
        mock.start()
        self.addCleanup(mock.stop)
        self.write(self.view, dashboard_app.render({"rows": 1}, fallback_html="<p>旧</p>"))

    def test_rebuild_preserves_renderer_and_bytes_of_settlement(self):
        self.trusted_preview()
        remote = self.commit("manual renderer preview")
        self.git("switch", "--detach", self.candidate)

        def regenerate(*args, **kwargs):
            self.assertFalse(kwargs["write_summary"])
            self.assertEqual(self.data.read_text(), "old row\nverified settlement\n")
            self.write(self.view, dashboard_app.render({"rows": 2}, fallback_html="<p>新</p>"))

        with patch("unified.pipeline.publish", side_effect=regenerate):
            p.replay(self.candidate, remote, "settle")
        self.assertEqual(self.git("rev-parse", "HEAD^"), remote)
        self.assertIn(".new-room {", self.view.read_text())
        self.assertIn('{"rows":2}', self.view.read_text())

    def test_conflicting_ledger_does_not_replay(self):
        self.trusted_preview()
        self.write(self.data, "old row\nother settlement\n")
        remote = self.commit("upstream ledger")
        self.git("switch", "--detach", self.candidate)
        with self.assertRaisesRegex(ValueError, "not limited"):
            p.replay(self.candidate, remote, "settle")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.candidate)

    def test_rejects_manual_html_even_when_renderer_files_changed(self):
        self.trusted_preview()
        self.write(self.view, self.view.read_text().replace("<body>", "<body><p>manual custom content</p>"))
        remote = self.commit("non-reproducible preview")
        self.git("switch", "--detach", self.candidate)
        with self.assertRaisesRegex(ValueError, "cannot be reconstructed"):
            p.replay(self.candidate, remote, "settle")
        self.assertEqual(self.data.read_text(), "old row\n")
