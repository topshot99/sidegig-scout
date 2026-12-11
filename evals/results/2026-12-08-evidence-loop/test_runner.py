import copy
import unittest
from runner import assess, packet


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.cases = [{'id':'x','prompt':'owned café, no shifts','pages':{'p':'quote','q':'other'}}]
        self.extracted = {'x':{'budget':20,'reserve':4,'radius':5,'launch':10,'steady':6,'pages':['p','q'],'offers':[{'id':'Café X','rows':[{'field':f,'value':v,'page':'p','quote':'quote'} for f,v in zip(('ownership','site','opening','launch','steady'),('owned',3,16,10,6))]}]}}

    def run_case(self, review=None):
        keys = packet(self.cases, self.extracted)
        return assess(self.cases,self.extracted,{r['key']: True if review is None else review(r) for r in keys})['x']['offers'][0]

    def test_exact_limits(self):
        self.assertEqual(self.run_case()['disposition'],'fit')

    def test_reserve(self):
        self.extracted['x']['reserve'] = 5
        self.assertEqual(self.run_case()['gates']['opening']['status'],'fail')

    def test_review_rejects_claim(self):
        self.assertEqual(self.run_case(lambda r:r['field']!='site')['disposition'],'unverified')

    def test_conflicting_evidence(self):
        offer=self.extracted['x']['offers'][0]
        offer['rows'].append(dict(copy.copy(offer['rows'][-1]),value=12,page='q',quote='other'))
        self.assertTrue(self.run_case()['gates']['steady']['conflict'])
        self.assertEqual(self.run_case()['disposition'],'unverified')

    def test_fabricated_quote(self):
        self.extracted['x']['offers'][0]['rows'][0]['quote']='fake'
        with self.assertRaises(ValueError): packet(self.cases,self.extracted)

    def test_capital_only_never_passes_owned_case(self):
        self.extracted['x']['offers'][0]['rows'][0]['value']='capital_only'
        self.assertEqual(self.run_case()['disposition'],'no fit')

    def test_stale_review(self):
        keys={r['key']:True for r in packet(self.cases,self.extracted)}
        self.extracted['x']['offers'][0]['rows'][-1]['value']=5
        with self.assertRaises(ValueError): assess(self.cases,self.extracted,keys)
