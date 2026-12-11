#!/usr/bin/env python3
"""Preview or copy trusted local rstack skills; never overwrite existing paths."""
import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def plan(agent, dest, main_only=False, source=ROOT / 'skills'):
    if agent not in ('claude', 'codex'):
        raise ValueError('unsupported agent')
    rows = []
    for folder in sorted(source.iterdir()):
        if not (folder / 'SKILL.md').is_file() or (main_only and folder.name != 'rstack'):
            continue
        name = folder.name if agent == 'claude' or folder.name == 'rstack' else 'rstack-' + folder.name
        target = dest / name
        rows.append((folder, target))
    return rows


def conflicts(rows):
    return [str(target) for _, target in rows if target.exists() or target.is_symlink()]


def adapt_codex(target, original):
    p = target / 'SKILL.md'
    text = p.read_text(encoding='utf-8')
    text = re.sub(r'^name: [^\n]+$', 'name: ' + target.name, text, count=1, flags=re.M)
    text = re.sub(r'^disable-model-invocation: true\n', '', text, count=1, flags=re.M)
    p.write_text(text, encoding='utf-8')
    d = target / 'agents'
    d.mkdir(exist_ok=True)
    (d / 'openai.yaml').write_text('policy:\n  allow_implicit_invocation: ' + ('true' if original == 'rstack' else 'false') + '\n', encoding='utf-8')


def apply(agent, rows):
    blocked = conflicts(rows)
    if blocked:
        raise FileExistsError('Existing paths; no files copied: ' + ', '.join(blocked))
    # Refuse source symlinks rather than dereference external files.
    for src, _ in rows:
        if src.is_symlink() or any(p.is_symlink() for p in src.rglob('*')):
            raise ValueError('Source contains symlink: ' + str(src))
    completed = []
    for src, target in rows:
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            # copytree refuses an existing target, including a race after preflight.
            shutil.copytree(src, target, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            if agent == 'codex':
                adapt_codex(target, src.name)
        except (OSError, ValueError) as e:
            raise RuntimeError(f'Installation stopped at {target}: {e}. Completed: {completed}. Inspect any partial target manually.') from e
        completed.append(str(target))
    return completed


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--agent', choices=('claude', 'codex'), required=True)
    ap.add_argument('--scope', choices=('user', 'project'), default='user')
    ap.add_argument('--project', type=Path, default=Path.cwd())
    ap.add_argument('--dest', type=Path, help='Explicit skills directory (overrides default scope)')
    ap.add_argument('--main-only', action='store_true')
    ap.add_argument('--apply', action='store_true', help='Actually copy files; default is preview')
    a = ap.parse_args()
    dest = a.dest or ((Path.home() if a.scope == 'user' else a.project.resolve()) / ('.claude' if a.agent == 'claude' else '.agents') / 'skills')
    rows = plan(a.agent, dest, a.main_only)
    if not rows:
        ap.error('No source skills found')
    blocked = conflicts(rows)
    print(json.dumps({'agent': a.agent, 'mode': 'apply' if a.apply else 'preview', 'targets': [str(t) for _, t in rows], 'conflicts': blocked}, indent=2))
    if a.apply:
        try:
            print(json.dumps({'installed': apply(a.agent, rows)}, indent=2))
        except (OSError, RuntimeError, ValueError) as e:
            ap.exit(1, f'{e}\n')


if __name__ == '__main__':
    main()
