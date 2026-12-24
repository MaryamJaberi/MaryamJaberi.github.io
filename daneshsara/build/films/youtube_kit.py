"""صفحهٔ کمکی آپلود در یوتوب (با دکمهٔ کپی) از روی youtube.json و meta.json.  python3 youtube_kit.py out.html"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: json.load(open(os.path.join(H, f), encoding='utf-8'))
Y, M = rd('youtube.json'), rd('meta.json')['films']
ORDER = ['gaslight', 'fade', 'memory', 'narcissism', 'maybe', 'loop', 'step', 'crowd', 'neighbours', 'cave']
SITE = 'https://maryamjaberi.github.io/daneshsara/'
D = []
for k in ORDER:
    y, m = Y[k], M[k]; o = {'k': k}
    for i, l in enumerate(('fa', 'en')):
        tags = y['tags' + l.title()]
        src = ('منبع: ', 'Source: ')[i] + m['src'][i]
        more = ('بیشتر بخوان: ', 'Read more (in Persian): ')[i] + SITE + y['pages'][0]
        o[l] = {'t': y[l][0], 'd': '\n\n'.join([y[l][1], src, more, ' '.join('#' + t.replace(' ', '_' if l == 'fa' else '') for t in tags[:3])]), 'g': (('دانش‌سرا', 'Daneshsara')[i]) + ', ' + ', '.join(tags)}
    D.append(o)
T = open(os.path.join(H, 'youtube_kit.html'), encoding='utf-8').read()
open(sys.argv[1], 'w', encoding='utf-8').write(T.replace('/*DATA*/[]', json.dumps(D, ensure_ascii=False).replace('<', '\\u003c')))
