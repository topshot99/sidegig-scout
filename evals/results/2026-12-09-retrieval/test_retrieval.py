import unittest
from search import Index,replay
from score import score

class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.idx=Index({'alpha':{'title':'elm site','text':'tea shop'},'beta':{'title':'elm contract','text':'owner hours'}})
    def test_search_then_open(self):
        self.assertEqual(replay(self.idx,[{'search':'site'},{'open':'alpha'}])[0],['alpha'])
    def test_unseen_page_rejected(self):
        with self.assertRaises(ValueError):replay(self.idx,[{'search':'site'},{'open':'beta'}])
    def test_budget_rejected(self):
        with self.assertRaises(ValueError):replay(self.idx,[{'search':str(i)} for i in range(5)])
    def test_duplicate_open_rejected(self):
        with self.assertRaises(ValueError):replay(self.idx,[{'search':'site'},{'open':'alpha'},{'open':'alpha'}])
    def test_partial_pack_not_counted_complete(self):
        labels={'x':{'kind':'posit','docs':{'site':'alpha','staff':'beta'},'decisive':['site','staff']}}
        report=score(self.idx,labels,{'x':[{'search':'site'},{'open':'alpha'}]})['aggregate']
        self.assertEqual((report['decisive_coverage'],report['complete']),(.5,0))
