# -*- coding: utf-8 -*-
"""صفحهٔ «ویدیوهای یک‌دقیقه‌ای» و کارت ویدیو در صفحه‌های مرتبط.
ورودی: build/films/youtube.json (صفحه‌ها، عنوان و توضیح) و build/films/meta.json (زمان و متن؛ خروجی `node render.cjs x meta fa`).
خروجی: film/index.html و core/films.js.   python3 build/films_page.py
برای افزودن یک ویدیو: صحنه در build/films/films*.js، یک مدخل در youtube.json، رندر، بعد همین اسکریپت."""
import html, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/..'); E = html.escape
Y = json.load(open(H + '/films/youtube.json', encoding='utf-8')); M = json.load(open(H + '/films/meta.json', encoding='utf-8'))['films']
SRC = ''.join(open(f'{H}/films/films{i}.js', encoding='utf-8').read() for i in (1, 2))
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
ORDER = ['gaslight', 'fade', 'memory', 'narcissism', 'maybe', 'loop', 'step', 'crowd', 'neighbours', 'cave']
WIKI = {'psy': ('روان', 'Psychology'), 'soc': ('جامعه', 'Society'), 'phil': ('فلسفه', 'Philosophy')}
def lines(k, l):                                      # متن کامل ویدیو به ترتیب زمان، برای خواندن و صفحه‌خوان
    blk = re.search(r'FILMS\.' + k + r' = \{.*?\n\};', SRC, re.S).group(0)
    L = [(c[0], c[2 + l]) for c in M[k]['cap']] + [(float(m[2]), ('«%s»', '“%s”')[l] % m[l]) for m in re.findall(r'bubble\(L\("(.+?)", "(.+?)"\).*?env\(t, ([\d.]+)', blk)]
    if k == 'loop': L.append((0, ('«چرا آن حرف را زدم؟» «کاش نمی‌گفتم.» و دوباره، و دوباره.', '“Why did I say that?” “I wish I hadn\'t.” Again, and again.')[l]))
    if k == 'memory': L.append((3.2, ('تخت، بالش، شب، رویا، پتو، خمیازه، چرت، لالایی، خستگی، بیداری', 'bed, pillow, night, dream, blanket, yawn, nap, lullaby, tired, awake')[l]))
    return ' '.join(t.replace('\n', ' ') for _, t in sorted(L)) + ' ' + M[k]['name'][l] + ('؛ ' if not l else ': ') + M[k]['def'][l].replace('\n', ' ')
css = '''body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--font);font-size:17px;line-height:1.95}.pg{max-width:1160px;margin:0 auto;padding:20px 18px 64px}.pg h1{font-size:clamp(1.8rem,4.6vw,2.6rem);line-height:1.35;margin:14px 0 8px}.pg .lead{max-width:44em;color:var(--ink-2);margin:0 0 16px}
.lg{display:inline-flex;border:1px solid var(--line-strong);border-radius:999px;overflow:hidden;margin:0 0 22px}.lg button{font:inherit;font-size:.9rem;min-height:44px;padding:4px 20px;border:0;background:var(--surface);color:var(--ink);cursor:pointer}.lg button[aria-pressed=true]{background:var(--primary);color:var(--paper)}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:26px 20px}.f{display:flex;flex-direction:column;min-width:0;scroll-margin-top:80px}.f video{width:100%;aspect-ratio:9/16;border-radius:16px;background:#15121c;display:block}.f h2{font-size:1.15rem;margin:12px 0 2px;line-height:1.5}.f p{margin:0 0 8px;font-size:.94rem;line-height:1.85;color:var(--ink-2)}.f .w{font-size:.8rem;color:var(--ink-3)}.f a.go{display:inline-flex;align-items:center;min-height:44px;color:var(--primary);font-weight:650;font-size:.95rem}.f details{font-size:.88rem;color:var(--ink-2);line-height:1.9}.f summary{cursor:pointer;min-height:36px;color:var(--ink-3)}[data-en] [lang=fa].t,body:not([data-en]) [lang=en].t{display:none}.note{margin-top:34px;padding:14px 18px;border-radius:14px;background:var(--surface-subtle);font-size:.93rem;max-width:52em}'''
two = lambda a, b, tag='span': f'<{tag} class="t" lang="fa" dir="rtl">{a}</{tag}><{tag} class="t" lang="en" dir="ltr">{b}</{tag}>'
cards = ''
for k in ORDER:
    m, y = M[k], Y[k]; w = WIKI[m['topic']]; T = round(m['T'])
    cards += f'''<article class="f" id="{k}"><video controls playsinline preload="none" poster="{k}-fa.jpg" data-k="{k}" src="{k}-fa.mp4" aria-label="{E(m['name'][0])}"></video>
<h2>{two(E(m['name'][0]), E(m['name'][1]))}</h2><span class="w">{two(f'ویکی {w[0]} · {fa(T)} ثانیه', f'{w[1]} · {T} s')}</span>
<p>{two(E(y['fa'][1]), E(y['en'][1]))}</p><a class="go" href="../{y['pages'][0]}">{two('بیشتر دربارهٔ این مفهوم ←', 'Read more (in Persian) →')}</a>
<details><summary>{two('متن ویدیو', 'Transcript')}</summary>{two(E(lines(k, 0)), E(lines(k, 1)), 'p')}</details></article>
'''
page = f'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; media-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ویدیوهای یک‌دقیقه‌ای: مفهوم‌ها را حس کن | دانش‌سرا</title>
<meta name="description" content="{fa(len(ORDER))} ویدیوی کوتاه فارسی و انگلیسی از روان‌شناسی، جامعه‌شناسی و فلسفه: گازلایتینگ، حافظهٔ کاذب، نشخوار فکری، تمثیل غار و مفهوم‌های دیگر، طوری که خودت تجربه‌شان کنی.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{css}</style>
<link id="ds-unified-css" rel="stylesheet" href="../core/design/unified.css">
</head>
<body>
<main class="pg" id="main">
<h1>{two('مفهوم‌ها را در یک دقیقه حس کن', 'Feel an idea in one minute')}</h1>
{two('هر ویدیو یک مفهوم از ویکی‌های دانش‌سرا را نشان می‌دهد، نه با تعریف، با تجربه. صدا فقط موسیقی است و همهٔ حرف‌ها روی تصویر نوشته شده.', 'Each film turns one idea from the Daneshsara wikis into something you experience rather than read. Sound is music only; all words are on screen.', 'p').replace('class="t"', 'class="t lead"')}
<div class="lg" role="group" aria-label="زبان ویدیو / Video language"><button type="button" data-l="fa" aria-pressed="true">فارسی</button><button type="button" data-l="en" aria-pressed="false" lang="en">English</button></div>
<div class="fg">
{cards}</div>
<p><a href="../core/cinema.html">{two('سینمای دانش‌سرا: قصه‌های کوتاه با سبک‌های دیگر ←', 'Daneshsara Cinema: short stories in other styles (in Persian) →')}</a></p>
<div class="note">{two('این ویدیوها برای آشنایی‌اند، نه تشخیص یا درمان. اگر در رابطه‌ای ترس، تهدید یا خشونت هست، اول <a href="../psy/topics/crisis.html">راهنمای کمک فوری</a> را ببین.', 'These films are an introduction, not diagnosis or treatment. If there is fear, threat or violence in a relationship, contact your local emergency or support service first.')}</div>
</main>
<script>
(() => {{
const vs = [...document.querySelectorAll("video[data-k]")], bs = [...document.querySelectorAll(".lg button")];
function set(l) {{ document.body.toggleAttribute("data-en", l === "en"); bs.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.l === l))); vs.forEach(v => {{ v.poster = v.dataset.k + "-" + l + ".jpg"; v.src = v.dataset.k + "-" + l + ".mp4"; }}); }}
bs.forEach(b => b.addEventListener("click", () => {{ set(b.dataset.l); history.replaceState(null, "", (b.dataset.l === "en" ? "?l=en" : location.pathname) + location.hash); }}));
if (new URLSearchParams(location.search).get("l") === "en") set("en");
vs.forEach(v => v.addEventListener("play", () => vs.forEach(o => o !== v && o.pause())));
}})();
</script>
<script defer src="../core/nav.js"></script>
</body>
</html>
'''
os.makedirs(R + '/film', exist_ok=True); open(R + '/film/index.html', 'w', encoding='utf-8').write(page)
at = {}
for k in ORDER:
    for p in Y[k]['pages']: at.setdefault(p, []).append(k)
at['psy/narcissism.html'].sort(key=['narcissism', 'gaslight', 'maybe'].index)
D = {k: [M[k]['name'][0], M[k]['name'][1], Y[k]['fa'][0].split(' | ')[0], round(M[k]['T'])] for k in ORDER}
js = '''/* کارت ویدیوی مفهومی در صفحه‌های مرتبط. Generated by build/films_page.py; do not edit by hand. */
(() => {
const src = document.currentScript && document.currentScript.src || ""; const ROOT = src.replace(/core\\/films\\.js.*$/, ""); if (!ROOT) return;
const AT = __AT__, F = __F__, HOMES = ["", "index.html", "psy/", "psy/index.html", "soc/", "soc/index.html", "phil/", "phil/index.html", "core/cinema.html"];
const path = location.href.split(/[?#]/)[0].slice(ROOT.length); if (path.startsWith("film/")) return;
const css = document.createElement("style"); css.textContent = `
.ds-films{margin:20px 0;padding:16px;border:1px solid var(--line,#e5e1d8);border-radius:18px;background:var(--surface,#fff);color:var(--ink,#222)}
.ds-films>b{display:block;font-size:1.05rem;margin:0 0 10px}.ds-films .r{display:flex;flex-wrap:wrap;gap:16px}
.ds-films figure{margin:0;padding:0;border:0;background:none;box-shadow:none;width:min(230px,100%)}.ds-films video{width:100%;aspect-ratio:9/16;border-radius:14px;background:#15121c;display:block}
.ds-films figcaption{font-size:.9rem;line-height:1.7;margin-top:6px}.ds-films .l{display:flex;gap:14px;align-items:center}
.ds-films button,.ds-films .all{font:inherit;font-size:.85rem;min-height:40px;padding:0;border:0;background:none;color:var(--primary,#0a6b60);cursor:pointer;text-decoration:underline;text-underline-offset:4px}
.ds-films.h{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center;justify-content:space-between;padding:12px 16px}.ds-films.h>b{margin:0}
@media print{.ds-films{display:none}}`; document.head.appendChild(css);
const el = (t, p = {}, ...c) => { const e = Object.assign(document.createElement(t), p); e.append(...c); return e; };
function card(k) {
  const [n, , hook] = F[k], v = el("video", {controls: true, preload: "none", poster: ROOT + "film/" + k + "-fa.jpg", src: ROOT + "film/" + k + "-fa.mp4"}); v.setAttribute("playsinline", ""); v.setAttribute("aria-label", n);
  let l = "fa"; const b = el("button", {type: "button", textContent: "English", lang: "en"}); b.addEventListener("click", () => { l = l === "fa" ? "en" : "fa"; v.poster = ROOT + "film/" + k + "-" + l + ".jpg"; v.src = ROOT + "film/" + k + "-" + l + ".mp4"; b.textContent = l === "fa" ? "English" : "فارسی"; b.lang = l === "fa" ? "en" : "fa"; });
  return el("figure", {}, v, el("figcaption", {}, hook, el("div", {className: "l"}, b)));
}
function box(ks) { const s = el("section", {className: "ds-films", dir: "rtl", lang: "fa"}); s.setAttribute("aria-label", "ویدیوی این مفهوم"); s.append(el("b", {textContent: ks.length > 1 ? "این مفهوم‌ها را در یک دقیقه حس کن" : "این مفهوم را در یک دقیقه حس کن"}), el("div", {className: "r"}, ...ks.map(card)), el("a", {className: "all", href: ROOT + "film/", textContent: "همهٔ ویدیوها ←"})); return s; }
function put() {
  if (HOMES.includes(path)) { const h = document.querySelector("main .gal-sec, main .hero, main .welcome, main .htext, main h1"); if (h && !document.querySelector(".ds-films")) { const top = h.closest(".gal-sec, .hero, .welcome") || h.parentElement.closest("header, section") || h; top.after(el("section", {className: "ds-films h", dir: "rtl", lang: "fa"}, el("b", {textContent: "مفهوم‌ها را در یک دقیقه حس کن"}), el("a", {className: "all", href: ROOT + "film/", textContent: "دیدن ویدیوهای کوتاه ←"}))); } return; }
  if (path.endsWith("entries.html")) {
    const h = decodeURIComponent(location.hash.slice(1)).replace(/^\\w+:/, ""), ks = AT[path + "#" + h], art = document.querySelector("#main article.detail"); if (!ks || !art || art.querySelector(".ds-films") || !art.querySelector(".status")) return;
    const lead = art.querySelector(".lead:not([role])") || art.querySelector("h1"); lead.after(box(ks)); return; }
  const ks = AT[path]; if (ks && !document.querySelector(".ds-films")) { const h = document.querySelector("main .story-hero") || document.querySelector("main p.lead, main .lead") || document.querySelector("main h1"); if (h) h.after(box(ks)); }
}
put();
if (path.endsWith("entries.html")) { const m = document.getElementById("main"); if (m) new MutationObserver(put).observe(m, {childList: true}); }
})();
'''.replace('__AT__', json.dumps(at, ensure_ascii=False)).replace('__F__', json.dumps(D, ensure_ascii=False))
open(R + '/core/films.js', 'w', encoding='utf-8').write(js); print('film/index.html', len(ORDER), 'films; core/films.js', len(at), 'pages')
