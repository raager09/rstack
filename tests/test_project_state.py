import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT=Path(__file__).resolve().parents[1]/'skills/rstack/scripts/project_state.py'
spec=importlib.util.spec_from_file_location('project_state',SCRIPT)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def record(i='a',scope=None,pref='Monochrome',key='palette',**kw):
 return dict(id=i,decision_key=key,preference=pref,scope=scope or {},exceptions=[],confirmation={'date':'2026-01-01','feedback':'Confirmed fictional example'},**kw)
def ledger(*rows): return {'schema_version':1,'preferences':list(rows)}

class TestProjectState(unittest.TestCase):
 def test_missing_fields(self):
  self.assertEqual(m.validate_config({'schema_version':1,'dimensions':{}})['dimensions'],{})
  self.assertEqual(m.resolve(None,None,{})['selected'],[])
 def test_invalid_config(self):
  for v in [True,-1,101,1.5,'50']:
   with self.assertRaises(ValueError): m.validate_config({'schema_version':1,'dimensions':{'motion':v}})
  with self.assertRaises(ValueError): m.validate_config({'schema_version':1,'dimensions':{},'unknown':True})
 def test_profile(self):
  m.validate_config({'schema_version':1,'dimensions':{},'profile':'quiet-monochrome'})
  with self.assertRaises(ValueError): m.validate_config({'schema_version':1,'dimensions':{},'profile':'wrong'})
 def test_scope(self):
  p=ledger(record(scope={'category':'infrastructure','surface':'marketing'}))
  self.assertFalse(m.resolve(p,None,{'category':'infrastructure'})['selected'])
  self.assertFalse(m.resolve(p,None,{'category':'kids','surface':'marketing'})['selected'])
  self.assertTrue(m.resolve(p,None,{'category':'infrastructure','surface':'marketing'})['selected'])
 def test_store_priority(self):
  p=ledger(record(pref='Warm'))
  u=ledger(record(scope={'surface':'app'},pref='Cool'))
  res=m.resolve(p,u,{'surface':'app'})
  self.assertEqual(res['selected'][0]['candidates'][0]['store'],'project')
 def test_specificity(self):
  p=ledger(record(),record('b',{'surface':'app'},'Colorful'))
  res=m.resolve(p,None,{'surface':'app'})
  self.assertEqual(res['selected'][0]['candidates'][0]['record']['id'],'b')
 def test_conflict(self):
  p=ledger(record(scope={'category':'infrastructure'}),record('b',{'surface':'marketing'},'Colorful'))
  res=m.resolve(p,None,{'category':'infrastructure','surface':'marketing'})
  self.assertFalse(res['selected']); self.assertEqual(len(res['conflicts']),1)
 def test_corroboration(self):
  res=m.resolve(ledger(record(),record('b')),None,{})
  self.assertEqual(len(res['selected'][0]['candidates']),2)
 def test_supersedes(self):
  res=m.resolve(ledger(record(),record('b',pref='Colorful',supersedes=['a'])),None,{})
  self.assertEqual(res['selected'][0]['candidates'][0]['record']['id'],'b')
 def test_invalid_supersedes(self):
  for r in [record('b',{'surface':'app'},supersedes=['a']),record('b',supersedes=['b']),record('b',key='other',supersedes=['a']),record('b',supersedes=['missing'])]:
   with self.assertRaises(ValueError): m.validate_taste(ledger(record(),r))
 def test_duplicate_id(self):
  with self.assertRaises(ValueError): m.validate_taste(ledger(record(),record()))
 def test_bad_date(self):
  r=record(); r['confirmation']['date']='2026-02-30'
  with self.assertRaises(ValueError): m.validate_taste(ledger(r))
 def test_init_no_defaults_and_no_overwrite(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); self.assertFalse(m.init(root)['written']); self.assertEqual(list(root.iterdir()),[])
   self.assertEqual(len(m.init(root,True)['written']),3)
   self.assertEqual(m.load_json(root/'rstack.config.json',m.validate_config)['dimensions'],{})
   self.assertEqual(m.load_json(root/'.rstack/taste.json',m.validate_taste)['preferences'],[])
   before=(root/'DESIGN.md').read_bytes()
   with self.assertRaises(ValueError): m.init(root,True)
   self.assertEqual(before,(root/'DESIGN.md').read_bytes())
 def test_symlink_refusal(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); (root/'other').mkdir()
   try: (root/'.rstack').symlink_to(root/'other',target_is_directory=True)
   except (OSError, NotImplementedError) as exc: self.skipTest(f'Symlink creation unavailable: {exc}')
   with self.assertRaises(ValueError): m.init(root,True)
   self.assertFalse((root/'DESIGN.md').exists())
 def test_symlinked_ancestor_of_root_allowed(self):
  with tempfile.TemporaryDirectory() as td:
   real=Path(td)/'real'; real.mkdir(); link=Path(td)/'link'
   try: link.symlink_to(real,target_is_directory=True)
   except (OSError, NotImplementedError) as exc: self.skipTest(f'Symlink creation unavailable: {exc}')
   self.assertEqual(m.main(['--root',str(link/'.'),'init','--apply']),0)
   self.assertEqual(m.main(['--root',str(link),'check']),0)
   (real/'other.json').write_text('{}'); (real/'rstack.config.json').unlink()
   (real/'rstack.config.json').symlink_to(real/'other.json')
   self.assertEqual(m.main(['--root',str(link),'check']),1)
   import os; cwd=os.getcwd(); os.chdir(td)
   try: self.assertEqual(m.no_symlinks(Path('link/DESIGN.md'),Path('link')),Path(td).absolute()/'link/DESIGN.md')
   finally: os.chdir(cwd)
 def test_duplicate_json(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'config.json'; p.write_text('{"schema_version":1,"schema_version":1,"dimensions":{}}')
   with self.assertRaises(ValueError): m.load_json(p,m.validate_config)
 def test_no_parent_discovery(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td); m.init(root,True); sub=root/'sub'; sub.mkdir()
   self.assertIsNone(m.load_json(sub/'rstack.config.json',m.validate_config))

if __name__=='__main__': unittest.main()
