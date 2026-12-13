#!/usr/bin/env python3
"""Render an authorized annotation board. No network, remote images or overwrites."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlsplit

LABELS={'catalog-note','observed','inferred','unavailable'}
CSS='''*{box-sizing:border-box}body{margin:0;background:#f5f4f0;color:#202320;font:16px/1.55 system-ui,sans-serif}main{max-width:1120px;padding:48px 24px;margin:auto}header{border-bottom:1px solid #b8b9b0;padding-bottom:28px;margin-bottom:28px}h1{font-size:clamp(28px,5vw,50px);line-height:1.06;letter-spacing:-.04em;margin:12px 0}h2{font-size:24px;letter-spacing:-.03em}h3{margin:0;font-size:20px}small,.muted{color:#5c625c}a{color:#174d69;overflow-wrap:anywhere}section.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px}article{padding:24px;background:#fff;border:1px solid #d4d5cd;min-width:0;overflow-wrap:anywhere}dl{margin:18px 0 0}dt{font-size:12px;font-weight:700;color:#555f55;margin-top:14px}dd{margin:3px 0 0}.label{font-size:12px;border:1px solid #b8b9b0;display:inline-block;padding:3px 7px;margin:12px 0}.synthesis{border-top:1px solid #b8b9b0;margin-top:32px;padding-top:20px}footer{margin-top:28px;border-top:1px solid #ccc;padding-top:18px;font-size:13px;color:#5c625c}'''
def esc(x): return html.escape(x,quote=True)
def text(x,field,allow_empty=False):
    if type(x) is not str or len(x)>4000 or (not allow_empty and not x.strip()): raise ValueError('invalid '+field)
    return x

def safe_url(url):
    text(url,'url',True)
    if not url: return ''
    p=urlsplit(url)
    if p.scheme not in ('https','http') or not p.hostname or p.username is not None or p.password is not None: raise ValueError('only public http(s) reference links allowed')
    # Conservative block for known Mobbin hosts; this is not a comprehensive rights classifier.
    if p.hostname.lower().rstrip('.').split('.')[-2:]==['mobbin','com'] or 'mobbin' in p.hostname.lower().split('.'): raise ValueError('Mobbin content is live-only; do not export to a board')
    return url

def render(data):
    if type(data) is not dict or set(data)!={'title','question','references','synthesis'}: raise ValueError('invalid board structure')
    title=esc(text(data['title'],'title')); question=esc(text(data['question'],'question'))
    refs=data['references']; syn=data['synthesis']
    if type(refs) is not list or not 1<=len(refs)<=12: raise ValueError('expected 1–12 references')
    cards=[]
    for r in refs:
        fields={'name','url','artifact','evidence','observation','principle','application','avoid'}
        if type(r) is not dict or set(r)!=fields: raise ValueError('invalid reference record')
        for k in fields: text(r[k],k,k=='url')
        if r['evidence'] not in LABELS: raise ValueError('invalid evidence label')
        if 'mobbin' in r['name'].casefold() or 'mobbin' in r['artifact'].casefold(): raise ValueError('Mobbin references must stay live-only')
        url=safe_url(r['url']); link=f'<a href="{esc(url)}" rel="noreferrer noopener">Open reference</a>' if url else '<span class="muted">Local / original study</span>'
        labels=[('Artifact','artifact'),('Observation or note','observation'),('Principle','principle'),('Application','application'),('Do not copy','avoid')]
        cards.append(f'<article><h3>{esc(r["name"])}</h3><span class="label">{esc(r["evidence"])}</span><br>{link}<dl>'+''.join(f'<dt>{label}</dt><dd>{esc(r[key])}</dd>' for label,key in labels)+'</dl></article>')
    if type(syn) is not dict or set(syn)!={'thesis','principles','signature','omit'}: raise ValueError('invalid synthesis')
    def listing(v):
        if type(v) is not list or len(v)>12: raise ValueError('invalid synthesis list')
        return '<ul>'+''.join('<li>'+esc(text(i,'list item'))+'</li>' for i in v)+'</ul>'
    return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'"><title>{title}</title><style>{CSS}</style><main><header><small>rstack / Research board</small><h1>{title}</h1><p>{question}</p></header><section class="grid">{"".join(cards)}</section><section class="synthesis"><h2>Design synthesis</h2><p>{esc(text(syn["thesis"],"thesis"))}</p><h3>Principles</h3>{listing(syn["principles"])}<h3>Signature detail</h3><p>{esc(text(syn["signature"],"signature"))}</p><h3>Omit</h3>{listing(syn["omit"])}</section><footer>Evidence labels are author-supplied, not independently verified. No remote images or provider content are included. Only use references you are allowed to retain.</footer></main></html>'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    try:
        result=render(json.loads(a.input.read_text(encoding='utf-8')))
        with a.out.open('x',encoding='utf-8') as f: f.write(result)
    except (ValueError,OSError) as e:p.error(str(e))
    print(a.out)
if __name__=='__main__':main()
