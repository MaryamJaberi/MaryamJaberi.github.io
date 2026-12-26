/* سیمرغ — پوستهٔ مشترک همهٔ صفحه‌ها
   ۱) نوار فصل‌ها و صفحه‌های هم‌فصل   ۲) راه برگشت به صفحهٔ قبلی   ۳) گام بعدی در پایین صفحه
   ۴) خواندنِ قدم‌به‌قدم برای صفحه‌های بلند (data-sm-step)   ۵) معنی سادهٔ واژه‌های سخت با یک ضربه
   هیچ چیزی از کاربر ذخیره یا ارسال نمی‌شود. راهنمای استفاده: README-ux.md در همین پوشه. */
(() => {
"use strict";
if (window.__SM_SHELL) return;
window.__SM_SHELL = 1;

const s = document.currentScript;
const BASE = (s && s.src || "").replace(/simorgh-shell\.js.*$/, "");
if (!BASE) return;
const DS_ROOT = BASE.replace(/simorgh\/$/, "");
const EN = (document.documentElement.lang || "fa").startsWith("en");
const fa = n => EN ? String(n) : String(n).replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
const $$ = (q, r = document) => [...r.querySelectorAll(q)];

function relOf(url) {
  try {
    const u = new URL(url, location.href), b = new URL(BASE);
    if (u.origin !== b.origin || !u.pathname.startsWith(b.pathname)) return null;
    let p = decodeURIComponent(u.pathname.slice(b.pathname.length));
    if (!p || p.endsWith("/")) p += "index.html";
    return p;
  } catch (_) { return null; }
}
const rel = relOf(location.href) || "index.html";

/* ── نقشهٔ یگانهٔ سیمرغ: هر صفحه فقط همین‌جا تعریف می‌شود ── */
const CHAPTERS = [
  { id:"home", num:"",  title:"خانه",         q:"سیمرغ چیست؟", pages:[["index.html","خانهٔ سیمرغ","ایدهٔ اصلی در یک تصویر"]] },
  { id:"ch1",  num:"۱", title:"چه گذشت؟",     q:"چطور به این‌جا رسیدیم؟", pages:[
      ["par/evolution.html","داستان میز","۱۵ ایستگاه از صفویه تا امروز، و ۵ آیندهٔ ممکن"],
      ["par/two-irans.html","دو ایران","ریشهٔ پانصدسالهٔ قدرت روحانیت"],
      ["par/shared.html","ایرانیان و اسرائیلی‌ها","۴۷ سال دشمنی در برابر ۲۶۰۰ سال پیوند"]] },
  { id:"ch2",  num:"۲", title:"چرا قفل است؟", q:"اگر بیشترمان ناراضی هستیم، چرا چیزی عوض نمی‌شود؟", pages:[
      ["sim.html","بازی و شبیه‌ساز","خودت امتحان کن سکوت چطور می‌شکند"],
      ["par/roles.html","۵۱ نقش میز","چه کسانی دور این میز نشسته‌اند"],
      ["meet.html","دورهمی ۹۰ دقیقه‌ای","همین بازی با دوستان، آنلاین یا حضوری"]] },
  { id:"ch3",  num:"۳", title:"از کدام راه؟", q:"کدام راه کم‌هزینه‌تر است؟", pages:[
      ["transitions.html","۱۸ کشور و ۵ مسیر","تجربهٔ دیگران، هزینهٔ هر راه و نقد مخالفان"],
      ["par/problems.html","نقشهٔ ۲۴ مشکل","کدام مشکل چه جور پاسخی می‌خواهد"],
      ["par/europe.html","ارائه برای اروپا","۱۴ اسلاید فارسی و انگلیسی"]] },
  { id:"ch4",  num:"۴", title:"سهم من",       q:"منِ معمولی چه کار امنی می‌توانم بکنم؟", pages:[
      ["par/gam.html","کارت قدم تو","۲۳ کارت؛ کارت خودت را پیدا کن"],
      ["birds.html","گروه پنج‌نفره","۳۰ نقش سازنده و ۱۰ نهادی که نداریم"]] },
  { id:"ch5",  num:"۵", title:"از کجا معلوم؟", q:"این حرف‌ها چقدر سند دارد؟", pages:[
      ["par/data.html","شواهد و نقد خودمان","۸۴ ادعا با منبع و راه رد کردنش"],
      ["poll.html","نبض میز","یک پرسش ناشناس در ماه"],
      ["entries.html","همهٔ مدخل‌ها","فهرست کامل برای جست‌وجو"]] }
];
/* صفحه‌هایی که در نوار نیستند ولی به فصلی تعلق دارند */
const EXTRA = {
  "par/docs/didgah.html":"ch5", "par/docs/manabe.html":"ch5", "par/docs/masterplan.html":"ch5",
  "par/docs/qa-europe.html":"ch5", "par/docs/qa-site.html":"ch5"
};
const chOf = p => CHAPTERS.find(c => c.pages.some(x => x[0] === p)) || CHAPTERS.find(c => c.id === EXTRA[p]) || null;
const pageOf = p => { const c = chOf(p); return c && c.pages.find(x => x[0] === p); };
const cur = chOf(rel) || CHAPTERS[0];
const curIdx = CHAPTERS.indexOf(cur);

const EN_PAGES = [["par/en/index.html","Overview"],["par/en/gam.html","What is your card?"],["par/en/shared.html","Iranians and Israelis"],["par/en/library.html","How do we know?"]];

/* ── ۱ و ۲: نوار بالا ── */
function mountRail() {
  if (document.getElementById("sm-rail-wrap")) return;
  const wrap = document.createElement("div");
  wrap.id = "sm-rail-wrap"; wrap.className = "sm-rail-wrap";
  if (EN) {
    wrap.innerHTML = `<nav class="sm-rail" aria-label="Simorgh in English">` +
      EN_PAGES.map(([u,t]) => `<a href="${BASE}${u}"${u === rel ? ' class="on" aria-current="page"' : ""}>${t}</a>`).join("") +
      `<a href="${BASE}index.html" lang="fa" dir="rtl">فارسی</a></nav>`;
  } else {
    let h = `<nav class="sm-rail" aria-label="فصل‌های سیمرغ">` + CHAPTERS.map(c =>
      `<a href="${BASE}${c.pages[0][0]}" title="${c.q}"${c === cur ? ' class="on" aria-current="true"' : ""}>${c.num ? `<i>${c.num}</i>` : ""}${c.title}</a>`).join("") + `</nav>`;
    const from = document.referrer ? relOf(document.referrer) : null;
    const fp = from && from !== rel ? pageOf(from) : null;
    const back = fp && chOf(from) !== cur && from !== "index.html"
      ? `<a class="sm-back" href="${BASE}${from}" data-sm-back>→ برگشت به «${fp[1]}»</a>` : "";
    if (cur.pages.length > 1 || back) {
      h += `<nav class="sm-subbar" aria-label="صفحه‌های این فصل">` + (cur.pages.length > 1 ? cur.pages.map(([u,t]) =>
        `<a href="${BASE}${u}"${u === rel ? ' class="on" aria-current="page"' : ""}>${t}</a>`).join("") : "") + back + `</nav>`;
    }
    wrap.innerHTML = h;
  }
  const crumbs = document.querySelector(".ds-crumbs");
  if (crumbs && crumbs.parentNode) crumbs.parentNode.insertBefore(wrap, crumbs.nextSibling);
  else document.body.insertBefore(wrap, document.body.firstChild);
  const b = wrap.querySelector("[data-sm-back]");
  if (b) b.addEventListener("click", e => { if (history.length > 1) { e.preventDefault(); history.back(); } });
  $$(".sm-rail,.sm-subbar", wrap).forEach(r => {
    const on = r.querySelector(".on");
    if (on && r.scrollWidth > r.clientWidth) r.scrollLeft += on.getBoundingClientRect().left - r.getBoundingClientRect().left - (r.clientWidth - on.offsetWidth) / 2;
  });
}

/* ── ۳: گام بعدی ── */
function mountNext() {
  if (document.getElementById("sm-next") || EN || rel === "index.html") return;
  const next = CHAPTERS[curIdx + 1];
  const mates = cur.pages.filter(p => p[0] !== rel);
  const foot = document.createElement("aside");
  foot.id = "sm-next"; foot.className = "sm-next";
  foot.setAttribute("aria-label", "ادامهٔ مسیر");
  const main = next
    ? `<a class="sm-go" href="${BASE}${next.pages[0][0]}"><small>پرسش بعدی</small><b>${next.q}</b><span>${next.pages[0][1]} ←</span></a>`
    : `<a class="sm-go" href="${DS_ROOT}sakht/constitution.html"><small>مسیر سیمرغ تمام شد. حالا ساختن:</small><b>اگر فردا قرار بود قانون اساسی بنویسیم، چه می‌نوشتیم؟</b><span>قانون اساسی به زبان ساده ←</span></a>`;
  foot.innerHTML = main + (mates.length && cur.id !== "home"
    ? `<div class="sm-mates"><small>یا در همین فصل بمان:</small>${mates.map(([u,t,d]) => `<a href="${BASE}${u}"><b>${t}</b><span>${d}</span></a>`).join("")}</div>` : "");
  const anchor = document.querySelector("main") || document.body.lastElementChild;
  const host = $$("#sm-end")[0];
  if (host) host.replaceWith(foot); else document.body.appendChild(foot);
}

/* ── ۴: خواندن قدم‌به‌قدم ── */
function mountSteps() {
  const marks = $$("[data-sm-step]");
  if (marks.length < 2) return;
  const box = marks[0].parentNode;
  const nav = document.createElement("nav");
  nav.className = "sm-steps"; nav.setAttribute("aria-label", EN ? "Parts of this page" : "بخش‌های این صفحه");
  box.insertBefore(nav, marks[0]);
  const steps = marks.filter(m => m.parentNode === box).map((m, i) => {
    const w = document.createElement("div");
    w.className = "sm-step"; w.id = "sm-s" + (i + 1);
    box.insertBefore(w, m);
    let n = m;
    do { const nx = n.nextSibling; w.appendChild(n); n = nx; }
    while (n && !(n.nodeType === 1 && (n.hasAttribute("data-sm-step") || n.hasAttribute("data-sm-after") || n.classList.contains("sm-step"))));
    return { w, label: m.dataset.smStep };
  });
  let at = 0, all = false;
  const L = EN ? { all:"Show everything", one:"One part at a time", prev:"Back", next:"Next" } : { all:"همه را یک‌جا نشان بده", one:"قدم‌به‌قدم نشان بده", prev:"قبلی", next:"بعدی" };
  nav.innerHTML = `<ol>${steps.map((x, i) => `<li><button type="button" data-i="${i}"><i>${fa(i + 1)}</i>${x.label}</button></li>`).join("")}</ol><button type="button" class="sm-all"></button>`;
  const pager = document.createElement("div");
  pager.className = "sm-pager";
  steps[steps.length - 1].w.after(pager);
  function draw() {
    steps.forEach((x, i) => {
      if (all || i === at) x.w.removeAttribute("hidden"); else x.w.setAttribute("hidden", "until-found");
    });
    $$("button[data-i]", nav).forEach((b, i) => { b.toggleAttribute("aria-current", !all && i === at); if (!all && i === at) b.setAttribute("aria-current", "step"); });
    nav.querySelector(".sm-all").textContent = all ? L.one : L.all;
    pager.hidden = all;
    const arrowP = EN ? "← " : "→ ", arrowN = EN ? " →" : " ←";
    pager.innerHTML = (at > 0 ? `<button type="button" class="sm-btn" data-go="${at - 1}">${arrowP}${steps[at - 1].label}</button>` : "<span></span>") +
      `<small>${fa(at + 1)} / ${fa(steps.length)}</small>` +
      (at < steps.length - 1 ? `<button type="button" class="sm-btn pri" data-go="${at + 1}">${L.next}: ${steps[at + 1].label}${arrowN}</button>` : "<span></span>");
    const on = nav.querySelector('[aria-current="step"]'), ol = nav.querySelector("ol");
    if (on && ol.scrollWidth > ol.clientWidth) ol.scrollLeft += on.getBoundingClientRect().left - ol.getBoundingClientRect().left - (ol.clientWidth - on.offsetWidth) / 2;
    window.dispatchEvent(new Event("resize"));
  }
  function go(i, push) {
    at = i; all = false; draw();
    if (push) { try { history.pushState({ sm: i }, "", "#sm-s" + (i + 1)); } catch (_) {} }
    const y = nav.getBoundingClientRect().top + scrollY - 56;
    if (scrollY > y) scrollTo({ top: y });
  }
  nav.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.i) go(+b.dataset.i, true); else { all = !all; draw(); }
  });
  pager.addEventListener("click", e => { const b = e.target.closest("[data-go]"); if (b) { go(+b.dataset.go, true); steps[at].w.setAttribute("tabindex", "-1"); steps[at].w.focus({ preventScroll:true }); } });
  function toHash() {
    let id = ""; try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) {}
    if (!id) { if (!all) { at = 0; draw(); } return; }
    const m = /^sm-s(\d+)$/.exec(id);
    if (m && steps[m[1] - 1]) { go(m[1] - 1); return; }
    const t = document.getElementById(id); if (!t) return;
    const i = steps.findIndex(x => x.w.contains(t));
    if (i >= 0 && !all && i !== at) { at = i; draw(); }
    openAround(t); t.scrollIntoView();
  }
  steps.forEach((x, i) => x.w.addEventListener("beforematch", () => { at = i; setTimeout(draw, 0); }));
  addEventListener("hashchange", toHash); addEventListener("popstate", toHash);
  draw(); if (location.hash) setTimeout(toHash, 0);
}
/* زبانهٔ انتخاب‌شده در گوشی همیشه دیده شود */
function showTab(b) {
  const r = b && b.parentElement; if (!r || r.scrollWidth <= r.clientWidth) return;
  r.scrollLeft += b.getBoundingClientRect().left - r.getBoundingClientRect().left - (r.clientWidth - b.offsetWidth) / 2;
}
function mountTabs() {
  const Q = '[role=tab]';
  $$(Q).forEach(b => new MutationObserver(() => { if (b.getAttribute("aria-selected") === "true") showTab(b); }).observe(b, { attributes:true, attributeFilter:["aria-selected"] }));
  $$(Q + '[aria-selected="true"]').forEach(showTab);
  document.addEventListener("keydown", e => {
    const b = e.target.closest && e.target.closest(Q); if (!b || !/^Arrow(Left|Right)$/.test(e.key)) return;
    const all = $$(Q, b.parentElement), rtl = getComputedStyle(b.parentElement).direction === "rtl";
    const n = all[(all.indexOf(b) + ((e.key === "ArrowLeft") === rtl ? 1 : -1) + all.length) % all.length];
    if (n && n !== b && !e.defaultPrevented) { e.preventDefault(); n.focus(); n.click(); }
  });
}
function openAround(t) { for (let e = t; e; e = e.parentElement) if (e.tagName === "DETAILS") e.open = true; }

/* ── ۵: واژه‌های سخت، به زبان ساده ── */
const S = "soc/#";
const TERMS = [
  ["تلهٔ سکوت", "هر کس ساکت می‌ماند چون خیال می‌کند بقیه با او هم‌نظر نیستند یا همراهی نمی‌کنند. نتیجه: همه با هم ساکت می‌مانند.", S+"preference-falsification"],
  ["ترجیح پنهان|ترجیحِ پنهان|تحریف ترجیحات", "نظری که آدم در جمع نمی‌گوید و به‌جایش چیز بی‌خطرتری می‌گوید.", S+"preference-falsification"],
  ["تعادل نش", "حالتی که هیچ‌کس با عوض کردنِ تنهاییِ کارش سود نمی‌برد؛ برای همین همه همان‌جا می‌مانند، حتی اگر حالت بهتری هم باشد.", S+"gt-explainer-nash-and-classic-games"],
  ["شکار گوزن|شکار گوزنِ", "بازیِ اعتماد: اگر همه با هم بیایند سود بزرگ است؛ اگر تنها بیایی ضرر می‌کنی. پس هر کس به سود کوچکِ مطمئن راضی می‌شود.", S+"gt-explainer-nash-and-classic-games"],
  ["نقطهٔ کانونی|نقطه کانونی", "نشانه‌ای که همه بدون قرار قبلی روی آن جمع می‌شوند؛ مثل «زیر ساعت میدان».", S+"coordination-focal-points"],
  ["BATNA", "بهترین کاری که یک طرف می‌تواند بکند اگر توافقی نشود. هر چه این گزینه بهتر باشد، کمتر کوتاه می‌آید."],
  ["شپلی", "روشی برای اندازه‌گرفتن اینکه حضور هر طرف چقدر در پیش رفتن کار اثر دارد. این‌جا برآورد مدل است، نه اندازه‌گیری."],
  ["زیان‌گریزی", "از دست دادن بیشتر درد دارد تا به دست آوردنِ همان‌قدر لذت؛ پس آدم‌ها کمتر خطر می‌کنند."],
  ["سواری مجانی", "وقتی از نتیجهٔ کار جمعی سود می‌بری ولی هزینه‌اش را به بقیه می‌سپاری."],
  ["آبشار اطلاعاتی|آبشارِ اطلاعاتی", "وقتی دیدن چند نفر اول باعث می‌شود نفر بعدی هم جرئت کند، و همین‌طور تا آخر."],
  ["آستانهٔ همراهی|مدل آستانه", "اینکه هر کس باید چند نفر دیگر را ببیند تا خودش هم راه بیفتد.", S+"threshold-models-of-collective-behaviour"],
  ["اجماع سلبی", "توافق روی آنچه نمی‌خواهیم."],
  ["اجماع ایجابی", "توافق روی آنچه می‌خواهیم."],
  ["گذار میثاقی|گذارِ میثاقی", "تغییری که گروه‌های مختلف پیش از آن روی چند قاعدهٔ حداقلی توافق کرده و نوشته باشند."],
  ["عدالت انتقالی", "رسیدگی به جنایت‌های گذشته بعد از تغییر، با دادگاه و حقیقت‌یابی و بدون انتقام."],
  ["شرط ابطال", "جواب این پرسش: چه مدرکی اگر پیدا شود، این حرف غلط است؟"],
  ["تورم نقطه‌به‌نقطه|تورمِ نقطه‌به‌نقطه", "قیمت این ماه در برابر همین ماهِ سال پیش."],
  ["نامتقارنی اطلاعاتی", "یک طرف خیلی بیشتر از طرف دیگر می‌داند."],
  ["کوهورت", "گروهی که در یک دوره به دنیا آمده‌اند؛ مثل دهه‌شصتی‌ها."],
  ["پیش‌مرگ|Pre-mortem|Pre-Mortem", "پیش از شروع فرض می‌کنیم کار شکست خورده و می‌پرسیم: چرا؟"],
  ["بهار دروغین", "وقتی حاکم می‌رود و همه جشن می‌گیرند، ولی استبداد با چهرهٔ تازه برمی‌گردد."],
  ["اتحاد سرخ‌وسیاه|اتحاد سرخ‌وسیاهِ", "همکاری بخشی از چپ‌ها با نیروهای مذهبی علیه شاه."],
  ["NAVCO", "پایگاه دادهٔ دانشگاهیِ خیزش‌های مدنی و مسلحانهٔ جهان."],
  ["ترنسکریپت", "متنِ نوشته‌شدهٔ حرف‌های یک ویدیو."]
].map(([k, d, u]) => ({ keys:k.split("|"), d, u }));
const KEY = {}; TERMS.forEach(t => t.keys.forEach(k => KEY[k] = t));
const RX = new RegExp("(^|[\\s«(؛،:.–—/])(" + Object.keys(KEY).sort((a, b) => b.length - a.length).map(k => k.replace(/[-]/g, "\\-")).join("|") + ")(?=$|[\\s»)؛،:.؟!–—/])");
const NO = "a,button,summary,h1,h2,h3,h4,label,svg,script,style,textarea,select,option,table,.sm-term,.sm-steps,.sm-next,.sm-rail-wrap,.src-pill,[data-no-term]";
function annotate(root) {
  if (EN || !root || (root.closest && root.closest(NO))) return;
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: n =>
    n.data.length > 3 && n.parentElement && !n.parentElement.closest(NO) && RX.test(n.data) ? 1 : 3 });
  const hits = []; while (w.nextNode()) hits.push(w.currentNode);
  hits.forEach(n => {
    const m = RX.exec(n.data); if (!m) return;
    const t = KEY[m[2]], scope = n.parentElement.closest(".sm-step,.panel,main > section,main") || document.body;
    if ($$(".sm-term", scope).some(b => KEY[b.textContent] === t)) return;
    const mid = n.splitText(m.index + m[1].length); mid.splitText(m[2].length);
    const b = document.createElement("button");
    b.type = "button"; b.className = "sm-term"; b.textContent = m[2]; b.title = "معنی ساده";
    mid.replaceWith(b);
  });
}
let pop;
function closePop() { if (pop) { pop.remove(); pop = null; } }
document.addEventListener("click", e => {
  const b = e.target.closest && e.target.closest(".sm-term");
  if (!b) { if (pop && !pop.contains(e.target)) closePop(); return; }
  e.preventDefault(); e.stopPropagation();
  const same = pop && pop._for === b; closePop(); if (same) return;
  const t = KEY[b.textContent]; if (!t) return;
  pop = document.createElement("div"); pop.className = "sm-pop"; pop.setAttribute("role", "status"); pop._for = b;
  pop.innerHTML = `<b>${b.textContent}</b><p>${t.d}</p>${t.u ? `<a href="${DS_ROOT}${t.u}">بیشتر در ویکی ←</a>` : ""}`;
  document.body.appendChild(pop);
  const r = b.getBoundingClientRect(), W = document.documentElement.clientWidth;
  const left = Math.max(10, Math.min(W - pop.offsetWidth - 10, r.left + r.width / 2 - pop.offsetWidth / 2));
  const below = r.bottom + pop.offsetHeight + 12 < innerHeight;
  pop.style.left = left + scrollX + "px";
  pop.style.top = (below ? r.bottom + 8 : r.top - pop.offsetHeight - 8) + scrollY + "px";
}, true);
document.addEventListener("keydown", e => { if (e.key === "Escape") closePop(); });

function mountTerms() {
  const m = document.querySelector("main") || document.querySelector(".essay") || document.body;
  annotate(m);
  let q = new Set(), tm;
  new MutationObserver(l => {
    l.forEach(x => x.addedNodes.forEach(n => { if (n.nodeType === 1 && !n.matches(".sm-term,.sm-pop")) q.add(n); }));
    if (q.size && !tm) tm = setTimeout(() => { tm = 0; const a = q; q = new Set(); a.forEach(n => n.isConnected && annotate(n)); }, 250);
  }).observe(m, { childList:true, subtree:true });
}

function mount() { mountRail(); mountSteps(); mountTabs(); mountNext(); mountTerms();
  addEventListener("hashchange", () => { const t = document.getElementById(location.hash.slice(1)); if (t) openAround(t); });
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
else mount();
})();
