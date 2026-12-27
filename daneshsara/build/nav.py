# -*- coding: utf-8 -*-
"""Site-wide «نقشه» panel + hover previews.
Writes core/preview.json (title + one-line summary for every page and every concept) and core/nav.js (one small script,
loaded on every page by crumbs.py).  python3 build/nav.py   — run after the pages exist, before crumbs.py."""
import os, json, glob, re, html
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..')
os.chdir(R)
cut = lambda t, n=170: t if len(t) <= n else t[:n - 2].rsplit(' ', 1)[0] + '…'
txt = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]*>', '', h))).strip()
WN = {'psy': 'روان‌شناسی', 'soc': 'جامعه', 'phil': 'فلسفه', 'tabar': 'تبار و ژنتیک', 'tarikh': 'تاریخ', 'iran': 'ایران'}
P = {}
for p in sorted(glob.glob('**/*.html', recursive=True)):
    if p.startswith('build/'): continue
    s = open(p, encoding='utf-8', errors='ignore').read()
    if 'http-equiv="refresh"' in s or 'name="robots" content="noindex"' in s: continue
    t = re.search(r'<title[^>]*>(.*?)</title>', s, re.S); d = re.search(r'<meta name="description" content="([^"]*)"', s)
    t = txt(t.group(1)).split(' | ')[0] if t else p
    P[p.replace(os.sep, '/')] = [t, cut(html.unescape(d.group(1))) if d else '']
C = {}
for p in glob.glob('data/*/concepts/*.json'):
    c = json.load(open(p, encoding='utf-8'))
    if not isinstance(c, dict) or 'id' not in c: continue
    w = c['id'].split(':')[0]
    C[c['id']] = [c['title']['fa'], cut((c.get('summary') or {}).get('fa') or ''), WN.get(w, w)]
for p in glob.glob('iran/*.json'):
    n = json.load(open(p, encoding='utf-8'))
    C[n['id']] = [n['question']['fa'], cut((n.get('finding') or {}).get('fa') or ''), 'ایران']
json.dump({'p': P, 'c': C}, open('core/preview.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

NAV = [   # پنج لایهٔ یکپارچهٔ دانش‌سرا: علم، علم برای ایران، مشکل‌ها، راه‌حل و ساخت، سیمرغ
 ['شروع', [['index.html', 'صفحهٔ اول'], ['atlas/master-map.html', 'نقشهٔ بزرگ علم و هستی (۶ قطعه)'], ['core/cinema.html', '🎬 سینمای دانش‌سرا (ویدیوهای کوتاه)'], ['core/map.html', 'نقشهٔ پنج لایه'], ['core/ask.html', 'بپرس از دانش‌سرا']]],
 ['۱ · علم', [['psy/', 'روان‌شناسی'], ['psy/collage-guilt.html', '🎬 ویدیو: حسِ گناهِ کاشته‌شده'], ['psy/relations.html', 'روابط، مرزها و سوگ'], ['psy/body-sleep.html', 'بدن، خواب و تاب‌آوری'], ['soc/', 'جامعه'], ['phil/', 'فلسفه'], ['phil/bioethics.html', 'زیست‌اخلاق و فرسودگی'], ['tabar/', 'تبار و ژنتیک'], ['tarikh/', 'تاریخ و ایران‌شناسی'], ['zaban/', 'زبان و نشانه'], ['soc/entries.html#myth-patterns', 'اسطوره‌ها'], ['miyan/', 'ارتباط رشته‌ها و نقشهٔ دانش'], ['core/library.html', 'کتابخانهٔ یکپارچه']]],
 ['۲ · علم دربارهٔ ایران', [['iran/', 'علم دربارهٔ ایران (به تفکیک رشته)'], ['iran/economy-banks.html', 'تورم، بانک‌ها و بازنشستگی'], ['iran/energy-grid.html', 'ناترازی برق و گاز'], ['iran/climate.html', 'آب، فرونشست و اقلیم ایران'], ['iran/tools/guess.html', 'اول حدس بزن: ایران در عدد'], ['iran/tools/check.html', 'راستی‌آزمای ادعا'], ['core/seen.html', 'دیده‌ها در شبکه‌ها']]],
 ['۳ · مشکل‌های امروز', [['iran/problems.html', 'آسیب‌ها به تفکیک رشته‌های علمی'], ['miyan/roots.html', 'ریشه‌یابی آسیب‌ها'], ['simorgh/par/problems.html', '۲۴ مشکل اصلی'], ['naghshe.html', 'نقشهٔ پیوند آسیب‌ها']]],
 ['۴ · راه‌حل و ساخت', [['sakht/constitution.html', 'کارگاه قانون اساسی (۱۴ اصل)'], ['sakht/transitional-justice.html', 'عدالت انتقالی و تضمین کارمندان'], ['sakht/licensing.html', 'سامانهٔ ملی گواهینامه و صلاحیت (۷ مرحله)'], ['sakht/fields.html', 'راه‌حل و ساخت فردا (به تفکیک رشته)'], ['sakht/day.html', 'نقشهٔ روزِ بعد'], ['sakht/work.html', 'صندلی‌های تخصصی']]],
 ['۵ · سیمرغ (۵ پرسش)', [['simorgh/', 'خانهٔ سیمرغ'], ['simorgh/par/evolution.html', '۱ · چه گذشت؟'], ['simorgh/sim.html', '۲ · چرا قفل است؟'], ['simorgh/transitions.html', '۳ · از کدام راه؟'], ['simorgh/par/gam.html', '۴ · سهم من'], ['simorgh/par/data.html', '۵ · از کجا معلوم؟']]],
 ['همیاری مردم', [['core/hamyari.html', 'درگاه همیاری و کمک عملی'], ['core/city-watch.html', '📍 دیده‌بان مکانِ ایران (نقشهٔ مشکلات محله)'], ['core/sofreh.html', 'سفرهٔ محله (الگوی Too Good To Go)'], ['core/literacy.html', 'سواد مالی، هوش مصنوعی و سپر دیجیتال'], ['psy/topics/crisis.html', 'کمک فوری در بحران (۱۱۵/۱۲۳)'], ['core/hamyari.html#intake', 'یادداشت مشکل و نیاز مردم ایران']]],
 ['آزمایشگاه‌ها', [['soc/tools/games.html', 'آزمایشگاه بازی'], ['soc/tools/compass.html', 'قطب‌نمای سیاسی'], ['phil/tools/thinking-lab.html', 'آزمایشگاه اندیشه'], ['psy/tools/', 'ابزارهای روان'], ['atlas/tools/', 'ابزارهای میان‌رشته‌ای']]],
 ['منابع و راهنما', [['core/library.html#sources', 'منابع و کتابخانه'], ['core/people.html', 'چهره‌ها'], ['core/insights.html', 'دانش‌سرا در عدد'], ['core/map.html', 'نقشهٔ کامل سایت']]],
 ['قطعات همسایهٔ نقشهٔ علم', [['../earth-through-time/', '۱ · زمین در گذر زمان'], ['../earth-through-time/tabar/', '۲ · اطلس تبار انسان (زاگرس)'], ['../iran-myth-atlas/', '۳ · اطلس قصه‌های کهن جهان'], ['../ganjoor-no/', '۳ · گنجور نو (شعر و خوانش)']]],
]
# هر چه در این نسخه نیست (لایه‌های گاوصندوق) از نقشه برداشته می‌شود؛ بقیه باید واقعاً باشند.
def _here(u):
    u = u.split('#')[0]
    f = u + 'index.html' if u.endswith('/') else u
    # a public redirect stub to the vault (meta refresh to vault.html#…) does not count as present
    head = open(f, encoding='utf-8').read(2000) if os.path.exists(f) else ''
    return os.path.exists(f) and 'vault.html#' not in head and 'name="robots" content="noindex"' not in head
NAV = [[g, [it for it in items if _here(it[0])]] for g, items in NAV]
NAV = [[g, items] for g, items in NAV if items]
assert NAV, 'nav: هیچ صفحه‌ای پیدا نشد'

JS = r'''/* دانش‌سرا — نقشهٔ همیشه‌دردسترس و پیش‌نمایش پیوندها. Generated by build/nav.py; do not edit by hand. */
(() => {
const src = (document.currentScript && document.currentScript.src) || "";
const ROOT = src.replace(/core\/nav\.js.*$/, "");
if (!ROOT) return;
const NAV = __NAV__;
const rel = u => { try { const x = new URL(u, location.href); if (!x.href.startsWith(ROOT)) return null; let p = x.pathname.slice(new URL(ROOT).pathname.length); if (p === "" || p.endsWith("/")) p += "index.html"; return [decodeURIComponent(p), decodeURIComponent(x.hash.slice(1))]; } catch (e) { return null; } };
const here = rel(location.href);
const css = document.createElement("style");
css.textContent = `
.ds-mapb{font:inherit;font-size:.8rem;min-height:36px;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;justify-content:center;gap:4px;flex:none}
.ds-mapb:hover,.ds-mapb[aria-expanded=true]{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
.ds-mapb.float{position:fixed;inset-block-end:14px;inset-inline-start:14px;z-index:60;padding:7px 16px;box-shadow:0 4px 14px rgba(0,0,0,.18)}
@media (max-width:720px){.ds-crumbs .ds-mapb{padding:4px 10px;min-width:38px}.ds-crumbs .ds-mapb .ds-lbl{display:none}}
#ds-map{position:fixed;inset:0;z-index:70;background:color-mix(in srgb,var(--ink,#000) 35%,transparent);display:grid;align-items:start;justify-items:center;padding:max(10px,env(safe-area-inset-top,0px)) 10px 10px;overflow:auto}
#ds-map[hidden]{display:none}
#ds-map .in{width:min(100%,980px);background:var(--paper,#faf8f3);color:var(--ink,#222);border:1px solid var(--line-strong,#cfc9bc);border-radius:16px;padding:16px 18px 18px;box-shadow:0 12px 40px rgba(0,0,0,.3);direction:rtl;font-size:.92rem;line-height:1.8}
#ds-map .top{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:8px}
#ds-map .top b{font-size:1.05rem}#ds-map .top a{color:var(--primary,#0a6b60);font-size:.85rem}
#ds-map .x{font:inherit;min-height:36px;border:1px solid var(--line-strong,#cfc9bc);background:none;color:inherit;border-radius:999px;padding:4px 14px;cursor:pointer}
#ds-map .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:14px}
#ds-map h3{margin:0 0 4px;font-size:.82rem;color:var(--ink-3,#6b655b);font-weight:600;border-bottom:1px solid var(--line,#e5e1d8);padding-bottom:3px}
#ds-map ul{list-style:none;margin:0;padding:0;display:grid;gap:2px}
#ds-map li a{display:flex;align-items:center;min-height:36px;padding:4px 9px;border-radius:8px;color:inherit;text-decoration:none}
#ds-map li a:hover{background:var(--surface-subtle,#f1ede6)}
#ds-map li a.on{background:var(--primary,#0a6b60);color:var(--paper,#fff);font-weight:600}
#ds-map .w{font-size:.8rem;color:var(--ink-3,#6b655b);margin:10px 0 0}
.ds-pv{position:fixed;z-index:80;width:min(340px,calc(100vw - 24px));background:var(--surface,#fff);color:var(--ink,#222);border:1px solid var(--line-strong,#cfc9bc);border-radius:12px;padding:11px 14px 10px;box-shadow:0 8px 28px rgba(0,0,0,.22);direction:rtl;font-size:.86rem;line-height:1.8;pointer-events:none;opacity:0;transition:opacity .12s}
.ds-pv.on{opacity:1}
.ds-pv i{font-style:normal;font-size:.72rem;font-weight:650;color:var(--paper,#fff);background:var(--primary,#0a6b60);border-radius:999px;padding:0 9px}
.ds-pv b{display:block;margin:4px 0 2px;font-size:.95rem;line-height:1.6}
.ds-pv p{margin:0;color:var(--ink-2,#5c574c)}
.ds-pv small{display:block;margin-top:5px;color:var(--ink-3,#6b655b);font-size:.72rem}
@media (prefers-reduced-motion:reduce){.ds-pv{transition:none}}`;
document.head.appendChild(css);

/* ---- نقشه ---- */
const btn = document.createElement("button"); btn.type = "button"; btn.className = "ds-mapb"; btn.innerHTML = '☰<span class="ds-lbl"> نقشه</span>'; btn.setAttribute("aria-label", "نقشهٔ دانش‌سرا"); btn.setAttribute("aria-expanded", "false"); btn.setAttribute("aria-controls", "ds-map");
const bar = document.querySelector(".ds-crumbs") || document.getElementById("ds-home-actions");
if (bar) bar.appendChild(btn); else { btn.classList.add("float"); document.body.appendChild(btn); }
let map = null;
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function build() {
  map = document.createElement("div"); map.id = "ds-map"; map.hidden = true; map.setAttribute("role", "dialog"); map.setAttribute("aria-label", "نقشهٔ دانش‌سرا");
  const cur = here ? here[0] : "";
  const dir = cur.replace(/[^/]*$/, "");
  map.innerHTML = `<div class="in"><div class="top"><b>نقشهٔ دانش‌سرا</b><span><a href="${ROOT}index.html" data-nopv>صفحهٔ اول</a> &nbsp; <button type="button" class="x">بستن</button></span></div><div class="g">` +
    NAV.map(([h, items]) => `<div><h3>${esc(h)}</h3><ul>` + items.map(([u, t]) => { const p = u.endsWith("/") ? u + "index.html" : u; const on = p === cur || (u.endsWith("/") && dir === u && !items.some(([v]) => (v.endsWith("/") ? v + "index.html" : v) === cur)); return `<li><a href="${ROOT}${u}"${on ? ' class="on" aria-current="page"' : ""}>${esc(t)}</a></li>`; }).join("") + "</ul></div>").join("") +
    `</div><p class="w">پنج لایهٔ پیوسته از علم تا سیمرغ: ۱ علم، ۲ علم برای ایران، ۳ مشکل‌ها، ۴ راه‌حل و ساخت، ۵ سیمرغ و مافیا. جای فعلی شما پررنگ است.</p></div>`;
  document.body.appendChild(map);
  map.addEventListener("click", e => { if (e.target === map || e.target.closest(".x")) toggle(false); });
}
function toggle(v) { if (!map) build(); const open = v == null ? map.hidden : v; map.hidden = !open; btn.setAttribute("aria-expanded", String(open)); if (open) { hide(); (map.querySelector("a.on") || map.querySelector(".x")).focus({preventScroll: true}); } else btn.focus({preventScroll: true}); }
btn.addEventListener("click", () => toggle());

/* ---- پیش‌نمایش ---- */
let PV = null, loading = null, card = null, timer = 0, cur = null;
const load = () => loading || (loading = fetch(ROOT + "core/preview.json").then(r => r.ok ? r.json() : null).then(j => (PV = j)).catch(() => null));
const WIKI = /^(soc|phil|tabar|tarikh|iran|simorgh)\/(?:index\.html|entries\.html)$/;
function lookup(a) {
  if (!PV) return null;
  const r = rel(a.href); if (!r) return null;
  const [p, h] = r;
  if (here && p === here[0] && (!h || !/entries\.html$|graph\.html$/.test(p))) return null;
  let m = p.match(WIKI);
  if (m && h && PV.c[m[1] + ":" + h]) return PV.c[m[1] + ":" + h];
  if (/^psy\/(?:tools\/)?graph\.html$/.test(p) && h && PV.c["psy:" + h]) return PV.c["psy:" + h];
  const pg = PV.p[p]; return pg ? [pg[0], pg[1], "صفحه"] : null;
}
function hide() { clearTimeout(timer); cur = null; if (card) card.classList.remove("on"); }
function show(a) {
  const d = lookup(a); if (!d || cur !== a) return;
  if (!card) { card = document.createElement("div"); card.className = "ds-pv"; card.setAttribute("role", "tooltip"); document.body.appendChild(card); }
  card.innerHTML = `<i>${esc(d[2] || "صفحه")}</i><b>${esc(d[0])}</b>${d[1] ? `<p>${esc(d[1])}</p>` : ""}<small>برای باز کردن کلیک کنید</small>`;
  const r = a.getBoundingClientRect(), w = card.offsetWidth, h = card.offsetHeight;
  let x = Math.min(Math.max(8, r.left + r.width / 2 - w / 2), innerWidth - w - 8);
  let y = r.bottom + 8; if (y + h > innerHeight - 8) y = Math.max(8, r.top - h - 8);
  card.style.left = x + "px"; card.style.top = y + "px"; card.classList.add("on");
}
function arm(a) { if (!a || a.hasAttribute("data-nopv") || a.closest(".ds-pv")) return; const hr = a.getAttribute("href") || ""; if (!hr || hr[0] === "#" || /^(mailto|tel|javascript):/.test(hr)) return; cur = a; clearTimeout(timer); timer = setTimeout(() => load().then(() => show(a)), 320); }
if (matchMedia("(hover:hover)").matches) {
  document.addEventListener("mouseover", e => { const a = e.target.closest && e.target.closest("a[href]"); if (a) { if (a !== cur) arm(a); } else if (cur) hide(); });
  document.addEventListener("focusin", e => { const a = e.target.closest && e.target.closest("a[href]"); if (a && a.matches(":focus-visible")) arm(a); });
  document.addEventListener("focusout", hide);
  addEventListener("scroll", hide, {passive: true}); document.addEventListener("mousedown", hide);
}
document.addEventListener("keydown", e => { if (e.key === "Escape") { hide(); if (map && !map.hidden) toggle(false); } });
})();
'''
GUARD = '\n(()=>{const c=document.querySelector(\'script[src$="core/nav.js"]\')||document.currentScript;if(!c)return;const s=document.createElement("script");s.src=new URL("guard.js",c.src).href;s.defer=true;document.head.appendChild(s)})();\n'
# افزونه‌ها: plus.js (جست‌وجوی سراسری، نوار پیشرفت، لایه‌بندی مدخل‌ها)، qa.js، و guide.js فقط در صفحه‌هایی که #exp دارند
EXTRAS = ''.join('\n(()=>{const c=document.querySelector(\'script[src$="core/nav.js"]\')||document.currentScript;if(!c)return;' + cond + 'const s=document.createElement("script");s.src=new URL("' + f + ('?v=2' if f == 'story-kit.js' else '') + '",c.src).href;s.defer=true;document.head.appendChild(s)})();\n'
                 for f, cond in [('plus.js', ''), ('qa.js', ''), ('ux.js', ''), ('films.js', ''), ('story-kit.js', ''), ('lib-shelf.js', 'if(!document.querySelector("[data-ds-shelf]"))return;'), ('guide.js', 'if(!document.getElementById("exp"))return;')] if os.path.exists('core/' + f))
open('core/nav.js', 'w', encoding='utf-8').write(JS.replace('__NAV__', json.dumps(NAV, ensure_ascii=False)) + GUARD + EXTRAS)
print(f'core/preview.json: {len(P)} pages, {len(C)} concepts, {os.path.getsize("core/preview.json") // 1024} KB; core/nav.js {os.path.getsize("core/nav.js") // 1024} KB')
