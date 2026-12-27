/* ==========================================================================
   اطلس همه‌چیز — ویجت مشترک و ایزولهٔ ۸ قطعه (Shadow DOM · v2)
   زیر ۴٫۵ کیلوبایت · صفر نشت CSS/JS · ۱۰۰٪ محلی ('self') · موبایل ۳۲۰px و کیبورد
   ========================================================================== */
(() => {
"use strict";
if (window.__DS_UNIVERSE_BAR) return;
window.__DS_UNIVERSE_BAR = 1;

const s = document.currentScript;
const BASE = ((s && s.src) || "/daneshsara/core/universe-bar.js").replace(/universe-bar\.js.*$/, "");

const FALLBACK = {
  title: { fa: "اطلس همه‌چیز — نقشهٔ بزرگ علم" },
  masterMapPath: "/daneshsara/atlas/master-map.html",
  pieces: [
    { id: "piece.earth",          num: "۱", title: { fa: "کیهان، زمین و حیات" },           path: "/earth-through-time/index.html?lang=fa", match: ["/earth-through-time/"], accent: "#0A6B60" },
    { id: "piece.tabar_ancient",  num: "۲", title: { fa: "تبار انسان و پارینه‌سنگی زاگرس" }, path: "/earth-through-time/tabar/index.html",   match: ["/earth-through-time/tabar/"], accent: "#B07A22" },
    { id: "piece.tabar_genetics", num: "۳", title: { fa: "ژنتیک مدرن و تکامل" },            path: "/daneshsara/tabar/index.html",           match: ["/daneshsara/tabar/"], accent: "#2F6B4F" },
    { id: "piece.myths",          num: "۴", title: { fa: "قصه‌ها، اسطوره‌ها و ادیان" },      path: "/iran-myth-atlas/#home",                 match: ["/iran-myth-atlas/"], accent: "#5B4B8A" },
    { id: "piece.poetry",         num: "۵", title: { fa: "شعر کلاسیک (گنجور نو)" },          path: "/ganjoor-no/",                           match: ["/ganjoor-no/"], accent: "#8B5A2B" },
    { id: "piece.history_lang",   num: "۶", title: { fa: "تاریخ ایران و نشانه‌شناسی" },       path: "/daneshsara/tarikh/index.html",          match: ["/daneshsara/tarikh/", "/daneshsara/zaban/"], accent: "#7C4A2D" },
    { id: "piece.mind_society",   num: "۷", title: { fa: "ذهن، فلسفه و جامعه" },             path: "/daneshsara/miyan/index.html",           match: ["/daneshsara/psy/", "/daneshsara/phil/", "/daneshsara/soc/", "/daneshsara/miyan/", "/daneshsara/atlas/"], accent: "#1F6E7A" },
    { id: "piece.iran_future",    num: "۸", title: { fa: "ایرانِ امروز، فردا و سیمرغ" },     path: "/daneshsara/iran/index.html",            match: ["/daneshsara/iran/", "/daneshsara/sakht/", "/daneshsara/simorgh/"], accent: "#A8481A" }
  ]
};

const txt = v => (typeof v === "string" ? v : (v && v.fa) || "");

function detectPiece(pieces) {
  const p = location.pathname || "/";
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
        border: 1.5px solid #C9BFA6; background: #F4F0E7; color: #142B3A;
        font: 700 0.88rem/1.4 "Vazirmatn", Tahoma, sans-serif;
        box-shadow: 0 6px 22px rgba(20,43,58,.24); cursor: pointer;
        display: inline-flex; align-items: center; gap: 7px;
      }
      .fab:hover, .fab:focus-visible { border-color: #0A6B60; outline: 2px solid #D8A653; outline-offset: 2px; }
      .fab i { font-style: normal; width: 24px; height: 24px; border-radius: 50%; background: #142B3A; color: #F4F0E7; display: inline-grid; place-items: center; font-size: 0.82rem; }
      .backdrop {
        position: fixed; inset: 0; z-index: 2147483001; background: rgba(12, 22, 30, 0.56);
        display: grid; place-items: center; padding: 12px;
      }
      .backdrop[hidden] { display: none; }
      .panel {
        width: min(100%, 660px); max-height: 90vh; overflow: auto;
        background: #F4F0E7; color: #142B3A; border: 1px solid #C9BFA6;
        border-radius: 18px; padding: 20px 22px; box-shadow: 0 18px 48px rgba(0,0,0,.35);
      }
      .head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 6px; }
      .head b { font-size: 1.06rem; }
      .close {
        min-width: 44px; min-height: 44px; border-radius: 999px; border: 1px solid #C9BFA6;
        background: #fff; color: #142B3A; font: 700 0.94rem/1 inherit; cursor: pointer;
      }
      .sub { margin: 0 0 12px; font-size: 0.88rem; color: #3D4E59; line-height: 1.8; }
      .list { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 270px), 1fr)); gap: 8px; }
      .item a {
        display: flex; align-items: center; gap: 9px; min-height: 48px; padding: 9px 12px;
        border-radius: 12px; border: 1px solid #DDD6C5; background: #FFFFFF;
        color: #142B3A; text-decoration: none; font-size: 0.88rem; font-weight: 600;
      }
      .item a:hover, .item a:focus-visible { border-color: #0A6B60; }
      .item.on a { border-color: #142B3A; background: #E9F3F1; }
      .num {
        width: 26px; height: 26px; border-radius: 50%; background: #142B3A; color: #fff;
        display: inline-grid; place-items: center; font-size: 0.84rem; flex: none;
      }
      .here {
        margin-inline-start: auto; font-size: 0.76rem; padding: 2px 8px; border-radius: 999px;
        background: #142B3A; color: #F4F0E7; white-space: nowrap;
      }
      .foot {
        margin-top: 14px; padding-top: 12px; border-top: 1px solid #DDD6C5;
        display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
      }
      .foot a {
        min-height: 44px; padding: 6px 14px; border-radius: 999px; text-decoration: none;
        font-size: 0.86rem; font-weight: 700; display: inline-flex; align-items: center;
        border: 1px solid #C9BFA6; color: #142B3A; background: #fff;
      }
      .foot a.pri { background: #142B3A; border-color: #142B3A; color: #F4F0E7; }
      @media (prefers-color-scheme: dark) {
        .fab, .panel { background: #142029; color: #F4F0E7; border-color: #364B59; }
        .fab i { background: #D8A653; color: #142029; }
        .sub { color: #C2D0D9; }
        .item a, .close, .foot a { background: #1C2D38; color: #F4F0E7; border-color: #364B59; }
        .item.on a { background: #223B47; border-color: #63AFA4; }
        .here, .foot a.pri { background: #D8A653; border-color: #D8A653; color: #142029; }
      }
    </style>
    <button type="button" class="fab" id="ub-open" aria-haspopup="dialog" aria-expanded="false">
      <i>${cur ? cur.num : "۸"}</i>
      <span>اطلس همه‌چیز</span>
    </button>
    <div class="backdrop" id="ub-dlg" role="dialog" aria-modal="true" aria-label="اطلس همه‌چیز — نقشهٔ ۸ قطعه" hidden>
      <div class="panel">
        <div class="head">
          <b>${txt(data.title) || txt(FALLBACK.title)}</b>
          <button type="button" class="close" id="ub-close" aria-label="بستن">✕</button>
        </div>
        <p class="sub">هشت خانهٔ اصلیِ دانش بدون دوباره‌کاری. ${cur ? `الان در خانهٔ <strong>${cur.num} (${txt(cur.title)})</strong> هستی:` : "از هر خانه که می‌خواهی شروع کن:"}</p>
        <ol class="list">
          ${pieces.map(p => `
            <li class="item${cur && cur.id === p.id ? " on" : ""}">
              <a href="${p.path}">
                <span class="num" style="background:${p.accent || "#142B3A"}">${p.num}</span>
                <span>${txt(p.title)}</span>
                ${cur && cur.id === p.id ? `<span class="here">اینجایی</span>` : ""}
              </a>
            </li>`).join("")}
        </ol>
        <div class="foot">
          ${prev ? `<a href="${prev.path}">→ قبلی: ${txt(prev.title)}</a>` : `<span></span>`}
          <a class="pri" href="${data.masterMapPath || FALLBACK.masterMapPath}">ورود به نقشهٔ کلان ۸ قطعه ←</a>
          ${next ? `<a href="${next.path}">بعدی: ${txt(next.title)} ←</a>` : ""}
        </div>
      </div>
    </div>`;

  const btn = root.getElementById("ub-open");
  const dlg = root.getElementById("ub-dlg");
  const cls = root.getElementById("ub-close");
  const close = () => { dlg.hidden = true; btn.setAttribute("aria-expanded", "false"); btn.focus(); };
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
