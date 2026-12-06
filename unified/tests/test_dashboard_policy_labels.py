"""Exercise policy/default helpers from the served dashboard asset."""
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("node"), "Node is needed for dashboard JavaScript")
class DashboardPolicyLabels(unittest.TestCase):
    def test_numbered_policy_is_version_aware_and_result_preferences_allowlisted(self):
        source=(Path(__file__).resolve().parents[1]/"dashboard_assets/app.js").read_text()
        script=("const assert=require('node:assert/strict');\n"
                +source[source.index("const num ="):source.index("function node(")]
                +source[source.index("const mainStrategies"):source.index("const publishedAt")]
                +r"""
let choice='unexpected';
const localStorage={getItem:k=>choice};
assert.equal(readDefaultStrategy(),"S3_quinella_wide_focus");
choice="S4_trio_leverage";
assert.equal(readDefaultStrategy(),canonicalS4);
choice="S7_place_equalized";
assert.equal(readDefaultStrategy(),choice);
assert.equal(resultOnly(choice),true);
assert.match(allocationLabel(choice),/^5頭複勝｜/);
assert.match(allocationLabel("S6_equalized_win"),/^単勝の払戻均等化｜発走前単勝オッズ/);
assert.match(allocationLabel(mainStrategies[0],"full_budget_v2"),/三連複/);
assert.doesNotMatch(allocationLabel(mainStrategies[0],"full_budget_v3"),/三連複/);
assert.match(allocationLabel(mainStrategies[3],"full_budget_v3"),/◎▲10%/);
assert.match(allocationLabel(mainStrategies[3],"full_budget_v2"),/^旧配分（三連複など）.*三連複/);
assert.match(allocationLabel(canonicalS4),/^三連単ボックス｜印の5頭の1〜3着を全順序で組み合わせる$/);
assert.doesNotMatch(allocationLabel(canonicalS4),/三連複/);
assert.deepEqual(visibleChoices().map(([id])=>short(id)),["複勝","馬連・ワイド","三連単ボックス","5頭複勝"]);
assert.ok(visibleChoices().every(([,x])=>!/^S\d/.test(x)));
for(const id of ["S1_equal_5types","S5_adaptive_allocator","S6_equalized_win"]){
  choice=id;
  assert.equal(readDefaultStrategy(),"S3_quinella_wide_focus");
  assert.ok(!visibleChoices().some(([id])=>id===choice));
  assert.notEqual(allocationPolicy(id),"買い方の記録なし");
}
assert.match(modelAllocationLabel("race_relative_calibrated_v4","fixed100"),/比較モデル v4.*各100円/);
assert.match(modelResearchLabel("race_relative_calibrated_v4"),/予想・採点用/);
""")
        result=subprocess.run(["node","-"],input=script,text=True,capture_output=True,check=False)
        self.assertEqual(result.returncode,0,result.stderr)
