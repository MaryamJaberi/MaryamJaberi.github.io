# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html) بر پایهٔ پنج لایه تا سیمرغ و زبان ساده برای عموم جامعهٔ ایران.
python3 build/home.py"""
import os, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
cnt = {}
for v in reg.values(): cnt[v['wiki']] = cnt.get(v['wiki'], 0) + 1
ex = lambda p: os.path.exists(f'{R}/' + (p + 'index.html' if p.endswith('/') else p.split('#')[0]))

# چهار درِ ورود متعادل (گرید ۲×۲، بدون کارت یتیم) به زبان روزمرهٔ مردم
DOORS = [
 ('آمار ایران را حدس بزنم یا حرفی را بسنجم', '۲۳ پرسش واقعی دربارهٔ ایران: اول حدس بزن، بعد عدد و منبعش را ببین', 'iran/tools/guess.html', '#A8481A'),
 ('یک مفهوم علمی را ساده یاد بگیرم', 'روان‌شناسی، جامعه، فلسفه، تاریخ و زبان؛ با مثال روشن و منبع', '#wikis', '#0A6B60'),
 ('بفهمم گره کجاست و فردا چه باید ساخت', 'نقشهٔ مشکل‌های امروز ایران و نهادهایی که کشور را سر پا نگه می‌دارند', 'naghshe.html', '#2A6F7A'),
 ('بازی مافیای وارونه و شروعِ جمعی را ببینم', 'چطور از تنهایی دربیاییم و سیمرغ را با هم بسازیم؟ (اطلس تحول مافیا، جنگ‌ها و بازی سه‌حالتهٔ شهر)', 'simorgh/', '#5B4B8A'),
]
# پنج لایهٔ واحد در کل سایت: از پایهٔ علم تا قلهٔ سیمرغ
LAYERS = [
 ('۱', 'علم به زبان ساده', 'انسان، ذهن، جامعه و تاریخ اصلاً چطور کار می‌کنند؟ (با منبع و درجهٔ اعتبار)', [('#wikis', 'هفت ویکی علم'), ('soc/entries.html#myth-patterns', 'اسطوره‌ها'), ('atlas/world.html', 'نقشهٔ جهان دانش'), ('core/library.html', 'کتابخانه')], '#0A6B60'),
 ('۲', 'علم دربارهٔ ایران', 'آمار واقعی ایران چیست و کدام حرفِ رسانه‌ها و شبکه‌ها راست یا شایعه است؟', [('iran/', 'عددهای ایران'), ('iran/tools/guess.html', 'اول حدس بزن'), ('iran/tools/check.html', 'راستی‌آزمای ادعا'), ('iran/tools/media-mirror.html', 'آینهٔ رسانه‌ها'), ('core/seen.html', 'دیده‌ها در شبکه‌ها')], '#A8481A'),
 ('۳', 'مشکل‌های امروز ما', 'چرا وضع ما این‌طور شده و چه قفل‌هایی ما را اینجا نگه داشته است؟', [('naghshe.html', 'نقشهٔ مسئله'), ('miyan/roots.html', 'ریشه‌یابی آسیب‌ها'), ('simorgh/par/problems.html', '۲۴ مشکل اصلی')], '#2A6F7A'),
 ('۴', 'راه‌حل و ساختِ فردا', 'کشور چطور بدون فروپاشی سر پا می‌ماند و در بحران روانی همین الان چه کنیم؟', [('sakht/', 'ساخت ایران'), ('sakht/day.html', 'روز بعد'), ('psy/topics/crisis.html', 'کمک فوری در بحران')], '#2F6B4F'),
 ('۵', 'سیمرغ و بازی مافیای وارونه', 'ما که اکثریتیم، چطور ترس و تنهایی را بشکنیم و کار را با هم شروع کنیم؟', [('simorgh/', 'ویکی سیمرغ'), ('simorgh/par/evolution.html', 'اطلس تحول میز مافیا و جنگ‌ها'), ('simorgh/sim.html', 'بازی سه‌حالتهٔ شهر'), ('simorgh/birds.html', 'سی مرغ و هستهٔ ۵ نفره'), ('core/contribute.html', 'از کجا شروع کنم')], '#5B4B8A'),
]

# هشت کارت متعادل (۷ ویکی + اطلس جهان دانش) — بدون جای خالی در گرید
WIKIS = [
 ('psy/', 'psy', 'روان‌شناسی', 'ذهن، هیجان، رشد، تاب‌آوری و آسیب'),
 ('soc/', 'soc', 'جامعه', 'اعتماد، نهاد، همکاری و کنش جمعی'),
 ('phil/', 'phil', 'فلسفه', 'حقیقت، آزادی، اخلاق و حکومت'),
 ('tabar/', 'tabar', 'تبار و ژنتیک', 'وراثت، کوچ و پیشینهٔ زیستی'),
 ('tarikh/', 'tarikh', 'تاریخ و ایران‌شناسی', 'دوره‌ها، تحول‌ها و روایت‌ها'),
 ('zaban/', 'zaban', 'زبان و نشانه', 'زبان فارسی، معنا و قدرت واژه'),
 ('miyan/', 'miyan', 'ارتباط رشته‌ها', 'جایی که دو علم به هم می‌رسند'),
 ('atlas/world.html', 'atlas', 'اطلس جهان دانش', 'نقشهٔ تصویری همهٔ رشته‌ها در یک نگاه'),
]

door = lambda d: f'<a class="door" href="{d[2]}" style="--dc:{d[3]}"><b>{E(d[0])}</b><span>{E(d[1])}</span></a>'
def layer_item(r):
    links = ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in r[3] if u.startswith('#') or ex(u))
    return f'<li style="--rc:{r[4]}"><span class="rn">{r[0]}</span><div><b>{E(r[1])}</b><p>{E(r[2])}</p><div class="rl">{links}</div></div></li>'
def wiki_card(w):
    if not ex(w[0]): return ''
    n = cnt.get(w[1], 0)
    meta = f'<i>{fa(n)} مدخل</i>' if n else '<i>نقشه و راهنما</i>'
    return f'<a class="wk" href="{w[0]}" style="--c:var(--c-{w[1]},var(--primary))"><b>{E(w[2])}</b><small>{E(w[3])}</small>{meta}</a>'

total = sum(cnt.values())
stack_svg = ''.join(
    f'<rect x="{12 + i*8}" y="{118 - i*24}" width="{136 - i*16}" height="18" rx="9" fill="{r[4]}" opacity=".92"/>'
    for i, r in enumerate(LAYERS)
) + '<path d="M80 4L93 17H67L80 4Z" fill="#C59B27"/>'

PAGE = '''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا — از علم ساده تا ساختن سیمرغ</title>
<meta name="description" content="دانش‌سرا: علم به زبان ساده و با منبع، آمار واقعی ایران، نقشهٔ مشکل‌ها و راه‌حل‌ها، و بازی مافیای وارونه برای ساختن سیمرغ؛ کاملاً بی‌نام و بدون ردیاب.">
<link rel="stylesheet" href="core/design/tokens.css">
<style>
body{margin:0}main{padding-bottom:64px}
header.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--paper) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:10px;min-height:var(--header-h,56px);flex-wrap:wrap;padding-block:6px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--ink);text-decoration:none;font-size:1.05rem}.brand svg{width:28px;height:28px;flex:none}
.ds-actions{display:flex;align-items:center;gap:6px;margin-inline-start:auto;flex-wrap:wrap}
.hero{padding-block:var(--s8) var(--s4);text-align:center}
.kicker{display:inline-block;font-size:var(--chip,.78rem);font-weight:700;padding:3px 12px;border-radius:999px;background:color-mix(in srgb,#C59B27 16%,var(--surface));color:#8A5E0A;margin-bottom:var(--s3)}
@media (prefers-color-scheme:dark){.kicker{color:#E8C362}}
.hero h1{font-size:clamp(2rem,5.5vw,2.75rem);margin:0 0 var(--s2);line-height:1.25}
.hero p{max-width:36em;margin:0 auto;color:var(--ink-2);line-height:1.95;font-size:1.05rem}
.search{position:relative;max-width:560px;margin:var(--s5) auto 0}
.search input{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:13px 20px;border-radius:var(--r-full);border:1.5px solid var(--line-strong);background:var(--surface,#fff);color:var(--ink)}
.search input:focus{outline:2px solid var(--primary);outline-offset:2px}
.results{position:absolute;inset-inline:0;top:calc(100% + 6px);background:var(--paper);border:1px solid var(--line-strong);border-radius:var(--r-md);box-shadow:0 8px 24px rgba(0,0,0,.14);z-index:25;text-align:start;overflow:hidden}
.results a{display:flex;justify-content:space-between;gap:10px;padding:10px 14px;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);font-size:var(--small)}
.results a:hover,.results a:focus{background:var(--primary-soft,#e6f0ee)}.results small{color:var(--ink-3);white-space:nowrap}.results .none{display:block;padding:10px 14px;font-size:var(--small);line-height:1.9}
.promise{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:var(--s5) 0 0;padding:0;list-style:none}
@media (max-width:680px){.promise{grid-template-columns:1fr}}
.promise li{padding:12px 14px;border-radius:var(--r-md);background:var(--surface,#fff);border:1px solid var(--line);font-size:var(--small);line-height:1.8;text-align:start}.promise b{display:block;color:var(--ink)}
.crisis-bar{margin-top:var(--s4);padding:10px 14px;border-radius:var(--r-md);border:1px solid color-mix(in srgb,#2F6B4F 35%,var(--line));background:color-mix(in srgb,#2F6B4F 7%,var(--surface));font-size:var(--small);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px}
.crisis-bar a{color:var(--primary);font-weight:700;text-decoration:none}
h2{font-size:var(--h3,1.3rem);margin:var(--s10) 0 var(--s2)}
p.sub{color:var(--ink-2);font-size:var(--small);margin:0 0 var(--s4);line-height:1.85;max-width:62ch}
.doors{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
@media (max-width:640px){.doors{grid-template-columns:1fr}}
.door{display:block;padding:16px 18px;border-radius:var(--r-md);border:1px solid var(--line-strong);border-inline-start:5px solid var(--dc,var(--primary));background:var(--surface,#fff);text-decoration:none;color:var(--ink);line-height:1.8;transition:border-color .15s}
.door b{display:block;font-size:1.05rem}.door span{color:var(--ink-2);font-size:var(--small)}.door:hover,.door:focus{border-color:var(--dc,var(--primary))}.door b::after{content:"\\00a0←";color:var(--dc,var(--primary));white-space:nowrap}
.rings{display:grid;grid-template-columns:minmax(0,1fr) 160px;gap:var(--s5);align-items:start}
.stack-box{position:sticky;top:74px;text-align:center;padding:12px;border-radius:var(--r-md);border:1px solid var(--line);background:var(--surface,#fff)}
.stack-box svg{width:140px;height:132px;display:block;margin:0 auto}
.stack-box small{display:block;font-size:var(--chip,.75rem);color:var(--ink-3);margin-top:6px;line-height:1.6}
@media (max-width:680px){.rings{grid-template-columns:1fr}.stack-box{position:static;display:flex;align-items:center;gap:12px;text-align:start;order:-1}.stack-box svg{width:84px;height:80px;margin:0;flex:none}}
ol.rl6{list-style:none;margin:0;padding:0;display:grid;gap:10px}
ol.rl6 li{display:flex;gap:12px;padding:13px 15px;border-radius:var(--r-md);background:var(--surface,#fff);border:1px solid var(--line);border-inline-start:5px solid var(--rc)}
.rn{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--rc);color:#fff;font-weight:700}
ol.rl6 b{font-size:1.02rem}ol.rl6 p{margin:2px 0 8px;color:var(--ink-2);font-size:var(--small);line-height:1.8}
.rl{display:flex;flex-wrap:wrap;gap:6px}.rl a{font-size:var(--small);padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong);text-decoration:none;color:var(--ink);background:var(--paper)}
.rl a:hover{border-color:var(--rc);color:var(--rc)}
.wikis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
@media (max-width:900px){.wikis{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.wikis{grid-template-columns:1fr}}
.wk{display:block;padding:14px 16px;border-radius:var(--r-md);border:1px solid var(--line);border-top:4px solid var(--c);background:var(--surface,#fff);text-decoration:none;color:var(--ink);line-height:1.7}
.wk b{display:block}.wk small{color:var(--ink-2)}.wk i{display:block;font-style:normal;font-size:var(--chip,.75rem);color:var(--ink-3);margin-top:4px}
footer.foot{margin-top:var(--s12);border-top:1px solid var(--line);padding-block:var(--s6) var(--s8);font-size:var(--small);color:var(--ink-3);line-height:2}
footer.foot a{color:var(--ink-2)}
</style>
</head>
<body>
<header class="top"><div class="wrap">
 <a class="brand" href="./">
  <svg viewBox="0 0 28 28" fill="none" aria-hidden="true">
   <rect x="3" y="21" width="22" height="3" rx="1.5" fill="#0A6B60"/>
   <rect x="4.5" y="16.5" width="19" height="3" rx="1.5" fill="#A8481A"/>
   <rect x="6" y="12" width="16" height="3" rx="1.5" fill="#2A6F7A"/>
   <rect x="7.5" y="7.5" width="13" height="3" rx="1.5" fill="#2F6B4F"/>
   <path d="M14 2L19.5 6H8.5L14 2Z" fill="#C59B27"/>
  </svg>
  <span>دانش‌سرا</span>
 </a>
 <div class="ds-actions" id="ds-home-actions"></div>
</div></header>
<main class="wrap">
 <section class="hero">
  <span class="kicker">پنج لایه از علم ساده تا ساختنِ سیمرغ</span>
  <h1>دانش‌سرا</h1>
  <p>علم به زبان ساده و با منبع، آمار واقعی ایران، نقشهٔ گره‌ها و راه‌حل‌ها — و اینکه ما که اکثریتیم چطور از تنهایی دربیاییم و با هم شروع کنیم.</p>
  <div class="search" role="search"><input id="q" type="search" autocomplete="off" placeholder="جست‌وجو: اعتماد، تورم، مافیا، تروما" aria-label="جست‌وجو در دانش‌سرا" aria-controls="res"><div class="results" id="res" hidden></div></div>
  <ul class="promise">
   <li><b>کاملاً بی‌نام و امن</b>نه حساب کاربری، نه ایمیل، نه ردیاب؛ همه‌چیز روی دستگاه خودت کار می‌کند.</li>
   <li><b>هر حرف با منبع و اعتبار</b>کنار هر ادعا منبع و درجهٔ اطمینانش هست تا مجبور نباشی حرف کسی را چشم‌بسته باور کنی.</li>
   <li><b>روراست با نادانسته‌ها</b>هرجا داده نداریم یا میان پژوهشگران اختلاف هست، صریح نوشته‌ایم.</li>
  </ul>
  <div class="crisis-bar">
   <span>اگر همین الان در فشار شدید روانی یا بحران هستی، لازم نیست مقاله بخوانی:</span>
   <a href="psy/topics/crisis.html">راهنمای گام‌به‌گام کمک فوری (۱۱۵ و ۱۲۳) ←</a>
  </div>
 </section>

 <h2>از کجا شروع کنم؟</h2>
 <p class="sub">هر کس بسته به نیاز امروزش می‌تواند از یکی از این چهار در وارد شود — بدون اینکه در صفحه‌ها گم شود:</p>
 <div class="doors">__DOORS__</div>

 <h2 id="rings">تصویر کل: پنج لایه روی هم (از علم تا سیمرغ)</h2>
 <p class="sub">کل این سایت روی پنج لایهٔ پیوسته چیده شده است: اول عینک علم، بعد عددهای ایران، بعد تشخیص گره‌ها، بعد تصویر روشنِ فردا، و در قله، ساختنِ سیمرغ.</p>
 <div class="rings">
  <ol class="rl6">__LAYERS__</ol>
  <div class="stack-box">
   <svg viewBox="0 0 160 142" aria-hidden="true">__SVG__</svg>
   <small><b>پنج لایه تا سیمرغ</b><br>از پایهٔ علم (پایین) تا همبستگی و کنش جمعی (قلهٔ زرین)</small>
  </div>
 </div>

 <h2 id="wikis">ویکی‌های علم و اطلس</h2>
 <p class="sub">لایهٔ پایهٔ دانش‌سرا: مرجع بی‌طرف برای یادگیری مفاهیم اصلی با مثال و منبع.</p>
 <div class="wikis">__WIKIS__</div>
</main>
<footer class="foot"><div class="wrap">
 <div>__TOTAL__ مدخل · <a href="core/users.html">این سایت برای کیست</a> · <a href="core/contribute.html">از کجا کمک کنم</a> · <a href="core/sources.html">منابع</a> · <a href="core/map.html">نقشهٔ پنج لایه</a> · <a href="atlas/sitemap.html">فهرست کامل</a></div>
</div></footer>
<script src="core/nav.js" defer></script>
<script>
(() => {
const $ = id => document.getElementById(id), box = $("res");
const NAME = {psy:"روان", soc:"جامعه", phil:"فلسفه", tabar:"تبار و ژنتیک", tarikh:"تاریخ", miyan:"ارتباط رشته‌ها", iran:"ایران", simorgh:"سیمرغ", sakht:"ساخت ایران", zaban:"زبان", atlas:"اطلس"};
const norm = s => String(s || "").toLowerCase().replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/[ۀة]/g, "ه").replace(/[أإآ]/g, "ا").replace(/[\\u064B-\\u065F]/g, "").replace(/[\\u200c\\u200d]/g, " ").replace(/\\s+/g, " ").trim();
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const CRISIS_RX = /خودکش|بحران|اضطراب شدید|ناامید|کمک فوری|پانیک|حمله عصبی/;
let IDX = null;
const load = () => IDX ? Promise.resolve(IDX) : fetch("core/registry.json").then(r => r.json()).then(r => (IDX = Object.entries(r.entries).map(([i, e]) => ({t: e.title.fa || "", n: norm((e.title.fa || "") + " " + (e.title.en || "")), w: e.wiki, u: e.url}))));
function show(){
  const q = norm($("q").value); if (q.length < 2) { box.hidden = true; return; }
  const pin = CRISIS_RX.test(q) ? `<a href="psy/topics/crisis.html" style="background:color-mix(in srgb,#2F6B4F 14%,var(--paper));font-weight:700"><span>کمک فوری در بحران روانی (شماره‌های ۱۱۵ و ۱۲۳)</span><small>کمک فوری</small></a>` : "";
  load().then(I => {
    const words = q.split(" ");
    const out = I.filter(x => words.every(w => x.n.includes(w))).sort((a, b) => (a.n.indexOf(q) < 0) - (b.n.indexOf(q) < 0) || a.t.length - b.t.length).slice(0, 8);
    box.innerHTML = pin + (out.length ? out.map(x => `<a href="${x.u}"><span>${esc(x.t)}</span><small>${NAME[x.w] || x.w}</small></a>`).join("")
      : (pin ? "" : `<div class="none" role="status">برای «${esc($("q").value)}» مدخلی پیدا نشد. واژهٔ ساده‌تری بنویس یا <a href="core/ask.html">بپرس</a> و <a href="naghshe.html">نقشهٔ مسئله</a> را ببین.</div>`));
    box.hidden = false;
  }).catch(() => { box.innerHTML = pin + '<div class="none" role="alert">جست‌وجو بار نشد؛ دوباره امتحان کن.</div>'; box.hidden = false; IDX = null; });
}
$("q").addEventListener("input", show);
$("q").addEventListener("keydown", e => { if (e.key === "Enter") { const a = box.querySelector("a[href]"); if (a) location.href = a.href; } if (e.key === "Escape") box.hidden = true; });
document.addEventListener("click", e => { if (!e.target.closest(".search")) box.hidden = true; });
})();
</script>
</body>
</html>
'''
out = (PAGE.replace('__DOORS__', ''.join(door(d) for d in DOORS if d[2].startswith('#') or ex(d[2])))
       .replace('__LAYERS__', ''.join(layer_item(r) for r in LAYERS)).replace('__SVG__', stack_svg)
       .replace('__WIKIS__', ''.join(wiki_card(w) for w in WIKIS)).replace('__TOTAL__', fa(total)))
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html:', len(out) // 1024, 'KB;', total, 'entries')
