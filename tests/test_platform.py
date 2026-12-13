import functools
import http.server
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
import zipfile
import json
import os

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import build_release
import capture_policy
from capture_policy import PublicAssets, origin
from evidence import compare, load_record


class PlatformTests(unittest.TestCase):
    def test_private_files_excluded_from_all_archives(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base/'source'
            for name in (ROOT/'scripts/release-files.txt').read_text().splitlines():
                target = source/name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT/name, target)
            for name in ('HANDOFF.md', 'VALIDATION-v9.md', '.notes/report.md', 'skills/rstack/references/private.txt'):
                private = source/name
                private.parent.mkdir(exist_ok=True)
                private.write_text('private sentinel')
            with patch.object(build_release, 'ROOT', source):
                build_release.build(base/'dist')
            archives = list((base/'dist').glob('*.zip'))
            self.assertEqual(len(archives), 4)
            licenses = {'rstack-skill': 'rstack/LICENSE'}
            for archive in archives:
                with zipfile.ZipFile(archive) as packaged:
                    entry = licenses.get(archive.name.split('-v')[0], 'LICENSE')
                    self.assertEqual(packaged.read(entry), (ROOT/'LICENSE').read_bytes())
                    self.assertFalse(any('private.txt' in name or 'HANDOFF' in name or 'VALIDATION-' in name or '.notes/' in name
                                         for name in packaged.namelist()))

    def test_release_accepts_unresolved_root(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base/'source'
            for name in (ROOT/'scripts/release-files.txt').read_text().splitlines():
                (source/name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT/name, source/name)
            try:
                (base/'link').symlink_to(source, target_is_directory=True)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(f'Symlink creation unavailable: {exc}')
            with patch.object(build_release, 'ROOT', base/'link'):
                build_release.build(base/'dist')
            self.assertEqual(len(list((base/'dist').glob('*.zip'))), 4)
            manifest = source/'scripts/release-files.txt'
            manifest.write_text(manifest.read_text() + '\n\n')
            with patch.object(build_release, 'ROOT', source), self.assertRaises(ValueError):
                build_release.build(base/'dist-blank')

    def test_origin_rejects_malformed_hostnames(self):
        self.assertEqual(origin('https://Example.org/'), 'example.org')
        for url in ('https://-bad.example/', 'https://bad..example/', 'https://bad-.example/'):
            with self.assertRaises(ValueError):
                origin(url)

    def curl(self, *results):
        calls = []
        def run(command, **kwargs):
            calls.append(command[command.index('--resolve') + 1])
            outcome = results[len(calls) - 1]
            if isinstance(outcome, int):
                raise subprocess.CalledProcessError(outcome, command)
            status, headers, body = outcome
            Path(command[command.index('--output') + 1]).write_bytes(body)
            return subprocess.CompletedProcess(command, 0, json.dumps({'http_code': status}).encode() + b'\n'
                                               + json.dumps(headers).encode())
        return calls, run

    def test_public_transport_status_cache_and_fallback(self):
        rows = [(None, None, None, '', ('2606:4700::1', 443, 0, 0)), (None, None, None, '', ('93.184.215.14', 443))]
        calls, run = self.curl(7, (301, {'location': ['https://example.org/docs/'], 'set-cookie': ['x']}, b''),
                               (200, {'content-type': ['text/html']}, b'<p>ok</p>'))
        with patch.object(capture_policy.socket, 'getaddrinfo', return_value=rows), \
             patch.object(capture_policy.subprocess, 'run', side_effect=run):
            transport = PublicAssets('https://example.org', [])
            status, headers, body = transport.read('https://example.org/docs')
            self.assertEqual((status, headers), (301, {'location': 'https://example.org/docs/'}))
            self.assertEqual(calls, ['example.org:443:[2606:4700::1]', 'example.org:443:93.184.215.14'])
            self.assertEqual(transport.read('https://example.org/docs')[0], 301)
            self.assertEqual(transport.read('https://example.org/docs/'), (200, {'content-type': 'text/html'}, b'<p>ok</p>'))
            self.assertEqual(len(calls), 3)
            self.assertEqual(calls[-1], 'example.org:443:93.184.215.14')
            self.assertEqual(transport.requests, 2)

    def test_public_transport_deadline_checked_per_attempt(self):
        rows = [(None, None, None, '', ('2606:4700::1', 443, 0, 0)), (None, None, None, '', ('93.184.215.14', 443))]
        calls, run = self.curl(7)
        transport = PublicAssets('https://example.org', [])
        times = iter([transport.deadline - 1, transport.deadline - 1, transport.deadline + 1])
        with patch.object(capture_policy.socket, 'getaddrinfo', return_value=rows), \
             patch.object(capture_policy.subprocess, 'run', side_effect=run), \
             patch.object(capture_policy.time, 'monotonic', side_effect=lambda: next(times)), \
             self.assertRaisesRegex(ValueError, 'allowance'):
            transport.read('https://example.org/')
        self.assertEqual(calls, ['example.org:443:[2606:4700::1]'])

    def test_public_transport_reports_other_curl_failures(self):
        rows = [(None, None, None, '', ('93.184.215.14', 443)), (None, None, None, '', ('93.184.215.15', 443))]
        calls, run = self.curl(28)
        with patch.object(capture_policy.socket, 'getaddrinfo', return_value=rows), \
             patch.object(capture_policy.subprocess, 'run', side_effect=run), self.assertRaises(subprocess.CalledProcessError):
            PublicAssets('https://example.org', []).read('https://example.org/')
        self.assertEqual(len(calls), 1)

    def test_evidence_rejects_other_records(self):
        with tempfile.TemporaryDirectory() as folder:
            for data, message in (([1, 2, 3], 'version 1'), ({'url': 'http://localhost', 'viewports': []}, 'older inspection')):
                path = Path(folder)/'inspection.json'
                path.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, message):
                    load_record(path)

    def test_compare_reports_removed_styles(self):
        def record(styles):
            element = {'selector': 'html > body:nth-child(2)', 'rect': {}, 'styles': styles}
            view = {'width': 390, 'height': 900, 'state': 'settled', 'motion': 'reduce', 'mobile': True, 'touch': True,
                    'scale': 1, 'screenshot': 'a.png', 'measured': {'elements': [element], 'overflow': 0}}
            return {'schema_version': 1, 'target': 'http://localhost/', 'observations': [view]}
        diff = compare(record({'color': 'red', 'opacity': '0.5'}), record({'color': 'red'}))
        self.assertEqual(diff['comparisons'][0]['elements'][0]['changed']['styles'], {'opacity': ['0.5', None]})

    def test_public_policy_rejects_loopback(self):
        with self.assertRaises(ValueError):
            PublicAssets('https://127.0.0.1', []).read('https://127.0.0.1/')
        with self.assertRaises(ValueError):
            PublicAssets('https://example.org', []).read('https://another.example/')

    def test_interactive_studies(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest('Optional browser integration requires Playwright')
        studies = ROOT/'skills/rstack/references/specimens'
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={'width': 390, 'height': 844}, reduced_motion='reduce')
            page.set_default_timeout(4000)
            errors = []
            page.on('pageerror', errors.append)
            page.goto((studies/'iris.html').as_uri())
            page.locator('input').press('Home')
            ribbon = page.locator('canvas')
            closed = ribbon.screenshot()
            page.locator('input').press('End')
            self.assertEqual(page.locator('output').inner_text(), '100%')
            self.assertNotEqual(ribbon.screenshot(), closed)
            page.goto((studies/'phase.html').as_uri())
            page.get_by_text('Opposite').click()
            self.assertTrue(page.get_by_text('A line of silence.').is_visible())
            self.assertEqual(page.locator('#sum').evaluate('path => path.getBBox().height'), 0)
            page.get_by_text('In step').click()
            self.assertGreater(page.locator('#sum').evaluate('path => path.getBBox().height'), 200)
            page.goto((studies/'soundings.html').as_uri())
            if page.evaluate("!!document.querySelector('#relief').getContext('webgl2')"):
                page.get_by_text('Contour relief').click()
                self.assertTrue(page.locator('#relief').is_visible())
                self.assertEqual(page.locator('[role=status]').inner_text(), '')
            page.add_init_script("""
                const context = HTMLCanvasElement.prototype.getContext;
                HTMLCanvasElement.prototype.getContext = function(type, ...args) {
                    return type === 'webgl2' ? null : context.call(this, type, ...args);
                };
            """)
            page.goto((studies/'soundings.html').as_uri())
            page.get_by_text('Contour relief').click()
            self.assertTrue(page.locator('#relief').is_hidden())
            self.assertIn('unavailable', page.locator('[role=status]').inner_text())
            trace = page.locator('#trace')
            middle = trace.get_attribute('d')
            page.locator('input').press('Home')
            self.assertNotEqual(trace.get_attribute('d'), middle)
            self.assertFalse(errors)
            browser.close()

    def test_fixture_refinement(self):
        try:
            import playwright
        except ImportError:
            self.skipTest('Optional browser integration requires Playwright')
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            site = base/'index.html'
            site.write_bytes((ROOT/'tests/fixtures/visual-study.html').read_bytes())
            server = http.server.ThreadingHTTPServer(('127.0.0.1',0),
                functools.partial(http.server.SimpleHTTPRequestHandler, directory=folder))
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
            records = []
            def inspect(label, motion, *extra):
                subprocess.run([sys.executable,str(ROOT/'rstack'),'inspect',
                    f'http://127.0.0.1:{server.server_port}/index.html','--widths','390','--out',str(base/label),
                    '--motion',motion,*extra],check=True)
                return load_record(base/label/'inspection.json')
            for label in ('before','after'):
                if label == 'after':
                    site.write_text(site.read_text().replace('width: 640px','width: min(100%, 640px)'))
                records.append(inspect(label, 'reduce', '--interactions', '--hover', 'button'))
            moving = inspect('motion', 'no-preference')
            entrance = next(v for v in moving['observations'] if v['state']=='entrance')['measured']
            self.assertEqual(moving['status'], 'complete')
            self.assertTrue(any(a['selector'] and a['selector'].endswith('svg:nth-child(3)') for a in entrance['animations']))
            self.assertEqual(entrance['rootVariables']['--ink'].strip(), '#183d55')
            svg = next(e for e in entrance['elements'] if e['tag']=='svg')
            self.assertIn('opacity', svg['styles'])
            diff = compare(*records)
            settled = next(v for v in diff['comparisons'] if v['state']=='settled')
            self.assertEqual(settled['overflow_px'], [250,0])
            before = next(v for v in records[0]['observations'] if v['state']=='settled')
            self.assertTrue((base/'before'/before['full_screenshot']).is_file())
            self.assertTrue(any(c['selector'].endswith('main:nth-child(1)') for c in before['measured']['checks']['overflowCandidates']))
            self.assertEqual(before['measured']['checks']['brokenImages'], [])
            self.assertEqual(len(diff['comparisons']), 6)
            sample = records[0]['observations'][1]['measured']
            self.assertTrue(any(e.get('renderedFonts') for e in sample['elements']))
            self.assertEqual(sample['animations'], [])
            self.assertEqual(sample['graphics']['contexts'][0]['usage']['context'], '2d')
            hover = next(v for v in records[1]['observations'] if v['state']=='hover')
            button = next(e for e in hover['measured']['elements'] if e['tag']=='button')
            self.assertEqual(button['styles']['backgroundColor'], 'rgb(128, 64, 41)')
            from evidence import write_review
            destination = base/'review.html'
            write_review(destination, base/'before/inspection.json', base/'after/inspection.json', diff)
            self.assertIn('before/390-settled.png', destination.read_text())

    def test_studio_light_study(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest('Optional browser integration requires Playwright')
        study = (ROOT/'skills/rstack/references/specimens/studio-light.html').as_uri()
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={'width': 390, 'height': 844})
            page.set_default_timeout(8000)
            errors = []
            page.on('pageerror', errors.append)
            page.goto(study)
            if page.evaluate("!!document.createElement('canvas').getContext('webgl')"):
                canvas = page.locator('canvas')
                self.assertTrue(canvas.is_visible(), 'shader failed to compile or link')
                lit = canvas.screenshot()
                page.get_by_label('Environment').uncheck()
                self.assertNotEqual(canvas.screenshot(), lit)
            self.assertFalse(errors)
            fallback = browser.new_page()
            fallback.add_init_script("""
                const context = HTMLCanvasElement.prototype.getContext;
                HTMLCanvasElement.prototype.getContext = function(type, ...args) {
                    return type === 'webgl' ? null : context.call(this, type, ...args);
                };
            """)
            fallback.goto(study)
            self.assertTrue(fallback.locator('canvas').is_hidden())
            self.assertTrue(fallback.locator('svg[role=img]').is_visible())
            self.assertIn('Vector proof', fallback.locator('#notice').inner_text())
            browser.close()

    def test_entrance_waits_for_render_blocking_stylesheet(self):
        try:
            import playwright
        except ImportError:
            self.skipTest('Optional browser integration requires Playwright')
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            (base/'index.html').write_text('<!doctype html><link rel="stylesheet" href="style.css">'
                '<p>Slow sheet</p><svg width="2000" height="10"></svg>')
            (base/'style.css').write_text('p{font-family:Georgia,serif}svg{display:block;width:100%}')
            class SlowSheet(http.server.SimpleHTTPRequestHandler):
                def do_GET(self):
                    if self.path == '/style.css':
                        time.sleep(0.4)
                    super().do_GET()
            server = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(SlowSheet, directory=folder))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
            subprocess.run([sys.executable,str(ROOT/'rstack'),'inspect',f'http://127.0.0.1:{server.server_port}/',
                '--widths','390','--out',str(base/'out'),'--motion','no-preference'],check=True)
            entrance = next(v for v in load_record(base/'out/inspection.json')['observations'] if v['state']=='entrance')
            text = next(e for e in entrance['measured']['elements'] if e['tag']=='p')
            self.assertIn('Georgia', text['styles']['fontFamily'])
            self.assertEqual(entrance['measured']['overflow'], 0)

    def test_full_page_capture_keeps_finished_entrance_animations(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest('Optional browser integration requires Playwright')
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            (base/'index.html').write_text('<!doctype html><style>body{margin:0}#card{width:300px;height:300px;'
                'background:#f00;animation:in .3s .1s both}@keyframes in{from{opacity:0}to{opacity:1}}</style>'
                '<div id="card"></div><div style="height:2000px"></div><script>addEventListener("resize",()=>{'
                'card.style.animation="none";card.offsetWidth;card.style.animation=""})</script>')
            server = http.server.ThreadingHTTPServer(('127.0.0.1',0),
                functools.partial(http.server.SimpleHTTPRequestHandler, directory=folder))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
            subprocess.run([sys.executable,str(ROOT/'rstack'),'inspect',f'http://127.0.0.1:{server.server_port}/',
                '--widths','390','--out',str(base/'out'),'--motion','no-preference'],check=True)
            settled = next(v for v in load_record(base/'out/inspection.json')['observations'] if v['state']=='settled')
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                page = browser.new_page()
                page.goto((base/'out'/settled['full_screenshot']).as_uri())
                red = page.evaluate('''() => { const i = document.images[0], c = document.createElement('canvas');
                    c.width = i.naturalWidth; c.height = i.naturalHeight; const x = c.getContext('2d'); x.drawImage(i, 0, 0);
                    return Array.from(x.getImageData(150, 150, 1, 1).data.slice(0, 3)); }''')
                browser.close()
            self.assertEqual(red, [255, 0, 0])
