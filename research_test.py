"""Deterministic, synthetic-only research harness. No betting or live predictions."""
import math
import unittest

def probabilities(scores):
    if not scores or not all(math.isfinite(s) for s in scores):
        raise ValueError("invalid scores")
    m=max(scores)
    weights=[math.exp(s-m) for s in scores]
    return [w/sum(weights) for w in weights]

def loss(p, winner):
    if not 0<=winner<len(p):
        raise ValueError("invalid outcome")
    return -math.log(max(p[winner],1e-15))

def gate(pairs, minimum=101, improvement=.01):
    if len(pairs)<minimum:
        return False
    return sum(a-b for a,b in pairs)/len(pairs)>=improvement

class ResearchTests(unittest.TestCase):
    def test_normalization(self):
        self.assertAlmostEqual(sum(probabilities([1000,999,998])),1)
    def test_determinism(self):
        self.assertEqual(probabilities([1,2]),probabilities([1,2]))
    def test_gate(self):
        self.assertFalse(gate([(1,.5)]*100))
        self.assertTrue(gate([(1,.5)]*101))
        self.assertFalse(gate([(1,1.1)]*101))
    def test_loss(self):
        self.assertLess(loss([.8,.2],0),loss([.5,.5],0))

if __name__=="__main__":
    unittest.main()
