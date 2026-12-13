#!/usr/bin/env python3
"""Offline catalog retrieval. Never contacts external providers."""
import argparse
import json
from pathlib import Path
import re

INDEX = Path(__file__).resolve().parents[1] / 'references' / 'research-index.json'
STOP = {'a','an','the','for','of','and','with','to','in','on','design','website'}

def normalize(s):
    return ' '.join(re.findall(r'[\w]+', s.casefold().replace('_',' ')))

def words(s):
    return set(normalize(s).split()) - STOP

def search(rows, query='', kind=None, category=None, tag=None, profile=None, limit=4, complementary=False):
    if type(limit) is not int or not 1 <= limit <= 12:
        raise ValueError('limit must be between 1 and 12')
    q=words(query); phrase=normalize(query); out=[]
    if phrase and not q:
        raise ValueError('Query has only generic words; add a product, visual or domain keyword')
    for row in rows:
        if kind and row['kind']!=kind: continue
        if category and normalize(row['category'])!=normalize(category): continue
        if tag and normalize(tag) not in {normalize(t) for t in row['tags']}: continue
        name=normalize(row['name']); name_terms=words(row['name'])
        tag_terms=words(' '.join(row['tags'])); category_terms=words(row['category'])
        detail=words(row['study']+' '+row['application'])
        hit=q & (name_terms|tag_terms|category_terms|detail)
        exact=bool(phrase and phrase==name)
        if q and not hit and not exact: continue
        score=0; reasons=[]
        if exact: score+=30; reasons.append('exact name')
        for label,terms,weight in [('name',name_terms,7),('tags',tag_terms,4),('category',category_terms,3),('study notes',detail,2)]:
            found=q & terms
            if found: score+=weight*len(found); reasons.append(f'{label}: '+', '.join(sorted(found)))
        if profile and normalize(profile) in {normalize(t) for t in row['tags']}:
            score+=5; reasons.append('profile: '+profile)
        if category: reasons.append('category filter')
        if tag: reasons.append('tag filter')
        if not reasons: reasons=['unranked catalog browse']
        out.append(dict(row,score=score,match_reasons=reasons))
    ranked = sorted(out, key=lambda row: (-row['score'], row['name'].casefold(), row['id']))
    destinations = {}
    for row in ranked:
        destination = row['url'].rstrip('/')
        if destination not in destinations:
            destinations[destination] = row
    candidates = list(destinations.values())
    if complementary:
        selected = []
        categories = set()
        while candidates and len(selected) < limit:
            best = max(candidates, key=lambda row: (row['score'], row['category'] not in categories))
            selected.append(best)
            categories.add(best['category'])
            candidates.remove(best)
        return selected
    return candidates[:limit]

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('query',nargs='?',default='');p.add_argument('--kind',choices=['product','resource']); p.add_argument('--category'); p.add_argument('--tag'); p.add_argument('--profile');p.add_argument('--limit',type=int,default=4);p.add_argument('--json',action='store_true',dest='as_json')
    p.add_argument('--complementary', action='store_true', help='Prefer different categories among matching candidates')
    a=p.parse_args()
    try: result=search(json.loads(INDEX.read_text(encoding='utf-8')),a.query,a.kind,a.category,a.tag,a.profile,a.limit,a.complementary)
    except (OSError,ValueError) as e: p.error(str(e))
    if a.as_json: print(json.dumps({'evidence':'catalog-note','results':result},ensure_ascii=True,indent=2))
    else:
        print('Catalog candidates only — not live or inspected results.')
        if not result: print('No matching entries. Broaden the query or filters.')
        for r in result:
            print(f"\n{r['name']} [{r['kind']}] — {r['url']}\n  {r['study']}\n  Application: {r['application']}\n  Match: {'; '.join(r['match_reasons'])}\n  Caution: {r['caution']}")
if __name__=='__main__': main()
