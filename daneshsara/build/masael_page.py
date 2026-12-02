# -*- coding: utf-8 -*-
"""core/seen.html — «دیده‌ها: از سرنخ تا مسئله». python3 build/masael_page.py
پست‌های شبکه‌ها سرنخ‌اند؛ هر کدام به یک مسئلهٔ ایران وصل می‌شود: مسئله، هدف، عددها از همهٔ منبع‌ها، ادعاها، پیشنهاد و ابزار."""
import os, sys, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
sys.path.insert(0, HERE)
from masael_data import ENERGY, OTHERS
E = html.escape
SOC = json.load(open(f'{R}/data/seen/social.json', encoding='utf-8'))
ITEM = {i['id']: i for i in SOC['items']}
TH = {t['id']: t for t in ITEM['s009']['threads']}
host = lambda u: u.split('/')[2].replace('www.', '') if u.startswith('http') else u
def vcls(v):
    return 'ok' if v.startswith('تأیید') else 'no' if v.startswith('نادرست') else 'pt' if v.startswith('نیمه') else 'nx'
def badge(v): return f'<span class="b {vcls(v)}">{E(v)}</span>'
def links(srcs): return ' '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a>' for l, u in srcs)
def srclist(s):
    if isinstance(s, list): return ' '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(host(u))}</a>' for u in s if u.startswith('http'))
    parts = [p.strip() for p in str(s).split('|')]
    return ' '.join(f'<a href="{E(p)}" target="_blank" rel="noopener">{E(host(p))}</a>' if p.startswith('http') else f'<span class="need">{E(p)}</span>' for p in parts if p)
def claim_row(c, v, why, src): return f'<li class="cl"><div class="ch">{badge(v)}<b>{E(c)}</b></div><p>{E(why)}</p><p class="src">{src}</p></li>'

def energy():
    P = ENERGY; s001 = ITEM[P['clue']['item']]
    nums, last = [], ''
    for t, v, y, who, u in P['numbers']:
        if t: nums.append(('</ul>' if nums else '') + f'<h4 class="ng">{E(t)}</h4><ul class="nl">'); last = t
        nums.append(f'<li><b class="v">{E(v)}</b><span class="y">{E(y)}</span><a href="{E(u)}" target="_blank" rel="noopener">{E(who)}</a></li>')
    nums.append('</ul>')
    clue = ''.join(claim_row(c['c'], c['v'], c['why'], srclist(c['src'])) for c in s001['claims'])
    got = ''.join(claim_row(c, v, w, links(s)) for c, v, w, s in P['claims'])
    go = lambda u: f' · <a href="../{u}">جایش در سایت ←</a>' if u else ''
    props = ''.join(f'<li class="pr"><b>{E(t)}</b><p>{E(d)}</p><small>{E(b)}</small>{go(u)}</li>' for t, d, b, u in P['proposals'])
    rel = ' · '.join(f'<a href="../{u}">{E(t)}</a>' for u, t in P['links'] if os.path.exists(f"{R}/{u.split('#')[0] + ('index.html' if u.endswith('/') else '')}"))
    return f'''<article class="prob" id="{P['id']}"><p class="kick">حلقهٔ ۳ · وضعیت کنونی</p><h2>{E(P['title'])}</h2>
<div class="pg"><div><h3>مسئله</h3><p>{E(P['problem'])}</p></div><div><h3>هدف</h3><p>{E(P['goal'])}</p></div></div>
<details class="clue"><summary>{E(P['clue']['title'])} <span class="muted">· {len(s001['claims'])} ادعا سنجیده شد</span></summary><p>{E(P['clue']['text'])}</p><ul class="cls">{clue}</ul><p class="note">{E(s001.get('iran', ''))}</p></details>
<h3>عددها: هر عددی که هر منبعی گفته، کنار هم</h3><p class="muted">عددها با هم فرق دارند چون سال، تعریف و گوینده فرق دارد. هیچ‌کدام را حذف نکرده‌ایم.</p>
<div class="nums">{''.join(nums)}</div>
<p class="cmp">{E(P['compare'])}</p>
<h3>ادعاهای بیشتر که جمع کردیم</h3><ul class="cls">{got}</ul>
<h3>پیشنهاد ما</h3><ol class="props">{props}</ol>
<h3>ابزار: چقدر گرما دور ریخته می‌شود؟</h3>
<p class="rel"><b>کجای سایت به این وصل است:</b> {rel}</p></article>'''

TOOL = '''<div class="tool" id="calc" aria-label="ماشین‌حساب گرمای هدررفته">
<label>ظرفیت نیروگاه (مگاوات برق) <input type="number" id="cP" value="1000" min="1" step="50" inputmode="numeric"></label>
<label>بازده نیروگاه (٪) <input type="range" id="cE" min="25" max="60" value="39.6" step="0.1"><output id="oE"></output></label>
<label>چه سهمی از گرما را می‌شود گرفت؟ (فرض تو، ٪) <input type="range" id="cR" min="0" max="60" value="20" step="5"><output id="oR"></output></label>
<label>ساعت‌هایی از سال که گرما لازم است <input type="range" id="cH" min="1000" max="8760" value="4000" step="250"><output id="oH"></output></label>
<div class="res" role="status" aria-live="polite"><p>گرمایی که به هوا می‌رود: <b id="rW"></b> مگاوات</p><p>گرمای گرفته‌شده: <b id="rG"></b> مگاوات، یعنی <b id="rY"></b> مگاوات‌ساعت در سال</p><p>برابر گرمایش سالانهٔ حدود <b id="rH"></b> خانهٔ دانمارکی</p></div>
<p class="muted small">مدل ساده است، نه پیش‌بینی. فرمول: گرمای هدر = ظرفیت × (۱۰۰ ÷ بازده − ۱). «خانهٔ دانمارکی» از عدد متا در اودنسه آمده (۱۰۰ هزار مگاوات‌ساعت برای ۶٬۹۰۰ خانه، یعنی حدود ۱۴٫۵ مگاوات‌ساعت برای هر خانه)؛ خانهٔ ایرانی گرمای متفاوتی لازم دارد. همهٔ گرما هم قابل گرفتن نیست: باید نزدیک مصرف باشد.</p>
</div>'''

def other(o):
    rows = ''.join(claim_row(TH[t]['claim'], TH[t]['v'], TH[t]['why'] + (f" برای ایران: {TH[t]['iran']}" if TH[t].get('iran') else ''), srclist(TH[t]['src'])) for t in o['threads'] if t in TH)
    return f'''<article class="prob small" id="{o['id']}"><p class="kick">حلقهٔ ۳ · نیمه‌کاره</p><h2>{E(o['title'])}</h2><p><b>هدف:</b> {E(o['goal'])}</p>
<details><summary>سرنخ‌ها: {len(o['threads'])} ادعا از رشته‌توییت‌ها، سنجیده</summary><ul class="cls">{rows}</ul></details>
<p class="next"><b>گام بعد:</b> {E(o['next'])}</p></article>'''

def history():
    it = ITEM['s002']
    rows = ''.join(claim_row(c['c'], c['v'], c['why'], srclist(c['src']) or '<span class="need">منبع لازم دارد</span>') for c in it['claims'])
    return f'''<article class="prob small" id="history"><p class="kick">ادعاهای تاریخی</p><h2>ادعاهایی دربارهٔ تاریخ دین‌ها</h2>
<p>{E(it['iran'])} داستان سارگون و موسی را در <a href="../soc/entries.html#exposed-child-becomes-king">کودک رهاشده که شاه می‌شود</a> با همهٔ روایت‌ها ببینید.</p>
<details><summary>{len(it['claims'])} ادعا، هر کدام با نتیجه و منبع</summary><ul class="cls">{rows}</ul></details></article>'''

def tools():
    out = []
    for k in ('s003', 's004', 's005', 's006', 's007', 's008'):
        it = ITEM.get(k)
        if not it: continue
        body = it.get('check', '')
        if it.get('sites'): body += ' ' + ' '.join(f"{x['s']}: {x['v']}." for x in it['sites'])
        out.append(f'<li><b>{E(it["title"])}</b><p>{E(body)}</p></li>')
    return f'<details class="tools"><summary>ابزارها و منبع‌هایی که دیده شد ({len(out)})</summary><ul>{"".join(out)}</ul></details>'

SHORT = {'water-food': 'آب و غذا', 'economy': 'تورم و پول نفت', 'regions': 'روستا و استان', 'air': 'هوای آلوده', 'voice': 'صدای مردم'}
JS = '''<script>(() => {
const $ = i => document.getElementById(i), f = n => Math.round(n).toLocaleString("fa-IR");
function go(){ const P = +$("cP").value || 0, e = +$("cE").value, r = +$("cR").value / 100, h = +$("cH").value;
  const W = P * (100 / e - 1), G = W * r, Y = G * h;
  $("oE").textContent = e.toLocaleString("fa-IR") + "٪"; $("oR").textContent = f(r * 100) + "٪"; $("oH").textContent = f(h);
  $("rW").textContent = f(W); $("rG").textContent = f(G); $("rY").textContent = f(Y); $("rH").textContent = f(Y / 14.5); }
["cP", "cE", "cR", "cH"].forEach(i => $(i).addEventListener("input", go)); go();
})();</script>'''

PAGE = '''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دیده‌ها: از سرنخ تا مسئله | دانش‌سرا</title><meta name="description" content="آنچه در شبکه‌ها دیده می‌شود فقط سرنخ است. هر سرنخ به یک مسئلهٔ ایران وصل می‌شود: مسئله، هدف، عددها از همهٔ منبع‌ها، ادعاهای سنجیده و پیشنهاد.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
main{padding-block:var(--s6) var(--s16)}h1{margin:0 0 var(--s2)}.lead{color:var(--ink-2);max-width:64ch;line-height:1.9}
ol.how{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:var(--s3) 0}ol.how li{font-size:var(--small);padding:3px 12px;border-radius:999px;border:1px solid var(--line-strong)}ol.how li+li::before{content:"← ";color:var(--ink-3)}
nav.toc{display:flex;flex-wrap:wrap;gap:8px;margin:var(--s3) 0 var(--s6)}nav.toc a{font-size:var(--small);padding:5px 12px;border-radius:999px;background:var(--surface);border:1px solid var(--line);text-decoration:none;color:var(--ink)}
.prob{border:1px solid var(--line);border-top:5px solid #8A3B12;border-radius:var(--r-md);background:var(--surface);padding:var(--s5);margin-block:var(--s5)}
.prob.small{border-top-width:3px}.prob h2{margin:2px 0 var(--s3);font-size:1.25rem;line-height:1.6}.prob h3{margin:var(--s6) 0 var(--s2);font-size:1.05rem}
.kick{margin:0;font-size:var(--chip,.75rem);color:#8A3B12;font-weight:600}.prob p{line-height:1.9}
.pg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:12px}.pg>div{background:var(--paper);border-radius:var(--r-md);padding:var(--s3) var(--s4)}.pg h3{margin:0 0 4px}
details{margin-block:10px;border:1px solid var(--line);border-radius:var(--r-md);background:var(--paper)}details>summary{padding:10px 14px;cursor:pointer;font-weight:600;line-height:1.7}details>*:not(summary){padding-inline:14px}
.muted{color:var(--ink-3);font-weight:400}.small{font-size:var(--small)}.note{font-size:var(--small);color:var(--ink-2)}
ul.cls{list-style:none;padding:0;margin:0}.cl{padding:10px 0;border-bottom:1px solid var(--line)}.cl:last-child{border:0}.ch{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}.cl p{margin:4px 0;font-size:var(--small)}
.src a,.rel a{margin-inline-end:8px;font-size:var(--small)}.need{font-size:var(--chip,.75rem);color:#7a4b06;background:#fbeed2;border-radius:999px;padding:1px 8px}
.b{font-size:var(--chip,.75rem);padding:1px 10px;border-radius:999px;white-space:nowrap}.ok{background:#dcefe6;color:#1d5a3f}.pt{background:#fbeed2;color:#7a4b06}.no{background:#f8dcd8;color:#8a1c12}.nx{background:#ece9e3;color:#5c574f}
.ng{margin:var(--s4) 0 4px;font-size:var(--small)}ul.nl{list-style:none;padding:0;margin:0;display:grid;gap:6px}ul.nl li{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;background:var(--paper);border-radius:8px;padding:6px 10px;font-size:var(--small);line-height:1.7}ul.nl .v{font-size:.95rem}ul.nl .y{color:var(--ink-3)}
.cmp{border-inline-start:4px solid #B45309;background:#fff8ec;padding:var(--s3) var(--s4);border-radius:var(--r-md);font-size:var(--small)}
ol.props{padding-inline-start:1.3em}.pr{margin-block:10px}.pr p{margin:2px 0;font-size:var(--small)}.pr small{color:var(--ink-3)}
.tool{background:var(--paper);border-radius:var(--r-md);padding:var(--s4);display:grid;gap:12px}.tool label{display:grid;gap:4px;font-size:var(--small)}.tool input[type=number]{font:inherit;padding:6px 10px;border:1px solid var(--line-strong);border-radius:8px;max-width:180px}
.tool input[type=range]{width:100%}.tool output{font-weight:700}.res{border-top:1px solid var(--line);padding-top:8px}.res p{margin:4px 0}.res b{font-size:1.1rem;color:var(--primary)}
.next{font-size:var(--small)}.tools ul{padding-inline-start:1.2em}.tools li p{font-size:var(--small);margin:2px 0 8px}
</style></head><body><main class="wrap">
<h1>دیده‌ها: از سرنخ تا مسئله</h1>
<p class="lead">آنچه در شبکه‌های اجتماعی دیده می‌شود فقط یک سرنخ است، نه منبع. هر سرنخ را به یک مسئلهٔ ایران وصل می‌کنیم و از آنجا جلو می‌رویم:</p>
<ol class="how"><li>مسئله</li><li>هدف</li><li>عددها از همهٔ منبع‌ها</li><li>ادعاها، سنجیده</li><li>پیشنهاد و ابزار</li></ol>
<nav class="toc"><a href="#energy">انرژی (کامل)</a>__TOC__<a href="#history">ادعاهای تاریخی</a></nav>
__ENERGY__
__OTHERS__
__HISTORY__
__TOOLS__
<p class="muted small">چیزی دیدی که باید سنجیده شود؟ پیوندش را برای کسی که دعوتت کرده بفرست؛ <a href="contribute.html#report">راهنمای فرستادن</a>. آخرین به‌روزرسانی سرنخ‌ها: __UPD__.</p>
</main>__JS__</body></html>'''
out = (PAGE.replace('__ENERGY__', energy()).replace('__OTHERS__', ''.join(other(o) for o in OTHERS)).replace('__HISTORY__', history())
       .replace('__TOOLS__', tools()).replace('__TOC__', ''.join(f'<a href="#{o["id"]}">{E(SHORT[o["id"]])}</a>' for o in OTHERS))
       .replace('__UPD__', E(SOC.get('updated', ''))).replace('__JS__', JS))
out = out.replace('<h3>ابزار: چقدر گرما دور ریخته می‌شود؟</h3>', '<h3>ابزار: چقدر گرما دور ریخته می‌شود؟</h3>' + TOOL, 1)
open(f'{R}/core/seen.html', 'w', encoding='utf-8').write(out)
print('core/seen.html:', len(out) // 1024, 'KB')
