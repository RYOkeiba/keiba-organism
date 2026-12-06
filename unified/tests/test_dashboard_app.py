import json
import re
import shutil
import subprocess
import unittest
from html.parser import HTMLParser

from unified import dashboard_app as app


def ratio(lighter, darker):
    def light(hex_):
        rgb = [int(hex_[i:i+2], 16)/255 for i in (0, 2, 4)]
        rgb = [x/12.92 if x <= 0.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
        return sum(x*y for x,y in zip(rgb,(.2126,.7152,.0722)))
    a,b = sorted((light(lighter), light(darker)), reverse=True)
    return (a+.05)/(b+.05)


class Structure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,dict(attrs)))


class DashboardAppTests(unittest.TestCase):
    def test_gate_badges_meet_aa(self):
        css = (app._ASSETS/"app.css").read_text()
        gates = re.findall(r"\.g([1-8])\{background:#([a-f0-9]+);color:#([a-f0-9]+)", css)
        self.assertEqual(len(gates), 8)
        for n, back, fg in gates:
            with self.subTest(gate=n):
                self.assertGreaterEqual(ratio(back.ljust(6, back[0]), fg.ljust(6, fg[0])), 4.5)

    def test_three_tabs_keyboard_dom_and_fallback(self):
        page = app.enhance('<main><table><tr><td>互換集計</td></tr></table></main>',
                           {"schema_version":1, "races":[], "strategies":[]})
        p = Structure()
        p.feed(page)
        tabs = [d for t,d in p.tags if t=="button" and d.get("role")=="tab"]
        self.assertEqual([d["id"] for d in tabs], ["tab-live","tab-returns","tab-friday"])
        panels = {d.get("id"): d for t,d in p.tags if d.get("role")=="tabpanel"}
        self.assertNotIn("panel-calendar", panels)
        self.assertIn('calendar:"live"',page)
        for tab in tabs:
            self.assertEqual(panels[tab["aria-controls"]]["aria-labelledby"],tab["id"])
        for element in ("ops-link", "panel-ops", "panel-study", "panel-brain"):
            self.assertTrue(any(d.get("id")==element for _,d in p.tags))
        self.assertIn('<main id="archive"><h2>互換テーブル</h2><table>',page)
        self.assertFalse(any(d.get("src") for t,d in p.tags if t=="script"))
        self.assertNotIn("fetch(",page)

    def test_s6_hidden_without_erasing_embedded_history(self):
        payload = {"schema_version": 1, "races": [], "strategies": [{"strategy_id": "S6_equalized_win"}]}
        page = app.render(payload, fallback_html="<table><tr><td>S3</td></tr><tr><td>S6_equalized_win</td></tr></table>")
        fallback, serialized = page.split('id="dashboard-data">', 1)
        self.assertIn("<tr><td>S3</td></tr>", fallback)
        self.assertNotIn("<td>S6_equalized_win</td>", fallback)
        self.assertEqual(json.loads(serialized.split("</script>", 1)[0]), payload)
        js = (app._ASSETS/"app.js").read_text()
        self.assertNotIn("S6_equalized_win", js.split("const mainStrategies", 1)[1].split("const archivedChoices", 1)[0])
        self.assertIn("data.strategies.filter(m=>!researchStrategy(sid(m))", js)

    def test_refresh_link_and_status_are_accessible(self):
        page = app.render({"schema_version":1, "races":[], "strategies":[]})
        p = Structure()
        p.feed(page)
        self.assertTrue(any(t == "a" and d.get("id") == "dash-refresh" for t,d in p.tags))
        self.assertTrue(any(d.get("id") == "refresh-status" and d.get("role") == "status" for _,d in p.tags))
        self.assertIn('sessionStorage.setItem(updateKey', page)
        self.assertIn('url.hash=view()', page)

    @unittest.skipUnless(shutil.which("node"), "race-state tests use Node")
    def test_live_statuses_keep_unfetched_results_out_of_official_results(self):
        js = (app._ASSETS/"app.js").read_text()
        function = "function liveMode(" + js.split("function liveMode(", 1)[1].split("\n}", 1)[0] + "\n}"
        harness = r"""
const assert=require("node:assert/strict");
const getStart=r=>r.start, hasOfficialResult=r=>Boolean(r.official);
const at=Date.parse("2026-12-06T01:00:00Z");
const race={start:"2026-12-06T01:00:00Z"};
assert.equal(liveMode(race,at-1),"upcoming");
assert.equal(liveMode(race,at),"judging");
assert.equal(liveMode({...race,official:true},at),"results");
assert.equal(liveMode({...race,status:"cancelled"},at),null);
assert.equal(liveMode({...race,status:"unconfirmed"},at),null);
assert.equal(liveMode({start:"unknown"},at),null);
"""
        subprocess.run(["node","-e",function+harness],check=True,timeout=10)
        self.assertIn('[["upcoming","これから"],["judging","判定待ち"],["results","結果"]]',js)

    @unittest.skipUnless(shutil.which("node"), "Node needed for incident classification")
    def test_incident_disposition_requires_evidence_and_never_backfills(self):
        js = (app._ASSETS/"app.js").read_text()
        helper = js[js.index("function incidentDisposition"):js.index("function ops(){")]
        script = r"""
const assert=require("node:assert/strict");
const getStart=r=>r.scheduled_start_utc, hasOfficialResult=r=>r.official===true;
const stamp=s=>Date.parse("2026-12-06T"+s+":00Z");
const failure={captured_utc:"2026-12-06T02:00:00Z"};
const capture={...failure,stage:"capture",scheduled_start_utc:"2026-12-06T03:00:00Z"};
const publish={...failure,stage:"runner",type:"publication_failure"};
assert.equal(incidentDisposition(capture,null,stamp("02:50"),NaN),"open");
assert.equal(incidentDisposition(capture,null,stamp("03:00"),NaN),"missed");
assert.equal(incidentDisposition(capture,{pre_race_valid:true},stamp("03:05"),NaN),"resolved");
assert.equal(incidentDisposition(publish,null,stamp("04:00"),NaN),"open");
assert.equal(incidentDisposition(publish,null,stamp("04:00"),stamp("03:00")),"published");
assert.equal(incidentDisposition({...publish,type:"test_failure"},null,stamp("04:00"),stamp("03:00")),"open");
assert.equal(incidentDisposition({...failure,stage:"settle"},{official:true,status:"result_only"},stamp("04:00"),NaN),"open");
assert.equal(incidentDisposition({...failure,stage:"settle"},{official:true,status:"settled"},stamp("04:00"),NaN),"resolved");
"""
        subprocess.run(["node","-e",helper+script],check=True,timeout=10)

    def test_theme_and_friday_are_embedded(self):
        page = app.render({"schema_version":1, "races":[], "strategies":[]})
        self.assertIn("prefers-color-scheme:dark", page)
        self.assertIn('id="theme-mode"', page)
        self.assertIn('data:image/webp;base64,UklGR', page)
        self.assertIn("採点済み", page)
        self.assertIn("学習ノート｜直近のStudy", page)
        self.assertIn("詳細：これまでに学習したこと", page)
        self.assertIn("どの情報が役立つかは判断できません", page)
        self.assertIn("実行中かどうかは未確認", page)

    def test_json_escapes_script_termination_without_data_loss(self):
        payload = {"bad":"</script><img src=x>&\u2028\u2029"}
        escaped = app.embed_json(payload)
        self.assertNotRegex(escaped, "[<>&\u2028\u2029]")
        self.assertEqual(json.loads(escaped),payload)
        with self.assertRaises(ValueError):
            app.embed_json({"bad":float("nan")})

    def test_fixed_100_is_only_a_returns_comparison(self):
        js = (app._ASSETS/"app.js").read_text()
        live = js.split("function live()", 1)[1].split("function settlement", 1)[0]
        performance = js.split("function returns()", 1)[1].split("function brain()", 1)[0]
        self.assertIn('strategyPicker(f,"表示戦略",draw,readDefaultStrategy())', live)
        self.assertNotIn('固定100円', live)
        self.assertNotIn('comparisonChoices', live)
        self.assertIn('strategyPicker(f,"戦略",draw,readDefaultStrategy())', performance)
        self.assertIn('詳細フィルター', performance)
        self.assertNotIn('研究用', live)
        self.assertNotIn('研究用', performance)
        self.assertIn('固定100円（比較用）を表示', performance)
        for label in ("純損益","回収率","的中／精算","判定待ち"):
            self.assertIn('kpi(gs,"'+label+'"', performance)
        self.assertIn('researchOutput.append(archive)', performance)
        self.assertIn('const defaultStrategy = "S3_quinella_wide_focus";', js)
        self.assertIn('固定100円（比較用）', js)
        self.assertIn('ps.filter(x=>sid(x)!=="fixed100")', js)
