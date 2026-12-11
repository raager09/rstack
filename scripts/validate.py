from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]/"skills"
for d in sorted(root.iterdir()):
 if not d.is_dir(): continue
 text=(d/"SKILL.md").read_text()
 assert re.search(r"^name: "+re.escape(d.name)+r"$",text,re.M),d
 assert len(text.splitlines())<500
 assert 'version: "1.9.0"' in text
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
assert len(json.loads((ref/'resource-catalog.json').read_text()))==109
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
