"""Exercise the production JST period boundaries and settlement projection."""
from pathlib import Path
import shutil
import subprocess
import unittest


ASSET = Path(__file__).resolve().parents[1] / "dashboard_assets/app.js"


@unittest.skipUnless(shutil.which("node"), "Node is needed to execute dashboard JavaScript")
class ReturnsPeriodTests(unittest.TestCase):
    def test_net_kpi_uses_currency_text_not_a_table_cell(self):
        source = ASSET.read_text(encoding="utf-8")
        js = source[source.index("const num ="):source.index("const pct =")]
        js += source[source.index("const netKpiText"):source.index("function kpi(")]
        js += """
const assert=require("node:assert/strict");
assert.equal(netKpiText(115840), "+¥115,840");
assert.equal(netKpiText(-500), "−¥500");
assert.equal(netKpiText(0), "¥0");
assert.equal(netKpiText(undefined), "未計測");
"""
        subprocess.run(["node", "-"], input=js, text=True, check=True, timeout=10)
        self.assertIn('kpi(gs,"純損益",netKpiText(t0?.net)', source)

    def test_jst_boundaries_and_filtered_portfolios(self):
        source = ASSET.read_text(encoding="utf-8")
        start = source.index("const num =")
        helper_end = source.index("function node(")
        settlement_start = source.index("function settlement(")
        settlement_end = source.index("function svgElement(")
        range_start = source.index("const returnsPeriods =")
        range_end = source.index("function returns()")
        js = ("const assert=require('node:assert/strict');\n"
              + source[start:helper_end]
              + source[settlement_start:settlement_end]
              + source[range_start:range_end]
              + r"""
const strategy="S5_adaptive_allocator";
const portfolio=(extra={})=>({strategy_id:strategy,model_role:"shadow",model_id:"m",allocation_version:"full_budget_v2",
  settlement:{stake_jpy:100,payout_jpy:260,refund_jpy:0,outcomes:[]},...extra});
const race=(race_id,start,portfolios,status="locked",domain="jra")=>
  ({race_id,scheduled_start_utc:start,portfolios,status,domain});
const races=[
  race("yesterday","2025-12-31T14:59:59Z",[portfolio()]),
  race("today","2025-12-31T15:00:00Z",[portfolio()]),
  race("pending","2026-01-01T01:00:00Z",[portfolio({settlement:null})]),
  race("missed","2026-01-01T02:00:00Z",[portfolio()],"missed_window"),
  race("duplicate","2026-01-01T03:00:00Z",[portfolio(),portfolio()]),
  race("nar","2026-01-01T04:00:00Z",[portfolio()],"settled","nar"),
  race("fixed","2026-01-01T05:00:00Z",[portfolio({strategy_id:"fixed100"})]),
  race("refunded","2026-01-01T06:00:00Z",[portfolio({settlement:{stake_jpy:100,payout_jpy:0,refund_jpy:100}})],"cancelled"),
  race("tomorrow","2026-01-01T15:00:00Z",[portfolio()]),
];
const today="2026-01-01";
const days=races.map(r=>day(getStart(r)));
assert.deepEqual(returnsRange("1",today,days),["2026-01-01","2026-01-01"]);
assert.deepEqual(returnsRange("7",today,days),["2025-12-26","2026-01-01"]);
assert.deepEqual(returnsRange("30",today,days),["2025-12-03","2026-01-01"]);
assert.deepEqual(returnsRange("90",today,days),["2025-10-04","2026-01-01"]);
assert.deepEqual(returnsRange("all",today,days),["2025-12-31","2026-01-01"]);
assert.deepEqual(returnsRange("all",today,[]),[null,null]);
const choose=(period,id=strategy)=>returnsSelection(races,...returnsRange(period,today,days),"jra","shadow","m","full_budget_v2",id);
const upcomingOnly={...races.find(x=>x.portfolios.length),domain:"jra",status:"pending",scheduled_start_utc:today+"T10:00:00Z",
                    portfolios:[{strategy_id:strategy,model_role:"shadow",model_id:"m",allocation_version:"full_budget_v2"}]};
assert.equal(returnsSelection([upcomingOnly],today,today,"jra","shadow","m","full_budget_v2",strategy,Date.parse(today+"T09:59:59Z")).pending,0);
assert.equal(returnsSelection([upcomingOnly],today,today,"jra","shadow","m","full_budget_v2",strategy,Date.parse(today+"T10:00:00Z")).pending,1);

const one=choose("1");
assert.deepEqual(one.rows.map(x=>x.r.race_id),["today","refunded"]);
assert.equal(one.pending,1);
assert.equal(one.ambiguous,1);
assert.equal(roi(sum(one.rows)),160);
assert.equal(series(one.rows).rollingHit.at(-1),null);
assert.deepEqual(choose("7").rows.map(x=>x.r.race_id),["yesterday","today","refunded"]);
assert.deepEqual(choose("1","fixed100").rows.map(x=>x.r.race_id),["fixed"]);
""")
        result = subprocess.run(["node", "-"], input=js, text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
