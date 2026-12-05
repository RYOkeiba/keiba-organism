from datetime import datetime, timedelta, timezone
import math
import unittest
from unittest.mock import patch

from unified import learning
from unified.form import validate_past_form

UTC = timezone.utc
T0 = datetime(2026, 10, 1, 2, tzinfo=UTC)


def snapshot(d=0, key="race", source="jra", form=None):
    at = T0 + timedelta(days=d)
    runners = [dict(number=i+1, frame=1+i//2, weight_carried=53.+i,
                    horse_weight=440.+9*i if i != 2 else None, horse_weight_diff=i*2.,
                    horse_id="horse"+str(i), jockey_id="jockey"+str(i), trainer_id="trainer"+str(i))
               for i in range(6)]
    if form is not None:
        runners[0]["past_form"] = form
    return {"domain":source, "race_id":key, "captured_utc":at, "scheduled_start_utc":at+timedelta(minutes=20),
            "pre_race_valid":True, "venue_code":"06", "surface":"turf", "distance":1600, "grade":"G3",
            "runners":runners}


def card(d, key):
    return learning.build_point_in_time_rows([snapshot(d, key)], [])[0]["JRA"][0]


def label(r, delta=50):
    return {"domain":r["domain"], "race_id":r["race_id"], "scheduled_start_utc":r["scheduled_start_utc"],
            "captured_utc": r["captured_utc"]+timedelta(minutes=delta),
            "finish":[{"number":x["number"],"place":x["number"]} for x in r["runners"]]}


class RaceRelativeV4(unittest.TestCase):
    def test_projection_prior_date_no_post_race_keys(self):
        previous = {"date":"2026-09-27","place":3,"distance":1400,"surface":"turf","venue_code":"06"}
        self.assertEqual(validate_past_form([previous], T0), [previous])
        for invalid in ({"date":"2026-10-01"}, {"date":"2026-10-02"}, {"final_odds":3},
                        {"payouts":[]}, {"race_time":"1:20"}, {"last_3f":33.7}, {"finish_order":[1,2]},
                        {"passing_order":"2-4"}, {"popularity":2}, {"distance":True}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                learning._snapshot(snapshot(form=[previous | invalid]))
        # 15:05 UTC is the next civil day in Japan, not the current UTC day.
        at = datetime(2026, 9, 30, 15, 5, tzinfo=UTC)
        self.assertEqual(validate_past_form([previous | {"date":"2026-09-30"}], at)[0]["date"], "2026-09-30")

    def test_ties_missing_and_form_leave_v3_unchanged(self):
        a = snapshot()
        b = snapshot(form=[{"date":"2026-09-27","place":3,"distance":1400,"surface":"turf","venue_code":"06"}])
        c0 = learning.build_point_in_time_rows([a], [])[0]["JRA"][0]
        c1 = learning.build_point_in_time_rows([b], [])[0]["JRA"][0]
        self.assertEqual(c0["features"], c1["features"])
        vals = c1["features_v4"]
        self.assertEqual(vals[0]["frame_race_rank"], vals[1]["frame_race_rank"])
        self.assertEqual(vals[2]["horse_weight_race_z"], 0.)
        self.assertEqual(vals[2]["horse_weight_missing"], 1)
        self.assertAlmostEqual(sum(r["weight_carried_race_z"] for r in vals), 0.)
        self.assertEqual(vals[0]["surface_distance"], "turf:mile")
        self.assertEqual(vals[0]["form_same_course"], 1)
        self.assertAlmostEqual(vals[0]["form_distance_change"], .2)
        self.assertEqual(vals[1]["form_missing"], 1)

    def test_only_as_of_outcomes_can_affect_history(self):
        a,b = snapshot(0,"a"), snapshot(1,"b")
        past = label(a)
        late = past | {"captured_utc": b["captured_utc"]}
        old = learning.build_point_in_time_rows([a,b],[past])[0]["JRA"][1]["features_v4"][0]
        new = learning.build_point_in_time_rows([a,b],[late])[0]["JRA"][1]["features_v4"][0]
        self.assertGreater(old["horse_win_rate"], new["horse_win_rate"])
        self.assertEqual(new["horse_win_rate"], 2./16.)
        train,_=learning.live_training(b,[a],[past])
        self.assertEqual(train[0][0]["label_available_utc"], past["captured_utc"])

    def test_calibration_is_chronological_and_keeps_unavailable_labels_out(self):
        groups = []
        for d in range(5):
            for i in range(6):
                c = card(d,f"r{d}-{i}")
                c["label_available_utc"] = c["start"] + timedelta(minutes=45)
                groups.append((c, 1 + i % 3))
        # Label is not available at the first calibration cutoff (day 2),
        # so an earlier race cannot become the late label's training sample.
        groups[0][0]["label_available_utc"] = T0 + timedelta(days=2)
        called = []
        def raw(train, tests, seed):
            self.assertTrue(all(c["label_available_utc"] < min(t["cutoff"] for t in tests)
                                and c["day"] < min(t["day"] for t in tests) for c,_ in train))
            called.append((train, tests))
            return [[1.,0.,0.,0.,0.,0.] for _ in tests]
        with patch.object(learning, "_fit_v4_raw", raw):
            temp = learning._calibrate_v4(groups, 1)
        self.assertEqual(len(called), 3)
        self.assertNotIn(groups[0], called[0][0])
        self.assertIn(temp, learning.TEMPERATURE_GRID)
        with patch.object(learning, "_fit_v4_raw", side_effect=AssertionError("must not fit")):
            self.assertEqual(learning._calibrate_v4(groups[:13],1), 1.)

    def test_group_model_sums_to_one_and_checks_cutoff(self):
        history = [(card(i//4, f"r{i}"), 1+i%5) for i in range(26)]
        for c,_ in history:
            c["label_available_utc"] = c["start"] + timedelta(minutes=45)
        live = card(9,"target")
        preexisting_reference = [[1/6]*6]
        ref, prob = next(learning.fit_v4(history,[live],1, reference_vectors=preexisting_reference))
        self.assertEqual(ref, preexisting_reference[0])
        self.assertAlmostEqual(math.fsum(prob),1.)
        self.assertTrue(all(0.<v<1. for v in prob))
        self.assertGreater(max(prob)-min(prob),0.)
        history[-1][0]["label_available_utc"] = live["cutoff"]
        with self.assertRaisesRegex(ValueError, "non-prior"):
            next(learning.fit_v4(history,[live],1, reference_vectors=preexisting_reference))
