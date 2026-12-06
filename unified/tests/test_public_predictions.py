import unittest
from unified.public_predictions import ARCHIVE, FEED, PUBLICATION_WORKFLOW, project, publication_provenance, publish
from pathlib import Path
from tempfile import TemporaryDirectory
import json
from unittest.mock import patch


class PublicPredictionsTest(unittest.TestCase):
    def fixture(self):
        p={"strategy_id":"fixed100","forecast_status":"published","model_id":"candidate",
           "captured_utc":"2026-12-06T00:14:00+00:00","tickets":["SECRET_TICKET"],"marks":[
               {"mark":"◎","horse_name":"<Horse>","number":2,"probability":0.7},
               {"mark":"○","horse_name":"Other","number":1,"probability":0.3}]}
        r={"domain":"jra","race_id":"one","race_no":1,"venue":"阪神","scheduled_start_utc":"2026-12-06T00:40:00+00:00",
           "status":"locked","pre_race_valid":True,
           "pre_race_snapshot_window":["2026-12-06T00:05:00+00:00","2026-12-06T00:35:00+00:00"],
           "portfolios":[p],"internal":{"PRIVATE_LEDGER":"yes"}}
        return {"generated_at":"2026-12-06T00:15:00+00:00","races":[r]}

    def test_publish_is_allowlisted_for_public_site(self):
        early=self.fixture()
        v=project(early)
        self.assertEqual(v["date"],"2026-12-06")
        self.assertEqual(v["races"][0]["venue"],"阪神")
        self.assertEqual(v["races"][0]["prediction"]["marks"][0]["name"],"<Horse>")
        for secret in ("PRIVATE_LEDGER","SECRET_TICKET","candidate","probability","unified_tips_roi","note"):
            self.assertNotIn(secret,repr(v))
        self.assertEqual(v["races"][0]["prediction"]["marks"][0]["number"],2)

    def test_known_race_metadata_is_public_but_not_full_roster(self):
        d = self.fixture()
        d["races"][0].update(race_id="202607040211",grade="G1",surface="dirt",distance=1800,
            runners=[{"number":1,"horse_name":"Secret1","weight_carried":54},{"number":2,"horse_name":"Secret2"}])
        row = project(d)["races"][0]
        self.assertEqual([(key,row[key]) for key in ("name","grade","surface","distance","field_size")],
          [("name","チャンピオンズカップ"),("grade","G1"),("surface","dirt"),("distance",1800),("field_size",2)])
        self.assertNotIn("runners",row)
        self.assertNotIn("Secret1",repr(row))
        d["races"][0]["pre_race_valid"]=False
        self.assertNotIn("field_size",project(d)["races"][0])

    def test_never_backfill_and_preserve_early_marks_after_result(self):
        early=self.fixture()
        v=project(early)
        later=self.fixture()
        later.update(generated_at="2026-12-06T01:11:00+00:00")
        later["races"][0].update(status="settled",result_sha256="a"*64,
           result_captured_utc="2026-12-06T01:10:00+00:00",top_finish=[{"place":1,"number":2,"horse_name":"Winner"}])
        self.assertIsNone(project(later)["races"][0]["prediction"])
        end=project(later,v)
        self.assertEqual(end["races"][0]["prediction"],v["races"][0]["prediction"])
        self.assertEqual(end["races"][0]["finish"][0]["number"],2)

    def test_cancelled_card_suppresses_obsolete_marks_and_finish_without_mutating_source(self):
        published=project(self.fixture())
        later=self.fixture()
        source=later["races"][0]
        later["generated_at"]="2026-12-06T01:11:00+00:00"
        source.update(status="cancelled",result_sha256="a"*64,
            result_captured_utc="2026-12-06T01:10:00+00:00",top_finish=[{"place":1,"number":2}])
        cancelled=project(later,published)["races"][0]
        self.assertEqual(cancelled["id"],published["races"][0]["id"])
        self.assertTrue(cancelled["cancelled"])
        self.assertIsNone(cancelled["prediction"])
        self.assertEqual(cancelled["finish"],[])
        self.assertTrue(published["races"][0]["prediction"]["marks"])
        self.assertEqual(source["portfolios"][0]["tickets"],["SECRET_TICKET"])

    def test_tie_missed_and_prelaunch_not_shown(self):
        early=self.fixture()
        early["races"][0]["portfolios"][0]["marks"][0]["probability"]=0.3
        self.assertIsNone(project(early)["races"][0]["prediction"])
        early["races"][0]["pre_race_valid"]=False
        self.assertIsNone(project(early)["races"][0]["prediction"])
        early.update(generated_at="2026-12-05T14:00:00+00:00")
        self.assertEqual(project(early)["date"],"2026-12-06")
        self.assertIsNone(project(early)["races"][0]["prediction"])

    def test_past_race_keeps_early_marks_and_accepts_only_official_results(self):
        first=self.fixture()
        second=self.fixture()
        second["generated_at"]="2026-12-07T00:00:00+00:00"
        second["races"][0].update(status="settled",result_sha256="a"*64,
            result_captured_utc="2026-12-06T01:10:00+00:00",
            top_finish=[{"place":1,"number":2,"horse_name":"Winner"}])
        with TemporaryDirectory() as d:
            root=Path(d)
            publish(root,first)
            record=root/ARCHIVE/"2026-12-06.json"
            original=json.loads(record.read_text())["races"][0]["prediction"]
            publish(root,second)
            result=json.loads(record.read_text())["races"][0]
            self.assertEqual(result["prediction"],original)
            self.assertEqual(result["finish"][0]["place"],1)
            saved=record.read_bytes()
            second["races"]=[]
            publish(root,second)
            self.assertEqual(record.read_bytes(),saved)


    def test_public_bytes_do_not_change_on_clock_only_refresh(self):
        first=self.fixture()
        second=self.fixture()
        second["generated_at"]="2026-12-06T00:16:00+00:00"
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            publish(root,first)
            archive=root/ARCHIVE/"2026-12-06.json"
            originals=((root/FEED).read_bytes(),archive.read_bytes())
            publish(root,second)
            self.assertEqual(((root/FEED).read_bytes(),archive.read_bytes()),originals)
            self.assertFalse((root/"docs/race-live.html").exists())
            second["generated_at"]="2026-12-06T01:12:00+00:00"
            second["races"][0].update(status="settled",result_sha256="a"*64,
                result_captured_utc="2026-12-06T01:11:00+00:00",top_finish=[{"place":1,"number":2}])
            publish(root,second)
            self.assertEqual(json.loads((root/FEED).read_text())["races"][0]["finish"][0]["number"],2)
            self.assertEqual(json.loads(archive.read_text())["races"][0]["prediction"],
                             json.loads(originals[1])["races"][0]["prediction"])

    def test_publication_sources_are_distinct_and_allowlisted(self):
        env={"GITHUB_ACTIONS":"true","GITHUB_WORKFLOW_REF":PUBLICATION_WORKFLOW,
             "GITHUB_RUN_ID":"20000000000","GITHUB_RUN_ATTEMPT":"1","GH_TOKEN":"do-not-publish"}
        for event,pulse,attempt,source in (
            ("schedule","native_schedule","1","native_schedule"),
            ("schedule","schedule_rerun","2","schedule_rerun"),
            ("workflow_dispatch","manual_dispatch","1","dispatch"),
            ("workflow_run","workflow_run_fallback","1","workflow_run_fallback"),
        ):
            with self.subTest(event=event,attempt=attempt):
                values=env|{"GITHUB_EVENT_NAME":event,"PUBLIC_FEED_PULSE":pulse,
                            "GITHUB_RUN_ATTEMPT":attempt}
                self.assertEqual(publication_provenance(values),
                                 {"event":event,"source":source,"run_id":"20000000000","run_attempt":int(attempt)})
        self.assertEqual(publication_provenance({}),{"source":"unattributed"})
        bad=env|{"GITHUB_EVENT_NAME":"schedule","PUBLIC_FEED_PULSE":"manual_dispatch"}
        self.assertEqual(publication_provenance(bad),{"source":"unattributed"})
        correct=bad|{"PUBLIC_FEED_PULSE":"native_schedule"}
        for changes in ({"GITHUB_RUN_ID":"../../test"},{"GITHUB_RUN_ATTEMPT":"2"},
                        {"GITHUB_WORKFLOW_REF":PUBLICATION_WORKFLOW.replace("main","test")}):
            self.assertEqual(publication_provenance(correct|changes),{"source":"unattributed"})

    def test_clock_only_retry_cannot_replace_publication_source(self):
        base={"GITHUB_ACTIONS":"true","GITHUB_WORKFLOW_REF":PUBLICATION_WORKFLOW,
              "GITHUB_RUN_ATTEMPT":"1"}
        manual=base | {"GITHUB_EVENT_NAME":"workflow_dispatch","PUBLIC_FEED_PULSE":"manual_dispatch",
                       "GITHUB_RUN_ID":"111"}
        scheduled=base | {"GITHUB_EVENT_NAME":"schedule","PUBLIC_FEED_PULSE":"native_schedule",
                          "GITHUB_RUN_ID":"222"}
        d=self.fixture()
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            with patch.dict("os.environ",manual,clear=True):
                publish(root,d)
            live=root/FEED
            archive=root/ARCHIVE/"2026-12-06.json"
            original=live.read_bytes()
            self.assertEqual(json.loads(original)["publication"]["source"],"dispatch")
            with patch.dict("os.environ",scheduled,clear=True):
                d["generated_at"]="2026-12-06T00:16:00+00:00"
                publish(root,d)
                self.assertEqual(live.read_bytes(),original)
                self.assertEqual(archive.read_bytes(),original)
                d["generated_at"]="2026-12-07T00:00:00+00:00"
                d["races"][0].update(status="settled",result_sha256="b"*64,
                    result_captured_utc="2026-12-06T01:10:00+00:00",top_finish=[{"place":1,"number":2}])
                publish(root,d)
            self.assertEqual(json.loads(live.read_text())["publication"]["run_id"],"222")
            self.assertEqual(json.loads(archive.read_text())["publication"]["source"],"native_schedule")
