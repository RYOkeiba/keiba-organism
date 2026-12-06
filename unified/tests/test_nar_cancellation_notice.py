from datetime import date, datetime, timedelta, UTC
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unified import core as c, nar, pipeline

DAY=date(2026,12,6)
AT=datetime(2026,12,6,9,25,tzinfo=UTC)

def notice(text, venue="高知", day="2026年12月6日"):
    return ('<section class="earlyWarning"><div class="message">'+text+
            '</div></section><section class="raceTable"><table><tr><td>'+day+
            venue+'競馬当日メニュー</td></tr></table></section>')

def race(venue,n,d=DAY):
    tick=datetime(d.year,d.month,d.day,7,35,tzinfo=UTC)+timedelta(minutes=30*(n-4))
    return c.task({"domain":"nar","venue_code":venue,"race_number":n,
                   "race_id":f"nar-{d:%Y%m%d}-{venue}-{n:02d}","grade":"unclassified","surface":"dirt",
                   "distance":1300,"scheduled_start_utc":tick.isoformat(),
                   "scheduled_start_jst":tick.astimezone(c.JST).isoformat(),"cancelled":False})

class OfficialNoticeTests(unittest.TestCase):
    def test_exact_confirmed_notice_detects_including_full_width_and_dated_venue(self):
        s=notice('12/6（日）の高知競馬第４競走以降は、落雷の影響により取り止めとなりました。')
        self.assertEqual(nar.announced_cancellation_start(lambda _:s,DAY,'31'),4)
        s=notice('2026年12月6日（日）の佐賀競馬第4競走以降は、天候不良のため取り止めとなりました。','佐賀')
        self.assertEqual(nar.announced_cancellation_start(lambda _:s,DAY,'32'),4)

    def test_missing_conflicting_wrong_date_venue_and_possible_not_confirmed(self):
        negatives=[
            ('12/5（土）の高知競馬第4競走以降は、落雷で中止となりました。','高知','2026年12月6日'),
            ('12/6（日）の佐賀競馬第4競走以降は、落雷で中止となりました。','高知','2026年12月6日'),
            ('12/6（日）の高知競馬第4競走以降は、取り止めとなる可能性があります。','高知','2026年12月6日'),
            ('現在調整中のためレース成績はありません','高知','2026年12月6日'),
            ('12/6（日）の高知競馬第4競走以降は、落雷で中止となりました。','高知','2026年12月5日')]
        for wording,v,d in negatives:
            self.assertIsNone(nar.announced_cancellation_start(lambda _:notice(wording,v,d),DAY,'31'))
        s=notice('12/6（日）の高知競馬第4競走以降は、落雷で中止となりました。')
        s+=notice('12/6（日）の高知競馬第5競走以降は、落雷で中止となりました。').split('</section>',1)[0]+'</section>'
        self.assertIsNone(nar.announced_cancellation_start(lambda _:s,DAY,'31'))

    def test_reconcile_is_once_exact_revision_nonmonotone_result_proof_preserved(self):
        fixture=[race('31',3),race('31',4),race('31',5),race('32',4),race('31',4,DAY+timedelta(days=1))]
        p=c.signed({"races":fixture,"generated_utc":c.iso(AT-timedelta(hours=1))})
        class Provider:
            def announced_cancellation_start(self,fetch,day,venue):
                self.asserted=(day,venue)
                return 4 if venue=='31' else None
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            c.write_json(root/c.PLAN,p)
            first,changed=pipeline.reconcile_nar_cancellations(root,p,Provider(),None,AT,lambda:AT,{})
            self.assertTrue(changed)
            self.assertEqual([r["cancelled"] for r in first["races"]],[False,True,True,False,False])
            self.assertEqual(first,c.validated_plan(root))
            rows=c.all_rows(root,"schedule")
            self.assertEqual({x["race_id"] for x in rows},{fixture[1]["race_id"],fixture[2]["race_id"]})
            self.assertEqual(pipeline.reconcile_nar_cancellations(root,first,Provider(),None,AT,lambda:AT,{})[1],False)
            prior={c.race_version(fixture[1]):{"finish":[{"number":4,"place":1}]}}
            self.assertFalse(pipeline.reconcile_nar_cancellations(root,p,Provider(),None,AT,lambda:AT,prior)[1])
