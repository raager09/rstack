"""Paired visual benchmark. No network or paid model calls by default."""
import argparse, hashlib, html, json, random, re, shutil, subprocess, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TASKS={t['id']:t['brief'] for t in json.loads((ROOT/'evals/tasks.json').read_text())}
WIDTHS=(1440,1024,768,390)
CRITERIA={'art_direction':15,'typography':15,'composition':15,'originality':15,'hierarchy':10,'color_contrast':10,'consistency':5,'interaction_appearance':5,'responsive_design':5,'readability':5}
ARMS=('baseline','rstack')
def dump(path,data):
    with path.open('x',encoding='utf-8') as f: json.dump(data,f,indent=2)
def load(path): return json.loads(path.read_text(encoding='utf-8'))
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def prompt(task): return TASKS[task]+'\nReturn only a complete standalone HTML document with inline CSS, no remote resources, scripts, or external dependencies. Make it responsive at desktop and mobile widths. Use fictional data and original graphics. No commentary or markdown fences.'
def prepare(out, tasks, trials=1, fixture=False, model='manual-unspecified'):
    if not 1<=trials<=20 or not tasks or len(set(tasks))!=len(tasks) or any(t not in TASKS for t in tasks): raise ValueError('invalid tasks or trial count')
    out.mkdir(parents=True,exist_ok=False)
    rows=[]
    for t in tasks:
        for i in range(1,trials+1):
            pair=f'{t}-{i:02d}'; d=out/pair; d.mkdir(); p=prompt(t); (d/'prompt.txt').write_text(p,encoding='utf-8')
            for arm in ARMS: (d/arm).mkdir()
            rows.append({'id':pair,'task':t,'prompt_sha256':digest(p)})
    dump(out/'manifest.json',{'kind':'hand-authored-fixture' if fixture else 'model-evaluation','model':model,'pairs':rows,'widths':WIDTHS,'criteria':CRITERIA})
def pair_dir(out,pair,arm):
    if arm not in ARMS or pair not in {p['id'] for p in load(out/'manifest.json')['pairs']}: raise ValueError('unknown pair/arm')
    return out/pair/arm
def import_html(out,pair,arm,source):
    dest=pair_dir(out,pair,arm)/'index.html'
    s=source.read_text(encoding='utf-8')
    if len(s)>2_000_000 or not re.search(r'<html\b',s,re.I): raise ValueError('expected standalone HTML, <=2MB')
    with dest.open('x',encoding='utf-8') as f: f.write(s)
def render(out, chromium=None, retry_failed=False):
    from playwright.sync_api import sync_playwright
    m=load(out/'manifest.json')
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=chromium,headless=True)
        for pair in m['pairs']:
            for arm in ARMS:
                d=pair_dir(out,pair['id'],arm); src=d/'index.html'; report=d/'technical.json'
                if report.exists():
                    if not retry_failed or load(report)['status'] != 'failed':
                        continue
                    if (out/'review').exists():
                        raise ValueError('Retry before preparing the blind review packet')
                    report.unlink()
                if not src.exists(): continue
                # Offline, JS disabled, no file navigation: render only imported markup.
                ctx=browser.new_context(java_script_enabled=False,accept_downloads=False,offline=True,reduced_motion='reduce',service_workers='block')
                ctx.route('**/*',lambda r:r.abort())
                page=ctx.new_page(); results=[]
                try:
                    for width in WIDTHS:
                        page.set_viewport_size({'width':width,'height':900})
                        page.set_content(src.read_text(encoding='utf-8'),wait_until='domcontentloaded',timeout=15000)
                        data=page.evaluate('''() => ({overflow:Math.max(0,document.documentElement.scrollWidth-innerWidth),height:document.documentElement.scrollHeight,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length})''')
                        page.screenshot(path=str(d/f'{width}.png'),animations='disabled',timeout=15000)
                        results.append({'width':width,**data,'captureHeight':900,'truncated':data['height']>900})
                    dump(report,{'status':'rendered','measurements':results,'limitations':'Static HTML, JS disabled; no WCAG or functional audit.'})
                except Exception as e: dump(report,{'status':'failed','error':str(e)[:500],'measurements':results})
                finally: ctx.close()
        browser.close()
def blind(out, seed=None):
    m=load(out/'manifest.json'); review=out/'review'; key=out/'private-key.json'
    if key.exists() or review.exists(): raise FileExistsError('review already exists')
    review.mkdir(); rng=random.Random(seed); mapping={}; ratings={}
    for p in m['pairs']:
        name=p['id']; arms=list(ARMS); rng.shuffle(arms); mapping[name]=dict(zip(('A','B'),arms)); ratings[name]={}
        for label,arm in mapping[name].items():
            dest=review/name/label; dest.mkdir(parents=True)
            for width in WIDTHS:
                source=out/name/arm/f'{width}.png'
                if source.exists(): shutil.copyfile(source,dest/source.name)
            ratings[name][label]={k:None for k in CRITERIA}
    dump(key,mapping); dump(review/'ratings.json',ratings)
    (review/'README.txt').write_text('Rate each criterion 1–5: 1 poor, 3 adequate, 5 excellent against the brief. Leave missing cases null. Do not inspect the private key or original arm folders. Static screenshot judgment only.\n',encoding='utf-8')
    for p in m['pairs']: shutil.copyfile(out/p['id']/'prompt.txt',review/p['id']/'prompt.txt')
def score(r):
    if set(r)!=set(CRITERIA): raise ValueError('invalid criteria')
    for v in r.values():
        if v is not None and (type(v)!=int or not 1<=v<=5): raise ValueError('ratings must be 1–5 or null')
    if None in r.values(): return None
    return sum(r[k]*w/5 for k,w in CRITERIA.items())
def report(out):
    m=load(out/'manifest.json'); key=load(out/'private-key.json') if (out/'private-key.json').exists() else {}; ratings=load(out/'review/ratings.json') if (out/'review/ratings.json').exists() else {}; rows=[]
    for p in m['pairs']:
        name=p['id']; row={'pair':name,'arms':{}}
        for arm in ARMS:
            d=out/name/arm; technical=load(d/'technical.json') if (d/'technical.json').exists() else {'status':'missing'}
            label=next((l for l,a in key.get(name,{}).items() if a==arm),None)
            r=ratings.get(name,{}).get(label); s=score(r) if r is not None else None
            row['arms'][arm]={'technical':technical,'score':s if technical['status']=='rendered' else None}
        rows.append(row)
    complete=[r for r in rows if all(r['arms'][a]['score'] is not None for a in ARMS)]
    data={'kind':m['kind'],'model':m['model'],'total_pairs':len(rows),'scored_pairs':len(complete),'paired_mean_delta':sum(r['arms']['rstack']['score']-r['arms']['baseline']['score'] for r in complete)/len(complete) if complete else None,'pairs':rows}
    dump(out/'report.json',data)
    esc=html.escape; parts=['<!doctype html><meta charset=utf-8><title>rstack / bench</title><style>body{font:16px system-ui;margin:40px auto;max-width:1120px;padding:0 18px;color:#222}img{width:100%;border:1px solid #ddd}.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}small{color:#555}h1{font-size:42px;letter-spacing:-2px}</style><h1>rstack / bench</h1>',f'<p>{esc(m["kind"])} · {len(complete)}/{len(rows)} pairs scored. Unrated cases are not assigned scores.</p>']
    if m['kind']=='hand-authored-fixture': parts.append('<strong>Hand-authored demo — not evidence of model performance.</strong>')
    for r in rows:
        parts.append(f'<h2>{esc(r["pair"])}</h2><div class="pair">')
        for arm in ARMS:
            v=r['arms'][arm]; parts.append(f'<section><h3>{arm}</h3><p>{esc(v["technical"]["status"])} · score: {v["score"] if v["score"] is not None else "unrated"}</p>')
            for width in (1440,390):
                rel=f'{r["pair"]}/{arm}/{width}.png'
                if (out/rel).exists(): parts.append(f'<p><small>{width}px</small></p><img src="{esc(rel)}" alt="{arm} screenshot at {width}px">')
            parts.append('</section>')
        parts.append('</div>')
    with (out/'report.html').open('x',encoding='utf-8') as f:f.write(''.join(parts))
    return data

def fixture(out):
    prepare(out,['infrastructure','settings'],fixture=True,model='none')
    for p in load(out/'manifest.json')['pairs']:
        for arm in ARMS:
            good=arm=='rstack'; infra=p['task']=='infrastructure'; title='Northline Compute' if infra else 'Studio Desk'; heading='Dedicated by design.' if infra else 'Account settings'; labels=['Compute 01','Compute 02','Compute 03'] if infra else ['Profile','Notifications','Sessions']; vals=['$49 / mo','$89 / mo','$129 / mo'] if infra else ['Manage your name','Email updates','Active devices']; color='#152a28' if infra else '#26324a'; css='body{margin:0;font:16px system-ui;background:#f5f5ef;color:#202522}main{max-width:1060px;margin:auto;padding:40px 24px}header{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #aaa;padding-bottom:16px}h1{font-size:clamp(38px,7vw,84px);letter-spacing:-.06em;line-height:1;margin:55px 0 15px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1px;background:#b9bdb6;border:1px solid #b9bdb6;margin-top:40px}article{padding:24px;background:#fff}button{background:'+color+';color:white;border:0;padding:12px 20px}footer{margin-top:45px;color:#505650}' if good else 'body{font:16px system-ui;background:#f4eaff;color:#272033}main{padding:20px}header{border:3px solid #bd96df;padding:20px;border-radius:25px;text-align:center}h1{font-size:42px;text-align:center}.cards{display:flex;flex-wrap:wrap;justify-content:center;gap:15px}article{background:white;border:4px solid #d1a2ed;border-radius:25px;padding:24px;box-shadow:0 10px 20px #d4aaf3}button{border:0;border-radius:30px;background:#8244a7;color:white;padding:12px}footer{text-align:center;margin:30px}'
            text=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>{css}</style><main><header><strong>{title}</strong><span>Overview / Account</span></header><h1>{heading}</h1><p>Clear information. Simple controls. Built around your work.</p><button>Get started</button><div class="cards">'+''.join(f'<article><h2>{l}</h2><p>{v}</p><button>View details</button></article>' for l,v in zip(labels,vals))+'</div><footer>All systems operational · Support</footer></main></html>'
            (out/p['id']/arm/'index.html').write_text(text,encoding='utf-8')

def main():
    a=argparse.ArgumentParser(description=__doc__); sub=a.add_subparsers(dest='cmd',required=True)
    sub.add_parser('list'); b=sub.add_parser('prepare'); b.add_argument('out',type=Path); b.add_argument('--task',choices=TASKS,action='append'); b.add_argument('--trials',type=int,default=1); b.add_argument('--model',default='manual-unspecified')
    for cmd in ('fixture','render','blind','report','import'):
        b=sub.add_parser(cmd); b.add_argument('out',type=Path)
        if cmd=='render':
            b.add_argument('--chromium')
            b.add_argument('--retry-failed',action='store_true')
        if cmd=='blind': b.add_argument('--seed',type=int)
        if cmd=='import': b.add_argument('pair');b.add_argument('arm',choices=ARMS);b.add_argument('source',type=Path)
    x=a.parse_args()
    if x.cmd=='list': print(json.dumps(TASKS,indent=2));return
    if x.cmd=='prepare':prepare(x.out,x.task or list(TASKS),x.trials,model=x.model)
    elif x.cmd=='import':import_html(x.out,x.pair,x.arm,x.source)
    elif x.cmd=='fixture':fixture(x.out)
    elif x.cmd=='render':render(x.out,x.chromium,x.retry_failed)
    elif x.cmd=='blind':blind(x.out,x.seed)
    elif x.cmd=='report': print(json.dumps(report(x.out),indent=2))
if __name__=='__main__':main()
