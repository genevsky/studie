"""Controleert <modulemap>/data.json (leer.js) en schrijft data.js (window.EXAM). Gebruik: python build_data.py <modulemap>"""
import json, sys, os
mod = sys.argv[1]
d = json.load(open(f'{mod}/data.json'))
kinds = {'mc', 'tf', 'type', 'pick', 'order', 'sort', 'fill', 'open', 'num', 'formula', 'paper', 'calc', 'gen', 'conj', 'map', 'maplab', 'rko'}
def bsrc(b): return f'bronnen/p{b}.jpg' if isinstance(b, int) else b['src']
for t in d['topics']:
    assert t['id'] not in ('mix', 'go'), f"onderwerp-id {t['id']} is gereserveerd door leer.js"
    for i, q in enumerate(t['qs']):
        where = f"{t['id']} vraag {i}: {q.get('q', q.get('g'))}"
        assert q['k'] in kinds, where
        if q['k'] == 'mc': assert 0 <= q['a'] < len(q['opts']), where
        if q['k'] == 'pick': assert all(o in q['opts'] for o in q['ok']), where
        if q['k'] == 'fill': assert all(it[1] in q['opts'] for it in q['items']), where
        if q['k'] == 'sort': assert all(it[1] in q['cats'] for it in q['items']), where
        if q['k'] in ('type',): assert isinstance(q['a'], list) and q['a'], where
        if q['k'] in ('map', 'maplab'):
            P = d['map']['pts']; x0, y0, x1, y1 = q['view']
            ids = q['ids'] if q['k'] == 'maplab' else [q['a']] + q.get('opts', []) + q.get('cands', [])
            assert all(n in P for n in ids), where
            show = q['ids'] if q['k'] == 'maplab' else [q['a']] + q.get('cands', [])
            assert all(x0 <= P[n]['x'] <= x1 and y0 <= P[n]['y'] <= y1 for n in show), where
            if q.get('mode') == 'type': assert isinstance(q.get('alts', []), list), where
            if q.get('mode') == 'tap': assert q['a'] in q['cands'], where
            if q.get('mode') == 'name': assert q['a'] in q['opts'] and len(set(q['opts'])) == len(q['opts']), where
        if q['k'] == 'rko':
            Z = q['s'].split(' / '); OF = {'pv': ['pv'], 'ow': ['ow'], 'wg': ['pv', 'wg'], 'lv': ['lv'], 'mv': ['mv'], 'bwb': ['bwb'], 'arg': ['ow', 'lv', 'mv'], 'adj': ['bwb'], 'split': []}
            assert len(Z) == len(q['l']) and all(z.strip() == z and z for z in Z), where
            assert all(l in ('pv', 'ow', 'wg', 'lv', 'mv', 'bwb', 'x') for l in q['l']) and q['steps'] and all(st in OF for st in q['steps']), where
            for st in ('pv', 'wg', 'arg'):
                if st in q['steps']: assert any(l in OF[st] for l in q['l']), where + ' (geen ' + st + ')'
        if q.get('txt'): assert q['txt'] in d.get('texts', {}), where
        if q.get('tab'): assert q['tab'] in d.get('tables', {}), where
        for f in [q.get('img')] + [x[0] for x in t.get('fig', [])]:
            if f: assert os.path.exists(f'{mod}/{f}'), f
    for b in t.get('bron', []): assert os.path.exists(f'{mod}/{bsrc(b)}'), bsrc(b)
for b in d.get('bronnen', {}).get('pages', []): assert os.path.exists(f'{mod}/{bsrc(b)}'), bsrc(b)
for f in d.get('bronnen', {}).get('files', []): assert f['href'].startswith('https://') or os.path.exists(f"{mod}/{f['href']}"), f['href']
if 'map' in d: assert os.path.exists(f"{mod}/{d['map']['src']}"), d['map']['src']
open(f'{mod}/data.js', 'w').write('window.EXAM=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(d['topics']), 'onderwerpen,', sum(len(t['qs']) + len(t.get('beg', [])) for t in d['topics']), 'vragen')
