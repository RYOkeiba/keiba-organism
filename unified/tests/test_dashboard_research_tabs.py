"""Small offline DOM exercise for the public research tabs."""
import shutil
import subprocess
import unittest

from unified import dashboard_app


class LabRoomTests(unittest.TestCase):
    def test_room_navigation_has_two_peer_links(self):
        page = dashboard_app.training_screens()
        rooms = page.split("</nav>", 1)[0]
        self.assertIn('href="#friday">F.R.I.D.A.Y.', rooms)
        self.assertIn('href="#kairi">K.A.I.R.I.', rooms)
        self.assertIn('id="panel-kairi"', page)

# Model the narrow DOM the two tab functions need. Real browser smoke is separate.
SMOKE = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
class Element {
  constructor(tag){this.tag=tag;this.children=[];this.textContent="";}
  setAttribute(){}
  classList={add(){}};
  append(...xs){this.children.push(...xs);}
  querySelector(selector){return this.children.find(c=>c.tag===selector)||this;}
}
const page = {source:new Element("div"), "panel-brain":new Element("div"), "panel-study":new Element("div")};
page["dashboard-data"]={textContent:JSON.stringify({
 schema_version:1, races:[], strategies:[],
 kairi_research:{domain:"jra",status:"waiting_for_verified_pre_race_odds",signed_quote_races:0,
  paired_races:0,jst_days:0,diagnostic_gate:{races:30,days:8},
  collection:{created_utc:"2026-12-06T03:00:00Z",status:"partial",known:{official_fan_vote:2},added:2,attention_counts:{30:0,50:0,75:0,90:0,unrated:20}},
  candidate_templates:[{hypothesis:"発走前に公式確認できた引退予告を別検証"}]},
 models:{jra:{candidate_model:"race_relative_calibrated_v4",active_model:null,
  evaluation:{decision:"held",reason:"insufficient_paired_races",paired_races:5,jst_days:2,
   comparisons:{logistic:{log_loss:{delta:-0.125, upper:0.1}}}}}},
 study:{domains:{JRA:{eligible_settled_races:9,scored:{races:3,race_days:1,status:"判定なし（標本不足）"},
  hypotheses:[{id:"rest_interval",status:"not_replicated"}],slices:{venue:{tokyo:{races:2}}}}}},
 research_queue:[{id:"distance_course",category:"racing",assessment_period:["2026-12-06","2027-01-17"],verdicts:{}},
  {id:"rest_interval",category:"racing",verdicts:{JRA:{status:"not_replicated"}}}]
})};
page["kairi-note"]=new Element("div");
const document={getElementById:id=>page[id],createElement:tag=>new Element(tag)};
const input=fs.readFileSync(process.argv[1],"utf8");
assert.match(input,/live\(\);calendar\(\);returns\(\);brain\(\);study\(\);ops\(\);/);
const app=input.split("live();calendar();returns();brain();study();ops();")[0] + "\nbrain();study();kairiRecap(document.getElementById(\"kairi-note\"));\n};tryLoad();})();";
vm.runInNewContext(app,{document,HTMLElement:Element,console});
const txt=(x,skip=false)=>x instanceof Element ? (skip&&x.tag==="details" ? "" : x.textContent+x.children.map(k=>txt(k,skip)).join(" ")) : String(x);
const brain=page["panel-brain"], study=page["panel-study"];
assert.match(txt(brain,true),/予想は良くなった/);
assert.match(txt(brain,true),/判断にはまだ早い.*5 \/ 300レース.*2 \/ 10日.*次にすること/);
assert.doesNotMatch(txt(brain,true),/log_loss|補正した推定範囲の上限|insufficient_paired_races/);
assert.match(txt(brain,false),/詳しく見る.*log_loss.*−?0\.1250/);
assert.match(txt(brain,false),/補正した推定範囲の上限/);
assert.match(txt(study,true),/今なにを試してる.*判断に使えるレース数・開催日数が不足.*次にすること/);
assert.match(txt(study,true),/同じ競馬場での経験.*登録済み・まだ採点結果なし/);
assert.match(txt(study,true),/別の期間でも改善するとは確認できず/);
assert.doesNotMatch(txt(study,true),/2027-01-17|not_replicated|distance_course/);
assert.doesNotMatch(txt(study,false),/K\.A\.I\.R\.I\./);
assert.match(txt(study,false),/詳しく見る.*2027-01-17/);
const kairi=txt(page["kairi-note"]);
assert.match(kairi,/K\.A\.I\.R\.I\. .*中央競馬専用.*発走前の単勝オッズを待っています/);
assert.match(kairi,/0 \/ 30レース.*0 \/ 8日.*予想・採点・世代はまだありません/);
assert.match(kairi,/オッズが出る前に拾った話題.*12:00 JST.*一部の情報源.*公式ファン投票 2.*今回の追加：2件/);
assert.match(kairi,/オッズが出る前に拾った話題.*騎手の復帰・初騎乗など.*当日の市場との比較/);
assert.match(kairi,/注目度と判定理由.*30 ｜ 気になる ｜ 0件.*90 ｜ ウマいレース ｜ 保留.*判定材料なし：20レース/);
assert.match(kairi,/これから検証する仮説.*引退予告/);
"""


class ResearchTabTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "offline DOM smoke uses Node.js")
    def test_beginner_summary_separates_results_and_technical_details(self):
        output = subprocess.run(
            ["node", "-e", SMOKE, str(dashboard_app._ASSETS/"app.js")],
            text=True, capture_output=True, check=False, timeout=10,
        )
        self.assertEqual(output.returncode, 0, output.stderr)
