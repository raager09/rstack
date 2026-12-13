import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]/'skills/rstack'
def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
r=module('research'); b=module('research_board'); s=module('project_state')
rows=json.loads((ROOT/'references/research-index.json').read_text())
def board(): return json.loads((ROOT/'references/research-board.example.json').read_text())
class ResearchTests(unittest.TestCase):
    def test_stop_word_query_rejected(self):
        with self.assertRaisesRegex(ValueError,'generic words'): r.search(rows,query='website design')
        self.assertTrue(r.search(rows,kind='product'))
    def test_catalog(self):
        self.assertEqual(len(rows),215);self.assertEqual(len({x['id'] for x in rows}),215)
        self.assertTrue(all(x['evidence']=='catalog-note' for x in rows))
    def test_exact(self):self.assertEqual(r.search(rows,'Mullvad',kind='product')[0]['name'],'Mullvad')
    def test_music(self):
        top={x['name'] for x in r.search(rows,'music player desktop',kind='product',profile='immersive-media',limit=3)}; self.assertTrue({'Spotify','Apple Music'}<=top)
    def test_filter(self):
        result=r.search(rows,'',category='infrastructure',tag='industrial-technical',limit=12);self.assertEqual(len(result),9);self.assertTrue(all(x['kind']=='product' for x in result))
    def test_complementary_preserves_stronger_matches(self):
        results = r.search(rows, 'privacy account', limit=2, complementary=True)
        self.assertEqual({row['name'] for row in results}, {'Mullvad', 'Proton'})

    def test_complementary_breaks_ties_by_category(self):
        examples = [dict(rows[0], name=name, category=category, url='https://'+name+'.example')
                    for name,category in [('a','Type'), ('b','Type'), ('c','Composition')]]
        results = r.search(examples, limit=2, complementary=True)
        self.assertEqual([row['name'] for row in results], ['a','c'])

    def test_empty(self):self.assertEqual(r.search(rows,'zzznosuchreference'),[])
    def test_determinism(self):self.assertEqual(r.search(rows,'pricing typography'),r.search(list(reversed(rows)),'pricing typography'))
    def test_limit(self):
        for v in (0,13,True):
            with self.assertRaises(ValueError):r.search(rows,limit=v)
    def test_board_example(self):
        h=b.render(board());self.assertIn('catalog-note',h);self.assertIn('Design synthesis',h);self.assertNotIn('<img',h)
    def test_escape(self):
        d=board();d['title']='<script>alert(1)</script>';self.assertNotIn('<script>',b.render(d));self.assertIn('&lt;script&gt;',b.render(d))
    def test_urls(self):
        for url in ('javascript:alert(1)','https://mobbin.com/a','https://docs.mobbin.com/a','https://name:secret@example.com'):
            d=board();d['references'][0]['url']=url
            with self.assertRaises(ValueError):b.render(d)
    def test_invalid_evidence(self):
        d=board();d['references'][0]['evidence']='verified';
        with self.assertRaises(ValueError):b.render(d)
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'board.html';p.write_text('existing');run=subprocess.run([sys.executable,str(ROOT/'scripts/research_board.py'),str(ROOT/'references/research-board.example.json'),'--out',str(p)],capture_output=True);self.assertNotEqual(run.returncode,0);self.assertEqual(p.read_text(),'existing')
    def test_config_compatible(self):
        s.validate_config({'schema_version':1,'dimensions':{}});s.validate_config(json.loads((ROOT/'references/rstack.config.example.json').read_text()))
    def test_invalid_research_config(self):
        for cfg in [{'reference_budget':0},{'reference_budget':True},{'mobbin_call_budget':6},{'providers':{'mobbin':True}},{'providers':{'unknown':True}},{'include_saved_collections':'yes'},{'store_remote_images':True},{'preferred_sources':['x','x']},{'unknown':1}]:
            with self.assertRaises(ValueError):s.validate_config({'schema_version':1,'dimensions':{},'research':cfg})
if __name__=='__main__': unittest.main()
