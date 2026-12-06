"""Test payout/selection predicates from the rendered JavaScript, not reimplemented ones."""
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("node"), "Node is needed for dashboard JavaScript")
class DashboardResultFilters(unittest.TestCase):
    def test_payout_excludes_refunds_accepts_owner_evidence_and_uses_or(self):
        source=(Path(__file__).resolve().parents[1]/"dashboard_assets/app.js").read_text()
        script=("const assert=require('node:assert/strict');\n"
                +source[source.index("const num ="):source.index("function node(")]
                +source[source.index("const mainStrategies"):source.index("const publishedAt")]
                +source[source.index("function studyStrategy"):source.index("function card(")]
                +source[source.index("function settlement("):source.index("function series(")]
                +r"""
const s1=mainStrategies[0],s2=mainStrategies[1],s3=mainStrategies[2],s7="S7_place_equalized";
const start="2026-12-06T07:00:00Z";
const race=(id,...portfolios)=>({domain:"jra",race_id:id,scheduled_start_utc:start,portfolios});
const p=(id,payout,refund=0)=>({strategy_id:id,settlement:{stake_jpy:100,payout_jpy:payout,refund_jpy:refund}});
const refunds=race("refunds",p(s1,0,100));
const one=race("one",p(s1,250),p(s2,0));
const both=race("both",p(s1,150),p(s2,300));
const other=race("other",p(s3,800));
const owner=race("owner");
assert.equal(resultHasPayout(refunds,[s1]),false);
assert.deepEqual(filterResultRaces([refunds,one,both,both,other],[s1,s2],"paid"),[one,both]);
assert.deepEqual(filterResultRaces([refunds,one,both,other],[s1,s2],"all"),[refunds,one,both,other]);
assert.equal(resultHasPayout(owner,[s7]),false);
ownerStudies.set(studyKey("owner",start,s7),["owner",start,100,210,0,0,0,1,2,3,4,5]);
assert.equal(resultHasPayout(owner,[s1,s7]),true);
assert.equal(resultHasPayout(owner,[s1]),false);
ownerStudies.set(studyKey("owner",start,s7),["owner",start,100,0,100,0,0,1,2,3,4,5]);
assert.equal(resultHasPayout(owner,[s7]),false);
const negative=race("negative",p(s1,80,30),p(s2,0));
const even=race("even",p(s1,100,50));
const pure=race("plus",p(s1,101));
const zeroStake=race("not-a-bet",{strategy_id:s1,settlement:{stake_jpy:0,payout_jpy:200,refund_jpy:0}});
assert.deepEqual(filterResultRaces([negative,even,pure,zeroStake,refunds],[s1],"paid"),[negative,even,pure,zeroStake]);
assert.deepEqual(filterResultRaces([negative,even,pure,zeroStake,refunds,one,other],[s1,s2],"profit"),[pure,one]);
ownerStudies.set(studyKey("owner",start,s7),["owner",start,100,100,40,0,0,1,2,3,4,5]);
assert.equal(resultHasPayout(owner,[s7],"profit"),false);
ownerStudies.set(studyKey("owner",start,s7),["owner",start,100,101,0,0,0,1,2,3,4,5]);
assert.equal(resultHasPayout(owner,[s1,s7],"profit"),true);
const g=r=>r.race_id==="one"||r.race_id==="refunds";
assert.deepEqual(filterResultRaces([refunds,one,pure,one],[s1,s2],"all","selected",g),[refunds,one]);
assert.deepEqual(filterResultRaces([refunds,one,pure],[s1,s2],"profit","selected",g),[one]);
assert.deepEqual(filterResultRaces([refunds,one,pure],[s1,s2],"all","unmarked",g),[pure]);
assert.deepEqual(filterResultRaces([refunds,one,pure],[s1,s2],"all","selected",null),[refunds,one,pure]);
""")
        result=subprocess.run(["node","-"],input=script,text=True,capture_output=True,check=False)
        self.assertEqual(result.returncode,0,result.stderr)
