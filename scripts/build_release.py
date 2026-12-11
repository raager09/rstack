"""Create reviewed local distribution archives; no network or publication."""
import argparse, hashlib, tempfile, zipfile
from pathlib import Path
from install_skills import plan, apply
ROOT=Path(__file__).resolve().parents[1]
VERSION='1.9'
def files(root):
    for p in sorted(root.rglob('*')):
        rel=p.relative_to(root)
        if any(part in {'.git','__pycache__','.rstack','node_modules','.venv','visual-inspection'} or part.startswith('.env') for part in rel.parts) or p.suffix in {'.pyc','.zip'}:continue
        if p.is_symlink():raise ValueError(f'symlink refused: {p}')
        if p.is_file():yield p,rel.as_posix()
def archive(dest,root,prefix=''):
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p,rel in files(root):
            i=zipfile.ZipInfo(prefix+rel,(2026,1,1,0,0,0));i.external_attr=0o100644<<16;i.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(i,p.read_bytes(),compresslevel=9)
    with zipfile.ZipFile(dest) as z:assert z.testzip() is None

def build(out):
    if out.resolve().is_relative_to(ROOT.resolve()):raise ValueError('output must be external to repository')
    out.mkdir(parents=True,exist_ok=False)
    archive(out/f'rstack-repository-v{VERSION}.zip',ROOT)
    archive(out/f'rstack-claude-code-v{VERSION}.zip',ROOT/'skills')
    archive(out/f'rstack-skill-v{VERSION}.zip',ROOT/'skills/rstack','rstack/')
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)/'skills';apply('codex',plan('codex',d));archive(out/f'rstack-codex-v{VERSION}.zip',d)
    (out/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(out.glob('*.zip'))),encoding='utf-8')
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--out',required=True,type=Path);build(a.parse_args().out)
