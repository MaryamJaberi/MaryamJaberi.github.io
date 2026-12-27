/* ==========================================================================
   اطلس هستی، حیات و قصه‌های کهن جهان — کنترلر اصلی (بازنویسی کامل با الگوی سیمرغ)
   ۵ پرسش روشن، خانهٔ قصه‌محور با نمودار ۳-حالته و قطب‌نما، جزئیات قدم‌به‌قدم قصه‌ها
   ========================================================================== */
"use strict";

let DATA = null;
window.STORY_META = window.STORY_META || {};
let currentPage = "home";
let currentStoryId = null;
let activeCategory = "همه";
let searchQuery = "";

const S = () => window.AtlasShell;
const fa = n => S().fa(n);
const esc = s => S().esc(s);

const STORY_IMAGES = {
  "MYTH-0001": "img/dragon_journey.jpg",
  "MYTH-0002": "img/flood_varjamkard.jpg",
  "MYTH-0004": "img/siavash_underworld.jpg",
  "MYTH-0005": "img/invulnerable_hero.jpg",
  "MYTH-0012": "img/siavash_underworld.jpg",
  "MYTH-0011": "img/dragon_journey.jpg",
  "MYTH-0020": "img/flood_varjamkard.jpg",
  "MYTH-0007": "img/invulnerable_hero.jpg"
};

const CATEGORIES = [
  { id: "همه", label: "همهٔ قصه‌ها" },
  { id: "ایران‌زمین", label: "روایت ایران‌زمین" },
  { id: "ابراهیمی", label: "سنت‌های ابراهیمی" },
  { id: "جهانی", label: "پنج قاره و کهن" },
  { id: "حماسه", label: "قهرمان و اژدها" }
];

const FEATURED_STORY_IDS = [
  "MYTH-0002", // طوفان بزرگ (نوح / ورجمکرد / زیوسودرا)
  "MYTH-0012", // سیاوش و سودابه / یوسف و زلیخا / هیپولیتوس
  "MYTH-0001", // قهرمان اژدهاکش (فریدون و ضحاک)
  "MYTH-0005", // قهرمان رویین‌تن (اسفندیار / آشیل / زیگفرید)
  "MYTH-0004", // سفر به جهان زیرین (اینانا / اورفئوس)
  "MYTH-0014"  // کودک در سبد روی رود (سارگون / موسی / داراب)
];

function formatYear(y) {
  if (y == null || Number.isNaN(Number(y))) return "نامشخص";
  const n = Number(y);
  if (n < 0) return `${Math.abs(n).toLocaleString("fa-IR")} پ.م.`;
  return `${n.toLocaleString("fa-IR")} م.`;
}

function getStoryVariants(storyId) {
  return (DATA?.myth?.variants || [])
    .filter(v => v.story_id === storyId)
    .sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
}

function getStoryOrigin(storyId) {
  const vars = getStoryVariants(storyId);
  return vars[0] || null;
}

function getStoryConnections(storyId) {
  const vars = getStoryVariants(storyId);
  const vIds = new Set(vars.map(v => v.variant_id));
  return (DATA?.myth?.connections || []).filter(c => vIds.has(c.source_variant_id) || vIds.has(c.target_variant_id));
}

function relLabel(t) {
  if (t === "common_origin") return "ریشهٔ مشترک";
  if (t === "diffusion") return "انتقال فرهنگی";
  return "پیدایش مستقل";
}

function showTip(ev, html) {
  const tip = document.getElementById("floating-tip");
  if (!tip) return;
  tip.innerHTML = html;
  tip.classList.remove("hidden");
  const x = Math.min(window.innerWidth - 300, Math.max(12, ev.clientX + 14));
  const y = Math.min(window.innerHeight - 130, Math.max(12, ev.clientY + 14));
  tip.style.left = x + "px";
  tip.style.top = y + "px";
}
function hideTip() {
  document.getElementById("floating-tip")?.classList.add("hidden");
}

/* ==========================================================================
   مسیریابی یکپارچه (#home | #cosmos | #stories | #story/<id> | #funnel | #lands | #sources)
   ========================================================================== */
function setPage(page, storyId = null, pushHash = true) {
  currentPage = page;
  currentStoryId = storyId;

  const ids = ["home", "cosmos", "stories", "story", "funnel", "lands", "sources"];
  ids.forEach(id => {
    const el = document.getElementById("page-" + id);
    if (el) el.classList.toggle("hidden", id !== page);
  });

  S().mountRail(page);

  if (page === "home") renderHomePage();
  else if (page === "cosmos") window.AtlasCosmos.renderCosmosPage(DATA, openStory);
  else if (page === "stories") renderStoriesPage();
  else if (page === "story" && storyId) renderStoryDetailPage(storyId);
  else if (page === "funnel") renderFunnelChapter();
  else if (page === "lands") window.AtlasCosmos.renderLandsPage(DATA);
  else if (page === "sources") window.AtlasCosmos.renderSourcesPage(DATA);

  if (pushHash) {
    const targetHash = page === "story" && storyId ? `#story/${storyId}` : `#${page}`;
    if (location.hash !== targetHash) history.pushState(null, "", targetHash);
  }
  window.scrollTo({ top: 0, behavior: "instant" });
}

function openStory(storyId) {
  setPage("story", storyId, true);
}
window.openStory = openStory;
window.showPage = p => setPage(p, null, false);
window.goHome = () => setPage("home", null, true);

function parseHash() {
  const h = (location.hash || "#home").replace(/^#/, "");
  if (h.startsWith("story/")) {
    const sid = h.slice(6);
    if ((DATA?.myth?.stories || []).some(s => s.story_id === sid)) {
      setPage("story", sid, false);
      return;
    }
  }
  const allowed = new Set(["home", "cosmos", "stories", "funnel", "lands", "sources"]);
  if (h === "iran" || h === "archives") { setPage("cosmos", null, false); return; }
  setPage(allowed.has(h) ? h : "home", null, false);
}

/* ==========================================================================
   صفحهٔ خانه (#home) — الگوی سیمرغ: هیرو + نمودار ۳-حالته + مسیر ۵ پرسش + قطب‌نما
   ========================================================================== */
function renderHomePage() {
  const el = document.getElementById("page-home");
  if (!el || !DATA) return;

  const stories = DATA.myth.stories || [];
  const variants = DATA.myth.variants || [];
  const cultures = DATA.myth.cultures || [];
  const bridges = DATA.myth.motifGraph?.bridges || [];
  const cosmosCount = (DATA.myth.cosmosTimeline || []).length;
  const etymCount = (DATA.myth.nameEtymologies || []).length;
  const relCount = (DATA.myth.religionsTaxonomy || []).length;
  const iranVariants = variants.filter(v => v.is_iran).length;
  const iranPct = Math.round((iranVariants / Math.max(1, variants.length)) * 100);
  const confA = variants.filter(v => v.confidence_level === "A").length;
  const confB = variants.filter(v => v.confidence_level === "B").length;
  const confC = Math.max(1, variants.length - confA - confB);

  const featured = FEATURED_STORY_IDS
    .map(id => stories.find(s => s.story_id === id))
    .filter(Boolean);

  el.innerHTML = `
    <header class="hero">
      <div class="wrap">
        <div>
          <h1>قصه‌هایی که می‌شناسیم، هزاران سال پیش در کجا زاده شدند؟</h1>
          <p class="say">از بیگ‌بنگ و تصاویر جیمز وب تا پیدایش حیات، غارهای زاگرس و ${fa(stories.length)} قصهٔ کهن در ۵ قاره. هر قصه را باز کن تا سرچشمهٔ تاریخی‌اش، مسیر سفرش میان اقوام و پیوندش با ایران‌زمین را ببینی.</p>
          <div class="acts">
            <a class="ma-btn pri" href="#cosmos">از بیگ‌بنگ شروع کن ←</a>
            <a class="plain" href="#stories">مستقیم برو سراغ ${fa(stories.length)} قصه</a>
          </div>
        </div>

        <figure class="seen">
          <svg id="hero-svg" viewBox="0 0 520 300" role="img" aria-labelledby="hero-cap"></svg>
          <div class="view" id="hero-view-btns" role="group" aria-label="زاویهٔ نگاه به اطلس">
            <button type="button" data-v="cosmos" aria-pressed="true">از کیهان تا انسان</button>
            <button type="button" data-v="flood" aria-pressed="false">یک قصه، چند تمدن</button>
            <button type="button" data-v="web" aria-pressed="false">شبکهٔ پیوندها</button>
          </div>
          <figcaption id="hero-cap" aria-live="polite"></figcaption>
        </figure>
      </div>
    </header>

    <main class="wrap">
      <section class="sec" id="home-quiz-sec" style="padding-top:34px;">
        <h2>اول خودت امتحان کن: این قصه‌ها از کجا آمده‌اند؟</h2>
        <p>چهار پرسش کوتاه تا در یک دقیقه ببینی قصه‌ها چطور در تاریخ سفر می‌کنند.</p>
        <div id="home-quiz-host"></div>
      </section>

      <section class="sec" id="roadmap">
        <h2>مسیر اطلس، پنج پرسش</h2>
        <p>به ترتیب از اول جهان بیا، یا مستقیم از پرسشی شروع کن که الان در ذهنت است.</p>
        <ol class="road">
          <li>
            <span class="n" aria-hidden="true">۱</span>
            <div>
              <h3><a href="#cosmos">از بیگ‌بنگ تا نخستین قصه‌گو چه گذشت؟</a></h3>
              <p>${fa(cosmosCount)} مقطع مستند از بیگ‌بنگ، تلسکوپ جیمز وب و پنج انقراض بزرگ تا برخاستن فلات ایران و انسان‌های زاگرس.</p>
            </div>
            <div class="to">
              <a href="#cosmos">کیهان، حیات و ایران‌زمین ←</a>
              <a href="earth/index.html" target="_blank" rel="noopener">زمین در گذر زمان ↗</a>
              <a href="earth/tabar/index.html" target="_blank" rel="noopener">ویکی تبار و DNA باستانی ↗</a>
            </div>
          </li>
          <li>
            <span class="n" aria-hidden="true">۲</span>
            <div>
              <h3><a href="#stories">قصه‌هایی که می‌شناسیم قبلاً در کجا بوده‌اند؟</a></h3>
              <p>از طوفان نوح و ورجمکرد تا سیاوش و یوسف، سبد موسی و سیندرلا؛ با نقشهٔ سفر، ریشهٔ نام‌ها و مقایسهٔ مستقیم نسخه‌ها.</p>
              <div class="bars">
                <div><span>ایران‌زمین</span><i style="--w:${iranPct}%;--k:var(--gold)"></i><b>${fa(iranVariants)}</b></div>
                <div><span>دیگر تمدن‌ها</span><i style="--w:${100 - iranPct}%;--k:var(--teal)"></i><b>${fa(variants.length - iranVariants)}</b></div>
              </div>
            </div>
            <div class="to">
              <a href="#stories">کاوش همهٔ ${fa(stories.length)} قصه ←</a>
              <a href="#story/MYTH-0002">طوفان نوح و ورجمکرد</a>
              <a href="#story/MYTH-0012">سیاوش، یوسف و هیپولیتوس</a>
            </div>
          </li>
          <li>
            <span class="n" aria-hidden="true">۳</span>
            <div>
              <h3><a href="#funnel">هر قصه از کدام قوم به کدام قوم رفته؟</a></h3>
              <p>قیف تاریخی-جغرافیایی انتقال قصه‌ها، جریان کلان میان ${fa(cultures.length)} تمدن و شبکهٔ ${fa(bridges.length)} پیوند خودکار موتیف.</p>
            </div>
            <div class="to">
              <a href="#funnel">قیف انتقال و شبکهٔ موتیف ←</a>
            </div>
          </li>
          <li>
            <span class="n" aria-hidden="true">۴</span>
            <div>
              <h3><a href="#lands">قصه‌های یک سرزمین و نام‌هایش از کجا آمده‌اند؟</a></h3>
              <p>سهم قصه‌های بومی و مشترک هر سرزمین، معرفی علمی ${fa(relCount)} دین و سنت کهن، و ریشه‌شناسی ${fa(etymCount)} نام اسطوره‌ای.</p>
            </div>
            <div class="to">
              <a href="#lands">سرزمین‌ها، ادیان و نام‌ها ←</a>
            </div>
          </li>
          <li>
            <span class="n" aria-hidden="true">۵</span>
            <div>
              <h3><a href="#sources">این حرف‌ها چقدر سند دارد؟</a></h3>
              <p>تفکیک دادهٔ مستند از فرضیه؛ ترکیب درجهٔ اطمینان ${fa(variants.length)} نسخهٔ ثبت‌شده در اطلس:</p>
              <div class="stack-bar" role="img" aria-label="نسبت درجه‌های اطمینان روایات">
                <i style="--w:${Math.max(1, confA)};--k:var(--ok)"></i>
                <i style="--w:${Math.max(1, confB)};--k:var(--gold)"></i>
                <i style="--w:${Math.max(1, confC)};--k:var(--ac)"></i>
              </div>
              <div class="stack-legend">
                <span><i style="background:var(--ok)"></i>${fa(confA)} سند A</span>
                <span><i style="background:var(--gold)"></i>${fa(confB)} تطبیقی B</span>
                <span><i style="background:var(--ac)"></i>${fa(confC)} فرضیه C</span>
              </div>
            </div>
            <div class="to">
              <a href="#sources">شواهد، منابع و سلامت اطلس ←</a>
            </div>
          </li>
        </ol>
      </section>

      <section class="sec" id="compass">
        <h2>از کجا شروع کنم؟</h2>
        <p>دو انتخاب کوتاه تا مستقیم به بخش مناسبِ خودت بروی.</p>
        <div class="comp">
          <fieldset>
            <legend>۱ · الان کدام پرسش برایت جذاب‌تر است؟</legend>
            <div class="opts" id="comp-q1">
              <button type="button" data-v="story" aria-pressed="false">ریشهٔ یک قصهٔ آشنا را ببینم</button>
              <button type="button" data-v="cosmos" aria-pressed="false">از بیگ‌بنگ و حیات شروع کنم</button>
              <button type="button" data-v="land" aria-pressed="false">قصه‌های یک سرزمین یا دین را ببینم</button>
              <button type="button" data-v="method" aria-pressed="false">منابع علمی و روش کار را بسنجیم</button>
            </div>
          </fieldset>
          <fieldset id="comp-q2-wrap" hidden>
            <legend>۲ · کدام قصهٔ آشنا را باز کنیم؟</legend>
            <div class="opts" id="comp-q2">
              <button type="button" data-sid="MYTH-0002" aria-pressed="false">طوفان نوح و ورجمکرد</button>
              <button type="button" data-sid="MYTH-0012" aria-pressed="false">سیاوش و یوسف</button>
              <button type="button" data-sid="MYTH-0014" aria-pressed="false">سبد موسی و سارگون</button>
              <button type="button" data-sid="MYTH-0001" aria-pressed="false">فریدون، ضحاک و اژدها</button>
              <button type="button" data-sid="MYTH-0005" aria-pressed="false">اسفندیار و آشیل</button>
            </div>
          </fieldset>
          <div id="comp-out" class="comp-out" aria-live="polite" hidden></div>
        </div>
      </section>

      <section class="sec">
        <h2>چند قصهٔ آشنا برای شروع</h2>
        <p>هر کارت را باز کن تا نقشهٔ سفر، نسخه‌ها به ترتیب تاریخ و ریشهٔ نام‌هایش را ببینی.</p>
        <div class="card-grid">
          ${featured.map(st => renderStoryCardHtml(st, true)).join("")}
        </div>
        <div style="margin-top:20px;">
          <a class="ma-btn pri" href="#stories">دیدن همهٔ ${fa(stories.length)} قصهٔ جهان ←</a>
        </div>
      </section>
    </main>
  `;

  mountHeroInteractiveSvg();
  window.AtlasLessons?.mountHomeQuiz(document.getElementById("home-quiz-host"));
  mountHomeCompass(stories);
  S().annotateTerms(el);
}

function mountHeroInteractiveSvg() {
  const svg = document.getElementById("hero-svg");
  const cap = document.getElementById("hero-cap");
  const btns = document.getElementById("hero-view-btns");
  if (!svg || !cap || !btns) return;

  const draw = mode => {
    btns.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.v === mode)));

    if (mode === "cosmos") {
      const nodes = [
        [62, 195, "#F59E0B", "بیگ‌بنگ", "۱۳٫۸ م.س"],
        [146, 132, "#5B4B8A", "جیمز وب", "۱۳٫۵ م.س"],
        [232, 178, "#0A6B60", "زمین و تتیس", "۴٫۵ م.س"],
        [318, 118, "#2F6B4F", "حیات و انقراض", "۳٫۸ م.س"],
        [402, 168, "#B07A22", "زاگرس", "۷۰ هزار"],
        [468, 108, "#A8481A", "۱۳۰ قصه", "امروز"]
      ];
      const path = "M62,195 C105,135 120,132 146,132 C190,132 200,178 232,178 C275,178 282,118 318,118 C362,118 370,168 402,168 C435,168 446,108 468,108";
      svg.innerHTML = `
        <path d="${path}" fill="none" stroke="var(--line-strong)" stroke-width="3" stroke-dasharray="6 5"/>
        ${nodes.map(([x, y, c, t, s]) => `
          <circle cx="${x}" cy="${y}" r="16" fill="${c}" fill-opacity="0.18"/>
          <circle cx="${x}" cy="${y}" r="7.5" fill="${c}"/>
          <text x="${x}" y="${y - 22}" text-anchor="middle" fill="var(--ink)" font-size="12.5" font-weight="700" font-family="Vazirmatn">${t}</text>
          <text x="${x}" y="${y + 28}" text-anchor="middle" fill="var(--ink-3)" font-size="11" font-family="Vazirmatn">${s}</text>
        `).join("")}`;
      cap.innerHTML = `یک خط پیوسته از نخستین لحظهٔ کیهان تا نخستین قصه‌های بشر. <small>در فصل ۱ هر ۱۸ مقطع را با تصویر و مدرک علمی می‌بینی.</small>`;
    } else if (mode === "flood") {
      const nodes = [
        [80, 155, "#0A6B60", "سومر", "۲۱۰۰ پ.م."],
        [170, 110, "#0A6B60", "بابل", "۱۷۰۰ پ.م."],
        [262, 162, "#B07A22", "ایران (ورجمکرد)", "۱۰۰۰ پ.م."],
        [356, 108, "#5B4B8A", "تورات / نوح", "۶۰۰ پ.م."],
        [446, 155, "#A8481A", "یونان و هند", "۵۰۰ پ.م."]
      ];
      svg.innerHTML = `
        <path d="M80,155 Q125,95 170,110 T262,162 T356,108 T446,155" fill="none" stroke="var(--gold)" stroke-width="2.5"/>
        ${nodes.map(([x, y, c, t, s], i) => `
          <circle cx="${x}" cy="${y}" r="${i === 2 ? 18 : 13}" fill="${c}" fill-opacity="0.2"/>
          <circle cx="${x}" cy="${y}" r="${i === 2 ? 8 : 6.5}" fill="${c}"/>
          <text x="${x}" y="${y - 22}" text-anchor="middle" fill="var(--ink)" font-size="12.5" font-weight="700" font-family="Vazirmatn">${t}</text>
          <text x="${x}" y="${y + 28}" text-anchor="middle" fill="var(--ink-3)" font-size="11" font-family="Vazirmatn">${s}</text>
        `).join("")}`;
      cap.innerHTML = `یک قصهٔ آشنا مثل «طوفان بزرگ» پیش از آنکه به شکل امروز برسد، در چند تمدن روایت شده است. <small><a href="#story/MYTH-0002">باز کردن پروندهٔ طوفان نوح و ورجمکرد ←</a></small>`;
    } else {
      const cx = 260, cy = 152;
      const pts = [
        [95, 86, "یونان و اروپا"], [425, 86, "هند و شرق آسیا"],
        [88, 218, "مصر و آفریقا"], [432, 218, "اقیانوسیه و آمریکا"],
        [260, 48, "استپ اوراسیا"], [260, 256, "بین‌النهرین و شام"]
      ];
      svg.innerHTML = `
        ${pts.map(([x, y]) => `<line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="var(--teal)" stroke-width="1.8" stroke-opacity="0.55" stroke-dasharray="5 4"/>`).join("")}
        ${pts.map(([x, y, t]) => `
          <circle cx="${x}" cy="${y}" r="8" fill="var(--teal)"/>
          <text x="${x}" y="${y < 140 ? y - 14 : y + 22}" text-anchor="middle" fill="var(--ink)" font-size="12" font-weight="600" font-family="Vazirmatn">${t}</text>
        `).join("")}
        <circle cx="${cx}" cy="${cy}" r="28" fill="var(--gold)" fill-opacity="0.22"/>
        <circle cx="${cx}" cy="${cy}" r="14" fill="var(--gold)"/>
        <text x="${cx}" y="${cy + 44}" text-anchor="middle" fill="var(--gold)" font-size="13.5" font-weight="700" font-family="Vazirmatn">ایران‌زمین (چهارراه قصه‌ها)</text>
      `;
      cap.innerHTML = `ایران‌زمین در میانهٔ پنج قاره، هم قصه گرفته و هم به شرق و غرب قصه داده است. <small><a href="#funnel">دیدن قیف انتقال و ۶۲۱ پیوند موتیف ←</a></small>`;
    }
  };

  btns.addEventListener("click", e => {
    const b = e.target.closest("button[data-v]");
    if (b) draw(b.dataset.v);
  });
  draw("cosmos");
}

function mountHomeCompass(stories) {
  const q1 = document.getElementById("comp-q1");
  const q2Wrap = document.getElementById("comp-q2-wrap");
  const q2 = document.getElementById("comp-q2");
  const out = document.getElementById("comp-out");
  if (!q1 || !out) return;

  const mark = (box, btn) => box.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));

  q1.addEventListener("click", e => {
    const b = e.target.closest("button[data-v]");
    if (!b) return;
    mark(q1, b);
    const v = b.dataset.v;
    q2Wrap.hidden = v !== "story";
    if (v === "story") {
      out.hidden = true;
      return;
    }
    const map = {
      cosmos: ["از بیگ‌بنگ تا نخستین قصه‌گو", "۱۸ مقطع علمی با تصاویر اختصاصی: از تابش زمینه کیهانی و تلسکوپ جیمز وب تا پنج انقراض بزرگ و غارهای زاگرس.", "#cosmos", "ورود به فصل ۱: کیهان و حیات ←"],
      land: ["قصه‌های هر سرزمین از کجا آمده‌اند؟", "هر یک از ۲۶ تمدن را انتخاب کن تا سهم قصه‌های بومی و مشترکش را ببینی، یا میان ۲۱ دین و ۳۲ ریشهٔ نام جست‌وجو کن.", "#lands", "ورود به فصل ۴: سرزمین‌ها و ادیان ←"],
      method: ["همه چیز با درجهٔ اطمینان و منبع", "ببین کدام روایت سند دست‌اول (درجه A) است، کدام تطبیقی است و کدام فرضیه — همراه با سلامت زندهٔ کل پایگاه داده.", "#sources", "ورود به فصل ۵: از کجا معلوم؟ ←"]
    };
    const [h, d, href, cta] = map[v];
    out.hidden = false;
    out.innerHTML = `<h3>${h}</h3><p>${d}</p><a class="ma-btn pri" href="${href}">${cta}</a>`;
  });

  q2?.addEventListener("click", e => {
    const b = e.target.closest("button[data-sid]");
    if (!b) return;
    mark(q2, b);
    const st = stories.find(x => x.story_id === b.dataset.sid);
    if (!st) return;
    const orig = getStoryOrigin(st.story_id);
    out.hidden = false;
    out.innerHTML = `
      <h3>${esc(st.canonical_title)}</h3>
      <p>${esc(st.core_summary || "")}${orig ? ` کهن‌ترین گواه ثبت‌شده: <strong>${esc(orig.culture_name)}</strong> (${esc(formatYear(orig.estimated_composition_year))}).` : ""}</p>
      <a class="ma-btn pri" href="#story/${esc(st.story_id)}">باز کردن پروندهٔ کامل این قصه ←</a>`;
  });
}

/* ==========================================================================
   کارت خلوت قصه
   ========================================================================== */
function renderStoryCardHtml(st, showImage = true) {
  const vars = getStoryVariants(st.story_id);
  const orig = vars[0];
  const hasIran = vars.some(v => v.is_iran);
  const img = showImage ? (window.AtlasLessons ? window.AtlasLessons.getStoryArtSrc(st, vars) : STORY_IMAGES[st.story_id]) : null;
  return `
    <a class="story-card" href="#story/${esc(st.story_id)}">
      ${img ? `<img class="story-card-media" src="${esc(img)}" alt="${esc(st.canonical_title)}" loading="lazy" />` : ""}
      <div class="story-card-body">
        <div class="story-card-meta">
          ${orig ? `<span class="teal">کهن‌ترین گواه: ${esc(orig.culture_name)}</span>` : ""}
          ${hasIran ? `<span class="gold">· روایت ایران‌زمین</span>` : ""}
        </div>
        <h3>${esc(st.canonical_title)}</h3>
        <p>${esc((st.core_summary || "").slice(0, 135))}${(st.core_summary || "").length > 135 ? "…" : ""}</p>
        <div class="story-card-foot">
          <span>${fa(vars.length)} نسخه در تاریخ</span>
          <span style="color:var(--ac);font-weight:700;">یادگیری و ریشه‌یابی ←</span>
        </div>
      </div>
    </a>`;
}

/* ==========================================================================
   فصل ۲: قصه‌هایی که می‌شناسیم قبلاً در کجا بوده‌اند؟ (#stories)
   ========================================================================== */
function matchesCategory(st, cat) {
  if (cat === "همه") return true;
  const vars = getStoryVariants(st.story_id);
  if (cat === "ایران‌زمین") return vars.some(v => v.is_iran);
  if (cat === "ابراهیمی") {
    const txt = S().normFa(`${st.canonical_title} ${st.core_summary} ${vars.map(v => v.culture_name + " " + v.variant_title).join(" ")}`);
    return /ابراهیم|تورات|قرآن|نوح|موسی|یوسف|سلیمان|داوود|ایوب|یونس|آدم|حوا|شام/.test(txt);
  }
  if (cat === "حماسه") {
    const txt = S().normFa(`${st.canonical_title} ${st.core_summary}`);
    return /اژدها|قهرمان|پهلوان|رویین|رستم|فریدون|ضحاک|آشیل|هرکول|سفر|نبرد/.test(txt);
  }
  return vars.length >= 2;
}

function renderStoriesPage() {
  const el = document.getElementById("page-stories");
  if (!el || !DATA) return;
  const stories = DATA.myth.stories || [];

  const paths = window.AtlasLessons?.LEARNING_PATHS || [];
  const storiesMap = new Map(stories.map(s => [s.story_id, s]));

  el.innerHTML = `
    <header class="ma-head">
      <p class="q">پرسش ۲ از ۵ · قصه‌هایی که می‌شناسیم قبلاً در کجا بوده‌اند؟</p>
      <h1>یادگیری با ${fa(stories.length)} قصهٔ کهن جهان</h1>
      <p class="ans">به‌جای گشتن در یک بایگانیِ خشک، یکی از ۳ مسیر یادگیری زیر را انتخاب کن یا اسم قصهٔ آشنایی را بنویس (نوح، موسی، سیاوش، سیندرلا، سیمرغ، ادیپ) تا ریشه و تحولش را ببینی.</p>
    </header>

    ${paths.length ? `
      <div class="grid-3" style="margin-bottom:24px;">
        ${paths.map(p => `
          <div class="obs-lesson" style="border-top:3px solid var(--ac);">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
              <span class="obs-tier" data-tier="${esc(p.tier || "intro")}">${esc(p.tierLabel || "مسیر یادگیری")}</span>
              <span class="muted" style="font-size:.82rem;">${fa(p.ids.length)} پرونده</span>
            </div>
            <h3 style="font-size:1.28rem;">${esc(p.title)}</h3>
            <p style="margin:0;font-size:.9rem;color:var(--ink-2);">${esc(p.desc)}</p>
            ${p.goal ? `<p style="margin:0;font-size:.86rem;color:var(--teal);font-weight:600;">${esc(p.goal)}</p>` : ""}
            <div style="display:flex;flex-wrap:wrap;gap:6px;padding-top:4px;">
              ${p.ids.map(id => storiesMap.get(id)).filter(Boolean).map(st => `<a class="badge gold" href="#story/${esc(st.story_id)}">${esc(st.canonical_title.split("(")[0].trim())} ←</a>`).join("")}
            </div>
            ${p.transferQ ? `<details class="ma-more" style="margin-top:4px;"><summary style="min-height:40px;font-size:.86rem;">سؤال سنجش فهم این مسیر</summary><div class="ma-more-body" style="font-size:.88rem;color:var(--ink-2);">${esc(p.transferQ)}</div></details>` : ""}
          </div>
        `).join("")}
      </div>` : ""}

    <div class="search-bar">
      <input id="stories-search" class="search-input" type="search" value="${esc(searchQuery)}" placeholder="جست‌وجو: نوح، سیاوش، موسی، سیندرلا، رستم، ادیپ، ATU..." aria-label="جست‌وجوی قصه‌ها" />
      <button type="button" class="ma-btn" id="stories-random-btn">یک قصهٔ تصادفی باز کن</button>
    </div>

    <div class="ma-tabs" role="tablist" id="stories-cat-tabs" aria-label="دسته‌بندی قصه‌ها">
      ${CATEGORIES.map(c => `<button type="button" class="ma-tab" role="tab" aria-selected="${c.id === activeCategory}" data-cat="${esc(c.id)}">${esc(c.label)}</button>`).join("")}
    </div>

    <p id="stories-count-note" class="muted" style="margin:0 0 14px;font-size:.9rem;"></p>
    <div id="stories-grid" class="card-grid"></div>

    ${S().renderNextHtml("stories")}
  `;

  const paintList = () => {
    const terms = S().expandSearchTerms(searchQuery);
    const filtered = stories.filter(st => {
      if (!matchesCategory(st, activeCategory)) return false;
      if (!terms.length) return true;
      const vars = getStoryVariants(st.story_id);
      const hay = S().normFa([
        st.canonical_title, st.core_summary, st.atu_code, st.thompson_motifs, st.berezkin_codes,
        ...vars.map(v => `${v.variant_title} ${v.culture_name} ${v.documented_facts}`)
      ].join(" "));
      return terms.some(t => hay.includes(t));
    });

    document.getElementById("stories-count-note").textContent =
      filtered.length === stories.length
        ? `نمایش همهٔ ${fa(filtered.length)} قصه`
        : `${fa(filtered.length)} قصه پیدا شد`;

    const grid = document.getElementById("stories-grid");
    grid.innerHTML = filtered.length
      ? filtered.map(st => renderStoryCardHtml(st, true)).join("")
      : `<div class="panel-box"><p style="margin:0;">قصه‌ای با این عبارت پیدا نشد. واژهٔ ساده‌تری مثل «طوفان»، «آتش»، «سیاوش» یا «نوح» را امتحان کن.</p></div>`;
  };

  document.getElementById("stories-search")?.addEventListener("input", e => {
    searchQuery = e.target.value;
    paintList();
  });
  document.getElementById("stories-cat-tabs")?.addEventListener("click", e => {
    const b = e.target.closest("[data-cat]");
    if (!b) return;
    activeCategory = b.dataset.cat;
    document.querySelectorAll("#stories-cat-tabs [role=tab]").forEach(x => x.setAttribute("aria-selected", String(x === b)));
    paintList();
  });
  document.getElementById("stories-random-btn")?.addEventListener("click", () => {
    const pick = stories[Math.floor(Math.random() * stories.length)];
    if (pick) openStory(pick.story_id);
  });

  paintList();
}

/* ==========================================================================
   صفحهٔ جزئیات یک قصه (#story/<id>) — خواندن قدم‌به‌قدم در ۴ گام
   ========================================================================== */
function renderStoryDetailPage(storyId) {
  const el = document.getElementById("page-story");
  if (!el || !DATA) return;
  const st = (DATA.myth.stories || []).find(s => s.story_id === storyId);
  if (!st) { setPage("stories", null, true); return; }

  const vars = getStoryVariants(storyId);
  const conns = getStoryConnections(storyId);
  const orig = vars[0];
  const iranVar = vars.find(v => v.is_iran);
  const etymList = (DATA.myth.nameEtymologies || []).filter(e => (e.story_ids || []).includes(storyId));
  const bridges = (DATA.myth.motifGraph?.bridges || [])
    .filter(b => (b.story_a || b.story_id_a) === storyId || (b.story_b || b.story_id_b) === storyId)
    .slice(0, 6);
  const storiesMap = new Map((DATA.myth.stories || []).map(s => [s.story_id, s]));
  const heroImg = window.AtlasLessons ? window.AtlasLessons.getStoryArtSrc(st, vars) : STORY_IMAGES[storyId];
  const lessonHtml = window.AtlasLessons ? window.AtlasLessons.buildStoryLessonHtml(st, vars, conns) : "";

  el.innerHTML = `
    <div style="padding-top:16px;">
      <a class="ma-btn" href="#stories">→ برگشت به همهٔ قصه‌ها</a>
    </div>

    <header class="ma-head">
      <p class="q">پروندهٔ قصه (<span class="obs-ltr">${esc(st.story_id)}</span>) · ${orig ? `قدیمی‌ترین گواه شناخته‌شده: ${esc(orig.culture_name)} (${esc(formatYear(orig.estimated_composition_year))})` : ""}</p>
      <h1>${esc(st.canonical_title)}${st.english_title ? ` <small class="obs-ltr" style="font-size:.95rem;color:var(--ink-3);font-weight:500;">${esc(st.english_title)}</small>` : ""}</h1>
      <p class="ans">${esc(st.core_summary || "")}</p>
      <p class="do">این پرونده در ۴ گام چیده شده است: خلاصه و تفکیک گواه از خاستگاه، نقشهٔ سفر (همراه با معادل متنی)، پروندهٔ چندلایهٔ شواهد نسخه‌ها، و مقایسهٔ مستقیم.</p>
    </header>

    <section data-ma-step="خلاصه و نام‌ها">
      ${lessonHtml}
      <div class="panel-box">
        ${heroImg ? `<img src="${esc(heroImg)}" alt="${esc(st.canonical_title)}" style="width:100%;max-height:360px;object-fit:cover;border-radius:12px;margin-bottom:16px;display:block;" />` : ""}
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px;">
          <span class="badge teal">${fa(vars.length)} نسخه در ${fa(new Set(vars.map(v => v.culture_id)).size)} تمدن</span>
          ${iranVar ? `<span class="badge gold">روایت ایران‌زمین: ${esc(iranVar.variant_title)}</span>` : ""}
          ${st.atu_code ? `<span class="badge">تیپ ATU: ${esc(st.atu_code)}</span>` : ""}
        </div>

        ${etymList.length ? `
          <h2 style="margin-top:10px;">ریشهٔ نام‌های این قصه</h2>
          <div class="grid-2" style="margin-top:10px;">
            ${etymList.map(e => `
              <div class="subcard">
                <strong>${esc(e.name_fa)}</strong> <span class="muted">(${esc(e.ancient_form || "")})</span>
                <p style="margin:4px 0 0;font-size:.9rem;color:var(--ink-2);">${esc(e.meaning_fa || "")} · <span class="muted">${esc(e.language_chain || "")}</span></p>
              </div>
            `).join("")}
          </div>` : ""}

        <details class="ma-more">
          <summary>کدهای علمی، ابیات گنجور و پیوند سفاریا <small>برای پژوهشگران</small></summary>
          <div class="ma-more-body">
            <p style="margin:0 0 8px;color:var(--ink-2);">
              ${st.atu_code ? `<strong>ATU:</strong> ${esc(st.atu_code)} · ` : ""}
              ${st.thompson_motifs ? `<strong>تامپسون:</strong> ${esc(st.thompson_motifs)} · ` : ""}
              ${st.berezkin_codes ? `<strong>برزکین:</strong> ${esc(st.berezkin_codes)} · ` : ""}
              ${st.marzolph_code ? `<strong>مارزلف:</strong> ${esc(st.marzolph_code)}` : ""}
            </p>
            ${st.sefaria_url ? `<p style="margin:0 0 10px;"><a href="${esc(st.sefaria_url)}" target="_blank" rel="noopener">متن مرجع در سفاریا (${esc(st.sefaria_ref || "Sefaria")}) ↗</a></p>` : ""}
            ${(st.verses || []).length ? `
              <div class="subcard">
                <strong style="display:block;margin-bottom:6px;">ابیات مستند در گنجور نو (با خوانش صوتی و وزن):</strong>
                ${st.verses.map(v => {
                  const txt = typeof v === "string" ? v : (v.text || v.verse || "");
                  const pid = (v && (v.poem_id || v.ganjoor_id)) || "";
                  const gUrl = pid ? `../ganjoor-no/#/poem/${pid}` : (v && v.ganjoor_url ? v.ganjoor_url : "");
                  return `<p style="margin:6px 0;font-family:var(--font-display);font-size:1.18rem;">${esc(txt)}${gUrl ? ` <a href="${esc(gUrl)}" target="_blank" rel="noopener" style="font-family:var(--font);font-size:.82rem;margin-inline-start:8px;">شنیدن و خواندن در گنجور نو ↗</a>` : ""}</p>`;
                }).join("")}
              </div>` : ""}
          </div>
        </details>
      </div>
    </section>

    <section data-ma-step="نقشهٔ سفر">
      <div class="panel-box">
        <h2>مسیر جغرافیایی این قصه روی نقشهٔ جهان (با محوریت ایران‌زمین)</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">با دکمه‌های + و − یا چرخ ماوس روی نقشه زوم کن و روی هر نقطه بزن تا جزئیات همان تمدن را ببینی.</p>
        <div class="map-stage ltr">
          <div class="map-controls">
            <button type="button" id="story-zoom-in" aria-label="بزرگ‌نمایی">+</button>
            <button type="button" id="story-zoom-out" aria-label="کوچک‌نمایی">−</button>
            <button type="button" id="story-zoom-reset" aria-label="بازنشانی نما">↺</button>
          </div>
          <svg id="story-map-svg" viewBox="0 0 980 460" style="width:100%;height:auto;display:block;"></svg>
        </div>
        <div class="map-legend">
          <span class="obs-bridge-tag" data-btype="historical">★ ایران‌زمین</span>
          <span class="obs-bridge-tag" data-btype="biological">● پیوند مستند / ریشهٔ مشترک (پیوسته)</span>
          <span class="obs-bridge-tag" data-btype="cultural">◇ انتقال فرهنگی محتمل (خط‌چین)</span>
          <span class="obs-bridge-tag" data-btype="thematic">○ شباهت تطبیقی بدون اثبات انتقال (نقطه‌چین)</span>
        </div>
        <details class="ma-more">
          <summary>معادل متنیِ نقشه (برای صفحه‌خوان و حالت سبک)</summary>
          <div class="ma-more-body">
            <ol style="margin:0;padding-inline-start:20px;color:var(--ink-2);font-size:.92rem;">
              ${vars.map(v => `<li><strong>${esc(v.culture_name)}</strong> (${esc(v.place_name || "منطقه ثبت‌شده")}) — ${esc(v.historical_period || formatYear(v.estimated_composition_year))}: ${esc(v.variant_title)}</li>`).join("")}
            </ol>
          </div>
        </details>
      </div>
    </section>

    <section data-ma-step="نسخه‌ها و شواهد">
      <div class="panel-box">
        <h2>پروندهٔ چندلایهٔ شواهد (${fa(vars.length)} روایت از کهن‌ترین گواه بازمانده تا جدیدترین)</h2>
        <p style="margin:0 0 14px;color:var(--ink-2);font-size:.92rem;">توجه علمی: ترتیب زمانیِ زیر «قدیمی‌ترین گواه‌های مکتوبِ بازمانده» را نشان می‌دهد و الزاماً به معنای خاستگاه قطعی یا وام‌گیری مستقیم نیست.</p>
        ${vars.map((v, i) => `
          <article class="variant-item${v.is_iran ? " is-iran" : ""}">
            <div class="variant-top">
              <strong>${fa(i + 1)}. ${esc(v.culture_name)}</strong>
              <span class="obs-num">${esc(v.historical_period || formatYear(v.estimated_composition_year))} · اطمینان فرضیهٔ ریشه: ${esc(v.confidence_level || "B")}</span>
            </div>
            <h3>${esc(v.variant_title)}</h3>
            <p>${esc(v.documented_facts || "")}</p>
            <details class="ma-more">
              <summary>پروندهٔ چندلایهٔ شواهد (منبع، تفسیر، محدودیت و اختلاف‌نظر)</summary>
              <div class="ma-more-body">
                <div class="obs-ev-grid">
                  <div class="obs-ev-cell">
                    <strong>منبع اولیه و سند</strong>
                    ${esc(v.source_title || "سنت شفاهی یا متن تاریخی ثبت‌شده")}
                    ${v.pleiades_uri ? `<br><a href="${esc(v.pleiades_uri)}" target="_blank" rel="noopener">مختصات باستانی در پلیادس ↗</a>` : ""}
                  </div>
                  <div class="obs-ev-cell">
                    <strong>تفسیر تطبیقی پژوهشگران</strong>
                    ${esc(v.scientific_interpretation || "در حال تکمیل مقایسهٔ ساختاری.")}
                  </div>
                  <div class="obs-ev-cell warn">
                    <strong>فرضیهٔ ریشه و محدودیت علمی</strong>
                    ${esc(v.origin_hypothesis || "مسیر دقیق انتقال میان سنت‌های شفاهی و مکتوب هنوز به‌طور کامل اثبات نشده است (نمی‌دانیم).")}
                  </div>
                </div>
              </div>
            </details>
          </article>
        `).join("")}
      </div>
    </section>

    <section data-ma-step="مقایسه و پیوندها">
      <div class="panel-box">
        <h2>مقایسهٔ مستقیم دو روایت</h2>
        ${vars.length >= 2 ? `
          <div class="search-bar">
            <select id="cmp-left" class="ma-select" aria-label="انتخاب روایت اول">
              ${vars.map((v, i) => `<option value="${esc(v.variant_id)}"${(iranVar ? v.variant_id === iranVar.variant_id : i === 0) ? " selected" : ""}>${esc(v.culture_name)} — ${esc(v.variant_title)}</option>`).join("")}
            </select>
            <span class="muted">در برابر</span>
            <select id="cmp-right" class="ma-select" aria-label="انتخاب روایت دوم">
              ${vars.map((v, i) => `<option value="${esc(v.variant_id)}"${(iranVar ? v.variant_id !== iranVar.variant_id && i === 0 : i === 1) ? " selected" : ""}>${esc(v.culture_name)} — ${esc(v.variant_title)}</option>`).join("")}
            </select>
          </div>
          <div id="cmp-output" class="grid-2"></div>
        ` : `<p class="muted">برای مقایسه به دست‌کم دو نسخه نیاز است.</p>`}
      </div>

      ${bridges.length ? `
        <div class="panel-box">
          <h2>قصه‌های هم‌خانواده (بر پایهٔ موتیف مشترک)</h2>
          <div class="card-grid">
            ${bridges.map(b => {
              const sa = b.story_a || b.story_id_a;
              const sb = b.story_b || b.story_id_b;
              const otherId = sa === storyId ? sb : sa;
              const other = storiesMap.get(otherId);
              if (!other) return "";
              return `
                <a class="story-card" href="#story/${esc(other.story_id)}">
                  <div class="story-card-body">
                    <div class="story-card-meta"><span class="teal">${fa(b.shared_count || b.shared_motifs_count || 1)} موتیف مشترک</span></div>
                    <h3>${esc(other.canonical_title)}</h3>
                    <p>${esc((other.core_summary || "").slice(0, 110))}…</p>
                  </div>
                </a>`;
            }).join("")}
          </div>
        </div>` : ""}

      <div style="margin-top:14px;">
        <a class="ma-btn pri" href="#funnel" onclick="window.funnelStoryId='${esc(storyId)}'">دیدن قیف انتقال این قصه میان اقوام ←</a>
      </div>
    </section>

    ${S().renderNextHtml("stories")}
  `;

  // Render map & comparison
  renderStoryWorldMap(vars, conns);
  const drawCmp = () => {
    const lSel = document.getElementById("cmp-left");
    const rSel = document.getElementById("cmp-right");
    const box = document.getElementById("cmp-output");
    if (!lSel || !rSel || !box) return;
    const lv = vars.find(v => v.variant_id === lSel.value);
    const rv = vars.find(v => v.variant_id === rSel.value);
    const card = v => v ? `
      <div class="subcard"${v.is_iran ? ' style="border-color:var(--gold);"' : ""}>
        <div class="muted" style="font-size:.86rem;">${esc(v.culture_name)} · ${esc(v.historical_period || formatYear(v.estimated_composition_year))}</div>
        <h3 style="margin:4px 0 8px;">${esc(v.variant_title)}</h3>
        <p style="margin:0 0 8px;color:var(--ink-2);">${esc(v.documented_facts || "")}</p>
        ${v.source_title ? `<div class="muted" style="font-size:.84rem;">منبع: ${esc(v.source_title)}</div>` : ""}
      </div>` : "";
    box.innerHTML = card(lv) + card(rv);
  };
  document.getElementById("cmp-left")?.addEventListener("change", drawCmp);
  document.getElementById("cmp-right")?.addEventListener("change", drawCmp);
  drawCmp();

  S().mountSteps(el);
  S().annotateTerms(el);
}

/* ==========================================================================
   نقشهٔ D3 با محوریت ایران‌زمین و جلوگیری از همپوشانی برچسب‌ها
   ========================================================================== */
function renderStoryWorldMap(vars, conns) {
  const svgEl = document.getElementById("story-map-svg");
  if (!svgEl || typeof d3 === "undefined") return;
  const svg = d3.select(svgEl);
  svg.selectAll("*").remove();

  const W = 980, H = 460;
  const g = svg.append("g");
  const proj = d3.geoNaturalEarth1().rotate([-53, 0]).scale(185).translate([W / 2, H / 2 + 12]);
  const geoPath = d3.geoPath().projection(proj);

  if (window.LAND_GEOJSON) {
    g.append("path")
      .datum(window.LAND_GEOJSON)
      .attr("d", geoPath)
      .attr("fill", "#17253d")
      .attr("stroke", "rgba(148,163,184,0.28)")
      .attr("stroke-width", 0.7);
  }

  const pts = vars
    .filter(v => v.latitude != null && v.longitude != null)
    .map((v, idx) => {
      const xy = proj([Number(v.longitude), Number(v.latitude)]);
      return xy ? { v, x: xy[0], y: xy[1], idx } : null;
    })
    .filter(Boolean);

  const byId = new Map(pts.map(p => [p.v.variant_id, p]));

  // Draw connection arcs
  conns.forEach(c => {
    const a = byId.get(c.source_variant_id);
    const b = byId.get(c.target_variant_id);
    if (!a || !b) return;
    const mx = (a.x + b.x) / 2;
    const my = (a.y + b.y) / 2 - Math.min(80, Math.hypot(b.x - a.x, b.y - a.y) * 0.24);
    const col = c.relationship_type === "common_origin" ? "#4CC5B5" : c.relationship_type === "diffusion" ? "#E08A5E" : "#B3A2E5";
    g.append("path")
      .attr("d", `M${a.x},${a.y} Q${mx},${my} ${b.x},${b.y}`)
      .attr("fill", "none")
      .attr("stroke", col)
      .attr("stroke-width", 2)
      .attr("stroke-dasharray", c.relationship_type === "independent" ? "4 5" : "7 4")
      .attr("opacity", 0.8)
      .attr("class", "arc-flow");
  });

  // 2D label collision avoidance
  const placed = [];
  const labelOffsets = [[0, -14], [0, 22], [18, -8], [-18, -8], [18, 18], [-18, 18], [0, -28], [0, 34]];

  pts.forEach(p => {
    const col = p.v.is_iran ? "#E0B457" : "#4CC5B5";
    const node = g.append("g").attr("class", "map-node")
      .on("mouseenter", ev => showTip(ev, `<strong>${esc(p.v.culture_name)}</strong><br/>${esc(p.v.variant_title)}<br/><span style="opacity:.8">${esc(formatYear(p.v.estimated_composition_year))}</span>`))
      .on("mouseleave", hideTip);

    node.append("circle").attr("cx", p.x).attr("cy", p.y).attr("r", p.v.is_iran ? 8.5 : 6.5)
      .attr("fill", col).attr("stroke", "#0b1322").attr("stroke-width", 2);

    const lbl = (p.v.culture_name || "").split("(")[0].trim();
    const bw = Math.max(48, lbl.length * 6.5);
    const bh = 16;
    let chosen = null;
    for (const [dx, dy] of labelOffsets) {
      const lx = p.x + dx, ly = p.y + dy;
      const box = { x1: lx - bw / 2, y1: ly - bh / 2, x2: lx + bw / 2, y2: ly + bh / 2 };
      if (!placed.some(o => !(box.x2 < o.x1 || box.x1 > o.x2 || box.y2 < o.y1 || box.y1 > o.y2))) {
        placed.push(box);
        chosen = [lx, ly];
        break;
      }
    }
    if (chosen) {
      node.append("text")
        .attr("x", chosen[0]).attr("y", chosen[1])
        .attr("text-anchor", "middle")
        .attr("fill", p.v.is_iran ? "#FDE68A" : "#F1F5F9")
        .attr("font-size", 11.5)
        .attr("font-weight", p.v.is_iran ? 700 : 600)
        .attr("font-family", "Vazirmatn")
        .attr("paint-order", "stroke")
        .attr("stroke", "#0b1322")
        .attr("stroke-width", 3.2)
        .text(lbl);
    }
  });

  const zoom = d3.zoom().scaleExtent([1, 6]).on("zoom", ev => {
    g.attr("transform", ev.transform);
    g.selectAll("text").attr("font-size", 11.5 / Math.sqrt(ev.transform.k));
  });
  svg.call(zoom);

  document.getElementById("story-zoom-in")?.addEventListener("click", () => svg.transition().duration(250).call(zoom.scaleBy, 1.5));
  document.getElementById("story-zoom-out")?.addEventListener("click", () => svg.transition().duration(250).call(zoom.scaleBy, 0.7));
  document.getElementById("story-zoom-reset")?.addEventListener("click", () => svg.transition().duration(250).call(zoom.transform, d3.zoomIdentity));
}

/* ==========================================================================
   فصل ۳: هر قصه از کدام قوم به کدام قوم رفته؟ (#funnel)
   ========================================================================== */
function renderFunnelChapter() {
  const el = document.getElementById("page-funnel");
  if (!el || !DATA) return;

  el.innerHTML = `
    <header class="ma-head">
      <p class="q">پرسش ۳ از ۵ · هر قصه از کدام قوم به کدام قوم رفته؟</p>
      <h1>قیف انتقال و شبکهٔ موتیف‌ها</h1>
      <p class="ans">در اینجا می‌بینی هر قصه در طول تاریخ از کدام تمدن آغاز شده و به چه سمتی جریان یافته است؛ و کدام قصه‌های جهان از طریق بن‌مایه‌های مشترک به هم وصل‌اند.</p>
    </header>
    <div id="funnel-lab-host"></div>
    ${S().renderNextHtml("funnel")}
  `;

  if (typeof window.renderFunnelPage === "function") {
    window.renderFunnelPage();
  }
  S().annotateTerms(el);
}

/* ==========================================================================
   بارگذاری داده و راه‌اندازی
   ========================================================================== */
function normalizeDataset(d) {
  if (!d || !d.myth) return d;
  const relCatMap = {
    ancient: "ادیان باستان",
    living_major: "ادیان بزرگ زنده",
    sect_mystery_cult: "فرقه‌ها و آیین‌های رازآمیز",
    indigenous: "سنت‌های بومی و پنج قاره"
  };
  (d.myth.stories || []).forEach(st => {
    st.core_summary = st.core_summary || st.short_description || st.long_summary || "";
    st.english_title = st.english_title || st.en_title || "";
  });
  (d.myth.variants || []).forEach(v => {
    v.variant_title = v.variant_title || v.translated_title || v.original_title || v.story_title || "";
    v.historical_period = v.historical_period || v.estimated_composition_date || "";
    v.documented_facts = v.documented_facts || v.documented_level_1 || "";
    v.scientific_interpretation = v.scientific_interpretation || v.interpretation_level_2 || "";
    v.origin_hypothesis = v.origin_hypothesis || v.hypothesis_level_3 || "";
  });
  (d.myth.cultures || []).forEach(c => {
    c.description = c.description || c.cultural_notes || "";
  });
  (d.myth.religionsTaxonomy || []).forEach(r => {
    r.category_fa = r.category_fa || relCatMap[r.category] || r.category || "سنت دینی";
    r.era_label = r.era_label || r.origin_period || "";
    r.summary_fa = r.summary_fa || r.core_worldview_fa || "";
    r.core_texts_fa = r.core_texts_fa || r.signature_stories_fa || "";
  });
  (d.myth.nameEtymologies || []).forEach(e => {
    e.ancient_form = e.ancient_form || e.original_script || "";
    e.language_chain = e.language_chain || e.root_language || "";
    e.meaning_fa = e.meaning_fa || e.literal_meaning_fa || "";
    e.evolution_chain = e.evolution_chain || e.evolution_chain_fa || "";
  });
  if (d.myth.atlasHealth) {
    d.myth.atlasHealth.counts = d.myth.atlasHealth.counts || d.myth.atlasHealth.kpis || {};
    (d.myth.atlasHealth.expansionQueue || []).forEach(q => {
      q.title = q.title || (q.type ? `${q.type} — ${q.target || ""}` : (q.target || ""));
      q.reason = q.reason || q.action || q.description || "";
    });
  }
  return d;
}

async function boot() {
  try {
    const res = await fetch("data/unified-data.json");
    if (!res.ok) throw new Error("HTTP " + res.status);
    DATA = normalizeDataset(await res.json());
    window.DATA = DATA;
  } catch (err) {
    const home = document.getElementById("page-home");
    if (home) {
      home.innerHTML = `<div class="wrap" style="padding:48px 16px;"><h1>خطا در بارگذاری داده‌های اطلس</h1><p>لطفاً صفحه را یک‌بار تازه کن.</p></div>`;
    }
    return;
  }

  window.addEventListener("hashchange", parseHash);
  parseHash();
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
