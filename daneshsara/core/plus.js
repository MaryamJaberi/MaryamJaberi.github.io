/* دانش‌سرا — لایهٔ تجربهٔ کاربری: «کجا هستم»، جست‌وجوی سراسری، مرتب‌کردن فهرست‌های بلند، لایه‌بندی مدخل‌ها.
   بارگذاری از nav.js. هیچ درخواستی به بیرون از سایت نمی‌فرستد. */
(() => {
"use strict";
if (window.__DS_PLUS) return; window.__DS_PLUS = 1;
const SELF = document.currentScript;
const ROOT = (SELF && SELF.src || "").replace(/core\/plus\.js.*$/, "");
if (!ROOT) return;
const PATH = (() => { try { return decodeURIComponent(location.pathname.slice(new URL(ROOT).pathname.length)) || "index.html"; } catch (e) { return ""; } })();
const fa = n => Number(n).toLocaleString("fa-IR");
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const norm = s => String(s || "").toLowerCase().replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/[ۀة]/g, "ه").replace(/[أإآ]/g, "ا").replace(/ؤ/g, "و")
  .replace(/[ً-ٰٟٔ]/g, "").replace(/[‌‍­]/g, " ").replace(/\s+/g, " ").trim();

/* ---------- ثبت لایهٔ ضدِ قطعی اینترنت (Service Worker / PWA) ---------- */
(() => {
  try {
    if ("serviceWorker" in navigator && /^https?:$/.test(location.protocol)) {
      navigator.serviceWorker.register(ROOT + "sw.js", { scope: ROOT }).catch(() => {});
    }
  } catch (_) {}
  const syncNet = () => {
    let badge = document.getElementById("ds-offline-pill");
    if (navigator.onLine === false) {
      if (!badge) {
        const bar = document.querySelector(".ds-crumbs") || document.getElementById("ds-home-actions");
        if (bar) {
          badge = document.createElement("span");
          badge.id = "ds-offline-pill";
          badge.style.cssText = "font-size:.72rem;font-weight:700;padding:2px 9px;border-radius:999px;background:#B45309;color:#fff;white-space:nowrap;flex:none";
          badge.textContent = "آفلاین · نسخهٔ ذخیره‌شده";
          bar.appendChild(badge);
        }
      }
    } else if (badge) { badge.remove(); }
  };
  addEventListener("offline", syncNet);
  addEventListener("online", syncNet);
  if (document.readyState !== "loading") syncNet(); else document.addEventListener("DOMContentLoaded", syncNet);
})();

/* ---------- تم‌های فراگیرِ برگرفته از بازی «دور» (روشنایی + ۸ تم شناختی/دیدرنگی + متن بزرگ‌تر) ---------- */
const DS_THEMES = [
  { id:"default",       grp:"cognitive", name:"استاندارد دانش‌سرا",               desc:"کاغذ گرم ایرانی و سبز فیروزه‌ای با کنتراست استاندارد.",         swL:["#F7F4EF","#0A6B60","#A8481A","#2A6F7A","#5B4B8A"], swD:["#141210","#4FB3A6","#E08A5E","#6FB0BB","#A08FD0"] },
  { id:"dyslexia",      grp:"cognitive", name:"دوستدار دیسلکسیا (خوانایی بالا)", desc:"کرم ملایم بدون خیرگی، فاصلهٔ بیشتر کلمات و خطوط و حذف فونت کج.", swL:["#FAF4E4","#1D7A68","#1E4A8C","#B84233","#E0A526"], swD:["#1A1916","#4FC4AE","#7BA7F0","#E06B5A","#E5B44C"] },
  { id:"adhd",          grp:"cognitive", name:"تمرکز بالا (ADHD)",               desc:"پالت آرام بدون شلوغی، حذف کامل انیمیشن‌ها و کادر فوکوس واضح.",   swL:["#F4F6F8","#2C5AA0","#2E7D6B","#B84A39","#D99B26"], swD:["#12161E","#6B9BF2","#4CAF96","#D96B5B","#D9A74A"] },
  { id:"autism",        grp:"cognitive", name:"آرام و کم‌محرک (اوتیسم)",         desc:"رنگ‌های پاستلی بسیار ملایم و حذف کامل چشمک‌زدن و حرکت اضافه.",   swL:["#F3F5F2","#4A6B82","#528078","#A8645B","#C8AE6B"], swD:["#161A1D","#7FA1B8","#78ABA1","#C98A82","#C9B179"] },
  { id:"protanopia",    grp:"vision",    name:"پروتانوپیا (کوررنگی قرمز–سبز)",  desc:"پالت علمی آبی، فیروزه‌ای، طلایی و ارغوانی (Okabe–Ito).",         swL:["#F2F5FA","#0072B2","#007A99","#882255","#E69F00"], swD:["#0E1424","#56B4E9","#7CC8F8","#CC79A7","#F0B429"] },
  { id:"deuteranopia",  grp:"vision",    name:"دوتروانوپیا (کوررنگی سبز–قرمز)", desc:"تفکیک روشن با آبی لاجوردی، طلایی و آلبالویی تیره.",              swL:["#F3F5FA","#005AB5","#1A85FF","#882255","#DC8B00"], swD:["#0F1422","#5FA8FF","#64B5F6","#D66BA0","#F2B035"] },
  { id:"tritanopia",    grp:"vision",    name:"تریتانوپیا (کوررنگی آبی–زرد)",   desc:"حذف تداخل آبی و زرد با زرشکی، سبزآبی تیره و مرجانی.",            swL:["#F7F4F5","#00796B","#C81D4E","#D84315","#37474F"], swD:["#191216","#26A69A","#FF5C8D","#FF7043","#90A4AE"] },
  { id:"achromatopsia", grp:"vision",    name:"آکروماتوپسیا (تک‌رنگ کنتراست AAA)",desc:"سیاه‌وسفید با کنتراست حداکثری، کادرهای ضخیم و زیرخط پیوندها.",  swL:["#F2F2F2","#000000","#333333","#777777","#FFFFFF"], swD:["#000000","#FFFFFF","#CCCCCC","#666666","#121212"] }
];
const THEME_IDS = new Set(DS_THEMES.map(t => t.id));

function loadThemePrefs() {
  try {
    const raw = localStorage.getItem("ds_theme_prefs");
    if (raw) {
      const p = JSON.parse(raw);
      return {
        mode: (p.mode === "light" || p.mode === "dark" || p.mode === "system") ? p.mode : "system",
        a11y: THEME_IDS.has(p.a11y) ? p.a11y : "default",
        large: !!p.large
      };
    }
    /* همگام‌سازی هوشمند با تنظیم قبلی کاربر در بازی دور (اگر روی همین دامنه انتخاب کرده باشد) یا ds-theme */
    const dour = localStorage.getItem("dour_theme_prefs");
    if (dour) {
      const d = JSON.parse(dour);
      return {
        mode: (d.mode === "light" || d.mode === "dark" || d.mode === "system") ? d.mode : "system",
        a11y: THEME_IDS.has(d.a11yTheme) ? d.a11yTheme : "default",
        large: !!d.largeText
      };
    }
    const legacy = localStorage.getItem("ds-theme");
    return { mode: (legacy === "dark" || legacy === "light") ? legacy : "system", a11y: "default", large: false };
  } catch (_) { return { mode: "system", a11y: "default", large: false }; }
}

function applyThemePrefs(p) {
  const root = document.documentElement;
  const sysDark = !!(window.matchMedia && matchMedia("(prefers-color-scheme:dark)").matches);
  const resolved = p.mode === "system" ? (sysDark ? "dark" : "light") : p.mode;
  root.setAttribute("data-theme", resolved);
  root.setAttribute("data-theme-mode", p.mode);
  if (p.a11y && p.a11y !== "default") root.setAttribute("data-a11y-theme", p.a11y);
  else root.removeAttribute("data-a11y-theme");
  if (p.large) root.setAttribute("data-large-text", "true");
  else root.removeAttribute("data-large-text");
  try {
    localStorage.setItem("ds_theme_prefs", JSON.stringify(p));
    localStorage.setItem("ds-theme", resolved);
  } catch (_) {}
  return resolved;
}

let themePrefs = loadThemePrefs();
applyThemePrefs(themePrefs);
if (window.matchMedia) {
  try { matchMedia("(prefers-color-scheme:dark)").addEventListener("change", () => { if (themePrefs.mode === "system") applyThemePrefs(themePrefs); }); } catch (_) {}
}

/* ---------- لایه‌ها و جنسِ صفحه ---------- */
const LAYERS = [   /* پنج لایهٔ واحد دانش‌سرا + جنس شفاف برای هر صفحه */
  [/library|collection\.html|archive\.html/, "کتابخانه", "قفسه و منابع", "#6B4A2F"],
  [/\/tools\//, "ابزار تعاملی", "آزمایشگاه و کاوش", "#1F5E78"],
  [/^sakht\/constitution\.html/, "کارگاه", "قانون اساسی به زبان ساده", "#0A6B60"],
  [/^iran\/problems\.html/, "۳", "مشکل‌های امروز", "#2A6F7A"],
  [/^miyan\/roots\.html/, "۳", "ریشه‌یابی آسیب‌ها", "#2A6F7A"],
  [/^miyan\//, "۱", "ارتباط رشته‌ها", "#0A6B60"],
  [/^(psy|soc|phil|tabar|tarikh|zaban)\/entries\.html/, "مدخل علمی", "دائرةالمعارف مستند", "#0A6B60"],
  [/^(psy|soc|phil|tabar|tarikh|zaban)\//, "۱", "ویکی علم", "#0A6B60"],
  [/^atlas\//, "اطلس", "نقشهٔ دانش", "#0A6B60"],
  [/^iran\//, "۲", "علم دربارهٔ ایران", "#A8481A"],
  [/^naghshe\.html/, "۳", "مشکل‌های امروز", "#2A6F7A"],
  [/^sakht\//, "۴", "راه‌حل و ساخت فردا", "#2F6B4F"],
  [/^simorgh\//, "۵", "سیمرغ و مافیا", "#5B4B8A"],
  [/^core\/cinema\.html/, "سینما", "ویدیوهای کوتاه دانش‌سرا", "#B4532A"],
  [/^core\/city-watch\.html/, "همیاری", "دیده‌بان مکانِ ایران", "#0A6B60"],
  [/^core\/sofreh\.html/, "همیاری", "سفرهٔ محله", "#2F6B4F"],
  [/^core\/hamyari\.html/, "همیاری", "کمک عملی به مردم", "#2F6B4F"],
  [/^core\/(contribute|need)\.html/, "۵", "شروعِ جمعی", "#5B4B8A"],
  [/^wellbeing\//, "محصول", "سنجش سلامت سازمان", "#0A6B60"],
  [/^(core\/|vault)/, "هسته", "راهنما و فهرست", "#5C574F"]
];
const layer = LAYERS.find(l => l[0].test(PATH));

const css = document.createElement("style");
css.textContent = `
.ds-layer{display:inline-flex;align-items:center;gap:5px;font-size:.72rem;font-weight:700;border-radius:999px;padding:2px 9px;color:#fff;white-space:nowrap;flex:none}
.ds-here{font:inherit;font-size:.78rem;min-height:36px;color:var(--ink-2,#5c574c);border:1px dashed var(--line-strong,#cfc9bc);border-radius:999px;padding:4px 10px;cursor:pointer;background:var(--surface,#fff);max-width:26vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;display:inline-flex;align-items:center;gap:4px;flex:none}
.ds-here[hidden]{display:none}
.ds-sb,.ds-thb{font:inherit;font-size:.8rem;min-height:36px;padding:4px 11px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;justify-content:center;gap:4px;flex:none}
.ds-sb:hover,.ds-thb:hover,.ds-here:hover{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
.ds-thb{min-width:36px;padding:4px 9px}
.ds-sb kbd{font:600 .65rem ui-monospace,monospace;border:1px solid var(--line-strong,#cfc9bc);border-radius:4px;padding:0 4px;margin-inline-start:4px;opacity:.7}
@media (max-width:720px){
  .ds-layer{display:none}
  .ds-crumbs .ds-sb{padding:0;width:36px;min-width:36px;height:36px;font-size:1.05rem;line-height:1}
  .ds-crumbs .ds-sb .ds-lbl,.ds-crumbs .ds-sb kbd{display:none}
  .ds-crumbs .ds-here{padding:0;width:36px;min-width:36px;max-width:36px;height:36px;justify-content:center}
  .ds-crumbs .ds-here .ds-hlbl{display:none}
}
.ds-prog{position:fixed;top:0;inset-inline:0;height:3px;z-index:90;pointer-events:none}
.ds-prog i{display:block;height:100%;width:0;background:var(--primary,#0a6b60);transition:width .1s}
.ds-crumbs{position:sticky;top:0;z-index:50}
#ds-toc{position:fixed;z-index:75;inset-block-start:48px;inset-inline-end:12px;width:min(320px,calc(100vw - 24px));max-height:70vh;overflow:auto;background:var(--surface,#fff);border:1px solid var(--line-strong,#cfc9bc);border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.2);padding:8px;direction:rtl;font-size:.86rem;line-height:1.7}
#ds-toc[hidden]{display:none}
#ds-toc a{display:block;padding:3px 10px;border-radius:8px;color:var(--ink,#222);text-decoration:none}
#ds-toc a.h3{padding-inline-start:24px;font-size:.8rem;color:var(--ink-2,#5c574c)}
#ds-toc a:hover{background:var(--surface-subtle,#f1ede6)}
#ds-toc a.on{background:var(--primary,#0a6b60);color:#fff}
#ds-search{position:fixed;inset:0;z-index:95;background:color-mix(in srgb,var(--ink,#000) 40%,transparent);display:grid;justify-items:center;align-items:start;padding:8vh 10px 10px}
#ds-search[hidden]{display:none}
#ds-search .in{width:min(100%,720px);background:var(--paper,#faf8f3);border:1px solid var(--line-strong,#cfc9bc);border-radius:16px;box-shadow:0 14px 44px rgba(0,0,0,.3);direction:rtl;overflow:hidden}
#ds-search .sbar{display:flex;align-items:center;border-bottom:1px solid var(--line,#e5e1d8);background:var(--surface,#fff)}
#ds-search input{flex:1;min-width:0;box-sizing:border-box;font:inherit;font-size:1.05rem;padding:14px 18px;border:0;background:transparent;color:var(--ink,#222);outline:none}
#ds-search .x{font:inherit;font-size:1rem;border:1px solid var(--line-strong,#cfc9bc);background:transparent;color:var(--ink-2,#5c574c);border-radius:999px;padding:3px 11px;margin-inline-end:12px;cursor:pointer;white-space:nowrap}
#ds-search .x:hover{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
#ds-search .chips{display:flex;flex-wrap:wrap;gap:6px;padding:8px 14px;border-bottom:1px solid var(--line,#e5e1d8)}
#ds-search .chips button{font:inherit;font-size:.78rem;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);border-radius:999px;padding:0 10px;cursor:pointer}
#ds-search .chips button[aria-pressed=true]{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:#fff}
#ds-search ol{list-style:none;margin:0;padding:6px;max-height:58vh;overflow:auto}
#ds-search li a{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;padding:7px 10px;border-radius:10px;color:var(--ink,#222);text-decoration:none;font-size:.92rem;line-height:1.6}
#ds-search li a .w{grid-row:span 2;align-self:center;font-size:.7rem;font-weight:700;color:#fff;border-radius:6px;padding:1px 7px;min-width:3.2em;text-align:center}
#ds-search li a small{color:var(--ink-3,#8a8578);font-size:.76rem}
#ds-search li a.sel,#ds-search li a:hover{background:var(--surface-subtle,#f1ede6)}
#ds-search .ft{font-size:.75rem;color:var(--ink-3,#8a8578);padding:6px 14px;border-top:1px solid var(--line,#e5e1d8)}
#ds-theme-dlg{position:fixed;inset:0;z-index:96;background:color-mix(in srgb,var(--ink,#000) 45%,transparent);display:grid;place-items:center;padding:12px;overflow:auto}
#ds-theme-dlg[hidden]{display:none}
#ds-theme-dlg .in{width:min(100%,680px);max-height:90vh;overflow:auto;background:var(--paper,#faf8f3);color:var(--ink,#1c1915);border:1px solid var(--line-strong,#cfc9bc);border-radius:18px;padding:18px 20px;box-shadow:0 16px 46px rgba(0,0,0,.32);direction:rtl;display:grid;gap:14px}
#ds-theme-dlg .top{display:flex;justify-content:space-between;align-items:center;gap:10px}
#ds-theme-dlg .top b{font-size:1.08rem}
#ds-theme-dlg .x{font:inherit;min-height:36px;padding:4px 14px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer}
#ds-theme-dlg .seg{display:flex;flex-wrap:wrap;gap:6px}
#ds-theme-dlg .seg button{flex:1 1 110px;font:inherit;font-size:.84rem;font-weight:700;min-height:38px;padding:6px 12px;border-radius:10px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer}
#ds-theme-dlg .seg button[aria-pressed=true]{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:var(--paper,#fff)}
#ds-theme-dlg .grp-h{font-size:.8rem;font-weight:800;color:var(--ink-3,#6b655b);margin:2px 0 6px}
#ds-theme-dlg .tgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:8px}
#ds-theme-dlg .tcard{text-align:right;font:inherit;padding:11px 13px;border-radius:13px;border:1.5px solid var(--line,#e5e1d8);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer;display:grid;gap:5px;align-content:start}
#ds-theme-dlg .tcard:hover{border-color:var(--primary,#0a6b60)}
#ds-theme-dlg .tcard[aria-pressed=true]{border-color:var(--primary,#0a6b60);box-shadow:0 0 0 2px color-mix(in srgb,var(--primary,#0a6b60) 28%,transparent)}
#ds-theme-dlg .tcard b{font-size:.88rem;line-height:1.45}
#ds-theme-dlg .tcard small{font-size:.76rem;line-height:1.65;color:var(--ink-2,#5c574f)}
#ds-theme-dlg .sws{display:flex;gap:5px;margin-top:2px}
#ds-theme-dlg .sws i{width:15px;height:15px;border-radius:50%;border:1px solid rgba(0,0,0,.18);display:inline-block}
#ds-theme-dlg .lg-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 13px;border-radius:12px;border:1px solid var(--line,#e5e1d8);background:var(--surface,#fff);font-size:.85rem}
#ds-theme-dlg .lg-row button{font:inherit;font-size:.8rem;font-weight:700;min-height:34px;padding:4px 13px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--paper,#f7f4ef);color:var(--ink,#1c1915);cursor:pointer}
#ds-theme-dlg .lg-row button[aria-pressed=true]{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:var(--paper,#fff)}
.ds-tidy{position:relative}
.ds-tidy.fold{max-height:300px;overflow:hidden}
.ds-tidy.fold::after{content:"";position:absolute;inset-inline:0;bottom:0;height:70px;background:linear-gradient(transparent,var(--paper,var(--bg,#faf8f3)));pointer-events:none}
.ds-tbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:6px 0 8px;font-size:.82rem;color:var(--ink-3,#8a8578)}
.ds-tbar input{font:inherit;font-size:.85rem;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);min-width:min(260px,70vw)}
.ds-tbar button{font:inherit;font-size:.8rem;padding:2px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--primary,#0a6b60);cursor:pointer}
.ds-tbar .let{display:flex;flex-wrap:wrap;gap:2px}
.ds-tbar .let a{font-size:.75rem;padding:0 6px;border-radius:5px;text-decoration:none;color:var(--ink-2,#5c574c);border:1px solid var(--line,#e5e1d8)}
.ds-hide{display:none!important}
.ds-glance{display:grid;gap:8px;background:var(--surface-subtle,#f1ede6);border-radius:12px;padding:12px 14px;margin:12px 0;font-size:.86rem}
.ds-glance .row{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center}
.ds-glance .row b{font-size:1.1rem}
.ds-gbar{display:flex;height:12px;border-radius:6px;overflow:hidden;background:var(--line,#e5e1d8)}
.ds-gbar i{display:block;height:100%}
.ds-gleg{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:.76rem;color:var(--ink-2,#5c574c)}
.ds-gleg span::before{content:"";display:inline-block;width:9px;height:9px;border-radius:2px;margin-inline-end:4px;background:var(--c)}
.ds-gtools{display:flex;flex-wrap:wrap;gap:6px}
.ds-gtools button,.ds-gtools a{font:inherit;font-size:.8rem;padding:2px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.ds-gtools a.story{border-color:#B4532A;color:#B4532A;font-weight:700}
.ds-gtools button[aria-pressed=true]{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:#fff}
.ds-pl{display:none;font-weight:700}
.ds-compact ol.pts>li{cursor:pointer}
.ds-compact ol.pts>li .ds-pl{display:inline}
.ds-compact ol.pts>li .ds-pb,.ds-compact ol.pts>li>.ref{display:none}
.ds-compact ol.pts>li.open .ds-pl{display:none}
.ds-compact ol.pts>li.open .ds-pb{display:inline}.ds-compact ol.pts>li.open>.ref{display:flex}
.ds-compact ol.pts>li .ds-pl::after{content:" ＋";color:var(--ink-3,#8a8578);font-weight:400}
.ds-dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-inline-end:6px;vertical-align:1px}
@media print{.ds-prog,#ds-toc,#ds-search,.ds-sb,.ds-here{display:none!important}}
`;
document.head.appendChild(css);

const TIERC = {t1:"#2F6B4F", t2:"#0A6B60", t3:"#B45309", t4:"#9F1239", t0:"#8A847A"};
const TIERN = {t1:"فراتحلیل یا تکرار", t2:"مقاله یا آمار رسمی", t3:"کتاب یا سخنرانی", t4:"سرنخ", t0:"بی‌منبع"};
const WIKIC = {psy:"#0A6B60", soc:"#2A6F7A", phil:"#5B4B8A", tabar:"#C45C26", tarikh:"#8A6D2E", zaban:"#5B4B8A", miyan:"#9F1239", iran:"#B45309", simorgh:"#5B4B8A", sakht:"#2F6B4F", core:"#5C574F", atlas:"#1C39BB", page:"#8A847A"};
const WIKIN = {psy:"روان", soc:"جامعه", phil:"فلسفه", tabar:"تبار", tarikh:"تاریخ", zaban:"زبان", miyan:"پیوند", iran:"ایران", simorgh:"سیمرغ", sakht:"ساخت", core:"چهره", atlas:"اطلس", page:"صفحه"};

/* ---------- داستان‌ها و صفحه‌های تازه ---------- */
const STORIES = {"soc:preference-falsification": "soc/stories/preference-falsification.html"};

function boot() {
  const bar = document.querySelector(".ds-crumbs") || document.getElementById("ds-home-actions");
  const isCrumb = !!document.querySelector(".ds-crumbs");
  /* نوار پیشرفت خواندن */
  const prog = document.createElement("div"); prog.className = "ds-prog"; prog.innerHTML = "<i></i>"; document.body.appendChild(prog);
  const pi = prog.firstChild;
  /* برچسب لایه */
  if (isCrumb && layer && !bar.querySelector(".ds-layer")) {
    const c = document.createElement("span"); c.className = "ds-layer"; c.style.background = layer[3];
    c.textContent = (/^\d|[۱-۵]/.test(layer[1]) ? "لایهٔ " + layer[1] + ": " : layer[1] + ": ") + layer[2];
    c.title = "لایه‌ای که این صفحه در آن است"; bar.insertBefore(c, bar.firstChild);
  }
  /* «اینجا»: بخش فعلی صفحه + دکمهٔ تم سراسری + جست‌وجو */
  const here = document.createElement("button"); here.type = "button"; here.className = "ds-here"; here.hidden = true; here.title = "فهرست بخش‌های این صفحه"; here.setAttribute("aria-label", "بخش‌های این صفحه");
  const sb = document.createElement("button"); sb.type = "button"; sb.className = "ds-sb"; sb.innerHTML = '⌕<span class="ds-lbl"> جست‌وجو</span><kbd>/</kbd>'; sb.setAttribute("aria-label", "جست‌وجو در دانش‌سرا");
  let thb = null;
  let themeDlg = null;
  function openThemeDialog() {
    if (!themeDlg) {
      themeDlg = document.createElement("div");
      themeDlg.id = "ds-theme-dlg";
      themeDlg.hidden = true;
      themeDlg.setAttribute("role", "dialog");
      themeDlg.setAttribute("aria-label", "تنظیمات تم و خوانایی برای همهٔ آدم‌ها");
      document.body.appendChild(themeDlg);
      themeDlg.addEventListener("click", e => {
        if (e.target === themeDlg || e.target.closest("[data-th-close]")) { themeDlg.hidden = true; return; }
        const mb = e.target.closest("[data-th-mode]");
        if (mb) { themePrefs.mode = mb.dataset.thMode; applyThemePrefs(themePrefs); drawThemeDialog(); syncThbLabel(); return; }
        const ab = e.target.closest("[data-th-a11y]");
        if (ab) { themePrefs.a11y = ab.dataset.thA11y; applyThemePrefs(themePrefs); drawThemeDialog(); syncThbLabel(); return; }
        if (e.target.closest("[data-th-large]")) { themePrefs.large = !themePrefs.large; applyThemePrefs(themePrefs); drawThemeDialog(); return; }
      });
      addEventListener("keydown", e => { if (e.key === "Escape" && themeDlg && !themeDlg.hidden) themeDlg.hidden = true; });
    }
    drawThemeDialog();
    themeDlg.hidden = false;
  }
  function drawThemeDialog() {
    if (!themeDlg) return;
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    const card = t => {
      const sw = isDark ? t.swD : t.swL;
      return `<button type="button" class="tcard" data-th-a11y="${t.id}" aria-pressed="${themePrefs.a11y === t.id}"><b>${esc(t.name)}</b><small>${esc(t.desc)}</small><span class="sws">${sw.map(c => `<i style="background:${c}"></i>`).join("")}</span></button>`;
    };
    themeDlg.innerHTML = `<div class="in">
      <div class="top"><b>🎨 تم و خوانایی (طراحی‌شده برای همهٔ آدم‌ها)</b><button type="button" class="x" data-th-close="1">بستن</button></div>
      <div>
        <div class="grp-h">۱ · روشنایی صفحه</div>
        <div class="seg">
          <button type="button" data-th-mode="light" aria-pressed="${themePrefs.mode === "light"}">☀️ روشن</button>
          <button type="button" data-th-mode="dark" aria-pressed="${themePrefs.mode === "dark"}">🌙 تاریک</button>
          <button type="button" data-th-mode="system" aria-pressed="${themePrefs.mode === "system"}">💻 خودکار سیستم</button>
        </div>
      </div>
      <div class="lg-row">
        <span><b>اندازهٔ متن:</b> خواندن راحت‌تر برای چشم‌های خسته یا سالمندان (۱۱۴٪)</span>
        <button type="button" data-th-large="1" aria-pressed="${themePrefs.large}">${themePrefs.large ? "✓ متن بزرگ‌تر روشن" : "بزرگ‌تر کردن متن"}</button>
      </div>
      <div>
        <div class="grp-h">۲ · تم‌های شناختی، تمرکز و آرامش حسی (الهام از بازی «دور»)</div>
        <div class="tgrid">${DS_THEMES.filter(t => t.grp === "cognitive").map(card).join("")}</div>
      </div>
      <div>
        <div class="grp-h">۳ · تم‌های دید رنگی و کنتراست حداکثری</div>
        <div class="tgrid">${DS_THEMES.filter(t => t.grp === "vision").map(card).join("")}</div>
      </div>
      <div style="font-size:.76rem;color:var(--ink-3)">انتخاب تو روی همین دستگاه ذخیره می‌شود و در همهٔ صفحه‌های دانش‌سرا همگام می‌ماند.</div>
    </div>`;
  }
  const existingHomeBtn = document.getElementById("btnTheme");
  const syncThbLabel = () => {
    const targetBtn = existingHomeBtn || thb;
    if (!targetBtn) return;
    const curObj = DS_THEMES.find(t => t.id === themePrefs.a11y);
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    const icon = isDark ? "🌙" : "🎨";
    if (existingHomeBtn) {
      existingHomeBtn.textContent = themePrefs.a11y !== "default" ? `${icon} ${curObj.name.split(" (")[0]}` : `${icon} تم و خوانایی`;
    } else if (thb) {
      thb.textContent = icon;
      thb.title = `تم و خوانایی (${curObj ? curObj.name : "استاندارد"})`;
    }
  };
  if (existingHomeBtn) {
    existingHomeBtn.addEventListener("click", openThemeDialog);
    syncThbLabel();
  } else if (isCrumb && !document.getElementById("ds-theme-btn")) {
    thb = document.createElement("button"); thb.type = "button"; thb.id = "ds-theme-btn"; thb.className = "ds-thb";
    thb.setAttribute("aria-label", "تنظیمات تم و خوانایی برای همهٔ آدم‌ها");
    thb.addEventListener("click", openThemeDialog);
    syncThbLabel();
  }
  if (bar) {
    const mb = bar.querySelector(".ds-mapb");
    if (isCrumb) bar.insertBefore(here, mb || null);
    if (thb) bar.insertBefore(thb, mb || null);
    bar.insertBefore(sb, mb || null);
  }
  else { sb.style.cssText = "position:fixed;inset-block-end:14px;inset-inline-start:110px;z-index:60;padding:7px 16px;box-shadow:0 4px 14px rgba(0,0,0,.18)"; document.body.appendChild(sb); }
  sb.addEventListener("click", openSearch);

  /* فهرست این صفحه (فقط وقتی واقعاً ۲+ سرفصل h2 وجود داشته باشد) */
  let toc = null, heads = [];
  const collect = () => {
    const allH = [...document.querySelectorAll("main h2, main h3, article h2, article h3, section > h2, body > h2")].filter(h => h.offsetParent && h.textContent.trim() && !h.closest("#ds-map,#ds-toc,#ds-search,.ds-pv,nav,header"));
    const h2s = allH.filter(h => h.tagName === "H2");
    heads = h2s.length >= 2 ? allH : [];
  };
  const buildToc = () => {
    collect(); if (!toc) { toc = document.createElement("nav"); toc.id = "ds-toc"; toc.hidden = true; toc.setAttribute("aria-label", "بخش‌های این صفحه"); document.body.appendChild(toc); }
    heads.forEach((h, i) => { if (!h.id) h.id = "ds-h-" + i; });
    toc.innerHTML = `<div style="font-size:.75rem;color:var(--ink-3,#8a8578);padding:2px 10px 6px">بخش‌های این صفحه</div>` + heads.map(h => `<a class="${h.tagName.toLowerCase()}" href="#${esc(h.id)}">${esc(h.textContent.trim().slice(0, 70))}</a>`).join("");
    toc.onclick = e => { if (e.target.closest("a")) toc.hidden = true; };
  };
  here.addEventListener("click", () => { buildToc(); toc.hidden = !toc.hidden; mark(); });
  document.addEventListener("click", e => { if (toc && !toc.hidden && !e.target.closest("#ds-toc,.ds-here")) toc.hidden = true; });
  let cur = null;
  const mark = () => { if (toc) toc.querySelectorAll("a").forEach(a => a.classList.toggle("on", cur && a.getAttribute("href") === "#" + cur.id)); };
  const onScroll = () => {
    const h = document.documentElement, max = h.scrollHeight - innerHeight;
    pi.style.width = (max > 0 ? Math.min(100, scrollY / max * 100) : 0) + "%";
    if (!heads.length) collect();
    const y = (bar ? bar.offsetHeight : 0) + 20;
    let c = null; for (const x of heads) { if (x.getBoundingClientRect().top < y + 60) c = x; else break; }
    if (c !== cur) {
      cur = c;
      if (c) { const rawH = c.textContent.trim(); const cutH = rawH.length > 26 ? rawH.slice(0, 26).replace(/\s+\S*$/, "") + "…" : rawH; here.innerHTML = '§<span class="ds-hlbl"> ' + esc(cutH) + '</span>'; here.hidden = false; }
      else { here.hidden = heads.length < 3; if (heads.length >= 3) here.innerHTML = '§<span class="ds-hlbl"> بخش‌های صفحه</span>'; }
      mark();
    }
  };
  addEventListener("scroll", onScroll, {passive: true}); setTimeout(() => { collect(); onScroll(); }, 600);
  new MutationObserver(() => { heads = []; }).observe(document.body, {childList: true, subtree: false});

  tidyAll(); enhanceEntry();
  new MutationObserver(() => { clearTimeout(boot.t); boot.t = setTimeout(() => { tidyAll(); enhanceEntry(); heads = []; onScroll(); }, 150); }).observe(document.body, {childList: true, subtree: true});
  addEventListener("keydown", e => {
    if ((e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName) && !document.activeElement.isContentEditable) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k")) { e.preventDefault(); openSearch(); }
  });
}

/* ---------- مرتب‌کردن فهرست‌های بلند ---------- */
function tidyAll() {
  document.querySelectorAll(".lst, .idx, .chips, .tags, ul, ol, div").forEach(el => {
    if (el.dataset.dsTidy || el.closest("[data-notidy],#ds-map,#ds-toc,#ds-search,nav,header,footer,.ds-pv,svg,.row,.rack,#rack") || el.matches("ol.pts")) return;
    const kids = [...el.children]; if (kids.length < 30) return;
    const linky = kids.filter(k => k.tagName === "A" || (k.tagName === "LI" && k.querySelector("a")) || k.classList.contains("ig")).length;
    if (linky < kids.length * 0.8) return;
    if (el.offsetHeight < 420) return;
    el.dataset.dsTidy = 1;
    const tb = document.createElement("div"); tb.className = "ds-tbar";
    const n = el.classList.contains("idx") ? el.querySelectorAll("a").length : kids.length;
    tb.innerHTML = `<input type="search" placeholder="جست‌وجو در این فهرست (${fa(n)} مورد)…" aria-label="جست‌وجو در این فهرست"><button type="button" data-t>نمایش همه</button><span class="cnt"></span>`;
    if (el.classList.contains("idx")) {
      const lets = [...el.querySelectorAll(".ig > b")];
      lets.forEach((b, i) => { if (!b.id) b.id = "ds-l-" + Math.random().toString(36).slice(2, 7); });
      const L = document.createElement("div"); L.className = "let"; L.innerHTML = lets.map(b => `<a href="#${b.id}">${esc(b.textContent)}</a>`).join(""); tb.appendChild(L);
    }
    el.parentNode.insertBefore(tb, el);
    el.classList.add("ds-tidy", "fold");
    const btn = tb.querySelector("[data-t]"), inp = tb.querySelector("input"), cnt = tb.querySelector(".cnt");
    btn.onclick = () => { const f = el.classList.toggle("fold"); btn.textContent = f ? "نمایش همه" : "جمع کن"; if (f) tb.scrollIntoView({block: "nearest"}); };
    inp.oninput = () => {
      const q = norm(inp.value); el.classList.toggle("fold", !q && btn.textContent === "نمایش همه");
      let shown = 0;
      const items = el.classList.contains("idx") ? [...el.querySelectorAll("a")] : kids;
      items.forEach(k => { const ok = !q || norm(k.textContent).includes(q); k.classList.toggle("ds-hide", !ok); if (ok) shown++; });
      if (el.classList.contains("idx")) el.querySelectorAll(".ig").forEach(g => g.classList.toggle("ds-hide", !!q && !g.querySelector("a:not(.ds-hide)")));
      cnt.textContent = q ? fa(shown) + " مورد" : "";
    };
  });
}

/* ---------- لایه‌بندی مدخل ---------- */
function enhanceEntry() {
  const art = document.querySelector("article.detail"); if (!art || art.dataset.dsPlus) return;
  const ol = art.querySelector("ol.pts"); if (!ol) return;
  art.dataset.dsPlus = 1;
  const lis = [...ol.children];
  const cnt = {t1: 0, t2: 0, t3: 0, t4: 0, t0: 0}; let contested = 0;
  lis.forEach(li => {
    const ev = li.querySelector(".ev"); const t = ev ? (ev.className.match(/t(\d)/) || [0, 0])[1] : 0; cnt["t" + t] = (cnt["t" + t] || 0) + 1;
    if (li.querySelector(".flag.contested")) contested++;
    const tn = li.firstChild; if (!tn || tn.nodeType !== 3) return;
    const txt = tn.textContent.trim(); const k = txt.indexOf(":");
    let lead;
    if (k > 2 && k < 90) { lead = txt.slice(0, k); if (/[\(（][\d۰-۹]{3,4}/.test(lead) && lead.length < 30) lead += ": " + txt.slice(k + 1).trim().split(/\s+/).slice(0, 8).join(" ") + "…"; }
    else lead = txt.split(/\s+/).slice(0, 9).join(" ") + "…";
    const pl = document.createElement("span"); pl.className = "ds-pl"; pl.innerHTML = `<i class="ds-dot" style="background:${TIERC["t" + t]}"></i>` + esc(lead);
    const pb = document.createElement("span"); pb.className = "ds-pb"; pb.textContent = txt;
    tn.replaceWith(pl, pb);
  });
  const total = lis.length;
  const g = document.createElement("div"); g.className = "ds-glance";
  const segs = ["t1", "t2", "t3", "t4", "t0"].filter(t => cnt[t]);
  const id = (PATH.split("/")[0] || "") + ":" + decodeURIComponent(location.hash.slice(1));
  const story = STORIES[id];
  const links = art.querySelectorAll("a[href]").length;
  g.innerHTML = `<div class="row"><span><b>${fa(total)}</b> گزاره</span>${contested ? `<span>⚑ <b>${fa(contested)}</b> محل بحث</span>` : ""}<span><b>${fa(links)}</b> پیوند به مدخل‌ها و منابع</span></div>
    <div class="ds-gbar" role="img" aria-label="ترکیب اعتبار گزاره‌ها">${segs.map(t => `<i style="width:${cnt[t] / total * 100}%;background:${TIERC[t]}" title="${TIERN[t]}: ${fa(cnt[t])}"></i>`).join("")}</div>
    <div class="ds-gleg">${segs.map(t => `<span style="--c:${TIERC[t]}">${TIERN[t]} ${fa(cnt[t])}</span>`).join("")}</div>
    <div class="ds-gtools"><button type="button" data-mode aria-pressed="${total > 5}">فقط سرتیترها</button>${story ? `<a class="story" href="${ROOT + story}"><svg width="18" height="18" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 16 C24 11 14 11 6 13 V51 C14 49 24 49 32 54 Z" fill="#F7E6DD" stroke="#B4532A" stroke-width="3"/><path d="M32 16 C40 11 50 11 58 13 V51 C50 49 40 49 32 54 Z" fill="#E3EFF1" stroke="#2A6F7A" stroke-width="3"/><rect x="11" y="36" width="4" height="8" fill="#2A6F7A"/><rect x="18" y="30" width="4" height="14" fill="#2A6F7A"/><rect x="25" y="22" width="4" height="22" fill="#B4532A"/></svg>داستان‌های واقعی این مدخل</a>` : ""}</div>`;
  const lead = art.querySelector(".lead"); (lead || ol).parentNode.insertBefore(g, lead ? lead.nextSibling : ol);
  const mb = g.querySelector("[data-mode]");
  const setMode = on => { art.classList.toggle("ds-compact", on); mb.setAttribute("aria-pressed", String(on)); mb.textContent = on ? "متن کامل همه" : "فقط سرتیترها"; };
  setMode(total > 5);
  mb.onclick = () => setMode(!art.classList.contains("ds-compact"));
  ol.addEventListener("click", e => { if (!art.classList.contains("ds-compact") || e.target.closest("a")) return; const li = e.target.closest("ol.pts > li"); if (li) li.classList.toggle("open"); });
}

/* ---------- جست‌وجوی سراسری ---------- */
let IDX = null, box = null, filt = "all";
async function loadIdx() {
  if (IDX) return IDX;
  const [r, p] = await Promise.all([fetch(ROOT + "core/registry.json").then(x => x.json()).catch(() => ({entries: {}})), fetch(ROOT + "core/preview.json").then(x => x.json()).catch(() => ({p: {}}))]);
  IDX = [];
  for (const [id, e] of Object.entries(r.entries || {})) {
    const t = e.title || {}; const w = e.wiki || id.split(":")[0];
    IDX.push({t: t.fa || t.en || id, s: t.en || "", u: e.url, w, k: e.type === "person" ? "person" : "entry", n: norm((t.fa || "") + " " + (t.en || "") + " " + (t.nl || ""))});
  }
  for (const [u, v] of Object.entries(p.p || {})) IDX.push({t: v[0], s: v[1] ? v[1].slice(0, 90) : "", u, w: "page", k: "page", n: norm(v[0] + " " + (v[1] || ""))});
  for (const [id, u] of Object.entries(STORIES)) IDX.push({t: "داستان‌ها: " + id.split(":")[1].replace(/-/g, " "), s: "داستان‌های واقعی و تصویرسازی داده", u, w: "page", k: "page", n: norm("داستان داستان‌ها " + id)});
  IDX.push({t: "کتابخانهٔ دانش‌سرا", s: "همهٔ کتاب‌ها و منابع در یک قفسه، با فیلتر و بینش", u: "core/library.html", w: "page", k: "page", n: norm("کتابخانه کتاب منبع library")});
  IDX.push({t: "نقشهٔ لایه‌ها", s: "همهٔ بخش‌های دانش‌سرا روی یک نقشه", u: "core/map.html", w: "page", k: "page", n: norm("نقشه لایه sitemap map")});
  IDX.push({t: "بینش‌ها", s: "دانش‌سرا در عدد: پوشش، اعتبار، شکاف‌ها", u: "core/insights.html", w: "page", k: "page", n: norm("بینش آمار insight داشبورد")});
  return IDX;
}
function openSearch() {
  if (!box) {
    box = document.createElement("div"); box.id = "ds-search"; box.hidden = true; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "جست‌وجو در دانش‌سرا");
    box.innerHTML = `<div class="in"><div class="sbar"><input type="search" placeholder="جست‌وجو در همهٔ مدخل‌ها، چهره‌ها و صفحه‌ها… (فارسی یا انگلیسی)" aria-label="جست‌وجو"><button type="button" class="x" aria-label="بستن جست‌وجو">✕ بستن</button></div><div class="chips">${[["all", "همه"], ["entry", "مدخل‌ها"], ["person", "چهره‌ها"], ["page", "صفحه‌ها و ابزارها"]].map(([k, v]) => `<button type="button" data-f="${k}" aria-pressed="${k === "all"}">${v}</button>`).join("")}</div><ol></ol><div class="ft">↑↓ برای جابه‌جایی · Enter برای باز کردن · Esc برای بستن</div></div>`;
    document.body.appendChild(box);
    const inp = box.querySelector("input"), ol = box.querySelector("ol");
    let sel = 0, res = [];
    const CRISIS_RX = /خودکش|بحران|اضطراب شدید|ناامید|کمک فوری|پانیک|حمله عصبی/;
    const draw = async () => {
      await loadIdx(); const q = norm(inp.value);
      res = !q ? (filt === "all" ? [] : IDX.filter(x => x.k === filt).slice(0, 20)) : IDX.filter(x => (filt === "all" || x.k === filt) && x.n.includes(q)).sort((a, b) => (norm(a.t).startsWith(q) ? 0 : 1) - (norm(b.t).startsWith(q) ? 0 : 1) || a.t.length - b.t.length).slice(0, 40);
      sel = 0;
      const pin = q && CRISIS_RX.test(q) ? `<li><a href="${ROOT}psy/topics/crisis.html" class="sel" style="background:color-mix(in srgb,#2F6B4F 15%,transparent)"><span class="w" style="background:#2F6B4F">کمک فوری</span><span><b>راهنمای فوری در بحران روانی (شماره‌های ۱۱۵ و ۱۲۳)</b></span><small>قدم‌های عملی و آرام برای لحظه‌های سخت</small></a></li>` : "";
      ol.innerHTML = !q && filt === "all" ? `<li style="padding:14px;color:var(--ink-3,#8a8578);font-size:.88rem">چیزی بنویسید: نام یک مفهوم، اندیشمند، کتاب یا ابزار، یا یکی از صافی‌های بالا را بزنید. ${fa(IDX.length)} مورد در نمایه است.</li>` : (pin + (res.length ? res.map((x, i) => `<li><a href="${ROOT + x.u}" class="${!pin && i === 0 ? "sel" : ""}"><span class="w" style="background:${WIKIC[x.w] || "#8A847A"}">${WIKIN[x.w] || x.w}</span><span>${esc(x.t)}</span><small>${esc(x.s)}</small></a></li>`).join("") : (pin ? "" : `<li style="padding:14px;color:var(--ink-3,#8a8578)">چیزی پیدا نشد.</li>`)));
    };
    inp.addEventListener("input", draw);
    box.querySelector(".chips").onclick = e => { const b = e.target.closest("button"); if (!b) return; filt = b.dataset.f; box.querySelectorAll(".chips button").forEach(x => x.setAttribute("aria-pressed", x === b)); draw(); inp.focus(); };
    inp.addEventListener("keydown", e => {
      const as = [...ol.querySelectorAll("a")];
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); if (!as.length) return; sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + as.length) % as.length; as.forEach((a, i) => a.classList.toggle("sel", i === sel)); as[sel].scrollIntoView({block: "nearest"}); }
      if (e.key === "Enter" && as[sel]) { location.href = as[sel].href; box.hidden = true; }
      if (e.key === "Escape") box.hidden = true;
    });
    box.addEventListener("click", e => { if (e.target === box || e.target.closest(".x")) box.hidden = true; if (e.target.closest("a")) box.hidden = true; });
    draw();
  }
  box.hidden = false; const i = box.querySelector("input"); i.focus(); i.select();
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();

/* بارگذاری خودکار ویدیوی کوتاه کنار محتوای مرتبطِ همان صفحه */
(() => {
  if (!/^core\/cinema\.html/.test(PATH) && !/^psy\/collage-guilt\.html/.test(PATH) && PATH !== "psy/" && PATH !== "psy/index.html" && PATH !== "index.html") {
    const s = document.createElement("script");
    s.src = ROOT + "core/cinema-embed.js";
    s.defer = true;
    document.head.appendChild(s);
  }
})();
})();
