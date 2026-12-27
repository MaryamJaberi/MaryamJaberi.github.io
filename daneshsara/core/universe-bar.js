/* ==========================================================================
   نقشهٔ بزرگ علم و هستی — ویجت مشترک و ایزوله (Shadow DOM)
   زیر ۴ کیلوبایت · صفر نشت CSS/JS · ۱۰۰٪ محلی ('self') · سازگار با موبایل ۳۲۰px
   ========================================================================== */
(() => {
"use strict";
if (window.__DS_UNIVERSE_BAR) return;
window.__DS_UNIVERSE_BAR = 1;

const s = document.currentScript;
const BASE = ((s && s.src) || "/daneshsara/core/universe-bar.js").replace(/universe-bar\.js.*$/, "");

const FALLBACK = {
  title: "نقشهٔ بزرگ علم و هستی",
  masterMapPath: "/daneshsara/atlas/master-map.html",
  pieces: [
    { id: "earth",   num: "۱", title: "کیهان، زمین و حیات",       path: "/earth-through-time/index.html?lang=fa", match: ["/earth-through-time/"], accent: "#0A6B60" },
    { id: "tabar",   num: "۲", title: "تبار انسان، زاگرس و ژنتیک", path: "/earth-through-time/tabar/index.html",   match: ["/earth-through-time/tabar/", "/daneshsara/tabar/"], accent: "#B07A22" },
    { id: "myths",   num: "۳", title: "قصه‌ها، تاریخ، زبان و شعر", path: "/iran-myth-atlas/#home",                 match: ["/iran-myth-atlas/", "/ganjoor-no/", "/daneshsara/tarikh/", "/daneshsara/zaban/"], accent: "#5B4B8A" },
    { id: "mind",    num: "۴", title: "ذهن، فلسفه و جامعه",       path: "/daneshsara/miyan/index.html",           match: ["/daneshsara/psy/", "/daneshsara/phil/", "/daneshsara/soc/", "/daneshsara/miyan/", "/daneshsara/atlas/"], accent: "#0A6B60" },
    { id: "iran",    num: "۵", title: "ایرانِ امروز و ساختِ فردا", path: "/daneshsara/iran/index.html",            match: ["/daneshsara/iran/", "/daneshsara/sakht/"], accent: "#A8481A" },
    { id: "simorgh", num: "۶", title: "کنش جمعی و سیمرغ",        path: "/daneshsara/simorgh/index.html",         match: ["/daneshsara/simorgh/"], accent: "#3A2F61" }
  ]
};

function detectPiece(pieces) {
  const p = location.pathname || "/";
  // Check longer matches first (e.g. /earth-through-time/tabar/ before /earth-through-time/)
  let best = null, bestLen = -1;
  for (const item of pieces) {
    for (const m of (item.match || [])) {
      if (p.includes(m) && m.length > bestLen) { best = item; bestLen = m.length; }
    }
  }
  return best;
}

function mount(data) {
  const pieces = data.pieces || FALLBACK.pieces;
  const cur = detectPiece(pieces);
  const curIdx = cur ? pieces.indexOf(cur) : -1;
  const prev = curIdx > 0 ? pieces[curIdx - 1] : null;
  const next = curIdx >= 0 && curIdx < pieces.length - 1 ? pieces[curIdx + 1] : null;

  const host = document.createElement("div");
  host.id = "ds-universe-host";
  document.body.appendChild(host);
  const root = host.attachShadow({ mode: "open" });

  root.innerHTML = `
    <style>
      :host { all: initial; font-family: "Vazirmatn", Tahoma, system-ui, sans-serif; direction: rtl; }
      * { box-sizing: border-box; letter-spacing: 0 !important; }
      .fab {
        position: fixed; inset-block-end: 16px; inset-inline-end: 16px; z-index: 2147483000;
        min-height: 44px; padding: 8px 16px; border-radius: 999px;
        border: 1.5px solid #C9BFA6; background: #FAF8F3; color: #1C1917;
        font: 700 0.88rem/1.4 "Vazirmatn", Tahoma, sans-serif;
        box-shadow: 0 6px 22px rgba(0,0,0,.22); cursor: pointer;
        display: inline-flex; align-items: center; gap: 7px;
      }
      .fab:hover { border-color: #5B4B8A; color: #5B4B8A; }
      .fab i { font-style: normal; width: 22px; height: 22px; border-radius: 50%; background: #3A2F61; color: #fff; display: inline-grid; place-items: center; font-size: 0.78rem; }
      .backdrop {
        position: fixed; inset: 0; z-index: 2147483001; background: rgba(15, 12, 10, 0.52);
        display: grid; place-items: center; padding: 14px;
      }
      .backdrop[hidden] { display: none; }
      .panel {
        width: min(100%, 620px); max-height: 88vh; overflow: auto;
        background: #FAF8F3; color: #1C1917; border: 1px solid #C9BFA6;
        border-radius: 18px; padding: 20px 22px; box-shadow: 0 18px 48px rgba(0,0,0,.35);
      }
      .head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 8px; }
      .head b { font-size: 1.08rem; }
      .close {
        min-width: 42px; min-height: 42px; border-radius: 999px; border: 1px solid #C9BFA6;
        background: #fff; color: #1C1917; font: 700 0.9rem/1 inherit; cursor: pointer;
      }
      .sub { margin: 0 0 14px; font-size: 0.88rem; color: #4A453E; line-height: 1.8; }
      .list { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; }
      .item a {
        display: flex; align-items: center; gap: 10px; min-height: 48px; padding: 10px 14px;
        border-radius: 12px; border: 1px solid #E4DEC9; background: #FFFFFF;
        color: #1C1917; text-decoration: none; font-size: 0.92rem; font-weight: 600;
      }
      .item a:hover { border-color: #5B4B8A; }
      .item.on a { border-color: #5B4B8A; background: #F1ECFA; }
      .num {
        width: 28px; height: 28px; border-radius: 50%; background: #3A2F61; color: #fff;
        display: inline-grid; place-items: center; font-size: 0.86rem; flex: none;
      }
      .here {
        margin-inline-start: auto; font-size: 0.78rem; padding: 2px 9px; border-radius: 999px;
        background: #3A2F61; color: #fff; white-space: nowrap;
      }
      .foot {
        margin-top: 14px; padding-top: 12px; border-top: 1px solid #E4DEC9;
        display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
      }
      .foot a {
        min-height: 42px; padding: 6px 14px; border-radius: 999px; text-decoration: none;
        font-size: 0.86rem; font-weight: 700; display: inline-flex; align-items: center;
        border: 1px solid #C9BFA6; color: #1C1917; background: #fff;
      }
      .foot a.pri { background: #0A6B60; border-color: #0A6B60; color: #fff; }
      @media (prefers-color-scheme: dark) {
        .fab, .panel { background: #1D1A17; color: #F5F1E8; border-color: #4D463D; }
        .sub { color: #CFC8BC; }
        .item a, .close, .foot a { background: #26221E; color: #F5F1E8; border-color: #4D463D; }
        .item.on a { background: #2D2545; border-color: #B3A2E5; }
      }
    </style>
    <button type="button" class="fab" id="ub-open" aria-haspopup="dialog" aria-expanded="false">
      <i>${cur ? cur.num : "۶"}</i>
      <span>نقشهٔ بزرگ علم</span>
    </button>
    <div class="backdrop" id="ub-dlg" role="dialog" aria-modal="true" aria-label="نقشهٔ بزرگ علم و هستی" hidden>
      <div class="panel">
        <div class="head">
          <b>${data.title || FALLBACK.title}</b>
          <button type="button" class="close" id="ub-close" aria-label="بستن">✕</button>
        </div>
        <p class="sub">هر مفهوم فقط یک خانهٔ اصلی دارد. ${cur ? `الان در قطعهٔ <strong>${cur.num} (${cur.title})</strong> هستی:` : "از هر قطعه که می‌خواهی شروع کن:"}</p>
        <ol class="list">
          ${pieces.map(p => `
            <li class="item${cur && cur.id === p.id ? " on" : ""}">
              <a href="${p.path}">
                <span class="num" style="background:${p.accent || "#3A2F61"}">${p.num}</span>
                <span>${p.title}</span>
                ${cur && cur.id === p.id ? `<span class="here">الان اینجایی</span>` : ""}
              </a>
            </li>`).join("")}
        </ol>
        <div class="foot">
          ${prev ? `<a href="${prev.path}">→ قبلی: ${prev.title}</a>` : `<span></span>`}
          <a class="pri" href="${data.masterMapPath || FALLBACK.masterMapPath}">دیدن نقشهٔ کامل ۶ قطعه ←</a>
          ${next ? `<a href="${next.path}">بعدی: ${next.title} ←</a>` : ""}
        </div>
      </div>
    </div>`;

  const btn = root.getElementById("ub-open");
  const dlg = root.getElementById("ub-dlg");
  const cls = root.getElementById("ub-close");
  const close = () => { dlg.hidden = true; btn.setAttribute("aria-expanded", "false"); };
  btn.addEventListener("click", () => { dlg.hidden = false; btn.setAttribute("aria-expanded", "true"); cls.focus(); });
  cls.addEventListener("click", close);
  dlg.addEventListener("click", e => { if (e.target === dlg) close(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !dlg.hidden) close(); });
}

function boot() {
  fetch(BASE + "universe.json")
    .then(r => r.ok ? r.json() : FALLBACK)
    .then(mount)
    .catch(() => mount(FALLBACK));
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
})();
