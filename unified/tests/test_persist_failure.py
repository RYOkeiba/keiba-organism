"""Failure reporting must never publish a local, unvalidated success commit."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
LEDGER = "unified/ledger/incidents.jsonl"
LOCKED = "unified/data/jra/2026-12/snapshots.jsonl"


class PublishFailureTests(unittest.TestCase):
    def test_failure_publishes_only_incident_from_remote_main(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bare, repo = root / "origin.git", root / "checkout"

            def git(cwd, *args):
                return subprocess.run(
                    ["git", *args], cwd=cwd, check=True, text=True,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                ).stdout

            git(root, "init", "--bare", "--initial-branch=main", str(bare))
            git(root, "clone", str(bare), str(repo))
            git(repo, "config", "user.name", "Fixture")
            git(repo, "config", "user.email", "fixture@example.invalid")
            (repo / "unified").mkdir()
            for file in [SOURCE / "persist.sh", *SOURCE.glob("*.py")]:
                shutil.copyfile(file, repo / "unified" / file.name)
            for path, content in ((LOCKED, '{"sealed":true}\n'), (LEDGER, '{"old":true}\n')):
                file = repo / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(content)
            git(repo, "add", ".")
            git(repo, "commit", "-m", "fixture baseline")
            baseline = git(repo, "rev-parse", "HEAD").strip()
            git(repo, "push", "origin", "main")
            with (repo / LOCKED).open("a") as file:
                file.write('{"must_not_publish":true}\n')
            git(repo, "add", LOCKED)
            git(repo, "commit", "-m", "unpublished transaction")
            result = subprocess.run(
                ["bash", "unified/persist.sh", "failure"], cwd=repo,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
                     "UNIFIED_STAGE": "runner", "FAILED_STEP": "publication_failure"},
                text=True, capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(git(bare, "diff", "--name-only", baseline, "main").splitlines(), [LEDGER])
            self.assertEqual(git(bare, "show", "main:" + LOCKED), '{"sealed":true}\n')
            self.assertTrue(git(bare, "show", "main:" + LEDGER).startswith('{"old":true}\n'))
            self.assertIn('"type":"publication_failure"', git(bare, "show", "main:" + LEDGER))

    def test_committed_append_guard_rejects_bytes_replaced_after_rebase(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
            git("init", "--initial-branch=main")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            path = repo / LOCKED
            path.parent.mkdir(parents=True)
            path.write_bytes(b"sealed\n")
            git("add", ".")
            git("commit", "-m", "base")
            path.write_bytes(b"missing original\n")
            git("add", ".")
            git("commit", "-m", "unsafe")
            checked = subprocess.run(
                ["python", str(SOURCE / "check_append.py"), "--committed"],
                cwd=repo, text=True, capture_output=True,
            )
            self.assertNotEqual(checked.returncode, 0)
            self.assertIn("Refusing to rewrite existing ledger", checked.stderr)
