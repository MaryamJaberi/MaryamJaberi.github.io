# -*- coding: utf-8 -*-
"""ویدیوهای کوتاه داخل متن صفحه‌ها، و صفحهٔ film/ که فقط نشانی کانال یوتوب است (در منو نیست).
ورودی: build/films/places.json (جای هر ویدیو در متن و جمله‌های دو طرفش)، build/films/youtube.json (عنوان و توضیح) و build/films/meta.json (زمان و متن؛ خروجی `node render.cjs x meta fa`).
خروجی: film/index.html و core/films.js.   python3 build/films_page.py
برای افزودن یک ویدیو: صحنه در build/films/films*.js، یک مدخل در youtube.json، یک سطر در places.json، رندر، بعد همین اسکریپت.
ویدیوهای تازه (از ۲۶ دسامبر ۲۰۲۶) در build/films/craft/ ساخته می‌شوند؛ راهنما در craft/README.md. ویدیوهای cave و neighbours با shadows و lunch جایگزین شدند؛ فایلشان می‌ماند ولی جایی نشان داده نمی‌شود."""
import html, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/..'); E = html.escape
Y = json.load(open(H + '/films/youtube.json', encoding='utf-8')); M = json.load(open(H + '/films/meta.json', encoding='utf-8'))['films']
SRC = ''.join(open(f'{H}/films/films{i}.js', encoding='utf-8').read() for i in (1, 2, 3))
PL = json.load(open(H + '/films/places.json', encoding='utf-8'))
C = {k: v for k, v in json.load(open(H + '/films/craft/films.json', encoding='utf-8')).items() if k != '_'}   # ویدیوهای پکیجی: فقط فارسی، هر کدام با سبک خودش
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
ORDER = ['gaslight', 'fade', 'memory', 'narcissism', 'maybe', 'loop', 'step', 'crowd', 'quarrel', 'roles', 'pedestal', 'glass', 'line', 'balloon', 'echo', 'slide', 'pause']
HOME = {v[0]: p for p, v in reversed(PL['entries'].items())} | {f[0]: p + ('' if '#' not in f[2] or ' ' in f[2] else f[2]) for p, v in PL['pages'].items() for f in v}
WIKI = {'psy': ('روان', 'Psychology'), 'soc': ('جامعه', 'Society'), 'phil': ('فلسفه', 'Philosophy')}
def lines(k, l):                                      # متن کامل ویدیو به ترتیب زمان، برای خواندن و صفحه‌خوان
    blk = re.search(r'FILMS\.' + k + r' = \{.*?\n\};', SRC, re.S).group(0)
    L = [(c[0], c[2 + l]) for c in M[k]['cap']] + [(float(m[2]), ('«%s»', '“%s”')[l] % m[l]) for m in re.findall(r'bubble\(L\("(.+?)", "(.+?)"\).*?env\(t, ([\d.]+)', blk)]
    L += [(float(m[2]), ('«%s»', '“%s”')[l] % m[l]) for m in re.findall(r'\b[om]\(L\("(.+?)", "(.+?)"\), ([\d.]+)', blk)]
    if k == 'pedestal': L += [(3.8, ('«تو از همه باهوش‌تری.» «تو با بقیه فرق داری.» «حق تو بیشتر است.»', '“You\'re the smartest of all.” “You\'re not like the others.” “You deserve more than them.”')[l])]
    if k == 'echo': L += [(.5, ('«دیوار چین از ماه دیده می‌شود.» (هشت نفر، یکی پس از دیگری، تکرارش می‌کنند.)', '“The Great Wall can be seen from the Moon.” (Eight people repeat it, one after another.)')[l])]
    if k == 'balloon': L += [(3, ('(عکس: کودکی با بادکنک آبی، خانه و سگ)', '(Photo: a child with a blue balloon, a house and a dog)')[l]), (16.4, ('بادکنک چه رنگی بود؟', 'What colour was the balloon?')[l])]
    if k == 'loop': L.append((0, ('«چرا آن حرف را زدم؟» «کاش نمی‌گفتم.» و دوباره، و دوباره.', '“Why did I say that?” “I wish I hadn\'t.” Again, and again.')[l]))
    if k == 'memory': L.append((3.2, ('تخت، بالش، شب، رویا، پتو، خمیازه، چرت، لالایی، خستگی، بیداری', 'bed, pillow, night, dream, blanket, yawn, nap, lullaby, tired, awake')[l]))
    return ' '.join(t.replace('\n', ' ') for _, t in sorted(L)) + ' ' + M[k]['name'][l] + ('؛ ' if not l else ': ') + M[k]['def'][l].replace('\n', ' ')
def craft_lines(f): return ' '.join(' '.join(b[1:]) for b in f['beats']) + ' ' + f['name'] + '؛ ' + f['def']
css = '''body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--font);font-size:17px;line-height:1.95}.pg{max-width:1160px;margin:0 auto;padding:20px 18px 64px}.pg h1{font-size:clamp(1.8rem,4.6vw,2.6rem);line-height:1.35;margin:14px 0 8px}.pg .lead{max-width:44em;color:var(--ink-2);margin:0 0 16px}
.lg{display:inline-flex;border:1px solid var(--line-strong);border-radius:999px;overflow:hidden;margin:0 0 22px}.lg button{font:inherit;font-size:.9rem;min-height:44px;padding:4px 20px;border:0;background:var(--surface);color:var(--ink);cursor:pointer}.lg button[aria-pressed=true]{background:var(--primary);color:var(--paper)}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:26px 20px}.f{display:flex;flex-direction:column;min-width:0;scroll-margin-top:80px}.f video{width:100%;aspect-ratio:9/16;border-radius:16px;background:#15121c;display:block}.f h2{font-size:1.15rem;margin:12px 0 2px;line-height:1.5}.f p{margin:0 0 8px;font-size:.94rem;line-height:1.85;color:var(--ink-2)}.f .w{font-size:.8rem;color:var(--ink-3)}.f a.go{display:inline-flex;align-items:center;min-height:44px;color:var(--primary);font-weight:650;font-size:.95rem}.f details{font-size:.88rem;color:var(--ink-2);line-height:1.9}.f summary{cursor:pointer;min-height:36px;color:var(--ink-3)}[data-en] [lang=fa].t,body:not([data-en]) [lang=en].t{display:none}.note{margin-top:34px;padding:14px 18px;border-radius:14px;background:var(--surface-subtle);font-size:.93rem;max-width:52em}'''
two = lambda a, b, tag='span': f'<{tag} class="t" lang="fa" dir="rtl">{a}</{tag}><{tag} class="t" lang="en" dir="ltr">{b}</{tag}>'
cards = ''
for k in ORDER:
    m, y = M[k], Y[k]; w = WIKI[m['topic']]; T = round(m['T'])
    cards += f'''<article class="f" id="{k}"><video controls playsinline preload="none" poster="{k}-fa.jpg" data-k="{k}" src="{k}-fa.mp4" aria-label="{E(m['name'][0])}"></video>
<h2>{two(E(m['name'][0]), E(m['name'][1]))}</h2><span class="w">{two(f'ویکی {w[0]} · {fa(T)} ثانیه', f'{w[1]} · {T} s')}</span>
<p>{two(E(y['fa'][1]), E(y['en'][1]))}</p><a class="go" href="../{HOME[k]}">{two('بیشتر دربارهٔ این مفهوم ←', 'Read more (in Persian) →')}</a>
<details><summary>{two('متن ویدیو', 'Transcript')}</summary>{two(E(lines(k, 0)), E(lines(k, 1)), 'p')}</details></article>
'''
for k, f in C.items():
    cards += f'''<article class="f" id="{k}"><video controls playsinline preload="none" poster="{k}-fa.jpg" src="{k}-fa.mp4" aria-label="{E(f['name'])}"></video>
<h2>{E(f['name'])}</h2><span class="w">ویکی {WIKI[HOME[k].split('/')[0]][0]} · {fa(f['T'])} ثانیه</span>
<p>{E(Y[k]['fa'][1])}</p><a class="go" href="../{HOME[k]}">بیشتر دربارهٔ این مفهوم ←</a>
<details><summary>متن ویدیو</summary><p>{E(craft_lines(f))}</p></details></article>
'''
# Append all rendered Daneshsara Cinema Persian MP4 episodes right alongside them
cine_path = os.path.join(R, 'core', 'cinema-episodes.json')
cine_count = 0
if os.path.exists(cine_path):
    for ep in json.load(open(cine_path, encoding='utf-8')).get('episodes', []):
        slug = ep['slug']
        if not os.path.exists(os.path.join(R, 'film', f'{slug}-fa.mp4')):
            continue
        cine_count += 1
        T = sum(sc.get('dur', 10) for sc in ep.get('scenes', [])) or 35
        target = (ep.get('targetPage') or '../psy/').replace('../', '')
        topic = (ep.get('layer') or 'روان‌شناسی').split('·')[-1].strip()
        poster_attr = f' poster="{slug}-fa.jpg"' if os.path.exists(os.path.join(R, 'film', f'{slug}-fa.jpg')) else ''
        transcript = ' '.join((sc.get('line', '') + ' ' + sc.get('sub', '')).strip() for sc in ep.get('scenes', []))
        cards += f'''<article class="f" id="{slug}"><video controls playsinline preload="none"{poster_attr} src="{slug}-fa.mp4" aria-label="{E(ep['title'])}"></video>
<h2>{E(ep['title'])}</h2><span class="w">{E(topic)} · {fa(T)} ثانیه</span>
<p>{E(ep.get('subtitle', ''))}</p><a class="go" href="../{E(target)}">بیشتر دربارهٔ این مفهوم ←</a>
<details><summary>متن ویدیو</summary><p>{E(transcript)}</p></details></article>
'''
page = f'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; media-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ویدیوهای یک‌دقیقه‌ای: مفهوم‌ها را حس کن | دانش‌سرا</title>
<meta name="description" content="{fa(len(ORDER) + len(C) + cine_count)} ویدیوی کوتاه از روان‌شناسی، جامعه‌شناسی و فلسفه: گازلایتینگ، حافظهٔ کاذب، اعتیاد، نشخوار فکری، شفقت به خود، اعتماد اجتماعی، تاب‌آوری و مفهوم‌های دیگر، طوری که خودت تجربه‌شان کنی.">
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
<p><a href="../core/cinema.html">{two('همهٔ ویدیوهای کوتاه دانش‌سرا ←', 'All Daneshsara short videos (in Persian) →')}</a></p>
<div class="note">{two('این ویدیوها برای آشنایی‌اند، نه تشخیص یا درمان. اگر در رابطه‌ای ترس، تهدید یا خشونت هست، اول <a href="../psy/topics/crisis.html">راهنمای کمک فوری</a> را ببین.', 'These films are an introduction, not diagnosis or treatment. If there is fear, threat or violence in a relationship, contact your local emergency or support service first.')}</div>
</main>
<script>
(() => {{
const all = [...document.querySelectorAll("video")], vs = all.filter(v => v.dataset.k), bs = [...document.querySelectorAll(".lg button")];
function set(l) {{ document.body.toggleAttribute("data-en", l === "en"); bs.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.l === l))); vs.forEach(v => {{ v.poster = v.dataset.k + "-" + l + ".jpg"; v.src = v.dataset.k + "-" + l + ".mp4"; }}); }}
bs.forEach(b => b.addEventListener("click", () => {{ set(b.dataset.l); history.replaceState(null, "", (b.dataset.l === "en" ? "?l=en" : location.pathname) + location.hash); }}));
if (new URLSearchParams(location.search).get("l") === "en") set("en");
all.forEach(v => v.addEventListener("play", () => all.forEach(o => o !== v && o.pause())));
}})();
</script>
<script defer src="../core/nav.js"></script>
</body>
</html>
'''
os.makedirs(R + '/film', exist_ok=True); open(R + '/film/index.html', 'w', encoding='utf-8').write(page)
D = {k: [M[k]['name'][0], lines(k, 0)] for k in ORDER} | {k: [f['name'], craft_lines(f), 1] for k, f in C.items()}   # ۱ = فقط فارسی
js = '''/* ویدیوی کوتاه داخل متن، کنار همان قسمتی که روشنش می‌کند. Generated by build/films_page.py from build/films/places.json; do not edit by hand. */
(() => {
const src = document.currentScript && document.currentScript.src || ""; const ROOT = src.replace(/core\\/films\\.js.*$/, ""); if (!ROOT) return;
const PAGES = __P__, ENTRIES = __E__, F = __F__;
const path = location.href.split(/[?#]/)[0].slice(ROOT.length), isE = path.endsWith("entries.html"); if (!PAGES[path] && !isE) return;
const css = document.createElement("style"); css.textContent = `
.ds-see{display:grid;grid-template-columns:min(236px,42%) minmax(0,1fr);grid-template-rows:auto 1fr;column-gap:26px;margin:22px 0 30px;padding:0;border:0;background:none;box-shadow:none;text-align:start}
.ds-see video{grid-row:1/3;width:100%;aspect-ratio:9/16;border-radius:16px;background:#15121c;display:block;margin:0}
.ds-see p{margin:0;max-width:34em;line-height:1.95;color:var(--ink,#222)}.ds-see .a{font-size:1.14em;font-weight:600;padding-top:10px}.ds-see .b{align-self:end;padding-bottom:6px}
.ds-see .o{display:flex;flex-wrap:wrap;gap:0 18px;margin-top:8px;font-size:.85rem;font-weight:400}.ds-see button,.ds-see summary{font:inherit;min-height:40px;padding:0;border:0;background:none;color:var(--ink-3,#6b655b);cursor:pointer;text-decoration:underline;text-underline-offset:4px;line-height:40px;list-style:none}.ds-see summary::-webkit-details-marker{display:none}.ds-see details{margin:0;padding:0;border:0;background:none;color:var(--ink-2,#444);line-height:1.9}.ds-see details[open]{flex-basis:100%}
@media(max-width:620px){.ds-see{grid-template-columns:minmax(0,1fr);grid-template-rows:none;row-gap:12px}.ds-see video{grid-row:auto;order:1;width:min(270px,100%);margin:0 auto}.ds-see .a{padding:0}.ds-see .b{order:2;padding:0}}
@media print{.ds-see video,.ds-see .o{display:none}}`; document.head.appendChild(css);
const el = (t, p = {}, ...c) => { const e = Object.assign(document.createElement(t), p); e.append(...c); return e; };
function see(k, before, after) {
  const v = el("video", {controls: true, preload: "none"}), b = el("button", {type: "button"}); let l = "en"; v.setAttribute("playsinline", ""); v.setAttribute("aria-label", "ویدیو: " + F[k][0]);
  const flip = () => { l = l === "fa" ? "en" : "fa"; v.poster = ROOT + "film/" + k + "-" + l + ".jpg"; v.src = ROOT + "film/" + k + "-" + l + ".mp4"; b.textContent = l === "fa" ? "Watch in English" : "نسخهٔ فارسی"; b.lang = l === "fa" ? "en" : "fa"; }; flip(); b.addEventListener("click", flip);
  v.addEventListener("play", () => document.querySelectorAll(".ds-see video").forEach(o => o !== v && o.pause()));
  const w = el("div", {className: "ds-see", dir: "rtl", lang: "fa"}, el("p", {className: "a", textContent: before}), v, el("div", {className: "b"}, el("p", {textContent: after}), el("div", {className: "o"}, ...(F[k][2] ? [] : [b]), el("details", {}, el("summary", {textContent: "متن ویدیو"}), F[k][1])))); w.dataset.film = k; return w;
}
function entry() {
  const h = decodeURIComponent(location.hash.slice(1)).replace(/^\\w+:/, ""), e = ENTRIES[path + "#" + h], art = document.querySelector("#main article.detail"); if (!e || !art || art.querySelector(".ds-see") || !art.querySelector(".status")) return;
  (art.querySelector(".lead:not([role])") || art.querySelector("h1")).after(see(...e));
}
if (isE) { entry(); const m = document.getElementById("main"); if (m) new MutationObserver(entry).observe(m, {childList: true}); }
else for (const [k, pos, sel, a, b] of PAGES[path]) { const t = document.querySelector(sel); if (t) t[pos](see(k, a, b)); else console.warn("films.js: no place for", k, sel); }
})();
'''.replace('__P__', json.dumps(PL['pages'], ensure_ascii=False)).replace('__E__', json.dumps(PL['entries'], ensure_ascii=False)).replace('__F__', json.dumps(D, ensure_ascii=False))
open(R + '/core/films.js', 'w', encoding='utf-8').write(js); print('film/index.html', len(ORDER) + len(C), 'films; core/films.js', len(PL['pages']), 'pages,', len(PL['entries']), 'entries')
