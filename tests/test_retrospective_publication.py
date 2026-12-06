import subprocess as s,tempfile
import unittest
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/"scripts/push_retrospective.sh"

def run(d,*args,ok=True):
 r=s.run(args,cwd=d,text=True,capture_output=True)
 if ok and r.returncode: raise AssertionError((args,r.stdout,r.stderr))
 return r
def scenario(change,expect,fail_verifier=False):
 with tempfile.TemporaryDirectory() as td:
  p=Path(td)
  for x in ["remote","core","legacy"]: (p/x).mkdir()
  git=lambda d,*a,**kw:run(p/d,"git",*a,**kw)
  git("remote","init","--bare","--initial-branch=main")
  git("core","init","--initial-branch=main")
  git("core","remote","add","origin",str(p/"remote"))
  git("core","config","user.name","fixture")
  git("core","config","user.email","fixture@example.invalid")
  (p/"core"/"verify_ledgers.py").write_text("raise SystemExit("+str(int(fail_verifier))+")")
  (p/"core"/"legacy.txt").write_text("original")
  git("core","add","."); git("core","commit","-m","original"); git("core","push","origin","main")
  git("legacy","clone",str(p/"remote"),".")
  git("legacy","config","user.name","fixture")
  git("legacy","config","user.email","fixture@example.invalid")
  if change:
   f=p/"core"/change
   f.parent.mkdir(parents=True,exist_ok=True); f.write_text("new")
   git("core","add","."); git("core","commit","-m","parallel"); git("core","push","origin","main")
  (p/"legacy"/"append.txt").write_text("candidate")
  git("legacy","add","."); git("legacy","commit","-m","append")
  r=run(p/"legacy","bash",str(SCRIPT),ok=False)
  assert (r.returncode==0)==expect,(r.stdout,r.stderr)
  remote=git("remote","ls-tree","-r","--name-only","main").stdout.splitlines()
  assert ("append.txt" in remote)==expect
  assert not change or change in remote

class RetrospectivePublicationTests(unittest.TestCase):
    def test_clean_publish(self):
        scenario(None,True)

    def test_parallel_public_feed_is_preserved(self):
        scenario("unified/docs/race-live.json",True)

    def test_overlapping_legacy_change_is_left_intact(self):
        scenario("legacy.txt",False)

    def test_changed_unified_policy_is_not_an_output_only_conflict(self):
        scenario("unified/policy.json",False)

    def test_invalid_rebased_ledger_is_not_published(self):
        scenario("unified/docs/race-live.json",False,True)
