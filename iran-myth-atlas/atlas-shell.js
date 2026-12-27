/* ==========================================================================
   اطلس هستی، حیات و قصه‌های کهن جهان — پوستهٔ مشترک (الگوی سیمرغ)
   ۱) نقشهٔ یگانهٔ ۵ پرسش   ۲) خواندن قدم‌به‌قدم (data-ma-step)
   ۳) گام بعدی در پایان هر فصل   ۴) معنی سادهٔ واژه‌های سخت   ۵) جست‌وجوی فارسیِ نرمال
   ========================================================================== */
(() => {
"use strict";

const fa = n => String(n ?? "").replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

/* ── نرمال‌سازی فارسی (حروف عربی ي/ك، اعراب، نیم‌فاصله و واژه‌های روزمره) ── */
const ALIASES = {
  "نوح": "طوفان سیل کشتی ورجمکرد زیوسودرا اوتناپیشتیم",
  "موسی": "سبد نیل سارگون فرعون خواب",
  "یوسف": "سیاوش سودابه زلیخا پوتیفار پیراهن چاه یعقوب",
  "یعقوب": "جمشید کور گریه یوسف",
  "سیندرلا": "ماه‌پیشانی ماه پیشانی کفش",
  "ادیپ": "رستم سهراب سرنوشت پیشگویی",
  "ادیسه": "سندباد هفت‌خوان سفر بازگشت",
  "ابراهیم": "آتش نمرود سیاوش سیتا قربانی",
  "ققنوس": "سیمرغ پرنده جاودانه",
  "اژدها": "ضحاک فریدون تیامت وریترا"
};

function normFa(s) {
  return String(s || "")
    .toLowerCase()
    .replace(/[يى]/g, "ی")
    .replace(/ك/g, "ک")
    .replace(/[ۀة]/g, "ه")
    .replace(/[أإآ]/g, "ا")
    .replace(/ؤ/g, "و")
    .replace(/[ً-ٰٟٔ]/g, "")
    .replace(/[‌‍­]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function expandSearchTerms(rawQuery) {
  const q = normFa(rawQuery);
  if (!q) return [];
  const terms = [q];
  Object.keys(ALIASES).forEach(k => {
    const nk = normFa(k);
    if (q.includes(nk) || nk.includes(q)) {
      ALIASES[k].split(" ").forEach(w => terms.push(normFa(w)));
    }
  });
  return [...new Set(terms)];
}

/* ── نقشهٔ یگانهٔ ۵ پرسش اطلس ── */
const CHAPTERS = [
  { id: "home",    num: "",  title: "خانه",            q: "داستان ما از کجا شروع شد؟",                       hash: "#home" },
  { id: "cosmos",  num: "۱", title: "کیهان و حیات",    q: "از بیگ‌بنگ تا نخستین قصه‌گو چه گذشت؟",             hash: "#cosmos" },
  { id: "stories", num: "۲", title: "قصه‌های جهان",    q: "قصه‌هایی که می‌شناسیم قبلاً در کجا بوده‌اند؟",      hash: "#stories" },
  { id: "funnel",  num: "۳", title: "قیف و شبکه",      q: "هر قصه از کدام قوم به کدام قوم رفته؟",             hash: "#funnel" },
  { id: "lands",   num: "۴", title: "سرزمین‌ها و ادیان", q: "قصه‌های یک سرزمین و نام‌هایش از کجا آمده‌اند؟",    hash: "#lands" },
  { id: "sources", num: "۵", title: "از کجا معلوم؟",    q: "این حرف‌ها چقدر سند دارد؟",                        hash: "#sources" }
];

/* ── ۱: نوار فصل‌ها + تغییر تم ── */
function mountRail(activeId) {
  const host = document.getElementById("ma-rail-wrap");
  if (!host) return;
  const cur = activeId === "story" ? "stories" : (activeId || "home");
  const isDark = document.documentElement.getAttribute("data-theme") === "dark";
  const isLite = document.documentElement.classList.contains("obs-lite");
  host.innerHTML = `
    <div class="ma-rail-inner">
      <nav class="ma-rail" aria-label="فصل‌های اطلس">
        ${CHAPTERS.map(c => `
          <a href="${c.hash}" data-ch="${c.id}" title="${esc(c.q)}"${c.id === cur ? ' class="on" aria-current="page"' : ""}>
            ${c.num ? `<i>${c.num}</i>` : ""}${esc(c.title)}
          </a>
        `).join("")}
      </nav>
      <button type="button" class="obs-lite-btn" id="ma-lite-toggle" aria-pressed="${isLite}" title="حالت سبک برای اینترنت ضعیف و بدون انیمیشن">
        ${isLite ? "سبک: روشن" : "حالت سبک"}
      </button>
      <button type="button" class="ma-theme-btn" id="ma-theme-toggle" title="تغییر حالت روشن و تاریک" aria-label="تغییر حالت روشن و تاریک">
        ${isDark ? "☀ روشن" : "☾ تاریک"}
      </button>
    </div>`;

  const rail = host.querySelector(".ma-rail");
  const on = rail && rail.querySelector(".on");
  if (on && rail.scrollWidth > rail.clientWidth) {
    rail.scrollLeft += on.getBoundingClientRect().left - rail.getBoundingClientRect().left - (rail.clientWidth - on.offsetWidth) / 2;
  }

  const liteBtn = document.getElementById("ma-lite-toggle");
  if (liteBtn) {
    liteBtn.addEventListener("click", () => {
      const next = !document.documentElement.classList.contains("obs-lite");
      document.documentElement.classList.toggle("obs-lite", next);
      try { localStorage.setItem("obs-lite", next ? "1" : "0"); } catch (_) {}
      liteBtn.setAttribute("aria-pressed", String(next));
      liteBtn.textContent = next ? "سبک: روشن" : "حالت سبک";
    });
  }

  const btn = document.getElementById("ma-theme-toggle");
  if (btn) {
    btn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("ma-theme", next); } catch (_) {}
      btn.textContent = next === "dark" ? "☀ روشن" : "☾ تاریک";
    });
  }
}

/* ── ۲: خواندن قدم‌به‌قدم برای صفحه‌های بلند (data-ma-step) ── */
function mountSteps(container) {
  if (!container) return;
  container.querySelectorAll(":scope > .ma-steps, :scope > .ma-pager").forEach(el => el.remove());
  const marks = [...container.querySelectorAll(":scope > [data-ma-step]")];
  if (marks.length < 2) return;

  const nav = document.createElement("nav");
  nav.className = "ma-steps";
  nav.setAttribute("aria-label", "بخش‌های این صفحه");
  container.insertBefore(nav, marks[0]);

  const pager = document.createElement("div");
  pager.className = "ma-pager";
  marks[marks.length - 1].after(pager);

  let at = 0;
  let all = false;

  nav.innerHTML = `<ol class="ma-steps-ol">${marks.map((m, i) => `<li><button type="button" data-i="${i}"><i>${fa(i + 1)}</i>${esc(m.dataset.maStep)}</button></li>`).join("")}</ol><button type="button" class="ma-all"></button>`;

  function draw() {
    marks.forEach((m, i) => {
      if (all || i === at) m.removeAttribute("hidden");
      else m.setAttribute("hidden", "");
    });
    nav.querySelectorAll("button[data-i]").forEach((b, i) => {
      if (!all && i === at) b.setAttribute("aria-current", "step");
      else b.removeAttribute("aria-current");
    });
    nav.querySelector(".ma-all").textContent = all ? "قدم‌به‌قدم نشان بده" : "همه را یک‌جا نشان بده";
    pager.hidden = all;
    pager.innerHTML =
      (at > 0 ? `<button type="button" class="ma-btn" data-go="${at - 1}">→ ${esc(marks[at - 1].dataset.maStep)}</button>` : "<span></span>") +
      `<small>${fa(at + 1)} از ${fa(marks.length)}</small>` +
      (at < marks.length - 1 ? `<button type="button" class="ma-btn pri" data-go="${at + 1}">بعدی: ${esc(marks[at + 1].dataset.maStep)} ←</button>` : "<span></span>");

    const on = nav.querySelector('[aria-current="step"]');
    const ol = nav.querySelector("ol");
    if (on && ol && ol.scrollWidth > ol.clientWidth) {
      ol.scrollLeft += on.getBoundingClientRect().left - ol.getBoundingClientRect().left - (ol.clientWidth - on.offsetWidth) / 2;
    }
    window.dispatchEvent(new Event("resize"));
  }

  nav.addEventListener("click", e => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.i !== undefined) { at = Number(b.dataset.i); all = false; draw(); }
    else { all = !all; draw(); }
  });
  pager.addEventListener("click", e => {
    const b = e.target.closest("[data-go]");
    if (!b) return;
    at = Number(b.dataset.go);
    all = false;
    draw();
    const y = nav.getBoundingClientRect().top + window.scrollY - 58;
    if (window.scrollY > y) window.scrollTo({ top: Math.max(0, y), behavior: "smooth" });
  });

  draw();
}

/* ── ۳: کارت «گام بعدی» در پایان هر فصل ── */
function renderNextHtml(chapterId) {
  const idx = CHAPTERS.findIndex(c => c.id === chapterId);
  if (idx < 0 || chapterId === "home") return "";
  const next = CHAPTERS[idx + 1] || CHAPTERS[1];
  const label = CHAPTERS[idx + 1] ? "پرسش بعدی" : "از اولِ مسیر دوباره ببین:";
  return `
    <aside class="ma-next" aria-label="ادامهٔ مسیر">
      <a class="ma-go" href="${next.hash}">
        <small>${label}</small>
        <b>${esc(next.q)}</b>
        <span>${esc(next.title)} ←</span>
      </a>
    </aside>`;
}

/* ── ۴: واژه‌های سخت، به زبان ساده (یک ضربه) ── */
const TERMS = [
  ["موتیف", "کوچک‌ترین آجرِ تکرارشونده در قصه‌ها؛ مثل «گذر از آتش»، «کودک در سبد روی رودخانه» یا «نقطه‌ضعف در پاشنه/چشم»."],
  ["تیپ ATU|ATU", "نظام جهانیِ شماره‌گذاری قصه‌های عامیانه (آرنه–تامپسون–اوتر)؛ مثل ATU 510A برای خانوادهٔ سیندرلا و ماه‌پیشانی."],
  ["برزکین", "پژوهشگر روس که بیش از ۳٬۰۰۰ بن‌مایهٔ اسطوره‌ای را در سراسر پنج قاره روی نقشه و در زمان ردیابی کرده است."],
  ["تامپسون", "استیث تامپسون، سازندهٔ فهرست بزرگ بن‌مایه‌های قصه‌های جهان (Motif-Index)."],
  ["مارزلف", "اولریش مارزلف، پژوهشگر آلمانیِ فهرست علمی قصه‌های عامیانهٔ فارسی."],
  ["اوستا", "کهن‌ترین متن مکتوب بازمانده از سنت ایران باستان (ریشه در هزارهٔ دوم و اول پیش از میلاد)."],
  ["وَرِ گرم", "آزمون حقوقی-دینی با آتش در ایران باستان برای اثبات بی‌گناهی (چون گذر سیاوش از کوه آتش)."],
  ["دی‌ان‌ای باستانی|DNA باستانی|aDNA", "مادهٔ ژنتیکی استخراج‌شده از استخوان‌های هزاران سال پیش که مسیر مهاجرت و خویشاوندی اقوام را بدون حدس نشان می‌دهد."],
  ["لوکا|LUCA", "آخرین نیای مشترکِ همهٔ جانداران زندهٔ امروز روی زمین (حدود ۳٫۸ میلیارد سال پیش)."],
  ["تابش زمینه کیهانی|CMB", "نخستین نوری که ۳۸۰ هزار سال پس از بیگ‌بنگ در کیهان آزاد شد و هنوز در آسمان قابل اندازه‌گیری است."],
  ["جیمز وب|JWST", "قدرتمندترین تلسکوپ فضایی کنونی که نورِ کهکشان‌های کمتر از ۳۰۰ میلیون سال پس از بیگ‌بنگ را ثبت کرده است."],
  ["انقراض پرمین", "بزرگ‌ترین انقراض تاریخ زمین (۲۵۲ میلیون سال پیش) که حدود ۹۶٪ گونه‌های دریایی را از میان برد."],
  ["تتیس", "اقیانوس کهنی که میلیون‌ها سال پیش میان قاره‌ها بود و با بسته شدنش فلات ایران، زاگرس و البرز سر برآوردند."],
  ["انتقال فرهنگی", "وقتی قصه‌ای از طریق تجارت، همسایگی یا مهاجرت از یک قوم به قوم دیگر می‌رود و رنگِ بومی می‌گیرد."],
  ["ریشه مشترک", "وقتی دو قوم (مثلاً ایران و هند باستان) قصه‌ای را از یک نیای زبانی و فرهنگیِ کهن‌تر به ارث برده‌اند."],
  ["پیدایش مستقل", "وقتی دو جامعهٔ دور از هم، بدون تماس مستقیم، به دلیل تجربهٔ انسانیِ مشترک قصه‌ای شبیه هم می‌سازند."],
  ["ریشه‌شناسی نام", "بررسی اینکه نام یک قهرمان یا ایزد (مثل جمشید، فریدون یا سیمرغ) در زبان‌های کهن‌تر چه معنا و صورتی داشته است."],
  ["سفاریا|Sefaria", "کتابخانهٔ باز و دیجیتالِ متون کهن یهودی (تورات، تلمود و میدراش) با نشانی دقیق هر آیه."],
  ["گنجور", "پایگاه باز شعر فارسی که ابیات اصلی شاهنامه و متون کلاسیک را برای استناد مستقیم در دسترس می‌گذارد."],
  ["پلیادس|Pleiades", "فرهنگ جغرافیایی علمیِ مکان‌های جهان باستان با مختصات دقیق باستان‌شناسی."]
].map(([k, d]) => ({ keys: k.split("|"), d }));

const KEY = {};
TERMS.forEach(t => t.keys.forEach(k => { KEY[k] = t; }));
const TERM_RX = new RegExp("(^|[\\s«(؛،:.–—/])(" + Object.keys(KEY).sort((a, b) => b.length - a.length).map(k => k.replace(/[-]/g, "\\-")).join("|") + ")(?=$|[\\s»)؛،:.؟!–—/])");
const NO_TERM = "a,button,summary,h1,h2,h3,h4,label,svg,script,style,textarea,select,option,input,.ma-term,.ma-steps,.ma-next,.ma-rail-wrap,[data-no-term]";

function annotateTerms(root) {
  if (!root) return;
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: n => n.data.length > 2 && n.parentElement && !n.parentElement.closest(NO_TERM) && TERM_RX.test(n.data) ? 1 : 3
  });
  const hits = [];
  while (w.nextNode()) hits.push(w.currentNode);
  const used = new Set();
  hits.forEach(n => {
    const m = TERM_RX.exec(n.data);
    if (!m) return;
    const t = KEY[m[2]];
    if (!t || used.has(t)) return;
    used.add(t);
    const mid = n.splitText(m.index + m[1].length);
    mid.splitText(m[2].length);
    const b = document.createElement("button");
    b.type = "button";
    b.className = "ma-term";
    b.textContent = m[2];
    b.title = "معنی ساده";
    mid.replaceWith(b);
  });
}

let pop = null;
function closePop() { if (pop) { pop.remove(); pop = null; } }
document.addEventListener("click", e => {
  const b = e.target.closest && e.target.closest(".ma-term");
  if (!b) { if (pop && !pop.contains(e.target)) closePop(); return; }
  e.preventDefault();
  e.stopPropagation();
  const same = pop && pop._for === b;
  closePop();
  if (same) return;
  const t = KEY[b.textContent];
  if (!t) return;
  pop = document.createElement("div");
  pop.className = "ma-pop";
  pop.setAttribute("role", "status");
  pop._for = b;
  pop.innerHTML = `<b>${esc(b.textContent)}</b><p>${esc(t.d)}</p>`;
  document.body.appendChild(pop);
  const r = b.getBoundingClientRect();
  const W = document.documentElement.clientWidth;
  const left = Math.max(10, Math.min(W - pop.offsetWidth - 10, r.left + r.width / 2 - pop.offsetWidth / 2));
  const below = r.bottom + pop.offsetHeight + 12 < window.innerHeight;
  pop.style.left = left + window.scrollX + "px";
  pop.style.top = (below ? r.bottom + 8 : r.top - pop.offsetHeight - 8) + window.scrollY + "px";
}, true);

document.addEventListener("keydown", e => {
  if (e.key === "Escape") closePop();
  const tab = e.target.closest && e.target.closest('[role="tab"]');
  if (tab && /^Arrow(Left|Right)$/.test(e.key)) {
    const all = [...tab.parentElement.querySelectorAll('[role="tab"]')];
    const dir = (e.key === "ArrowLeft") ? 1 : -1;
    const next = all[(all.indexOf(tab) + dir + all.length) % all.length];
    if (next && next !== tab) { e.preventDefault(); next.focus(); next.click(); }
  }
});

/* Restore saved theme cleanly before paint */
try {
  const saved = localStorage.getItem("ma-theme");
  if (saved === "dark" || saved === "light") document.documentElement.setAttribute("data-theme", saved);
  if (localStorage.getItem("obs-lite") === "1") document.documentElement.classList.add("obs-lite");
} catch (_) {}

window.AtlasShell = {
  CHAPTERS,
  fa,
  esc,
  normFa,
  expandSearchTerms,
  mountRail,
  mountSteps,
  renderNextHtml,
  annotateTerms
};
})();
