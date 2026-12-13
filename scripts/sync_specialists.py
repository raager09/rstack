"""Refresh the shared files already included in standalone specialist skills."""
import argparse
import json
import re
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / 'skills'


def sync(apply=False):
    stale = []
    refs = SKILLS/'rstack/references'
    explorer = refs/'reference-explorer.html'
    index = json.loads((refs/'research-index.json').read_text(encoding='utf-8'))
    template = explorer.read_text(encoding='utf-8')
    payload = json.dumps(index, ensure_ascii=False).replace('<', r'\u003c')
    rendered = re.sub(r'(<script id="data" type="application/json">).*?(</script>)',
                      lambda match: match[1] + payload + match[2], template, count=1, flags=re.S)
    if template != rendered:
        stale.append(explorer.relative_to(SKILLS))
        if apply:
            explorer.write_text(rendered, encoding='utf-8')
    for folder in sorted(SKILLS.iterdir()):
        if folder.name == 'rstack':
            continue
        for group in ('scripts', 'references'):
            for target in sorted((folder/group).glob('*')):
                if target.name in {'ANTI-PATTERNS.md', 'design-review.md', 'decision-policy.md', 'visual-direction.md'}:
                    continue  # Standalone variants link only to their bundled modules.
                source = SKILLS/'rstack'/group/target.name
                if source.is_file() and target.is_file() and source.read_bytes() != target.read_bytes():
                    stale.append(target.relative_to(SKILLS))
                    if apply:
                        target.write_bytes(source.read_bytes())
    return stale


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    stale = sync(args.apply)
    for name in stale:
        print(name)
    raise SystemExit(int(bool(stale) and not args.apply))
