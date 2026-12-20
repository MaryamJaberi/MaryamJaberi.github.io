# -*- coding: utf-8 -*-
"""Build compact data/library/shelf-data.json from data/library/library.json for the
unified site-wide bookshelf library widget (core/lib-shelf.js).
Zero Drive IDs or private paths reach the public output.
Run: python build/lib_widget_data.py
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')

lib = json.load(open(f'{R}/data/library/library.json', encoding='utf-8'))
halls = {h['id']: h['fa'] for h in json.load(open(f'{R}/data/library/halls.json', encoding='utf-8'))}
reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']

def eurl(u):
    w, s = u.split('/#') if '/#' in u else (u.split('/')[0], u.split('#')[-1])
    k = f'{w}:{s}'
    return reg[k]['url'] if k in reg else None

IRAN_KEYS = ('ایران', 'مشروطه', 'قاجار', 'صفوی', 'پهلوی', 'انقلاب', 'تهران', 'آذربایجان', 'کرد', 'خراسان', 'بلوچ', 'iran', 'pahlavi', 'qajar', 'safavid', 'آبان')
CONST_KEYS = ('قانون اساسی', 'تفکیک قوا', 'دموکراسی', 'آزادی', 'حقوق', 'قضا', 'عدالت', 'گذار', 'نهاد', 'بانک مرکزی', 'مالیه', 'اقتصاد سیاسی', 'نظریه بازی', 'collective action', 'preference falsification', 'democratic transition', 'governing the commons', 'civil resistance', 'strategy of conflict', 'constitutional', 'rawls', 'popper', 'hayek', 'acemoglu')
SAKHT_KEYS = ('گذار', 'بازسازی', 'اقتصاد', 'بانک', 'بودجه', 'حقوق', 'قانون', 'آب', 'محیط‌زیست', 'نهاد', 'دموکراسی', 'transition', 'commons', 'constitution', 'institution', 'policy', 'governance', 'غنی‌نژاد')

out_items = []
for it in lib['items']:
    t = it.get('t', '')
    a = it.get('a', '')
    disc = it.get('disc', 'soc')
    hall = it.get('hall', 'soc')
    shelf = it.get('shelf', '')
    blob = f'{t} {a} {shelf}'.lower()

    scopes = [disc]
    if hall in ('psy', 'soc', 'phil', 'tarikh', 'tabar', 'zaban', 'miyan') and hall not in scopes:
        scopes.append(hall)
    if any(k in blob for k in IRAN_KEYS):
        scopes.append('iran')
    if any(k in blob for k in CONST_KEYS) or disc in ('law', 'policy'):
        scopes.append('constitution')
    if any(k in blob for k in SAKHT_KEYS) or disc in ('law', 'econ', 'env', 'policy', 'intl', 'tech'):
        scopes.append('sakht')
    if disc in ('econ', 'env', 'law', 'health', 'edu', 'intl', 'tech', 'policy', 'tarikh') or 'iran' in scopes:
        scopes.append('problems')

    en = [[e[0], eurl(e[1])] for e in (it.get('en') or []) if len(e) == 2 and eurl(e[1])]
    as_d = it.get('as') or {}
    x = {
        'id': it['id'],
        't': t,
        'a': a,
        'h': halls.get(hall, hall),
        'k': it.get('kind', 'book'),
        'tr': int(it.get('tier') or 3),
        'sc': int(it.get('score') or {1: 92, 2: 78, 3: 64, 4: 44}.get(int(it.get('tier') or 3), 64)),
        'd': disc,
        'sp': list(dict.fromkeys(scopes)),
        'tg': (it.get('tags') or [])[:3],
    }
    if as_d.get('lab') and 'ارزیابی اولیه از روی عنوان' not in as_d['lab']: x['lb'] = as_d['lab'][:200]
    if as_d.get('best') and not as_d['best'].startswith('خوب برای: آشنایی عمومی، دیدگاه'): x['bs'] = as_d['best'][:180]
    if as_d.get('cau') and not as_d['cau'][0].startswith('منبع ثبت:'): x['ca'] = as_d['cau'][:1]
    if it.get('ep_count'): x['ep'] = it['ep_count']
    if it.get('vols'):
        x['vs'] = [v.get('title') or v.get('t') or '' for v in it['vols'][:8] if (v.get('title') or v.get('t'))]
    if en: x['en'] = en[:5]
    out_items.append(x)

# Sort highest credibility & deepest metadata first
out_items.sort(key=lambda x: (x['tr'], -x['sc'], -len(x.get('en') or []), x['t']))
out = {'total': len(out_items), 'items': out_items}
p = f'{R}/data/library/shelf-data.json'
json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'Wrote {p}: {len(out_items)} items, {os.path.getsize(p) // 1024} KB')
