from pathlib import Path
import json,re
from fnmatch import fnmatchcase
root=Path(__file__).resolve().parents[1]/"skills"
for d in sorted(root.iterdir()):
 if not d.is_dir(): continue
 text=(d/"SKILL.md").read_text()
 assert re.search(r"^name: "+re.escape(d.name)+r"$",text,re.M),d
 assert len(text.splitlines())<500
 assert 'version: "2.0.0-rc.1"' in text
 for p in d.rglob("*.json"): json.loads(p.read_text())
 for p in d.rglob("*.md"):
  for target in re.findall(r"\]\(([^)]+)\)",p.read_text()):
   if target.startswith(("http:","https:","#","mailto:")): continue
   assert (p.parent/target.split("#")[0]).exists(), (p,target)
 print("PASS",d.name)

ref=root/'rstack'/'references'
profiles=json.loads((ref/'aesthetic-profiles.json').read_text())
diags=json.loads((ref/'visual-diagnostics.json').read_text())
schema=json.loads((ref/'rstack.config.schema.json').read_text())
example=json.loads((ref/'rstack.config.example.json').read_text())
assert len(profiles)==18 and len({p['id'] for p in profiles})==18
assert len(diags)==12 and len({d['id'] for d in diags})==12
assert len(schema['properties']['dimensions']['properties'])==8
assert all(type(v)==int and 0<=v<=100 for v in example['dimensions'].values())
studio=(ref/'visual-studio.html').read_text()
assert all(f'id="{d["id"]}"' in studio for d in diags)
assert studio.count('class="sample bad"')==12 and studio.count('class="sample good"')==12
assert len(json.loads((ref/'resource-catalog.json').read_text()))==110
assert len(json.loads((ref/'research-index.json').read_text()))==len(json.loads((ref/'resource-catalog.json').read_text()))+len(json.loads((ref/'website-references.json').read_text())), 'research index out of step with the catalogs'
assert len(json.loads((ref/'website-references.json').read_text()))==105
print('PASS v1.5 profiles, diagnostics, controls, catalogs')

for d in sorted(root.iterdir()):
 if not d.is_dir(): continue
 for name in ('design-modes.md','project-design-system.md','scoped-preferences.md','taste.schema.json','DESIGN.template.md','project-state.md'):
  assert (d/'references'/name).is_file(),(d,name)
assert 'Status: Draft' in (ref/'DESIGN.template.md').read_text()
assert json.loads((ref/'taste.example.json').read_text())['preferences']==[]
assert (root/'rstack'/'scripts'/'project_state.py').is_file()
print('PASS v1.6 continuity modules and state helper')

from sync_specialists import sync
assert not sync(), 'Regenerate standalone copies with scripts/sync_specialists.py --apply'
release_root = root.parent
public_files = set((release_root/'scripts/release-files.txt').read_text(encoding='utf-8').splitlines())
private_parts = {'.notes', '.claude', '.codex', '.gemini', '.agents', '.cursor', '.rstack'}
private_names = ('CLAUDE.md', 'AGENTS.md', 'GEMINI.md', '.mcp.json', '*HANDOFF*', 'VALIDATION-*.md', 'SOURCE-AUDIT-*.md',
                 'REFERENCE-AUDIT-*.md', 'RELEASE-CHECKLIST.md', 'AGENT-SMOKE-TESTS.md', 'COMMAND-EVALUATIONS.md', 'DESIGN.md', 'rstack.config.json')
def private(name):
 return private_parts.intersection(Path(name).parts) or any(fnmatchcase(Path(name).name, p) for p in private_names)
assert not private('skills/rstack/references/handoff.md')
if (release_root/'.git').exists():
 import subprocess
 tracked = subprocess.run(['git','ls-files','-z'], cwd=release_root, capture_output=True, check=True).stdout.decode('utf-8').split('\0')
 assert not [name for name in tracked if name and private(name)], 'Private files are tracked by git'
for name in public_files:
 assert not private(name), name
 path = release_root/name
 assert path.is_file() and path.resolve() == path, name
 if path.suffix == '.md' and not name.startswith('skills/'):
  for link in re.findall(r'\]\(([^) ]+)\)', path.read_text(encoding='utf-8')):
   if link.startswith(('https:', 'http:', '#', 'mailto:')):
    continue
   target = (path.parent/link.split('#')[0]).resolve().relative_to(release_root)
   assert target.as_posix() in public_files, (name, link)
print('PASS standalone reference parity and public documentation links')
