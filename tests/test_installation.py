import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
installer=module('install_skills')
release=module('validate_release')

class InstallationTests(unittest.TestCase):
    def test_release(self): release.validate()
    def test_plan_only(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t)/'skills'; rows=installer.plan('claude',dest)
            self.assertEqual(len(rows),14); self.assertFalse(dest.exists())
    def test_main_only(self):
        with tempfile.TemporaryDirectory() as t:
            rows=installer.plan('claude',Path(t),True)
            self.assertEqual([d.name for _,d in rows],['rstack'])
    def test_collision_no_writes(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t);(dest/'components').mkdir();p=dest/'components/SKILL.md';p.write_text('unrelated')
            rows=installer.plan('claude',dest)
            with self.assertRaises(FileExistsError):installer.apply('claude',rows)
            self.assertEqual(p.read_text(),'unrelated');self.assertEqual(len(list(dest.iterdir())),1)
    def test_claude_main(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t);rows=installer.plan('claude',dest,True);installer.apply('claude',rows)
            self.assertEqual((dest/'rstack/SKILL.md').read_bytes(),(ROOT/'skills/rstack/SKILL.md').read_bytes())
    def test_codex_all(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t);rows=installer.plan('codex',dest);out=installer.apply('codex',rows)
            self.assertEqual(len(out),14)
            for src,target in rows:
                text=(target/'SKILL.md').read_text(encoding='utf-8')
                self.assertIn('name: '+target.name+'\n',text)
                self.assertNotIn('disable-model-invocation:',text)
                self.assertIn('allow_implicit_invocation: '+('true' if src.name=='rstack' else 'false'),(target/'agents/openai.yaml').read_text())
            self.assertFalse((dest/'components').exists())
    def test_codex_ref_preserved(self):
        with tempfile.TemporaryDirectory() as t:
            dest=Path(t);installer.apply('codex',installer.plan('codex',dest,True))
            p='references/resource-catalog.json'
            self.assertEqual((dest/'rstack'/p).read_bytes(),(ROOT/'skills/rstack'/p).read_bytes())
    def test_unknown_agent(self):
        with self.assertRaises(ValueError):installer.plan('unknown',Path('.'))

if __name__=='__main__':unittest.main()
