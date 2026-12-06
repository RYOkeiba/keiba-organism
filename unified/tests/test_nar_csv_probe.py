import csv
from datetime import datetime, timezone
from email.message import Message
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile
from unittest.mock import Mock

from unified import nar_csv_probe as probe


def csv_data(column, row):
    file = io.StringIO()
    writer = csv.DictWriter(file, column)
    writer.writeheader()
    writer.writerow(row)
    return file.getvalue().encode("utf-8-sig")


class ProbeTests(unittest.TestCase):
    def test_offline_fixture_is_read_only_and_rejects_postrace_fields(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            at=probe.stamp("2026-12-06T05:21:00+00:00")
            for label in ("Race","Odds"):
                (root/f"{label}.retrieved").write_text(at.isoformat())
                (root/f"{label}.headers").write_text(f'filename="20261206_{int(at.timestamp())}_{label.lower()}.zip"')
            identity={"競馬場":"高知","競走年月日":"20261206","レース番号":"1"}
            racelist=identity|{"発走時刻":"1455","頭数":"1"}
            horse=identity|{"馬番":"1","馬名":"Test","人気":"1"}|dict.fromkeys(probe.POST,"")
            odds=identity|{"賭式":"単勝","番号1":"1","番号2":"","番号3":"","オッズ":"5"}
            def race_zip():
                with ZipFile(root/"Race.zip","w") as z:
                    z.writestr("20261206_racelist.csv",csv_data(list(racelist),racelist))
                    z.writestr("20261206_horselist.csv",csv_data(list(horse),horse))
                    z.writestr("20261206_payback.csv",",".join([*identity,*probe.PAID])+"\n")
            race_zip()
            with ZipFile(root/"Odds.zip","w") as z:
                z.writestr("20261206_odds.csv",csv_data(list(odds),odds))
            (root/"snapshots.jsonl").write_text("")
            (root/"results.jsonl").write_text("")
            (root/"plan.json").write_text(json.dumps({"races":[{"race_id":"nar-20261206-31-01","domain":"nar","cancelled":False,"scheduled_start_utc":"2026-12-06T05:55:00+00:00","pre_race_snapshot_window":["2026-12-06T05:20:00+00:00","2026-12-06T05:50:00+00:00"]}]}))
            before={f.name:f.read_bytes() for f in root.iterdir()}
            report=probe.report(probe.compare(root))
            self.assertEqual(report["cards_observed_in_capture_window"],1)
            self.assertEqual(report["complete_prestart_win_odds"],1)
            self.assertFalse(report["refunds_verified"])
            self.assertNotIn("Test",json.dumps(report))
            self.assertEqual({f.name:f.read_bytes() for f in root.iterdir()},before)
            horse["着順"]="1"
            race_zip()
            self.assertEqual(probe.report(probe.compare(root))["cards_observed_in_capture_window"],0)
            (root/"Race.retrieved").write_text("2026-12-06T05:20:59+00:00")
            with self.assertRaisesRegex(ValueError,"future"):
                probe.compare(root)

    def test_download_is_single_official_request_and_never_follows_mismatch(self):
        with TemporaryDirectory() as temp:
            response=Mock()
            response.__enter__=Mock(return_value=response)
            response.__exit__=Mock(return_value=False)
            response.status=200
            response.geturl.return_value=probe.ENDPOINT.format("Race")
            response.headers=Message()
            response.headers["Content-Type"]="application/zip"
            response.read.return_value=b"PK-fake"
            opener=Mock()
            opener.open.return_value=response
            probe.collect(Path(temp),"Race",opener=opener,clock=lambda:datetime.now(timezone.utc))
            self.assertEqual(opener.open.call_count,1)
            self.assertEqual(opener.open.call_args.args[0].full_url,probe.ENDPOINT.format("Race"))
            self.assertEqual(Path(temp,"Race.zip").read_bytes(),b"PK-fake")
            response.geturl.return_value="https://example.org/"
            with self.assertRaises(ValueError):
                probe.collect(Path(temp),"Odds",opener=opener,clock=lambda:datetime.now(timezone.utc))
            self.assertFalse(Path(temp,"Odds.zip").exists())

    def test_dead_heat_combinations_and_special_payout_fail_closed(self):
        rows=[{"単勝組番":"1","単勝払戻金（円）":"230"},{"単勝組番":"2","単勝払戻金（円）":"610"}]
        self.assertEqual(probe.market_pairs(rows,"win"),{((1,),230),((2,),610)})
        rows[-1]["単勝払戻金（円）"]="特払"
        self.assertIsNone(probe.market_pairs(rows,"win"))
