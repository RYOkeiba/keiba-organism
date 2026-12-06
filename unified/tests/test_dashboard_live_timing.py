"""Run the time and published-data classification helpers from the actual page."""
from pathlib import Path
import shutil
import subprocess
import unittest

ASSET = Path(__file__).resolve().parents[1] / "dashboard_assets/app.js"


@unittest.skipUnless(shutil.which("node"), "Node is needed for dashboard JavaScript")
class LiveTimingTests(unittest.TestCase):
    def test_live_status_uses_confirmed_window_and_never_fakes_publication(self):
        s = ASSET.read_text()
        js = ("const assert=require('node:assert/strict');\nconst data={};\n"
              + s[s.index("const num ="):s.index("function node(")]
              + s[s.index("const policy ="):s.index("function strategyLine(")]
              + r"""
const r={scheduled_start_utc:"2026-12-05T10:20:00Z",status:"pending",
         pre_race_snapshot_window:["2026-12-05T09:45:00Z","2026-12-05T10:15:00Z"]};
const t=s=>Date.parse("2026-12-05T"+s+":00Z");
assert.equal(isUpcoming(r,t("10:19")),true);
assert.equal(isUpcoming(r,t("10:20")),false);
assert.equal(predictionTiming(r,t("09:40")).label,"予想公開の目安");
assert.match(predictionTiming(r,t("09:40")).detail,/18:45〜19:15ごろ JST/);
assert.equal(predictionTiming(r,t("10:16")).label,"目安を経過・掲載未確認");
assert.equal(predictionTiming(r,t("10:20")).label,"この画面に公開予想なし");
assert.equal(predictionTiming({...r,status:"unconfirmed"},t("09:40")).label,"公開時刻未定");
assert.equal(predictionTiming({...r,pre_race_snapshot_window:null},t("09:40")).label,"公開時刻未定");
assert.equal(predictionTiming({...r,status:"cancelled"},t("09:40")).label,"開催取消");
const p={marks:[{number:1}],captured_utc:"2026-12-05T10:00:00Z"};
assert.equal(predictionTiming({...r,portfolios:[p]},t("10:01")).detail,"発走前の記録 19:00 JST");
assert.equal(predictionTiming({...r,portfolios:[{...p,forecast_status:"withheld_uniform"}]},t("10:01")).label,"予想公開の目安");
assert.equal(hasOfficialResult({...r,result_captured_utc:"2026-12-05T10:50:00Z"}),true);
assert.equal(isUpcoming({...r,status:"settled"},t("10:19")),false);
// A delayed result for an earlier race must rank above a newer start.
const early={...r,race_id:"early",result_captured_utc:"2026-12-05T11:20:00Z"};
const late={...r,race_id:"late",scheduled_start_utc:"2026-12-05T10:40:00Z",
            result_captured_utc:"2026-12-05T11:10:00+00:00"};
const legacy={...late,race_id:"legacy",status:"result_only",result_captured_utc:null};
assert.deepEqual([late,legacy,early].sort(newestResultFirst).map(r=>r.race_id),["early","late","legacy"]);
assert.ok(newestResultFirst({...late,result_captured_utc:early.result_captured_utc},early)<0);
assert.ok(newestResultFirst(late,{...legacy,result_captured_utc:"invalid"})<0);
assert.equal(Object.keys(policy).length,5);

const scenario={
 plan_generated_utc:"2026-12-06T04:00:00Z",
 coverage:{jra:{"2026-12-06":"published"},nar:{"2026-12-06":"published"}},
 schedule_day_counts:{"2026-12-06":{jra:2,nar:1}}
};
const at=Date.parse("2026-12-06T08:00:00Z");
const earlyWait={domain:"jra",race_id:"early",status:"locked",scheduled_start_utc:"2026-12-06T06:00:00Z"};
const lastRun={domain:"jra",race_id:"last",status:"result_only",scheduled_start_utc:"2026-12-06T07:00:00Z",
  result_captured_utc:"2026-12-06T07:30:00Z",result_sha256:"a".repeat(64),top_finish:[{place:1}]};
const cancelled={domain:"nar",race_id:"cancelled",status:"cancelled",scheduled_start_utc:"2026-12-06T10:00:00Z"};
const complete=[earlyWait,lastRun,cancelled];
assert.equal(liveMode(cancelled,at),null,"cancelled never upcoming");
assert.equal(liveMode(cancelled,Date.parse("2026-12-06T11:00:00Z")),null,"cancelled never awaiting result");
assert.equal(liveDaySummary(complete,scenario,at).state,"ended","an earlier result can remain pending");
assert.deepEqual(liveDaySummary(complete,scenario,at).cancelled,[cancelled]);
assert.equal(liveDaySummary(complete,scenario,at).pending,1);
const shared={coverage:{...scenario.coverage,day_close:{
 counts:scenario.schedule_day_counts,plan_generated_utc:scenario.plan_generated_utc
}}};
const cleanLast={...lastRun,official_finish_confirmed:true};
delete cleanLast.result_sha256;
assert.equal(liveDaySummary([earlyWait,cleanLast,cancelled],shared,at).state,"ended");
assert.equal(liveDaySummary([earlyWait,{...cleanLast,official_finish_confirmed:false},cancelled],shared,at).state,"finalPending");
assert.equal(liveDaySummary([earlyWait,{...cleanLast,result_captured_utc:"2026-12-06T09:00:00Z"},cancelled],shared,at).state,"finalPending");
assert.equal(liveDaySummary([earlyWait,{...lastRun,status:"locked",result_sha256:null},cancelled],scenario,at).state,"finalPending","no guessing last finish from the clock alone");
assert.equal(liveDaySummary([earlyWait,lastRun],scenario,at).state,"unknown","missing race fails closed");
assert.equal(liveDaySummary(complete,{...scenario,plan_generated_utc:"2026-12-05T04:00:00Z"},at).state,"unknown","old schedule fails closed");
assert.equal(liveDaySummary(complete,{...scenario,coverage:{...scenario.coverage,nar:{"2026-12-06":"partial"}}},at).state,"unknown","partial coverage fails closed");
assert.equal(liveDaySummary([earlyWait,lastRun,{...cancelled,status:"unconfirmed"}],scenario,at).state,"unknown");
assert.equal(liveDaySummary([earlyWait,lastRun,{...cancelled,status:"pending"}],scenario,at).state,"open");
assert.equal(liveDaySummary(complete.map(r=>({...r,status:"cancelled"})),scenario,at).allCancelled,true);
""")
        result = subprocess.run(["node", "-"], input=js, text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
