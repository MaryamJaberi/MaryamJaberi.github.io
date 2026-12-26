/* دانش‌سرا — نمایش خودکارِ ویدیوی کوتاه کنار محتوای مرتبطِ همان صفحه.
   بدون نمایش نام استایل یا دکمهٔ ضبط یوتیوب برای کاربران عادی. */
(() => {
"use strict";
if (window.__DS_CINEMA_EMBED) return; window.__DS_CINEMA_EMBED = 1;
const SELF = document.currentScript;
const ROOT = (SELF && SELF.src || "").replace(/core\/cinema-embed\.js.*$/, "");
if (!ROOT) return;

const normPath = p => {
  try {
    const u = new URL(p, ROOT + "core/cinema.html");
    const base = new URL(ROOT).pathname;
    let rel = decodeURIComponent(u.pathname);
    if (rel.startsWith(base)) rel = rel.slice(base.length);
    return rel.replace(/^\/+/, "").replace(/index\.html$/, "");
  } catch (_) { return ""; }
};

const curRel = normPath(location.href);
if (!curRel || curRel === "core/cinema.html" || curRel === "psy/collage-guilt.html" || curRel === "psy/") return;

const fa = n => Number(n).toLocaleString("fa-IR");
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

function injectStyles() {
  if (document.getElementById("ds-cine-emb-css")) return;
  const st = document.createElement("style");
  st.id = "ds-cine-emb-css";
  st.textContent = `
.ds-ce{margin:18px 0 22px;padding:14px 16px;border-radius:16px;border:1.5px solid color-mix(in srgb,var(--ce-c,#0A6B60) 26%,var(--line,var(--rule,#e5e1d8)));background:color-mix(in srgb,var(--ce-c,#0A6B60) 4%,var(--surface,var(--card,#fff)));display:grid;gap:12px}
.ds-ce-top{display:flex;gap:14px;align-items:center}
.ds-ce-th{width:76px;height:122px;border-radius:11px;overflow:hidden;flex:none;position:relative;border:0;padding:0;cursor:pointer;background:color-mix(in srgb,var(--ce-c,#0A6B60) 14%,var(--paper,#f7f4ef))}
.ds-ce-th img{width:100%;height:100%;object-fit:cover;display:block}
.ds-ce-th span{position:absolute;inset:0;display:grid;place-items:center;background:rgba(15,23,42,.26);color:#fff;font-size:1.35rem;transition:background .15s}
.ds-ce-th:hover span{background:rgba(15,23,42,.42)}
.ds-ce-bd{display:grid;gap:6px;min-width:0;flex:1}
.ds-ce-k{font-size:.73rem;font-weight:700;color:var(--ce-c,#0A6B60);background:color-mix(in srgb,var(--ce-c,#0A6B60) 12%,var(--paper,#f7f4ef));padding:2px 10px;border-radius:999px;justify-self:start}
.ds-ce-bd h3{margin:0;font-size:1rem;line-height:1.48;color:var(--ink,#141210)}
.ds-ce-bd p{margin:0;font-size:.84rem;line-height:1.75;color:var(--ink-2,var(--muted,#5c574c))}
.ds-ce-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:2px}
.ds-ce-btn{font:inherit;font-size:.8rem;font-weight:700;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong,var(--rule,#d7d1c5));background:var(--paper,#faf8f3);color:var(--ink,#141210);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:5px}
.ds-ce-btn.pri{background:var(--ce-c,#0A6B60);border-color:var(--ce-c,#0A6B60);color:#fff}
.ds-ce-btn:hover{filter:brightness(1.04);text-decoration:none}
.ds-ce-stage{display:none;justify-items:center;gap:8px;padding-top:10px;border-top:1px solid var(--line,var(--rule,#e5e1d8))}
.ds-ce-stage.open{display:grid}
.ds-ce-frame{width:min(100%,340px);height:668px;border:0;border-radius:14px;background:var(--paper,#f7f4ef);overflow:hidden}
.ds-ce-vid{width:min(100%,320px);aspect-ratio:9/16;border-radius:14px;background:#15121c;display:block}
@media(max-width:560px){.ds-ce-top{align-items:flex-start}.ds-ce-th{width:66px;height:106px}}
`;
  document.head.appendChild(st);
}

function mount(ep) {
  const host = document.querySelector("main") || document.querySelector("article") || document.body;
  if (!host || document.getElementById("ds-cinema-inline")) return;
  injectStyles();

  const dur = (ep.scenes || []).reduce((s, x) => s + (x.dur || 10), 0) || 40;
  const rawImg = (ep.scenes && ep.scenes[0] && ep.scenes[0].img) || "";
  const thumb = rawImg ? new URL(rawImg, ROOT + "core/cinema.html").href : "";
  const fullUrl = ep.slug === "guilt-collage"
    ? ROOT + "psy/collage-guilt.html"
    : ROOT + "core/cinema.html?ep=" + encodeURIComponent(ep.slug);
  const embedUrl = ROOT + "core/cinema.html?ep=" + encodeURIComponent(ep.slug) + "&embed=1&autoplay=1";

  const sec = document.createElement("aside");
  sec.id = "ds-cinema-inline";
  sec.className = "ds-ce";
  sec.style.setProperty("--ce-c", ep.accent || "#0A6B60");
  sec.setAttribute("aria-label", "ویدیوی کوتاهِ همین بخش");
  sec.innerHTML = `
    <div class="ds-ce-top">
      <button type="button" class="ds-ce-th" data-ce-toggle="1" aria-label="پخش ویدیوی کوتاه همین بخش">
        ${thumb ? `<img src="${esc(thumb)}" alt="" loading="lazy">` : ""}
        <span>▶</span>
      </button>
      <div class="ds-ce-bd">
        <span class="ds-ce-k">🎬 ویدیوی کوتاهِ همین بخش · ${fa(dur)} ثانیه</span>
        <h3>${esc(ep.title)}</h3>
        ${ep.subtitle ? `<p>${esc(ep.subtitle)}</p>` : ""}
        <div class="ds-ce-act">
          <button type="button" class="ds-ce-btn pri" data-ce-toggle="1">▶ تماشای ویدیو همین‌جا</button>
          <a class="ds-ce-btn" href="${esc(fullUrl)}">آینهٔ ۳۰ ثانیه‌ای و متن پرده‌ها ←</a>
        </div>
      </div>
    </div>
    <div class="ds-ce-stage" id="ds-ce-stage"></div>`;

  /* Place right after the opening hero/header so the video sits immediately beside its related content */
  const anchor = host.querySelector("header, .hero, .head, .top, h1");
  if (anchor && anchor.parentNode === host && anchor.nextSibling) {
    host.insertBefore(sec, anchor.nextSibling);
  } else if (host.firstElementChild && host.firstElementChild.nextSibling) {
    host.insertBefore(sec, host.firstElementChild.nextSibling);
  } else {
    host.prepend(sec);
  }

  const stage = sec.querySelector("#ds-ce-stage");
  const toggleBtn = sec.querySelector(".ds-ce-btn.pri");
  let open = false;
  sec.addEventListener("click", ev => {
    if (!ev.target.closest("[data-ce-toggle]")) return;
    open = !open;
    if (open) {
      stage.classList.add("open");
      if (ep.mp4) {
        const mp4Url = ROOT + ep.mp4;
        stage.innerHTML = `<video class="ds-ce-vid" controls autoplay playsinline${thumb ? ` poster="${esc(thumb)}"` : ""} src="${esc(mp4Url)}" aria-label="${esc(ep.title)}"></video>
        <button type="button" class="ds-ce-btn" data-ce-toggle="1">✕ بستن ویدیو</button>`;
      } else {
        stage.innerHTML = `<iframe class="ds-ce-frame" src="${esc(embedUrl)}" title="${esc(ep.title)}" allow="autoplay" loading="lazy"></iframe>
        <button type="button" class="ds-ce-btn" data-ce-toggle="1">✕ بستن پخش‌کننده</button>`;
      }
      if (toggleBtn) toggleBtn.textContent = "✕ بستن ویدیو";
    } else {
      stage.classList.remove("open");
      stage.innerHTML = "";
      if (toggleBtn) toggleBtn.textContent = "▶ تماشای ویدیو همین‌جا";
    }
  });
}

function run() {
  fetch(ROOT + "core/cinema-episodes.json")
    .then(r => r.json())
    .then(d => {
      const eps = Array.isArray(d.episodes) ? d.episodes : [];
      const hit = eps.find(e => normPath(e.targetPage || "") === curRel)
               || eps.find(e => normPath(e.secondaryPage || "") === curRel);
      if (hit) mount(hit);
    })
    .catch(() => {});
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run);
else run();
})();
