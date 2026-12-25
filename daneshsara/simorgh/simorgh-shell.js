/* سیمرغ — پوستهٔ ناوبری ۵ فصلیِ واحد (تزریق خودکار نوار فصل‌ها + راهنمای گام بعدی در همهٔ صفحه‌های سیمرغ) */
(() => {
"use strict";
if (window.__SM_SHELL) return;
window.__SM_SHELL = 1;

const s = document.currentScript;
const BASE = (s && s.src || "").replace(/simorgh-shell\.js.*$/, "");
if (!BASE) return;
const DS_ROOT = BASE.replace(/simorgh\/$/, "");

/* تشخیص مسیر نسبی داخل پوشهٔ simorgh/ */
const rel = (() => {
  try {
    let p = decodeURIComponent(location.pathname.slice(new URL(BASE).pathname.length));
    if (!p || p.endsWith("/")) p += "index.html";
    return p;
  } catch (_) { return "index.html"; }
})();

const CHAPTERS = [
  { id:"home",  num:"خانه", title:"سیمرغ چیست؟",        href:"index.html",         desc:"قصهٔ ۶۰ ثانیه‌ای مافیای وارونه + قطب‌نمای سهم امنِ من" },
  { id:"ch1",   num:"۱",    title:"تاریخِ میز",          href:"par/evolution.html", desc:"۲۰ ایستگاه از صفویه تا آبان ۹۸ و ۱۴۰۵ + ۲۸ جنگ و ۵ آینده" },
  { id:"ch2",   num:"۲",    title:"بازی و سکوت",         href:"sim.html",           desc:"بازی شهر، شبیه‌ساز ۴۰۰ عاملِ شکستن سکوت و میز دورهمی" },
  { id:"ch3",   num:"۳",    title:"گذار و نقد",          href:"transitions.html",   desc:"۱۸ کشور، هزینهٔ ۴ مسیر گذار، نقد ۹ جناح و ۱۱ دام شکست" },
  { id:"ch4",   num:"۴",    title:"قدم امن و هسته",      href:"birds.html",         desc:"۲۳ کارت قدم امنِ تو، سازندهٔ هستهٔ ۵ نفره و ۱۰ نهاد روز بعد" },
  { id:"ch5",   num:"۵",    title:"شواهد و نقش‌ها",      href:"par/data.html",      desc:"۸۴ ادعای قابل ابطال، کاوشگر ۵۱ نقش و ممیزیِ صادقانه" }
];

/* نگاشت هر صفحه (حتی زیرصفحه‌های عمیق) به فصلِ خودش + ابزارهای هم‌خانواده */
const PAGE_MAP = {
  "index.html":          { ch:"home" },
  "par/evolution.html":  { ch:"ch1" },
  "par/problems.html":   { ch:"ch1", subs:[["par/evolution.html","اطلس ۲۰ ایستگاه و ۲۸ جنگ"],["par/problems.html","ماتریس ۲۴ مشکل"]] },
  "sim.html":            { ch:"ch2", subs:[["sim.html","بازی شهر و شبیه‌ساز ۴۰۰ عامل"],["meet.html","میز دورهمی ۹۰ دقیقه‌ای"],["par/roles.html","۵۱ نقشِ میز"]] },
  "meet.html":           { ch:"ch2", subs:[["sim.html","بازی شهر و شبیه‌ساز ۴۰۰ عامل"],["meet.html","میز دورهمی ۹۰ دقیقه‌ای"],["par/roles.html","۵۱ نقشِ میز"]] },
  "transitions.html":    { ch:"ch3", subs:[["transitions.html","۱۸ گذار، هزینه و نقد ۹ جناح"],["par/two-irans.html","دو ایران"],["par/europe.html","ارائهٔ بین‌المللی"]] },
  "par/two-irans.html":  { ch:"ch3", subs:[["transitions.html","۱۸ گذار، هزینه و نقد ۹ جناح"],["par/two-irans.html","دو ایران"],["par/shared.html","مسیرهای مشترک"]] },
  "par/shared.html":     { ch:"ch3", subs:[["transitions.html","۱۸ گذار، هزینه و نقد ۹ جناح"],["par/two-irans.html","دو ایران"],["par/shared.html","مسیرهای مشترک"]] },
  "par/europe.html":     { ch:"ch3", subs:[["transitions.html","۱۸ گذار، هزینه و نقد ۹ جناح"],["par/europe.html","ارائهٔ بین‌المللی"]] },
  "birds.html":          { ch:"ch4", subs:[["birds.html","سازندهٔ هستهٔ ۵ نفره و ۱۰ نهاد"],["par/gam.html","۲۳ کارتِ «قدمِ امنِ تو»"]] },
  "par/gam.html":        { ch:"ch4", subs:[["birds.html","سازندهٔ هستهٔ ۵ نفره و ۱۰ نهاد"],["par/gam.html","۲۳ کارتِ «قدمِ امنِ تو»"]] },
  "par/data.html":       { ch:"ch5", subs:[["par/data.html","۸۴ ادعا، گراف و ممیزی"],["par/roles.html","کاوشگر ۵۱ نقش"],["poll.html","نبض میز"],["entries.html","فهرست مدخل‌ها"]] },
  "par/roles.html":      { ch:"ch5", subs:[["par/data.html","۸۴ ادعا، گراف و ممیزی"],["par/roles.html","کاوشگر ۵۱ نقش"],["poll.html","نبض میز"],["entries.html","فهرست مدخل‌ها"]] },
  "poll.html":           { ch:"ch5", subs:[["par/data.html","۸۴ ادعا، گراف و ممیزی"],["par/roles.html","کاوشگر ۵۱ نقش"],["poll.html","نبض میز"],["entries.html","فهرست مدخل‌ها"]] },
  "entries.html":        { ch:"ch5", subs:[["par/data.html","۸۴ ادعا، گراف و ممیزی"],["par/roles.html","کاوشگر ۵۱ نقش"],["poll.html","نبض میز"],["entries.html","فهرست مدخل‌ها"]] }
};

const meta = PAGE_MAP[rel] || { ch:"home" };
const curIdx = CHAPTERS.findIndex(c => c.id === meta.ch);

function mount() {
  /* 1. نوار فصل‌های ۵گانهٔ سیمرغ دقیقاً زیر بردکرامب دانش‌سرا */
  if (!document.getElementById("sm-rail-wrap")) {
    const wrap = document.createElement("div");
    wrap.id = "sm-rail-wrap";
    wrap.className = "sm-rail-wrap";
    const rail = document.createElement("nav");
    rail.className = "sm-rail";
    rail.setAttribute("aria-label", "فصل‌های ۵گانهٔ سیمرغ");
    rail.innerHTML = CHAPTERS.map(c => {
      const on = c.id === meta.ch;
      return `<a href="${BASE}${c.href}"${on ? ' class="on" aria-current="page"' : ""}><i>${c.num}</i>${c.title}</a>`;
    }).join("");
    wrap.appendChild(rail);

    if (meta.subs && meta.subs.length > 1) {
      const sub = document.createElement("div");
      sub.className = "sm-subbar";
      sub.innerHTML = `<span>در این فصل:</span>` + meta.subs.map(([u, t]) =>
        `<a href="${BASE}${u}"${u === rel ? ' class="on"' : ""}>${t}</a>`
      ).join("");
      wrap.appendChild(sub);
    }

    const crumbs = document.querySelector(".ds-crumbs");
    if (crumbs && crumbs.parentNode) crumbs.parentNode.insertBefore(wrap, crumbs.nextSibling);
    else document.body.insertBefore(wrap, document.body.firstChild);
  }

  /* 2. فوتر هدایت به گام بعدی در پایین هر صفحهٔ سیمرغ */
  if (!document.getElementById("sm-next")) {
    const prev = curIdx > 0 ? CHAPTERS[curIdx - 1] : null;
    const next = curIdx >= 0 && curIdx < CHAPTERS.length - 1 ? CHAPTERS[curIdx + 1] : null;
    const foot = document.createElement("aside");
    foot.id = "sm-next";
    foot.className = "sm-next";
    foot.setAttribute("aria-label", "ادامهٔ مسیر در سیمرغ");
    foot.innerHTML = `<div class="sm-next-box">
      <div class="sm-next-info">
        <small>${next ? `گام بعدی در مسیرِ سیمرغ (فصل ${next.num})` : "پایانِ ۵ فصلِ سیمرغ — حالا نوبت ساختِ فرداست"}</small>
        <b>${next ? next.title : "کارگاه قانون اساسی و ساختِ فردا (لایهٔ ۴)"}</b>
        <span>${next ? next.desc : "همهٔ شناخت و سازماندهی سیمرغ را به قانون اساسی به زبان ساده و صندلی‌های تخصصی وصل کن."}</span>
      </div>
      <div class="sm-next-btns">
        ${prev ? `<a class="sm-btn" href="${BASE}${prev.href}">→ ${prev.title}</a>` : ""}
        ${next
          ? `<a class="sm-btn pri" href="${BASE}${next.href}">ادامه: ${next.title} ←</a>`
          : `<a class="sm-btn teal" href="${DS_ROOT}sakht/constitution.html">ورود به قانون اساسی به زبان ساده ←</a>`}
        <a class="sm-btn" href="${DS_ROOT}core/hamyari.html">همیاری امروز</a>
      </div>
    </div>`;
    document.body.appendChild(foot);
  }
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
else mount();
})();
