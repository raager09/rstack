#!/usr/bin/env python3
"""Optional local browser inspection. Heuristics, not a design score or audit."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit


MEASURE_JS = '''() => {
                    const root=document.documentElement, visible=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return r.width>0&&r.height>0&&s.visibility==='visible'&&s.display!=='none'};
                    const label=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?' .'+e.className.trim().split(/\\s+/).slice(0,2).join('.'):''), overflow=[], clipping=[];
                    for(const e of document.querySelectorAll('body *')){if(!visible(e))continue;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if((r.right>root.clientWidth+2||r.left< -2)&&overflow.length<30)overflow.push({element:label(e),left:Math.round(r.left),right:Math.round(r.right)});
                    if(clipping.length<30&&e.children.length===0&&e.textContent.trim()&&((['hidden','clip'].includes(s.overflowX)&&e.scrollWidth>e.clientWidth+2)||(['hidden','clip'].includes(s.overflowY)&&e.scrollHeight>e.clientHeight+2)))clipping.push({element:label(e),scroll:[e.scrollWidth,e.scrollHeight],client:[e.clientWidth,e.clientHeight]})}
                    return {document_client_width:root.clientWidth,document_scroll_width:root.scrollWidth,horizontal_overflow:root.scrollWidth>root.clientWidth+2,overflow_candidates:overflow,text_clipping_candidates:clipping,broken_images:[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(label).slice(0,30),images_pending:[...document.images].filter(i=>!i.complete).length,font_status:document.fonts.status};
                }'''

def local(url):
    try:
        p = urlsplit(url)
        return p.scheme in ('http', 'https') and p.hostname in ('localhost','127.0.0.1','::1') and not p.username and not p.password
    except ValueError:
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('url', help='Local HTTP(S) page, e.g. http://localhost:3000')
    ap.add_argument('--out', required=True, type=Path, help='New output directory (may not already exist)')
    ap.add_argument('--widths', nargs='+', type=int, default=[1440,1024,768,390])
    ap.add_argument('--height', type=int, default=900)
    ap.add_argument('--chromium', help='Optional installed Chromium executable path')
    args = ap.parse_args()
    if not local(args.url): ap.error('Only loopback HTTP(S) URLs are supported.')
    if not 1 <= len(args.widths) <= 8 or len(set(args.widths)) != len(args.widths) or any(not 240 <= w <= 2560 for w in args.widths) or not 240 <= args.height <= 2160: ap.error('Choose 1–8 distinct widths from 240–2560 and height from 240–2160.')
    if args.out.exists(): ap.error('Output directory already exists; choose a new one.')
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        ap.error('Optional dependency missing: install Python Playwright and Chromium yourself before running.')
    args.out.mkdir(parents=True)
    report={'url':args.url,'height':args.height,'device_scale_factor':1,'reduced_motion':'reduce','network':'Loopback HTTP(S) only; external assets blocked. Fresh unauthenticated contexts.','limitations':['Bounding box and scroll heuristics can flag intentional clipping.','Text clipping candidates are not proof of clipped glyphs.','Missing images can result from blocked external requests.','No contrast, keyboard, functional or WCAG conformance audit.','No screenshots or report data uploaded.'],'viewports':[]}
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium)
        for width in args.widths:
            result={'width':width,'height':args.height,'status':'not completed'}
            ctx=browser.new_context(viewport={'width':width,'height':args.height},device_scale_factor=1,reduced_motion='reduce',service_workers='block',accept_downloads=False)
            blocked=[0]
            def route_handler(route):
                if local(route.request.url) or route.request.url.startswith(('data:','blob:')): route.continue_()
                else: blocked[0]+=1; route.abort()
            ctx.route('**/*',route_handler)
            page=ctx.new_page()
            try:
                response=page.goto(args.url,wait_until='domcontentloaded',timeout=20000)
                if not local(page.url): raise RuntimeError('Navigation left loopback origin')
                page.evaluate('Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,2500))])')
                page.wait_for_timeout(300)
                result.update(page.evaluate(MEASURE_JS))
                result['http_status']=response.status if response else None
                file=f'{width}-viewport.png'; page.screenshot(path=str(args.out/file),animations='disabled',timeout=15000); result['screenshot']=file
                if page.evaluate('document.documentElement.scrollHeight')<=16000:
                    file=f'{width}-full.png'; page.screenshot(path=str(args.out/file),full_page=True,animations='disabled',timeout=15000); result['full_screenshot']=file
                else: result['full_screenshot_skipped']='Page taller than 16000 CSS px'
                result['status']='captured' if result['http_status'] is not None and result['http_status']<400 else 'captured with HTTP warning'
            except Exception as exc: result['error']=str(exc)[:1500]
            finally: result['blocked_requests']=blocked[0];ctx.close();report['viewports'].append(result)
        browser.close()
    (args.out/'inspection.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(args.out/'inspection.json')
    return 0 if all(v['status']=='captured' for v in report['viewports']) else 1

if __name__=='__main__': raise SystemExit(main())
