/* دانش‌سرا — کمک‌های خوانایی (برنامهٔ اصلاحی آذر ۱۴۰۵). از nav.js بار می‌شود؛ دستی ویرایش‌پذیر است.
   - موبایل: فهرست صفحه و دکمه‌های «صفحه‌های همین موضوع» بسته می‌مانند تا متن زود شروع شود
   - دکمهٔ «نسخهٔ چاپی» و برگهٔ چاپ تمیز در صفحه‌های مقاله
   - خط «بی‌نام و بدون ثبت‌نام» بالای ابزارهای ویکی روان */
(() => {
const css = document.createElement("style");
css.textContent = `
html{scroll-padding-top:64px}
.ux-foldb{display:none}
@media (max-width:760px){
 .ux-fold > .ux-foldb{display:flex;width:100%;align-items:center;justify-content:space-between;min-height:44px;font:inherit;font-size:.92rem;font-weight:650;padding:6px 14px;border:1px solid var(--line-strong,var(--rule,#cfc9bc));border-radius:12px;background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer}
 .ux-fold > .ux-foldb::after{content:"▾";margin-inline-start:8px}
 .ux-fold.open > .ux-foldb::after{content:"▴"}
 .ux-fold:not(.open) > :not(.ux-foldb){display:none!important}
 .ux-fold.open > .ux-foldb{margin-bottom:8px}
}
@media (pointer:coarse){.sibs a,.sibs span{display:inline-flex;align-items:center;min-height:36px}.toc li a{display:inline-block;padding-block:5px}}
.ux-tools{display:inline-flex;gap:6px;flex-wrap:nowrap;flex:none}
.ux-tools button{font:inherit;font-size:.8rem;min-height:36px;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer;white-space:nowrap}
.ux-tools button:hover{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
@media (max-width:720px){.ux-tools{display:none}}
.ux-top{position:fixed;inset-block-end:14px;inset-inline-start:12px;z-index:42;width:36px;height:36px;border-radius:50%;border:1px solid var(--line-strong,#cfc9bc);background:color-mix(in srgb,var(--surface,#fff) 88%,transparent);backdrop-filter:blur(6px);color:var(--ink,#222);font:700 .95rem/1 inherit;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.14);display:grid;place-items:center;opacity:0;transform:translateY(10px);pointer-events:none;transition:opacity .18s,transform .18s}
.ux-top.on{opacity:.82;transform:translateY(0);pointer-events:auto}
.ux-top:hover{opacity:1;border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
.ux-endnav{max-width:var(--container,1120px);margin:28px auto 12px;padding:14px 16px;border-top:1px solid var(--line,#e5e1d8);display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;font-size:.84rem}
.ux-endnav .ux-elinks{display:flex;flex-wrap:wrap;gap:8px}
.ux-endnav a{display:inline-flex;align-items:center;min-height:36px;padding:4px 13px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);text-decoration:none;font-weight:600}
.ux-endnav a:hover{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60);text-decoration:none}
.ux-safe{margin:6px 0 14px;font-size:.9rem;color:var(--ink-2,#5c574c)}
@media print{
 .ds-crumbs,.mast,.toc,.ds-mapb,.ux-tools,.ux-foldb,.ux-top,.ux-endnav,.dstools,.nextbox,.ux-next,#ds-map,.ds-pv,button,nav{display:none!important}
 .wrap{display:block!important;max-width:none!important}
 body{background:#fff!important;color:#000!important;font-size:12pt}
 a{color:#000!important;text-decoration:none!important}
 .ux-glance,.ds-help{break-inside:avoid;border-color:#000!important}
 details{display:block}details>*{display:block!important}
}`;
document.head.appendChild(css);
const small = matchMedia("(max-width:760px)");

/* فهرست‌های تاشو در موبایل */
function fold(el, label) {
  if (!el || el.classList.contains("ux-fold")) return;
  const b = document.createElement("button"); b.type = "button"; b.className = "ux-foldb"; b.textContent = label; b.setAttribute("aria-expanded", "false");
  b.addEventListener("click", () => { const o = el.classList.toggle("open"); b.setAttribute("aria-expanded", String(o)); });
  el.classList.add("ux-fold"); el.insertBefore(b, el.firstChild);
}
const sibs = document.querySelector("nav.sibs");
if (sibs) fold(sibs, "صفحه‌های همین موضوع (" + sibs.querySelectorAll("a,span").length.toLocaleString("fa") + ")");
const toc = document.querySelector("nav.toc");
if (toc) fold(toc, "فهرست این صفحه");

/* نسخهٔ چاپی در صفحه‌های مقاله */
const bar = document.querySelector(".ds-crumbs");
if (bar && document.querySelector("main article")) {
  const box = document.createElement("span"); box.className = "ux-tools";
  const pr = document.createElement("button"); pr.type = "button"; pr.textContent = "نسخهٔ چاپی";
  pr.addEventListener("click", () => window.print()); box.appendChild(pr);
  bar.appendChild(box);
}

/* دکمهٔ بازگشت به بالای صفحه در صفحه‌های بلند */
const topBtn = document.createElement("button");
topBtn.type = "button"; topBtn.className = "ux-top"; topBtn.textContent = "↑";
topBtn.title = "بازگشت به بالای صفحه"; topBtn.setAttribute("aria-label", "بازگشت به بالای صفحه");
topBtn.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
document.body.appendChild(topBtn);
const syncTop = () => topBtn.classList.toggle("on", window.scrollY > 520);
window.addEventListener("scroll", syncTop, { passive: true });
syncTop();

/* نوار رفت‌وبرگشت انتهای صفحه‌های عمقیِ بی‌ادامه (بدون تغییر در صفحهٔ اول) */
const crumbs = document.querySelectorAll(".ds-crumbs .ds-trail a, .ds-crumbs > a");
const hasEnd = document.querySelector(".nextbox, .nextb, .ux-next, #hamyari, .ux-endnav");
if (crumbs.length >= 2 && !hasEnd && !/\/daneshsara\/(?:index\.html)?$/.test(location.pathname)) {
  const parent = crumbs[crumbs.length - 1];
  const home = crumbs[0];
  const host = document.querySelector("main") || document.body;
  const nav = document.createElement("nav");
  nav.className = "ux-endnav";
  nav.setAttribute("aria-label", "ادامهٔ مسیر");
  nav.innerHTML = `<span style="color:var(--ink-3,#6b655b)">ادامهٔ مسیر:</span><div class="ux-elinks"><a href="${parent.getAttribute("href")}">→ بازگشت به ${parent.textContent.trim()}</a><a href="${home.getAttribute("href")}">صفحهٔ اول دانش‌سرا</a></div>`;
  host.appendChild(nav);
}

/* ابزارهای ویکی روان: هیچ پاسخی فرستاده نمی‌شود (این ابزارها درخواستی به بیرون نمی‌فرستند) */
if (/\/psy\/tools\/[^/]+\.html$/.test(location.pathname) && !/\/tools\/index\.html$/.test(location.pathname)) {
  const h = document.querySelector("h1");
  const said = /فرستاده نمی‌شود|ذخیره یا فرستاده/.test((document.body.innerText || "").slice(0, 4000));
  if (h && !said) { const p = document.createElement("p"); p.className = "ux-safe"; p.textContent = "بی‌نام است: ثبت‌نام لازم نیست و هیچ پاسخی از دستگاه خودت بیرون نمی‌رود."; h.insertAdjacentElement("afterend", p); }
}
})();
