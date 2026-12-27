"""Create reviewed local distribution archives; no network or publication."""
import argparse, hashlib, subprocess, tempfile, zipfile
from pathlib import Path
from install_skills import plan, apply
ROOT=Path(__file__).resolve().parents[1]
VERSION='2.0.0-rc.2'
def files(root):
    for p in sorted(root.rglob('*')):
        rel=p.relative_to(root)
        if any(part in {'.git','__pycache__','.rstack','node_modules','.venv','visual-inspection'} or part.startswith('.env') for part in rel.parts) or p.suffix in {'.pyc','.zip'}:continue
        if p.is_symlink():raise ValueError(f'symlink refused: {p}')
        if p.is_file():yield p,rel.as_posix()
def archive(dest,root,prefix='',license=None):
    entries=list(files(root))
    if license:entries.append((license,'LICENSE'))
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p,rel in sorted(entries,key=lambda e:e[1]):
            i=zipfile.ZipInfo(prefix+rel,(2026,1,1,0,0,0));i.external_attr=(0o100755 if rel=='rstack' else 0o100644)<<16;i.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(i,p.read_bytes(),compresslevel=9)
    with zipfile.ZipFile(dest) as z:assert z.testzip() is None

def build(out):
    root = ROOT.resolve()
    if out.resolve().is_relative_to(root):raise ValueError('output must be external to repository')
    manifest = (root/'scripts/release-files.txt').read_text(encoding='utf-8').splitlines()
    if (root/'.git').exists():
        output = subprocess.check_output(['git','ls-files','-z'], cwd=root)
        tracked = set(output.decode('utf-8').split('\0'))
        missing = sorted(set(manifest) - tracked)
        if missing:
            raise ValueError('Release manifest contains untracked files: ' + ', '.join(missing))
    out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        public = Path(tmp) / 'public'
        for name in manifest:
            src = root / name
            if not name.strip() or src.resolve() != src or not src.is_relative_to(root) or '..' in Path(name).parts or Path(name).is_absolute():
                raise ValueError(f'invalid release entry: {name}')
            dest = public / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
        archive(out/f'rstack-repository-v{VERSION}.zip',public)
        archive(out/f'rstack-claude-code-v{VERSION}.zip',public/'skills',license=public/'LICENSE')
        archive(out/f'rstack-skill-v{VERSION}.zip',public/'skills/rstack','rstack/',license=public/'LICENSE')
        d=Path(tmp)/'skills'
        apply('codex',plan('codex',d,source=public/'skills'))
        archive(out/f'rstack-codex-v{VERSION}.zip',d,license=public/'LICENSE')
    (out/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(out.glob('*.zip'))),encoding='utf-8')
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--out',required=True,type=Path);build(a.parse_args().out)
