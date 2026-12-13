"""Optional commands for the rstack repository distribution."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from evidence import load_record, extract, compare, write_review

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/rstack'


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    helpers = {'research':SKILL/'scripts/research.py', 'bench':ROOT/'evals/bench.py'}
    if argv and argv[0] in helpers:
        return subprocess.call([sys.executable, str(helpers[argv[0]]), *argv[1:]])
    parser = argparse.ArgumentParser(prog='rstack', description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in helpers:
        sub.add_parser(name)
    init = sub.add_parser('init')
    init.add_argument('--root', type=Path, default=Path.cwd())
    init.add_argument('--apply', action='store_true')
    inspect = sub.add_parser('inspect')
    inspect.add_argument('url')
    inspect.add_argument('--out', required=True, type=Path)
    inspect.add_argument('--public', action='store_true')
    inspect.add_argument('--asset-origin', action='append', default=[])
    inspect.add_argument('--widths', type=int, nargs='+', default=[1440,1024,768,390])
    inspect.add_argument('--motion', choices=('reduce','no-preference'), default='no-preference')
    inspect.add_argument('--interactions', action='store_true')
    inspect.add_argument('--hover', help='CSS selector for a separate hover capture with --interactions')
    inspect.add_argument('--chromium')
    sub.add_parser('extract').add_argument('record', type=Path)
    diff = sub.add_parser('compare')
    diff.add_argument('before', type=Path)
    diff.add_argument('after', type=Path)
    diff.add_argument('--html', type=Path, help='Write a side-by-side review linking local screenshots')
    sub.add_parser('gallery').add_argument('--references', action='store_true')
    doctor = sub.add_parser('doctor')
    doctor.add_argument('--chromium')
    args = parser.parse_args(argv)
    try:
        if args.command == 'init':
            return subprocess.call([sys.executable, str(SKILL/'scripts/project_state.py'),
                                    '--root',str(args.root),'init', *(['--apply'] if args.apply else [])])
        if args.command == 'gallery':
            filename = 'reference-explorer.html' if args.references else 'visual-studio.html'
            print((SKILL/'references'/filename).as_uri())
            return 0
        if args.command == 'inspect':
            worker = Path(__file__).with_name('visual_capture.py')
            process = subprocess.Popen([sys.executable, str(worker)], text=True, stdin=subprocess.PIPE)
            try:
                process.communicate(json.dumps(vars(args), default=str), timeout=240)
            except subprocess.TimeoutExpired:
                process.terminate()
                try:
                    process.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                parser.exit(1, 'Capture exceeded four minutes. Completed viewports are in the partial record.\n')
            return process.returncode
        if args.command == 'doctor':
            print(json.dumps({name:shutil.which(name) for name in ('claude','codex','curl')}))
            from playwright.sync_api import sync_playwright
            with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=args.chromium, chromium_sandbox=True)
                page = browser.new_page()
                page.set_content('<h1>rstack</h1>')
                page.screenshot(path=str(Path(tmp)/'probe.png'))
                print('Chromium', browser.version, 'captured the fixture.')
                browser.close()
            return 0
        result = extract(load_record(args.record)) if args.command == 'extract' else compare(
            load_record(args.before),load_record(args.after))
        if args.command == 'compare' and args.html:
            write_review(args.html, args.before, args.after, result)
            print(args.html)
        else:
            print(json.dumps(result, indent=2))
        return 0
    except ImportError as exc:
        parser.exit(1, f'Optional dependency unavailable: {exc}\n')
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'{exc}\n')
