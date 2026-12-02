# -*- coding: utf-8 -*-
"""core/users.html — «این سایت برای کیست»: هدف، پرسوناها، یوزر استوری‌ها با وضعیت، فلوها و قاعده‌های طراحی.
python3 build/ux_page.py  (داده: build/ux_data.py)"""
import os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
sys.path.insert(0, HERE)
from ux_data import GOAL, PERSONAS, STORIES, FLOWS, RULES
E = html.escape
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
ST = {'done': ('ساخته شد', 'ok'), 'part': ('بخشی ساخته شد', 'pt'), 'next': ('نوبت بعد', 'nx')}
PN = {p['id']: p for p in PERSONAS}
cnt = {k: sum(1 for s in STORIES if s[6] == k) for k in ST}

def persona(p):
    st = [s for s in STORIES if s[1] == p['id']]
    return (f'<article class="card per" id="p-{p["id"]}"><div class="ph"><span class="ic">{p["icon"]}</span><div><h3>{E(p["name"])}</h3><small>{E(p["role"])}</small></div></div>'
            f'<p>{E(p["who"])}</p><h4>می‌خواهد</h4><ul>' + ''.join(f'<li>{E(g)}</li>' for g in p['goals']) + '</ul>'
            f'<h4>نگران است از</h4><p class="fr">{"، ".join(E(f) for f in p["fears"])}</p>'
            f'<p class="door"><b>درِ ورودش:</b> {E(p["door"])}</p><p class="sc">{fa(len(st))} استوری · {fa(sum(1 for s in st if s[6] == "done"))} ساخته شد</p></article>')

def story(s):
    sid, pid, txt, ac, pr, fl, stt = s
    lab, cls = ST[stt]
    return (f'<details class="st" id="{sid}"><summary><span class="sid">{sid}</span><span class="tx">{E(txt)}</span><span class="b {cls}">{lab}</span></summary>'
            f'<div class="sd"><p><b>کاربر:</b> {E(PN[pid]["name"])}، {E(PN[pid]["role"])} · <b>اولویت:</b> {pr} · <b>فلو:</b> <a href="#{fl}">{fl}</a></p>'
            f'<p><b>کی تمام است:</b></p><ul>' + ''.join(f'<li>{E(a)}</li>' for a in ac) + '</ul></div></details>')

def flow(f):
    fid, name, steps, before, after = f
    return (f'<article class="card fl" id="{fid}"><h3><span class="sid">{fid}</span> {E(name)}</h3><ol class="steps">' + ''.join(f'<li>{E(x)}</li>' for x in steps) + '</ol>'
            f'<p class="bf"><b>پیش از این:</b> {E(before)}</p><p class="af"><b>حالا:</b> {E(after)}</p></article>')

PAGE = '''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>این سایت برای کیست | دانش‌سرا</title><meta name="description" content="پنج آدمی که دانش‌سرا برایشان ساخته شده، کارهایی که می‌خواهند بکنند و اینکه سایت کجا به آن رسیده است.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
main{padding-block:var(--s6) var(--s16)} h1{margin:0 0 var(--s2)} .lead{color:var(--ink-2);max-width:62ch;line-height:1.9}
.goal{border-inline-start:4px solid var(--primary);padding:var(--s3) var(--s5);background:var(--surface);border-radius:var(--r-md);line-height:1.9;margin-block:var(--s4)}
h2{margin:var(--s10) 0 var(--s3)} nav.toc{display:flex;flex-wrap:wrap;gap:8px;margin-block:var(--s4)} nav.toc a{font-size:var(--small);padding:5px 12px;border-radius:999px;border:1px solid var(--line-strong);text-decoration:none;color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:12px}
.card{padding:var(--s4) var(--s5);border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface)}
.per .ph{display:flex;gap:12px;align-items:center}.per .ic{font-size:1.6rem;width:44px;height:44px;display:grid;place-items:center;border-radius:50%;background:var(--primary-soft,#e6f0ee);color:var(--primary)}
.per h3{margin:0}.per small{color:var(--ink-3)}.per h4{margin:var(--s3) 0 2px;font-size:var(--small);color:var(--ink-3)}.per ul{margin:0;padding-inline-start:1.2em;line-height:1.9}
.per p{line-height:1.9;margin:6px 0}.per .door,.per .sc{font-size:var(--small)}.per .sc{color:var(--ink-3)}
.sum{display:flex;gap:10px;flex-wrap:wrap;margin-block:var(--s3)}.sum span{padding:4px 12px;border-radius:999px;font-size:var(--small)}
.b{font-size:var(--chip);padding:1px 10px;border-radius:999px;white-space:nowrap}.ok{background:#dcefe6;color:#1d5a3f}.pt{background:#fbeed2;color:#7a4b06}.nx{background:#ece9e3;color:#5c574f}
.st{border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface);margin-block:8px}
.st summary{display:flex;gap:10px;align-items:baseline;padding:10px 14px;cursor:pointer;list-style:none;line-height:1.8}.st summary::-webkit-details-marker{display:none}
.st .tx{flex:1}.sid{font:600 .75rem ui-monospace,monospace;color:var(--ink-3);direction:ltr}.st .sd{padding:0 14px 10px;font-size:var(--small);line-height:1.9}.st .sd ul{margin:0;padding-inline-start:1.2em}
.fl h3{margin:0 0 6px}.steps{display:flex;flex-wrap:wrap;gap:4px;list-style:none;padding:0;margin:0 0 8px}.steps li{font-size:var(--small);padding:2px 10px;border-radius:999px;border:1px solid var(--line-strong)}
.steps li+li::before{content:"← ";color:var(--ink-3)}.fl p{margin:4px 0;font-size:var(--small);line-height:1.9}.bf b{color:#9a3412}.af b{color:#1d5a3f}
ol.rules{line-height:2}.pgrp h3{margin:var(--s6) 0 4px}
</style></head><body>
<main class="wrap">
<h1>این سایت برای کیست</h1>
<p class="lead">دانش‌سرا برای پنج نوع آدم ساخته شده. اینجا می‌بینید هر کدام چه می‌خواهد، چه کاری باید بتواند بکند، و سایت تا کجا به آن رسیده است.</p>
<div class="goal"><b>هدف سایت:</b> __GOAL__</div>
<nav class="toc"><a href="#personas">پنج آدم</a><a href="#stories">کارهایی که باید بتوانند بکنند</a><a href="#flows">مسیرها</a><a href="#rules">قاعده‌های طراحی</a></nav>
<h2 id="personas">پنج آدم</h2><div class="grid">__PERSONAS__</div>
<h2 id="stories">کارهایی که باید بتوانند بکنند</h2>
<p class="lead">هر سطر یک «یوزر استوری» است: چه کسی، چه می‌خواهد، و از کجا بفهمیم کار تمام است. روی هر سطر بزنید تا جزئیاتش باز شود.</p>
<div class="sum"><span class="ok">__N_DONE__ ساخته شد</span><span class="pt">__N_PART__ بخشی ساخته شد</span><span class="nx">__N_NEXT__ نوبت بعد</span></div>
__STORIES__
<h2 id="flows">مسیرها: پیش و پس از بازطراحی</h2><div class="grid">__FLOWS__</div>
<h2 id="rules">قاعده‌های طراحی</h2><ol class="rules">__RULES__</ol>
</main></body></html>'''
stories_html = ''.join(f'<div class="pgrp"><h3>{p["icon"]} {E(p["name"])}، {E(p["role"])}</h3>' + ''.join(story(s) for s in STORIES if s[1] == p['id']) + '</div>' for p in PERSONAS)
out = (PAGE.replace('__GOAL__', E(GOAL)).replace('__PERSONAS__', ''.join(persona(p) for p in PERSONAS)).replace('__STORIES__', stories_html)
       .replace('__FLOWS__', ''.join(flow(f) for f in FLOWS)).replace('__RULES__', ''.join(f'<li>{E(r)}</li>' for r in RULES))
       .replace('__N_DONE__', fa(cnt['done'])).replace('__N_PART__', fa(cnt['part'])).replace('__N_NEXT__', fa(cnt['next'])))
open(f'{R}/core/users.html', 'w', encoding='utf-8').write(out)
print('core/users.html:', len(PERSONAS), 'personas,', len(STORIES), 'stories,', len(FLOWS), 'flows')
