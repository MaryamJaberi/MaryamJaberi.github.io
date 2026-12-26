"""صفحهٔ کمکی آپلود در یوتوب (با دکمهٔ کپی) از روی youtube.json و meta.json.  python3 youtube_kit.py out.html"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: json.load(open(os.path.join(H, f), encoding='utf-8'))
Y, M = rd('youtube.json'), rd('meta.json')['films']
C = {k: v for k, v in rd('craft/films.json').items() if k != '_'}
P = rd('places.json'); HOME = {v[0]: p for p, v in reversed(P['entries'].items())} | {f[0]: p for p, v in P['pages'].items() for f in v}
ORDER = ['gaslight', 'balloon', 'fade', 'line', 'memory', 'quarrel', 'pause', 'narcissism', 'echo', 'maybe', 'glass', 'loop', 'roles', 'step', 'slide', 'crowd', 'pedestal', 'neighbours', 'cave']
SITE = 'https://maryamjaberi.github.io/daneshsara/'
D = []
for k in ORDER:
    y, m = Y[k], M[k]; o = {'k': k}
    for i, l in enumerate(('fa', 'en')):
        tags = y['tags' + l.title()]
        src = ('منبع: ', 'Source: ')[i] + m['src'][i]
        more = ('بیشتر بخوان: ', 'Read more (in Persian): ')[i] + SITE + HOME[k]
        o[l] = {'t': y[l][0], 'd': '\n\n'.join([y[l][1], src, more, ' '.join('#' + t.replace(' ', '_' if l == 'fa' else '') for t in tags[:3])]), 'g': (('دانش‌سرا', 'Daneshsara')[i]) + ', ' + ', '.join(tags)}
    D.append(o)
for k, f in reversed(C.items()):                     # تازه‌ترین‌ها اول؛ فقط فارسی
    y = Y[k]; D.insert(0, {'k': k, 'fa': {'t': y['fa'][0], 'd': '\n\n'.join([y['fa'][1], 'منبع: ' + f['src'], 'بیشتر بخوان: ' + SITE + HOME[k], ' '.join('#' + t.replace(' ', '_') for t in y['tagsFa'][:3])]), 'g': 'دانش‌سرا, ' + ', '.join(y['tagsFa'])}})
T = open(os.path.join(H, 'youtube_kit.html'), encoding='utf-8').read()
open(sys.argv[1], 'w', encoding='utf-8').write(T.replace('/*DATA*/[]', json.dumps(D, ensure_ascii=False).replace('<', '\\u003c')))
