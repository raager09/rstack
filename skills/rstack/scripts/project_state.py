#!/usr/bin/env python3
"""Optional offline project-state reader. Only init --apply writes files."""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import sys

REF = Path(__file__).resolve().parents[1] / 'references'
SCOPE = ('project', 'category', 'surface', 'platform', 'component')
DIM = ('expression', 'density', 'color', 'motion', 'typography', 'decoration', 'composition', 'depth')
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, required, optional=(), label='object'):
    require(type(obj) is dict, f'{label}: expected object')
    require(set(required) <= obj.keys(), f'{label}: missing {sorted(set(required)-obj.keys())}')
    require(obj.keys() <= set(required)|set(optional), f'{label}: unknown {sorted(obj.keys()-set(required)-set(optional))}')


def slug(v):
    return type(v) is str and len(v) <= 80 and SLUG.fullmatch(v) is not None


def short(v):
    return type(v) is str and 1 <= len(v) <= 1000 and bool(v.strip())


def array(v, test, label):
    require(type(v) is list and all(test(i) for i in v), f'{label}: invalid array')
    require(len(v) == len(set(v)), f'{label}: duplicate values')


def version(obj):
    require(type(obj['schema_version']) is int and obj['schema_version'] == 1, 'schema_version must be 1')


def validate_config(obj):
    fields(obj, ('schema_version','dimensions'), ('profile','constraints','research'), 'config')
    version(obj)
    fields(obj['dimensions'], (), DIM, 'dimensions')
    for k,v in obj['dimensions'].items():
        require(type(v) is int and 0 <= v <= 100, f'dimension {k}: expected integer 0–100')
    if 'profile' in obj:
        profiles = {p['id'] for p in json.loads((REF/'aesthetic-profiles.json').read_text(encoding='utf-8'))} | {'custom'}
        require(type(obj['profile']) is str and obj['profile'] in profiles, 'unknown profile')
    if 'constraints' in obj:
        array(obj['constraints'],lambda v:type(v) is str and len(v)>0,'constraints')
    if 'research' in obj:
        r=obj['research']
        fields(r, (), ('providers','preferred_sources','reference_budget','mobbin_call_budget','include_saved_collections','store_remote_images'), 'research')
        if 'providers' in r:
            fields(r['providers'], (), ('mobbin','public_web','local_catalog'), 'research.providers')
            for k,v in r['providers'].items():
                require((type(v) is str and v in ('auto','ask','off')) if k=='mobbin' else type(v) is bool, f'invalid provider {k}')
        if 'preferred_sources' in r:
            array(r['preferred_sources'],lambda v:type(v) is str and 1<=len(v)<=80 and bool(v.strip()),'preferred_sources')
            require(len(r['preferred_sources'])<=20,'too many preferred sources')
        for k,lo,hi in [('reference_budget',1,12),('mobbin_call_budget',0,5)]:
            if k in r: require(type(r[k]) is int and lo<=r[k]<=hi,f'invalid {k}')
        if 'include_saved_collections' in r: require(type(r['include_saved_collections']) is bool,'invalid collection setting')
        if 'store_remote_images' in r: require(r['store_remote_images'] is False,'remote image storage not supported')
    return obj


def validate_taste(obj):
    fields(obj, ('schema_version','preferences'), label='taste')
    version(obj)
    require(type(obj['preferences']) is list, 'preferences must be array')
    records = {}
    for i,r in enumerate(obj['preferences']):
        label=f'preferences[{i}]'
        fields(r, ('id','decision_key','preference','scope','exceptions','confirmation'), ('supersedes',), label)
        require(slug(r['id']) and slug(r['decision_key']), f'{label}: invalid id or decision_key')
        require(r['id'] not in records, f'{label}: duplicate id')
        require(short(r['preference']), f'{label}: invalid preference')
        fields(r['scope'], (), SCOPE, f'{label}.scope')
        require(all(slug(v) for v in r['scope'].values()), f'{label}: invalid scope value')
        array(r['exceptions'],short,f'{label}.exceptions')
        fields(r['confirmation'], ('date','feedback'), label=f'{label}.confirmation')
        day=r['confirmation']['date']
        require(type(day) is str and re.fullmatch(r'\d{4}-\d{2}-\d{2}',day) is not None, f'{label}: invalid date')
        dt.date.fromisoformat(day)
        require(short(r['confirmation']['feedback']),f'{label}: missing confirmed feedback')
        array(r.get('supersedes',[]),slug,f'{label}.supersedes')
        # Only previous records can be replaced: cycles, unknown IDs and self-replacement rejected.
        for old in r.get('supersedes',[]):
            require(old in records,f'{label}: supersession must reference an earlier record')
            prior=records[old]
            require(prior['decision_key']==r['decision_key'] and prior['scope']==r['scope'], f'{label}: supersession must retain decision key and exact scope')
        records[r['id']]=r
    return obj


def matches(record, context):
    return all(context.get(k)==v for k,v in record['scope'].items())


def resolve(project, personal, context):
    fields(context, (), SCOPE, 'context')
    require(all(slug(v) for v in context.values()),'invalid context identifier')
    groups={}
    for store,data in [('personal',personal),('project',project)]:
        if data is None: continue
        validate_taste(data)
        superseded={i for r in data['preferences'] for i in r.get('supersedes',[])}
        for record in data['preferences']:
            if record['id'] in superseded or not matches(record,context): continue
            rank=(store=='project',len(record['scope']))
            groups.setdefault(record['decision_key'],[]).append((rank,store,record))
    selected=[]; conflicts=[]
    for key,group in sorted(groups.items()):
        rank=max(x[0] for x in group)
        top=[dict(store=s,record=r) for n,s,r in group if n==rank]
        signatures={(x['record']['preference'],tuple(sorted(x['record']['exceptions']))) for x in top}
        if len(signatures)>1:
            conflicts.append({'decision_key':key,'candidates':top})
        else:
            selected.append({'decision_key':key,'candidates':top})
    return {'selected':selected,'conflicts':conflicts,'note':'Candidates only: apply approved DESIGN.md and task constraints first; interpret exceptions manually.'}


def no_symlinks(path, root=None):
    """Refuse links from path up to the resolved root; without root, check the leaf only."""
    path=path.absolute()
    if root is not None: root=root.absolute()
    for p in [path,*path.parents]:
        if p==root: break
        require(not p.is_symlink(),f'symlink refused: {p}')
        if root is None: break
    return path


def unique_keys(pairs):
    obj={}
    for k,v in pairs:
        require(k not in obj,f'duplicate JSON key: {k}')
        obj[k]=v
    return obj


def load_json(path, validator, required=False, root=None):
    no_symlinks(path, root)
    if not path.exists():
        require(not required,f'file not found: {path}')
        return None
    require(path.is_file(),f'not a regular file: {path}')
    require(path.stat().st_size <= 2_000_000,f'state file exceeds 2 MB: {path}')
    return validator(json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=unique_keys))


def paths(root):
    return {'design':root/'DESIGN.md','config':root/'rstack.config.json','taste':root/'.rstack'/'taste.json'}


def init(root, apply=False):
    p=paths(root)
    existing=[]
    for f in p.values():
        no_symlinks(f, root)
        if f.exists(): existing.append(str(f))
    require(not existing,'init refuses existing targets: '+', '.join(existing))
    if p['taste'].parent.exists():
        require(p['taste'].parent.is_dir(), 'expected .rstack directory')
    if not apply: return {'mode':'preview','would_create':[str(f) for f in p.values()],'written':[]}
    payloads={'design':(REF/'DESIGN.template.md').read_text(encoding='utf-8'), 'config':json.dumps({'schema_version':1,'dimensions':{}},indent=2)+'\n','taste':json.dumps({'schema_version':1,'preferences':[]},indent=2)+'\n'}
    written=[]
    made_directory = False
    try:
        if not p['taste'].parent.exists():
            p['taste'].parent.mkdir()
            made_directory = True
        for key,f in p.items():
            no_symlinks(f, root)
            with f.open('x',encoding='utf-8') as out:
                written.append(str(f))
                out.write(payloads[key])
    except (OSError, ValueError):
        for created in reversed(written):
            Path(created).unlink(missing_ok=True)
        if made_directory and not any(p['taste'].parent.iterdir()):
            p['taste'].parent.rmdir()
        raise
    return {'mode':'applied','written':written}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,required=True,help='explicit existing project directory')
    subs=parser.add_subparsers(dest='command',required=True)
    for name in ('check','resolve'):
        sub=subs.add_parser(name)
        sub.add_argument('--personal-file',type=Path,help='explicit authorized optional personal taste file')
        if name=='resolve':
            for k in SCOPE: sub.add_argument('--'+k)
    subs.add_parser('init').add_argument('--apply',action='store_true')
    args=parser.parse_args(argv)
    try:
        root=args.root.resolve()
        require(root.is_dir(),'root must be an existing directory')
        if args.command=='init': result=init(root,args.apply)
        else:
            p=paths(root)
            no_symlinks(p['design'], root)
            require(not p['design'].exists() or p['design'].is_file(),'DESIGN.md must be a file')
            config=load_json(p['config'],validate_config,root=root)
            taste=load_json(p['taste'],validate_taste,root=root)
            personal=None
            if args.personal_file:
                chosen=args.personal_file.expanduser().absolute()
                personal=load_json(chosen.parent.resolve()/chosen.name,validate_taste,True)
            result={'paths':{k:{'path':str(v),'present':v.exists()} for k,v in p.items()},'config':config,'project_record_count':len(taste['preferences']) if taste else 0,'personal_record_count':len(personal['preferences']) if personal else 0,'personal_lookup':bool(args.personal_file),'design_markdown_interpreted':False}
            if args.command=='resolve':
                context={k:getattr(args,k) for k in SCOPE if getattr(args,k) is not None}
                result.update(resolve(taste,personal,context))
        print(json.dumps(result,indent=2,ensure_ascii=False)); return 0
    except (OSError,ValueError,TypeError) as e:
        print(json.dumps({'error':str(e)},ensure_ascii=False),file=sys.stderr); return 1

if __name__=='__main__':
    sys.exit(main())
