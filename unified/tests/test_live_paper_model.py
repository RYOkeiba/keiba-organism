import math
import unittest
from unittest.mock import patch

from unified.learning import predict_live
from unified.tests.test_learning import snapshot,result


class LivePaperTests(unittest.TestCase):
    def test_uniform_and_payout_rejection(self):
        card=snapshot('target',700,680)
        out=predict_live(card,[],[])
        self.assertEqual(out['baseline']['model_id'],'uniform_no_training_v1')
        self.assertEqual(set(out['baseline']['probabilities'].values()),{0.25})
        self.assertIsNone(out['shadow'])
        bad=result('target',700,730)
        with self.assertRaisesRegex(ValueError,'label-only'):
            predict_live(card,[],[{**bad,'paper':{'wide':100}}])
        bad['finish'][0]['dividend_yen']=100
        with self.assertRaisesRegex(ValueError,'label-only'):
            predict_live(card,[],[bad])

    def test_strict_fit_labels(self):
        card=snapshot('target',700,680)
        past=[snapshot(str(i),10+i*10,5+i*10) for i in range(50)]
        labels=[result(str(i),10+i*10,12+i*10,win=i%4+1) for i in range(50)]
        other=[snapshot('same',679,678),snapshot('late',675,671),snapshot('cross',200,199,'NAR')]
        extra=[result('target',700,730),result('same',679,680),result('late',675,685),result('cross',200,210,'NAR')]
        def fit(train, tests, _seed):
            self.assertEqual([x['key'][1] for x,y in train],[str(i) for i in range(50)])
            return iter([([0.25]*4,[0.1,0.2,0.3,0.4])])
        with patch('unified.learning._fit_fold',side_effect=fit):
            out=predict_live(card,past+[card]+other,labels+extra)
        self.assertEqual(out['shadow']['training_count'],50)
        out=predict_live(card,past,labels)
        self.assertTrue(all(math.isclose(math.fsum(r['probabilities'].values()),1) for r in out.values()))
