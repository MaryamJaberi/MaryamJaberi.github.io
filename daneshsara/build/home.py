# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html) بر پایهٔ پرسوناها و شش حلقه.  python3 build/home.py
کوتاه: یک جمله، جست‌وجو، سه قول، پنج در «می‌خواهم…»، شش حلقه، ویکی‌های علم، و پیوندهای سازنده در پایان."""
import os, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
cnt = {}
for v in reg.values(): cnt[v['wiki']] = cnt.get(v['wiki'], 0) + 1
ex = lambda p: os.path.exists(f'{R}/' + (p + 'index.html' if p.endswith('/') else p.split('#')[0]))

DOORS = [  # (برای کدام پرسونا، عنوان، توضیح، پیوند)
 ('امید', 'چرا وضع ما این‌طور است؟', 'مشکل‌ها، ریشه‌هایشان و آنچه هنوز نمی‌دانیم، روی یک صفحه', 'naghshe.html'),
 ('سارا', 'یک مفهوم را ساده یاد بگیرم', 'روان‌شناسی، جامعه، فلسفه، تاریخ و…؛ با مثال، داستان و ابزار', '#wikis'),
 ('بهرام', 'یک عدد یا ادعا را بسنجم', 'عددهای ایران با سال، روش و ردهٔ کیفیت؛ ادعاهای شبکه‌ها سنجیده', 'iran/'),
 ('نرگس', 'ببینم چه کاری از من برمی‌آید', 'مشکل‌ها و جاهای خالی هر رشته؛ یک قدم، بی‌حساب کاربری', 'core/contribute.html'),
 ('همه', 'تصویر کل را ببینم', 'شش حلقه، از علم تا کار من', '#rings'),
]
RINGS = [  # شش حلقه از طرح دستی مریم (۲۸ نوامبر)
 ('۱', 'علم', 'هر رشته با موضوعش: روان‌شناسی ← انسان، جامعه‌شناسی ← اجتماع', [('#wikis', 'ویکی‌های علم'), ('soc/entries.html#myth-patterns', 'اسطوره‌ها'), ('core/library.html', 'کتابخانه')], 'var(--fam-soc)'),
 ('۲', 'علم و ایران', 'همان موضوع در ایران: انسان ایرانی، جامعهٔ ایران؛ با تاریخ', [('iran/', 'ویکی ایران'), ('miyan/roots.html', 'ریشه‌یابی آسیب')], '#B45309'),
 ('۳', 'وضعیت کنونی', 'مشکل ما دقیقاً چیست و چطور به اینجا رسیدیم', [('naghshe.html', 'نقشهٔ مسئله'), ('core/seen.html', 'دیده‌ها: از سرنخ تا مسئله')], '#8A3B12'),
 ('۴', 'کارها', 'هر کار به یک مشکل وصل است', [('sakht/', 'ساخت ایران'), ('sakht/day.html', 'روز بعد')], '#2F6B4F'),
 ('۵', 'سیمرغ', 'هر کس سهم و قدم خودش را پیدا می‌کند؛ بازی مافیا همین‌جاست', [('simorgh/', 'ویکی سیمرغ'), ('simorgh/plan.html', 'نقشهٔ کلان')], '#5B4B8A'),
 ('۶', 'کار من', 'کاری که از تو برمی‌آید، اولویت دارد و بهترین کار توست', [('core/contribute.html', 'از کجا کمک کنم'), ('core/need.html', 'چیزهایی که باید پیدا کنیم')], 'var(--primary)'),
]
WIKIS = [('psy/', 'psy', 'روان‌شناسی', 'ذهن، هیجان، رشد، آسیب'), ('soc/', 'soc', 'جامعه', 'اعتماد، نهاد، کنش جمعی، اسطوره'), ('phil/', 'phil', 'فلسفه', 'حقیقت، آزادی، اخلاق، حکومت'),
         ('tabar/', 'tabar', 'تبار و ژنتیک', 'وراثت، کوچ، دیرینه‌شناسی'), ('tarikh/', 'tarikh', 'تاریخ و ایران‌شناسی', 'انقلاب‌ها، دوره‌ها، روایت‌ها'),
         ('zaban/', 'zaban', 'زبان و نشانه', 'زبان فارسی، معنا'), ('miyan/', 'miyan', 'ارتباط رشته‌ها', 'جایی که دو علم به هم می‌رسند')]

door = lambda d: f'<a class="door" href="{d[3]}"><b>{E(d[1])}</b><span>{E(d[2])}</span></a>'
def ring(r):
    links = ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in r[3] if u.startswith('#') or ex(u))
    return f'<li style="--rc:{r[4]}"><span class="rn">{r[0]}</span><div><b>{E(r[1])}</b><p>{E(r[2])}</p><div class="rl">{links}</div></div></li>'
def wiki(w):
    if not ex(w[0]): return ''
    n = cnt.get(w[1], 0)
    return f'<a class="wk" href="{w[0]}" style="--c:var(--c-{w[1]},var(--primary))"><b>{E(w[2])}</b><small>{E(w[3])}</small>{f"<i>{fa(n)} مدخل</i>" if n else ""}</a>'
total = sum(cnt.values())
svg = ''.join(f'<circle cx="60" cy="60" r="{8 + i * 9}" fill="none" stroke="{r[4]}" stroke-width="5" opacity=".85"/>' for i, r in enumerate(RINGS))

PAGE = '''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا</title>
<meta name="description" content="دانش‌سرا: علم به زبان ساده و با منبع، و اینکه این دانش برای مردم و سرزمین ایران چه می‌گوید.">
<link rel="stylesheet" href="core/design/tokens.css">
<style>
body{margin:0}main{padding-bottom:70px}
header.top{border-bottom:1px solid var(--line)}header.top .wrap{display:flex;align-items:center;gap:10px;min-height:var(--header-h,56px)}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;color:var(--ink);text-decoration:none}.brand svg{width:26px;height:26px;color:var(--primary)}
.hero{padding-block:var(--s8) var(--s4);text-align:center}.hero h1{font-size:clamp(2rem,6vw,2.8rem);margin:0 0 var(--s2)}
.hero p{max-width:32em;margin:0 auto;color:var(--ink-2);line-height:1.9;font-size:1.05rem}
.search{position:relative;max-width:560px;margin:var(--s5) auto 0}
.search input{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:13px 20px;border-radius:var(--r-full);border:1.5px solid var(--line-strong);background:var(--surface,#fff);color:var(--ink)}
.search input:focus{outline:2px solid var(--primary);outline-offset:2px}
.results{position:absolute;inset-inline:0;top:calc(100% + 6px);background:var(--paper);border:1px solid var(--line-strong);border-radius:var(--r-md);box-shadow:0 8px 24px rgba(0,0,0,.14);z-index:4;text-align:start;overflow:hidden}
.results a{display:flex;justify-content:space-between;gap:10px;padding:10px 14px;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);font-size:var(--small)}
.results a:hover,.results a:focus{background:var(--primary-soft,#e6f0ee)}.results small{color:var(--ink-3);white-space:nowrap}.results .none{display:block;padding:10px 14px;font-size:var(--small);line-height:1.9}
.promise{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:10px;margin:var(--s6) 0 0;padding:0;list-style:none}
.promise li{padding:12px 14px;border-radius:var(--r-md);background:var(--surface,#fff);border:1px solid var(--line);font-size:var(--small);line-height:1.8}.promise b{display:block;color:var(--ink)}
h2{font-size:var(--h3,1.3rem);margin:var(--s10) 0 var(--s3)}
.doors{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:10px}
.door{display:block;padding:16px 18px;border-radius:var(--r-md);border:1px solid var(--line-strong);background:var(--surface,#fff);text-decoration:none;color:var(--ink);line-height:1.8;transition:border-color .15s}
.door b{display:block;font-size:1.05rem}.door span{color:var(--ink-2);font-size:var(--small)}.door:hover,.door:focus{border-color:var(--primary)}.door b::after{content:" ←";color:var(--primary)}
.rings{display:grid;grid-template-columns:minmax(0,1fr) 130px;gap:var(--s5);align-items:start}.rings svg{width:130px;height:130px;position:sticky;top:70px}
@media (max-width:560px){.rings{grid-template-columns:1fr}.rings svg{display:none}}
ol.rl6{list-style:none;margin:0;padding:0;display:grid;gap:8px}
ol.rl6 li{display:flex;gap:12px;padding:12px 14px;border-radius:var(--r-md);background:var(--surface,#fff);border:1px solid var(--line);border-inline-start:5px solid var(--rc)}
.rn{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--rc);color:#fff;font-weight:700}
ol.rl6 b{font-size:1rem}ol.rl6 p{margin:2px 0 6px;color:var(--ink-2);font-size:var(--small);line-height:1.8}
.rl{display:flex;flex-wrap:wrap;gap:6px}.rl a{font-size:var(--small);padding:3px 12px;border-radius:999px;border:1px solid var(--line-strong);text-decoration:none;color:var(--ink)}
.wikis{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:10px}
.wk{display:block;padding:14px 16px;border-radius:var(--r-md);border:1px solid var(--line);border-top:4px solid var(--c);background:var(--surface,#fff);text-decoration:none;color:var(--ink);line-height:1.7}
.wk b{display:block}.wk small{color:var(--ink-2)}.wk i{display:block;font-style:normal;font-size:var(--chip,.75rem);color:var(--ink-3);margin-top:4px}
footer.foot{margin-top:var(--s12);border-top:1px solid var(--line);padding-block:var(--s6) var(--s10);font-size:var(--small);color:var(--ink-3);line-height:2}
footer.foot a{color:var(--ink-2)}footer.foot .own{margin-top:var(--s3)}
</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="./"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 7l8-4 8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4"/><path d="M4 17l8 4 8-4"/></svg><span>دانش‌سرا</span></a></div></header>
<main class="wrap">
 <section class="hero">
  <h1>دانش‌سرا</h1>
  <p>علم به زبان ساده و با منبع، و اینکه این دانش برای مردم و سرزمین ایران چه می‌گوید.</p>
  <div class="search" role="search"><input id="q" type="search" autocomplete="off" placeholder="چه می‌خواهی بدانی؟ مثلاً: اعتماد، ضحاک، طلاق" aria-label="جست‌وجو در دانش‌سرا" aria-controls="res"><div class="results" id="res" hidden></div></div>
  <ul class="promise">
   <li><b>بی‌نام</b>حساب کاربری، ایمیل یا نام نمی‌خواهیم.</li>
   <li><b>هر حرف با منبع</b>کنار هر گزاره منبع و میزان اعتبارش هست.</li>
   <li><b>خودت وارسی کن</b>جایی که نمی‌دانیم یا محل بحث است، نوشته‌ایم.</li>
  </ul>
 </section>
 <h2>می‌خواهم…</h2>
 <div class="doors">__DOORS__</div>
 <h2 id="rings">تصویر کل: شش حلقه</h2>
 <div class="rings"><ol class="rl6">__RINGS__</ol><svg viewBox="0 0 120 120" aria-hidden="true">__SVG__</svg></div>
 <h2 id="wikis">ویکی‌های علم</h2>
 <div class="wikis">__WIKIS__</div>
</main>
<footer class="foot"><div class="wrap">
 <div>__TOTAL__ مدخل · <a href="core/users.html">این سایت برای کیست</a> · <a href="core/log.html">چه تازه است</a> · <a href="core/sources.html">منابع</a> · <a href="atlas/sitemap.html">نقشهٔ کامل سایت</a></div>
 <div class="own">برای سازنده: <a href="core/need.html">کارهای من</a> · <a href="?qa=1">روشن کردن ابزار بازبینی روی این گوشی</a> · <a href="?qa=0">خاموش کردن</a></div>
</div></footer>
<script src="core/nav.js" defer></script>
<script>
(() => {
const $ = id => document.getElementById(id), box = $("res");
const NAME = {psy:"روان", soc:"جامعه", phil:"فلسفه", tabar:"تبار و ژنتیک", tarikh:"تاریخ", miyan:"ارتباط رشته‌ها", iran:"ایران", simorgh:"سیمرغ", sakht:"ساخت ایران", zaban:"زبان"};
const norm = s => String(s || "").toLowerCase().replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/[ۀة]/g, "ه").replace(/[أإآ]/g, "ا").replace(/[\\u064B-\\u065F]/g, "").replace(/[\\u200c\\u200d]/g, " ").replace(/\\s+/g, " ").trim();
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let IDX = null;
const load = () => IDX ? Promise.resolve(IDX) : fetch("core/registry.json").then(r => r.json()).then(r => (IDX = Object.entries(r.entries).map(([i, e]) => ({t: e.title.fa || "", n: norm((e.title.fa || "") + " " + (e.title.en || "")), w: e.wiki, u: e.url}))));
function show(){
  const q = norm($("q").value); if (q.length < 2) { box.hidden = true; return; }
  load().then(I => {
    const words = q.split(" ");
    const out = I.filter(x => words.every(w => x.n.includes(w))).sort((a, b) => (a.n.indexOf(q) < 0) - (b.n.indexOf(q) < 0) || a.t.length - b.t.length).slice(0, 8);
    box.innerHTML = out.length ? out.map(x => `<a href="${x.u}"><span>${esc(x.t)}</span><small>${NAME[x.w] || x.w}</small></a>`).join("")
      : `<div class="none" role="status">برای «${esc($("q").value)}» مدخلی پیدا نشد. واژهٔ کوتاه‌تر یا هم‌معنی را امتحان کن، یا <a href="naghshe.html">نقشهٔ مسئله</a> و <a href="core/ask.html">بپرس</a> را ببین.</div>`;
    box.hidden = false;
  }).catch(() => { box.innerHTML = '<div class="none" role="alert">جست‌وجو بار نشد؛ شاید اینترنت کند است. دوباره بنویس.</div>'; box.hidden = false; IDX = null; });
}
$("q").addEventListener("input", show);
$("q").addEventListener("keydown", e => { if (e.key === "Enter") { const a = box.querySelector("a[href]"); if (a) location.href = a.href; } if (e.key === "Escape") box.hidden = true; });
document.addEventListener("click", e => { if (!e.target.closest(".search")) box.hidden = true; });
})();
</script>
</body>
</html>
'''
out = (PAGE.replace('__DOORS__', ''.join(door(d) for d in DOORS if d[3].startswith('#') or ex(d[3])))
       .replace('__RINGS__', ''.join(ring(r) for r in RINGS)).replace('__SVG__', svg)
       .replace('__WIKIS__', ''.join(wiki(w) for w in WIKIS)).replace('__TOTAL__', fa(total)))
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html:', len(out) // 1024, 'KB;', total, 'entries')
