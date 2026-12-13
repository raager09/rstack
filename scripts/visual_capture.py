"""Capture a versioned evidence record with optional Chromium tooling."""
from datetime import datetime, timezone
import json
from pathlib import Path
import signal
import subprocess
import sys
from types import SimpleNamespace
from urllib.parse import urlsplit

from capture_policy import PublicAssets

SAMPLE = Path(__file__).with_name('sample_visual.js')


def local(url):
    try:
        p = urlsplit(url)
        return p.scheme in ('http', 'https') and p.hostname in ('localhost','127.0.0.1','::1') and p.username is None and p.password is None
    except ValueError:
        return False


def fonts(session, elements):
    from playwright.sync_api import Error
    document = session.send('DOM.getDocument')['root']['nodeId']
    for element in elements:
        if element['tag'] not in ('h1', 'h2', 'h3', 'p', 'button', 'a'):
            continue
        try:
            node = session.send('DOM.querySelector', {'nodeId': document, 'selector': element['selector']})
            result = session.send('CSS.getPlatformFontsForNode', node)
            element['renderedFonts'] = result['fonts']
        except Error:
            element['renderedFonts'] = None


def capture(args):
    from playwright.sync_api import sync_playwright, Error
    if args.hover and not args.interactions:
        raise ValueError('--hover requires --interactions')
    url = args.url
    parts = urlsplit(url)
    if not args.public and not local(url):
        raise ValueError('Local inspection requires a loopback URL. Use --public for public HTTPS.')
    if args.asset_origin and not args.public:
        raise ValueError('Asset origins require public mode')
    if args.public:
        PublicAssets(url, args.asset_origin)
    if not all(240 <= w <= 2560 for w in args.widths) or len(set(args.widths)) != len(args.widths) or len(args.widths) > 8:
        raise ValueError('Choose up to eight distinct widths between 240 and 2560')
    args.out.mkdir(mode=0o700, parents=True, exist_ok=False)
    record = {'schema_version': 1, 'target': parts._replace(query='', fragment='').geturl(),
              'captured_at': datetime.now(timezone.utc).isoformat(), 'mode': 'public' if args.public else 'local',
              'hover_selector': args.hover, 'asset_origins': sorted(set(args.asset_origin)), 'observations': [], 'failures': [],
              'limitations': ['DOM samples cover up to 40 visible semantic elements, headings, controls and canvases first. Graphics instrumentation observes main-thread context requests and shader compile calls only.',
                              'Geometry, motion and glyph usage are runtime samples. Screenshot and sample times can differ.',
                              'Overflow and text clipping candidates can flag intentional clipping; they do not prove clipped glyphs. Missing images can result from blocked requests.',
                              'No contrast, keyboard, functional or WCAG conformance audit.']}
    path = args.out / 'inspection.json'
    def save():
        pending = path.with_suffix('.tmp')
        pending.write_text(json.dumps(record, indent=2), encoding='utf-8')
        pending.replace(path)
    record['status'] = 'in_progress'
    save()
    try:
        with sync_playwright() as pw:
            launch = {'executable_path': args.chromium}
            if args.public:
                launch.update(chromium_sandbox=True, proxy={'server':'http://127.0.0.1:1','bypass':'<-loopback>'},
                              args=['--force-webrtc-ip-handling-policy=disable_non_proxied_udp'])
            browser = pw.chromium.launch(**launch)
            record['browser'] = browser.version
            for width in args.widths:
                context = browser.new_context(viewport={'width':width,'height':900}, device_scale_factor=1,
                    is_mobile=width <= 480, has_touch=width <= 768, reduced_motion=args.motion,
                    service_workers='block', accept_downloads=False)
                transport = PublicAssets(url, args.asset_origin) if args.public else None
                blocked = 0

                def route_request(route):
                    nonlocal blocked
                    request = route.request
                    try:
                        dest = urlsplit(request.url)
                        if request.method != 'GET':
                            raise ValueError()
                        if dest.scheme in ('data', 'blob'):
                            route.continue_()
                        elif transport:
                            status, headers, body = transport.read(request.url)
                            route.fulfill(status=status, headers=headers, body=body)
                        elif local(request.url) and dest.netloc == parts.netloc and dest.scheme == parts.scheme:
                            route.continue_()
                        else:
                            raise ValueError()
                    except (OSError, ValueError, subprocess.SubprocessError):
                        blocked += 1
                        route.abort()

                context.route('**/*', route_request)
                context.route_web_socket('**/*', lambda ws: ws.close())
                context.add_init_script(path=SAMPLE.with_name('graphics_probe.js'))
                page = context.new_page()
                page.set_default_timeout(8000)
                state = 'setup'
                try:
                    session = context.new_cdp_session(page)
                    session.send('DOM.enable')
                    session.send('CSS.enable')
                    states = ['entrance', 'settled']
                    if args.interactions:
                        states.extend(['stationary', 'pointer', 'scroll'])
                        if args.hover:
                            states.append('hover')
                    for state in states:
                        blocked = 0
                        if state != 'settled':
                            page.mouse.move(0, 0)
                            response = page.goto(url, wait_until='domcontentloaded', timeout=20000)
                            if not response or not response.ok:
                                raise ValueError('Page navigation failed')
                        if state == 'entrance':
                            # DOMContentLoaded can precede render-blocking CSS; the first frame cannot.
                            page.evaluate('Promise.race([new Promise(r=>requestAnimationFrame(()=>r())),new Promise(r=>setTimeout(r,5000))])')
                        else:
                            page.evaluate('Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,2000))])')
                            if state == 'hover':
                                page.locator(args.hover).first.hover(timeout=3000)
                            if state == 'pointer':
                                page.mouse.move(width // 2, 450, steps=8)
                            if state == 'scroll':
                                page.mouse.wheel(0, 600)
                            page.wait_for_timeout(600)
                        observed = page.evaluate(SAMPLE.read_text(encoding='utf-8'))
                        fonts(session, observed['elements'])
                        image = f'{width}-{state}.png'
                        page.screenshot(path=str(args.out/image), timeout=10000)
                        extra = {}
                        if state == 'settled' and page.evaluate('document.documentElement.scrollHeight') <= 16000:
                            extra['full_screenshot'] = f'{width}-settled-full.png'
                            # Full-page capture resizes the viewport, which can restart entrance animations.
                            settle = page.add_style_tag(content='*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important}')
                            page.screenshot(path=str(args.out/extra['full_screenshot']), full_page=True, timeout=15000)
                            settle.evaluate('node => node.remove()')
                        record['observations'].append(dict(width=width, height=900, state=state,
                            motion=args.motion, mobile=width <= 480, touch=width <= 768, scale=1,
                            screenshot=image, elapsed_ms=round(page.evaluate('performance.now()')), blocked_requests=blocked,
                            measured=observed, **extra))
                except (Error, ValueError) as exc:
                    record['failures'].append({'width':width, 'reason':type(exc).__name__, 'state':state,
                                               'detail':str(exc).splitlines()[0][:300] if str(exc) else ''})
                finally:
                    context.close()
                    save()
            browser.close()
        record['status'] = ('failed' if not record['observations'] else 'partial') if record['failures'] else 'complete'
    except Exception:
        record['status'] = 'partial' if record['observations'] else 'failed'
        raise
    finally:
        save()
    return path, bool(record['failures'])


def stop(signum, frame):
    raise TimeoutError('Capture stopped before completion')


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, stop)
    options = SimpleNamespace(**json.load(sys.stdin))
    options.out = Path(options.out)
    try:
        result, partial = capture(options)
    except (ImportError, ValueError, OSError) as exc:
        sys.exit(str(exc))
    print(result)
    sys.exit(int(partial))
