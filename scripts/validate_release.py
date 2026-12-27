#!/usr/bin/env python3
"""Static package checks; not an official host runtime validator."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {'creative-director', 'visual-researcher', 'typographer', 'design-engineer', 'visual-critic'}


def validate(root=ROOT):
    plugin = json.loads((root / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))
    marketplace = json.loads((root / '.claude-plugin/marketplace.json').read_text(encoding='utf-8'))
    assert plugin['name'] == 'rstack' and plugin['version'] == '2.0.0-rc.2'
    assert marketplace['plugins'][0]['source'] == './'
    assert marketplace['plugins'][0]['name'] == plugin['name']
    assert marketplace['plugins'][0]['version'] == plugin['version']
    assert plugin['license'] == marketplace['plugins'][0]['license'] == 'MIT' and (root / 'LICENSE').is_file()
    assert len(list((root / 'skills').glob('*/SKILL.md'))) == 14
    for p in (root / 'skills').glob('*/SKILL.md'):
        text = p.read_text(encoding='utf-8')
        fm = text.split('---', 2)[1]
        desc = re.search(r'^description: (.+)$', fm, re.M).group(1)
        assert 0 < len(desc) <= 1024
        if p.parent.name != 'rstack':
            assert desc.endswith(f'Use only when the user explicitly runs /rstack:{p.parent.name} or names this skill.')
    files = list((root / 'agents').glob('*.md'))
    assert {p.stem for p in files} == EXPECTED
    for p in files:
        fm = p.read_text(encoding='utf-8').split('---', 2)[1]
        assert f'name: {p.stem}\n' in fm
        tools = set(re.search(r'^tools: (.+)$', fm, re.M).group(1).split(', '))
        assert tools <= {'Read','Grep','Glob','WebSearch','WebFetch'}
        assert {'Read','Grep','Glob'} <= tools
        assert 'maxTurns: 10' in fm and 'model: inherit' in fm
        assert not re.search(r'^(memory|permissionMode|mcpServers|hooks|background):', fm, re.M)
    for path in ('.mcp.json', 'hooks', '.env', '.rstack/taste.json'):
        assert not (root / path).exists(), path
    print('PASS: plugin/marketplace metadata, 14 invocation policies, five advisory tool allowlists, no bundled MCP or hooks')

if __name__ == '__main__':
    validate()
