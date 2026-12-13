"""Read and compare saved visual evidence offline."""
import json
from collections import Counter
from pathlib import Path


def load_record(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if isinstance(data, dict) and 'viewports' in data and 'schema_version' not in data:
        raise ValueError('This is an older inspection report format; capture again with ./rstack inspect')
    if not isinstance(data, dict) or data.get('schema_version') != 1 or not isinstance(data.get('observations'), list):
        raise ValueError('Expected a version 1 inspection record')
    return data


def extract(record):
    samples = []
    for view in record['observations']:
        measured = view['measured']
        frequencies = {}
        for key in ('color','backgroundColor','fontSize','lineHeight','gap','borderRadius'):
            counts = Counter(element['styles'][key] for element in measured['elements'])
            frequencies[key] = dict(counts.most_common())
        samples.append({'sample_frequencies': frequencies, 'width': view['width'], 'state': view['state'], 'image': view['screenshot'],
                        'root_variables': measured['rootVariables'],
                        'elements': [{key: element.get(key) for key in ('selector','styles','renderedFonts')}
                                     for element in measured['elements']]})
    return {'source':record['target'], 'evidence':'measured', 'samples':samples}


def compare(before, after):
    dimensions = ('width', 'height', 'state', 'motion', 'mobile', 'touch', 'scale')
    def indexed(record):
        return {tuple(view[k] for k in dimensions):view for view in record['observations']}
    left, right = indexed(before), indexed(after)
    if not left.keys() & right.keys():
        raise ValueError('No matching viewport and state')
    rows = []
    for key in sorted(left.keys() & right.keys()):
        a, b = left[key], right[key]
        previous = {e['selector']:e for e in a['measured']['elements']}
        changes = []
        for element in b['measured']['elements']:
            old = previous.pop(element['selector'], None)
            if old is None:
                changes.append({'selector':element['selector'], 'change':'appeared'})
                continue
            fields = {field:[old.get(field), element.get(field)] for field in ('rect','renderedFonts')
                      if old.get(field) != element.get(field)}
            styles = {prop:[old['styles'].get(prop), element['styles'].get(prop)]
                      for prop in sorted(old['styles'].keys() | element['styles'].keys())
                      if old['styles'].get(prop) != element['styles'].get(prop)}
            if styles:
                fields['styles'] = styles
            if fields:
                changes.append({'selector':element['selector'],'changed':fields})
        changes.extend({'selector':selector,'change':'disappeared'} for selector in previous)
        rows.append({**dict(zip(dimensions,key)), 'images':[a['screenshot'],b['screenshot']],
                     'overflow_px':[a['measured']['overflow'], b['measured']['overflow']], 'elements':changes})
    return {'sources':[before['target'],after['target']], 'comparisons':rows,
            'unmatched_states':len(left.keys() ^ right.keys()),
            'capture_status':[before.get('status', 'unknown'), after.get('status', 'unknown')],
            'different_conditions':[k for k in ('browser','mode','asset_origins','hover_selector') if before.get(k)!=after.get(k)]}


def write_review(out, before, after, result):
    import html
    import os
    from urllib.parse import quote

    def image_path(record_path, name):
        image = Path(name)
        if image.name != name or image.suffix != '.png':
            raise ValueError('Expected a local screenshot filename')
        path = record_path.resolve().parent/image
        if path.is_symlink() or not path.is_file():
            raise ValueError('Screenshot missing or linked outside capture directory')
        return html.escape(quote(os.path.relpath(path, out.resolve().parent).replace(os.sep, '/')))

    blocks = ['<!doctype html><html lang="en"><meta charset="utf-8">',
              '<meta name="viewport" content="width=device-width, initial-scale=1">',
              '<title>Visual comparison</title><style>body{font:1rem/1.5 system-ui;margin:2rem} '
              '.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));gap:1rem} '
              'figure{margin:0}img{width:100%;height:auto}</style><main><h1>Visual comparison</h1>']
    if result['different_conditions']:
        blocks.append('<p>Capture conditions differ across ' + html.escape(', '.join(result['different_conditions'])) + '.</p>')
    for row in result['comparisons']:
        blocks.append(f'<section><h2>{int(row["width"])} px · {html.escape(row["state"])}</h2>')
        blocks.append(f'<p>Horizontal overflow changed from {int(row["overflow_px"][0])} to {int(row["overflow_px"][1])} px.</p><div class="pair">')
        for label, record, name in zip(('Before','After'), (before,after), row['images']):
            blocks.append(f'<figure><figcaption>{label}</figcaption><img loading="lazy" src="{image_path(record,name)}" alt="{label} capture"></figure>')
        blocks.append('</div></section>')
    with out.open('x', encoding='utf-8') as stream:
        stream.write(''.join(blocks) + '</main></html>')
