import unittest, tempfile, json
from pathlib import Path
from evals import bench as b
class BenchTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.out=Path(self.tmp.name)/'run'
    def test_tasks(self):self.assertEqual(len(b.TASKS),12);self.assertEqual(sum(b.CRITERIA.values()),100)
    def test_prepare(self):
        b.prepare(self.out,['music'],2);m=b.load(self.out/'manifest.json');self.assertEqual(len(m['pairs']),2);self.assertEqual(m['pairs'][0]['prompt_sha256'],m['pairs'][1]['prompt_sha256'])
    def test_existing(self):
        b.prepare(self.out,['music']);self.assertRaises(FileExistsError,b.prepare,self.out,['music'])
    def test_invalid(self):self.assertRaises(ValueError,b.prepare,self.out,['music'],0)
    def test_duplicate(self):self.assertRaises(ValueError,b.prepare,self.out,['music','music'])
    def test_import(self):
        b.prepare(self.out,['music']);p=Path(self.tmp.name)/'source.html';p.write_text('<html></html>');b.import_html(self.out,'music-01','baseline',p);self.assertRaises(FileExistsError,b.import_html,self.out,'music-01','baseline',p)
    def test_invalid_import(self):
        b.prepare(self.out,['music']);p=Path(self.tmp.name)/'source.html';p.write_text('not html');self.assertRaises(ValueError,b.import_html,self.out,'music-01','baseline',p)
    def test_traversal(self):
        b.prepare(self.out,['music']);self.assertRaises(ValueError,b.pair_dir,self.out,'../bad','baseline')
    def test_blind(self):
        b.fixture(self.out);b.blind(self.out);key=b.load(self.out/'private-key.json');self.assertEqual(set(key['infrastructure-01'].values()),set(b.ARMS));self.assertFalse((self.out/'review/private-key.json').exists());self.assertRaises(FileExistsError,b.blind,self.out)
    def test_scores(self):self.assertEqual(b.score(dict.fromkeys(b.CRITERIA,5)),100);self.assertEqual(b.score(dict.fromkeys(b.CRITERIA,1)),20);self.assertIsNone(b.score(dict.fromkeys(b.CRITERIA,None)))
    def test_bad_score(self):self.assertRaises(ValueError,b.score,dict.fromkeys(b.CRITERIA,True));self.assertRaises(ValueError,b.score,dict.fromkeys(b.CRITERIA,6))
    def test_unrated(self):
        b.fixture(self.out);b.blind(self.out);r=b.report(self.out);self.assertEqual(r['kind'],'hand-authored-fixture');self.assertEqual(r['scored_pairs'],0);self.assertIsNone(r['paired_mean_delta'])
    def test_failed_not_scored(self):
        b.fixture(self.out);b.blind(self.out);p=self.out/'review/ratings.json';r=b.load(p)
        for pair in r.values():
            for arm in pair.values():
                for k in arm:arm[k]=5
        p.write_text(json.dumps(r));self.assertEqual(b.report(self.out)['scored_pairs'],0)
