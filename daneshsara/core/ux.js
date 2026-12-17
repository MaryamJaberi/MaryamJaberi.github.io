/* دانش‌سرا — کمک‌های خوانایی (برنامهٔ اصلاحی آذر ۱۴۰۵). از nav.js بار می‌شود؛ دستی ویرایش‌پذیر است.
   - موبایل: فهرست صفحه و دکمه‌های «صفحه‌های همین موضوع» بسته می‌مانند تا متن زود شروع شود
   - دکمهٔ «متن بزرگ‌تر» (در همین مرورگر به خاطر می‌ماند)
   - دکمهٔ «نسخهٔ چاپی» و برگهٔ چاپ تمیز در صفحه‌های مقاله
   - خط «بی‌نام و بدون ثبت‌نام» بالای ابزارهای ویکی روان */
(() => {
const css = document.createElement("style");
css.textContent = `
.ux-foldb{display:none}
@media (max-width:760px){
 .ux-fold > .ux-foldb{display:flex;width:100%;align-items:center;justify-content:space-between;min-height:44px;font:inherit;font-size:.92rem;font-weight:650;padding:6px 14px;border:1px solid var(--line-strong,var(--rule,#cfc9bc));border-radius:12px;background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer}
 .ux-fold > .ux-foldb::after{content:"▾";margin-inline-start:8px}
 .ux-fold.open > .ux-foldb::after{content:"▴"}
 .ux-fold:not(.open) > :not(.ux-foldb){display:none!important}
 .ux-fold.open > .ux-foldb{margin-bottom:8px}
}
@media (pointer:coarse){.sibs a,.sibs span{display:inline-flex;align-items:center;min-height:36px}.toc li a{display:inline-block;padding-block:5px}}
.ux-tools{display:inline-flex;gap:6px;flex-wrap:wrap}
.ux-tools button{font:inherit;font-size:.8rem;padding:2px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#222);cursor:pointer;white-space:nowrap}
.ux-tools button[aria-pressed=true]{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60)}
html.ux-big{font-size:118%}
.ux-safe{margin:6px 0 14px;font-size:.9rem;color:var(--ink-2,#5c574c)}
@media print{
 .ds-crumbs,.mast,.toc,.ds-mapb,.ux-tools,.ux-foldb,.dstools,.nextbox,.ux-next,#ds-map,.ds-pv,button,nav{display:none!important}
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

/* متن بزرگ‌تر و نسخهٔ چاپی */
const KEY = "ds-big";
try { if (localStorage.getItem(KEY) === "1") document.documentElement.classList.add("ux-big"); } catch (e) {}
const bar = document.querySelector(".ds-crumbs");
if (bar) {
  const box = document.createElement("span"); box.className = "ux-tools";
  const big = document.createElement("button"); big.type = "button"; big.textContent = "متن بزرگ‌تر";
  const sync = () => big.setAttribute("aria-pressed", String(document.documentElement.classList.contains("ux-big")));
  big.addEventListener("click", () => { const on = document.documentElement.classList.toggle("ux-big"); try { localStorage.setItem(KEY, on ? "1" : "0"); } catch (e) {} sync(); });
  sync(); box.appendChild(big);
  if (document.querySelector("main article")) {
    const pr = document.createElement("button"); pr.type = "button"; pr.textContent = "نسخهٔ چاپی";
    pr.addEventListener("click", () => window.print()); box.appendChild(pr);
  }
  bar.appendChild(box);
}

/* ابزارهای ویکی روان: هیچ پاسخی فرستاده نمی‌شود (این ابزارها درخواستی به بیرون نمی‌فرستند) */
if (/\/psy\/tools\/[^/]+\.html$/.test(location.pathname) && !/\/tools\/index\.html$/.test(location.pathname)) {
  const h = document.querySelector("h1");
  const said = /فرستاده نمی‌شود|ذخیره یا فرستاده/.test((document.body.innerText || "").slice(0, 4000));
  if (h && !said) { const p = document.createElement("p"); p.className = "ux-safe"; p.textContent = "بی‌نام است: ثبت‌نام لازم نیست و هیچ پاسخی از دستگاه خودت بیرون نمی‌رود."; h.insertAdjacentElement("afterend", p); }
}
})();
