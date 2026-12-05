import json
import math
import unittest

from unified.budget import STRATEGIES, harville, recommend


def v(*p):
    return {str(i+1):x for i,x in enumerate(p)}


class BudgetTests(unittest.TestCase):
    def test_exact_harville(self):
        edge=harville(v(.25,.25,.25,.25))
        self.assertAlmostEqual(edge["quinella"][(1,2)],1/6)
        self.assertAlmostEqual(edge["wide"][(1,2)],.5)
        self.assertAlmostEqual(edge["trio"][(1,2,3)],.25)
        edge=harville(v(.6,.25,.10,.05))
        self.assertAlmostEqual(edge["quinella"][(1,2)],.6*.25/.4+.25*.6/.75)
        self.assertAlmostEqual(edge["wide"][(1,2)],edge["trio"][(1,2,3)]+edge["trio"][(1,2,4)])
        self.assertAlmostEqual(math.fsum(edge["trio"].values()),1)

    def test_cap_increments_and_formation(self):
        p=v(.6,.15,.1,.08,.07)
        d=recommend(p)
        self.assertEqual(d,recommend(dict(reversed(list(p.items())))))
        self.assertEqual(tuple(d["strategies"]),STRATEGIES)
        json.dumps(d,allow_nan=False)
        for key,block in d["strategies"].items():
            lines=block["tickets"]
            amount=sum(t["stake_jpy"] for t in lines)
            self.assertLessEqual(amount,10_000)
            self.assertTrue(all(t["stake_jpy"]>=100 and t["stake_jpy"]%100==0 for t in lines))
            self.assertEqual(len({(t["kind"],tuple(t["numbers"])) for t in lines}),len(lines))
            self.assertEqual(amount+d["diagnostics"]["accounting"][key]["cash_jpy"],10_000)
        s1=d["strategies"][STRATEGIES[0]]["tickets"]
        self.assertEqual([t["stake_jpy"] for t in s1 if t["kind"]=="quinella"],[700,700,600])
        s4=[t for t in d["strategies"][STRATEGIES[3]]["tickets"] if t["kind"]=="trio"]
        self.assertEqual([t["numbers"] for t in s4],[[1,2,3],[1,2,4],[1,2,5],[1,3,4],[1,3,5]])
        self.assertGreater(s4[0]["stake_jpy"],s4[-1]["stake_jpy"])

    def test_small_and_uniform_fields_allocate_full_budget(self):
        for values in [(1/size,)*size for size in (2,3,4,5,30)]+[(.75,.25),(1.,0.,0.,0.,0.)]:
            d=recommend(v(*values))
            for n,s in d["strategies"].items():
                self.assertEqual(sum(x["stake_jpy"] for x in s["tickets"]),10_000)
                self.assertEqual(d["diagnostics"]["accounting"][n]["cash_jpy"],0)
                self.assertTrue(all(x["stake_jpy"]%100==0 for x in s["tickets"]))
        uniform=recommend(v(.5,.5))
        self.assertEqual(uniform["diagnostics"]["regime"],"uniform_or_flat")
        for s in uniform["strategies"].values():
            self.assertEqual(s["tickets"],[{"kind":"win","numbers":[1],"stake_jpy":10_000}])

    def test_regime_boundaries_and_untrusted_inputs(self):
        for p,r,c in [((.6,.15,.1,.08,.07),"dominant",10_000),((.4,.32,.16,.08,.04),"balanced",10_000),((.28,.20,.18,.12,.12,.10),"high_entropy",10_000)]:
            d=recommend(v(*p))["diagnostics"]
            self.assertEqual((d["regime"],d["accounting"][STRATEGIES[-1]]["allocated_jpy"]),(r,c))
        for bad in ({"1":.5,"2":.5,"odds":1},{"1":.5,"2":.5,"payouts":{}},v(float("nan"),.5),
                    v(float("inf"),.5),{"1":.5,"02":.5},v(True,0)):
            with self.assertRaises(ValueError):
                recommend(bad)
