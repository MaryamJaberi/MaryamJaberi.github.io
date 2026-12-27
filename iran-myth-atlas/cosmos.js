/* ==========================================================================
   فصل ۱ (کیهان، حیات و ایران‌زمین)، فصل ۴ (سرزمین‌ها، ادیان و نام‌ها) و فصل ۵ (از کجا معلوم؟)
   طراحی یکدست به سبک سیمرغ: هر صفحه یک پرسش، خواندن قدم‌به‌قدم، جزئیات تاشو
   ========================================================================== */
(() => {
"use strict";

const S = () => window.AtlasShell;
const fa = n => S().fa(n);
const esc = s => S().esc(s);

function renderMilestoneCard(m, storiesMap) {
  const linked = (m.story_ids || [])
    .map(id => storiesMap.get(id))
    .filter(Boolean)
    .map(st => `<a class="badge gold" href="#story/${esc(st.story_id)}">${esc(st.canonical_title)} ←</a>`)
    .join(" ");

  const timeLbl = m.time_label_fa || m.time_label || "";
  const emerged = m.species_emerged_fa || m.species_emerged || "";
  const extinct = m.species_extinct_fa || m.species_extinct || "";
  const evidence = m.key_evidence_fa || m.scientific_evidence || "—";

  const bioBits = (emerged || extinct) ? `
    <div style="display:flex;flex-wrap:wrap;gap:10px;margin:8px 0;font-size:.88rem;">
      ${emerged ? `<span class="badge teal">پدیدار شد: ${esc(emerged)}</span>` : ""}
      ${extinct ? `<span class="badge" style="color:var(--err);">منقرض شد: ${esc(extinct)}</span>` : ""}
    </div>` : "";

  const takeaway = window.AtlasLessons?.COSMOS_TAKEAWAYS?.[m.milestone_id];
  return `
    <article class="milestone-row">
      <img class="milestone-img" src="${esc(m.image_path || "img/cb_01.svg")}" alt="${esc(m.title_fa)}" loading="lazy" />
      <div>
        <div class="milestone-time">${esc(timeLbl)}</div>
        <h3>${esc(m.title_fa)}</h3>
        <p style="margin:4px 0 8px;color:var(--ink-2);">${esc(m.summary_fa)}</p>
        ${takeaway ? `<div class="takeaway-line"><strong>نکتهٔ کلیدی:</strong> ${esc(takeaway)}</div>` : ""}
        ${bioBits}
        ${linked ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">${linked}</div>` : ""}
        <details class="ma-more">
          <summary>مدرک علمی و پیوند پژوهش <small>${esc(m.subtitle_fa || "")}</small></summary>
          <div class="ma-more-body">
            <p style="margin:0 0 8px;color:var(--ink-2);"><strong>گواه علمی:</strong> ${esc(evidence)}</p>
            ${m.external_link ? `<a class="ma-btn" href="${esc(m.external_link)}" target="_blank" rel="noopener">مشاهدهٔ منبع علمی ↗</a>` : ""}
          </div>
        </details>
      </div>
    </article>`;
}

/* ==========================================================================
   فصل ۱: از بیگ‌بنگ تا نخستین قصه‌گو چه گذشت؟ (#cosmos)
   ========================================================================== */
function renderCosmosPage(DATA, openStoryById) {
  const el = document.getElementById("page-cosmos");
  if (!el || !DATA) return;

  const timeline = DATA.myth.cosmosTimeline || [];
  const storiesMap = new Map((DATA.myth.stories || []).map(s => [s.story_id, s]));
  const clades = DATA.iran.cladesOfLife || [];
  const iranTimeline = DATA.iran.timeline || [];

  const cosmosItems = timeline.filter(x => x.era_group === "cosmos");
  const lifeItems = timeline.filter(x => x.era_group === "life");
  const humanItems = timeline.filter(x => x.era_group === "human");

  el.innerHTML = `
    <header class="ma-head">
      <p class="q">پرسش ۱ از ۵ · از بیگ‌بنگ تا نخستین قصه‌گو چه گذشت؟</p>
      <h1>کیهان، حیات، تبار و فلات ایران</h1>
      <p class="ans">قصه‌های انسان در خلأ ساخته نشده‌اند؛ آن‌ها آخرین برگِ داستانی ۱۳٫۸ میلیارد ساله‌اند که از بیگ‌بنگ و کهکشان‌های جیمز وب آغاز شد، از پنج انقراض بزرگ گذشت و در چهارراه زاگرس و ایران‌زمین به نخستین روایت‌های بشر رسید.</p>
      <p class="do">این صفحه بلند است، پس قدم‌به‌قدم می‌رویم. می‌توانی بخش به بخش بخوانی یا روی «همه را یک‌جا نشان بده» بزنی.</p>
    </header>

    <section data-ma-step="کیهان و جیمز وب">
      <div class="lesson-card" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
        <div>
          <strong style="display:block;color:var(--teal);">قطعهٔ ۱ از نقشهٔ بزرگ علم · خانهٔ اصلیِ زمین‌شناسی و قاره‌ها</strong>
          <span style="font-size:.92rem;color:var(--ink-2);">اینجا پیش‌درآمد روایی را می‌خوانی؛ برای نقشه‌های واقعیِ حرکت قاره‌ها و ۳۲ ایستگاه زمین‌شناسی مستقیم به خانهٔ اصلی‌اش برو:</span>
        </div>
        <a class="ma-btn pri" href="earth/index.html?lang=fa#era-big-bang">ورود به زمین در گذر زمان ←</a>
      </div>
      <div id="cosmos-calendar-host"></div>
      <div class="panel-box">
        <h2>از بیگ‌بنگ تا زمین و گردش سیارات</h2>
        <p style="margin:0 0 14px;color:var(--ink-2);">هر مقطع با تصویر اختصاصی و نکتهٔ کلیدی‌اش:</p>
        ${cosmosItems.map(m => renderMilestoneCard(m, storiesMap)).join("")}
      </div>
    </section>

    <section data-ma-step="حیات و ۵ انقراض">
      <div class="lesson-card" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
        <div>
          <strong style="display:block;color:var(--teal);">خانهٔ اصلیِ درخت حیات و انقراض‌ها در نقشهٔ بزرگ علم</strong>
          <span style="font-size:.92rem;color:var(--ink-2);">اینجا آزمایشگاه کوتاهِ ۵ انقراض را می‌بینی؛ برای نقشه‌های دوران پرمین، کامبرین و چیکسولوب به خانهٔ اصلی برو:</span>
        </div>
        <a class="ma-btn pri" href="earth/index.html?lang=fa#era-end-permian">دیدن در زمین در گذر زمان ←</a>
      </div>
      <div id="cosmos-extinction-host"></div>
      <div class="panel-box">
        <h2>از نخستین سلول (لوکا) تا پنج انقراض بزرگ و پستانداران</h2>
        <p style="margin:0 0 14px;color:var(--ink-2);">هر جهش بزرگ در تاریخ حیات زمین — چه گونه‌هایی پدید آمدند و چه گونه‌هایی از میان رفتند:</p>
        ${lifeItems.map(m => renderMilestoneCard(m, storiesMap)).join("")}
      </div>
      ${clades.length ? `
        <details class="ma-more">
          <summary>شاخه‌های بزرگ درخت حیات <small>${fa(clades.length)} شاخهٔ کلیدی از باکتری تا نخستی‌ها</small></summary>
          <div class="ma-more-body card-grid">
            ${clades.map(c => `
              <div class="subcard">
                <div style="font-size:.84rem;color:var(--teal);font-weight:700;">${esc(c.appeared || c.era || "")}</div>
                <h3 style="margin:4px 0;">${esc(c.nameFa || c.name || "")}</h3>
                <p style="margin:0;font-size:.9rem;color:var(--ink-2);">${esc(c.descFa || c.summaryFa || c.description || "")}</p>
              </div>
            `).join("")}
          </div>
        </details>` : ""}
    </section>

    <section data-ma-step="زاگرس و ایران‌زمین">
      <div class="lesson-card" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
        <div>
          <strong style="display:block;color:var(--gold);">قطعهٔ ۲ از نقشهٔ بزرگ علم · خانهٔ اصلیِ تبار و DNA باستانی</strong>
          <span style="font-size:.92rem;color:var(--ink-2);">برای نقشه‌های واقعی AADR (۱۷ هزار ژنوم باستانی)، غارهای زاگرس و رادیوکربن به اطلس تبار انسان برو، و برای ژنتیک مدرن به ویکی ژنتیک دانش‌سرا:</span>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <a class="ma-btn pri" href="earth/tabar/index.html#/iran">اطلس تبار انسان (زاگرس) ←</a>
          <a class="ma-btn" href="../daneshsara/tabar/index.html">ویکی ژنتیک و تکامل ←</a>
        </div>
      </div>
      <div class="panel-box">
        <h2>انسان خردمند، زاگرس و تولد نخستین قصه‌ها</h2>
        ${humanItems.map(m => renderMilestoneCard(m, storiesMap)).join("")}
      </div>

      <div class="panel-box">
        <h2>سفر زمانی در ۱۲ دورهٔ ایران‌زمین (از اقیانوس تتیس تا امروز)</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">نوار زمان را جابه‌جا کن تا ببینی در هر دوره در فلات ایران چه می‌گذشت و هم‌زمان در جهان چه قصه‌هایی شکل می‌گرفت:</p>
        <div class="subcard">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
            <strong id="cosmos-iran-name" style="color:var(--gold);font-size:1.15rem;"></strong>
            <span id="cosmos-iran-period" class="badge gold"></span>
          </div>
          <input id="cosmos-iran-slider" type="range" min="0" max="${Math.max(0, iranTimeline.length - 1)}" value="3" step="1" aria-label="انتخاب دوره تاریخی ایران‌زمین" />
          <div style="display:flex;gap:8px;margin:10px 0 14px;flex-wrap:wrap;">
            <button type="button" class="ma-btn" id="cosmos-iran-prev">→ دورهٔ قبلی</button>
            <button type="button" class="ma-btn pri" id="cosmos-iran-next">دورهٔ بعدی ←</button>
          </div>
          <div class="grid-2">
            <div><strong style="color:var(--gold);">در ایران‌زمین:</strong> <p id="cosmos-iran-desc" style="margin:4px 0 0;color:var(--ink-2);"></p></div>
            <div><strong style="color:var(--teal);">هم‌زمان در جهان:</strong> <p id="cosmos-world-desc" style="margin:4px 0 0;color:var(--ink-2);"></p></div>
          </div>
        </div>
      </div>
    </section>

    <section data-ma-step="آرشیوهای پیوسته">
      <div class="panel-box">
        <h2>آرشیوهای علمی پیوسته (زمین‌شناسی و DNA باستانی)</h2>
        <p style="margin:0 0 16px;color:var(--ink-2);">اگر می‌خواهی عمیق‌تر در جغرافیای دیرینه و ژنتیک تبار بروی، این سه پروژه مستقیم به همین اطلس وصل‌اند:</p>
        <div class="grid-3">
          <div class="subcard" style="display:flex;flex-direction:column;gap:8px;">
            <span class="badge teal" style="align-self:start;">تاریخ سیاره و قاره‌ها</span>
            <h3>زمین در گذر زمان</h3>
            <p style="margin:0;color:var(--ink-2);font-size:.92rem;">نقشه قاره‌ها، اقیانوس تتیس و حیات از ۴٫۵ میلیارد سال پیش.</p>
            <a class="ma-btn" style="margin-top:auto;" href="../earth-through-time/index.html" target="_blank" rel="noopener">باز کردن ↗</a>
          </div>
          <div class="subcard" style="display:flex;flex-direction:column;gap:8px;">
            <span class="badge gold" style="align-self:start;">باستان‌شناسی و AADR</span>
            <h3>ویکی تبار (پارینه‌سنگی)</h3>
            <p style="margin:0;color:var(--ink-2);font-size:.92rem;">غارهای زاگرس، رادیوکربن و نقشه DNA باستانی.</p>
            <a class="ma-btn" style="margin-top:auto;" href="../earth-through-time/tabar/index.html" target="_blank" rel="noopener">باز کردن ↗</a>
          </div>
          <div class="subcard" style="display:flex;flex-direction:column;gap:8px;">
            <span class="badge" style="align-self:start;">ژنتیک جمعیت</span>
            <h3>ویکی تبار دانش‌سرا</h3>
            <p style="margin:0;color:var(--ink-2);font-size:.92rem;">مدخل‌های تبارشناسی، خط زمانی استپ و آزمایشگاه‌ها.</p>
            <a class="ma-btn" style="margin-top:auto;" href="../daneshsara/tabar/index.html" target="_blank" rel="noopener">باز کردن ↗</a>
          </div>
        </div>
      </div>
    </section>

    ${S().renderNextHtml("cosmos")}
  `;

  // Wire Iran 12-era slider
  const slider = document.getElementById("cosmos-iran-slider");
  const drawEra = idx => {
    const item = iranTimeline[idx];
    if (!item) return;
    document.getElementById("cosmos-iran-name").textContent = item.nameFa || "";
    document.getElementById("cosmos-iran-period").textContent = item.periodDisplay || "";
    document.getElementById("cosmos-iran-desc").textContent = item.keyAchievementFa || item.summaryFa || "";
    document.getElementById("cosmos-world-desc").textContent = item.worldSyncFa || "";
  };
  if (slider && iranTimeline.length) {
    slider.addEventListener("input", () => drawEra(Number(slider.value)));
    document.getElementById("cosmos-iran-prev")?.addEventListener("click", () => {
      slider.value = String(Math.max(0, Number(slider.value) - 1));
      drawEra(Number(slider.value));
    });
    document.getElementById("cosmos-iran-next")?.addEventListener("click", () => {
      slider.value = String(Math.min(iranTimeline.length - 1, Number(slider.value) + 1));
      drawEra(Number(slider.value));
    });
    drawEra(Number(slider.value));
  }

  if (window.AtlasLessons) {
    window.AtlasLessons.renderCosmicCalendar(document.getElementById("cosmos-calendar-host"));
    window.AtlasLessons.renderExtinctionLab(document.getElementById("cosmos-extinction-host"));
  }
  S().mountSteps(el);
  S().annotateTerms(el);
}

/* ==========================================================================
   فصل ۴: قصه‌های یک سرزمین و نام‌هایش از کجا آمده‌اند؟ (#lands)
   ========================================================================== */
function renderLandsPage(DATA) {
  const el = document.getElementById("page-lands");
  if (!el || !DATA) return;

  const cultures = DATA.myth.cultures || [];
  const variants = DATA.myth.variants || [];
  const storiesMap = new Map((DATA.myth.stories || []).map(s => [s.story_id, s]));
  const conns = DATA.myth.connections || [];
  const religions = DATA.myth.religionsTaxonomy || [];
  const etymologies = DATA.myth.nameEtymologies || [];

  const relCategories = ["همه", ...new Set(religions.map(r => r.category_fa).filter(Boolean))];

  el.innerHTML = `
    <header class="ma-head">
      <p class="q">پرسش ۴ از ۵ · قصه‌های یک سرزمین و نام‌هایش از کجا آمده‌اند؟</p>
      <h1>سرزمین‌ها، ادیان و ریشهٔ نام‌ها</h1>
      <p class="ans">هر سرزمینی بخشی از قصه‌هایش را خودش زاییده، بخشی را از همسایگان گرفته و بخشی را به دیگران داده است. اینجا هم نقشهٔ ورودی و خروجی هر تمدن را می‌بینی، هم سنت‌های دینی جهان و هم ریشهٔ نام قهرمان‌ها را.</p>
    </header>

    <section data-ma-step="قصه‌های هر سرزمین">
      <div class="lesson-card">
        <strong style="display:block;color:var(--teal);margin-bottom:4px;">چرا فلات ایران چهارراه قصه‌های جهان شد؟</strong>
        <p style="margin:0;color:var(--ink-2);font-size:.94rem;">فلات ایران دقیقاً میان بین‌النهرین و مصر در غرب، هند و چین در شرق، و استپ‌های اوراسیا در شمال قرار دارد. همین جغرافیا باعث شد هم بسیاری از قصه‌های هندوایرانی و شاهنامه اینجا ریشه بگیرند و هم قصه‌های جادهٔ ابریشم و خاورنزدیک از همین گذرگاه به شرق و غرب بروند.</p>
      </div>
      <div class="panel-box">
        <h2>یک سرزمین را انتخاب کن</h2>
        <div class="search-bar">
          <select id="land-culture-select" class="ma-select" aria-label="انتخاب سرزمین یا تمدن" style="flex:1 1 280px;">
            ${cultures.map(c => `<option value="${esc(c.culture_id)}"${c.culture_id === "CUL-IRN" ? " selected" : ""}>${esc(c.name)} — ${esc(c.geographic_region || "")}</option>`).join("")}
          </select>
        </div>
        <div id="land-detail-out"></div>
      </div>
    </section>

    <section data-ma-step="ادیان و سنت‌ها">
      <div class="panel-box">
        <h2>ادیان، مذاهب و سنت‌های کهن جهان</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">بررسی کاملاً علمی، بی‌طرفانه و محترمانهٔ ${fa(religions.length)} سنت دینی، آیینی و بومی و پیوند روایی آن‌ها با قصه‌های اطلس:</p>
        <div class="ma-tabs" role="tablist" id="rel-cat-tabs">
          ${relCategories.map((c, i) => `<button type="button" class="ma-tab" role="tab" aria-selected="${i === 0}" data-rcat="${esc(c)}">${esc(c)}</button>`).join("")}
        </div>
        <div id="rel-cards-grid" class="card-grid-2"></div>
      </div>
    </section>

    <section data-ma-step="ریشهٔ نام‌ها">
      <div class="panel-box">
        <h2>ریشه‌شناسی نام‌های اسطوره‌ای و تاریخی (${fa(etymologies.length)} نام)</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">نام «جمشید»، «فریدون»، «سیمرغ»، «سیاوش»، «نوح» یا «ادیپ» از کدام زبان آمده و در اصل چه معنایی داشته است؟</p>
        <div class="search-bar">
          <input id="etym-search" class="search-input" type="search" placeholder="جست‌وجوی نام: جمشید، سیمرغ، موسی، فریدون، ادیپ..." />
        </div>
        <div id="etym-grid" class="card-grid-2"></div>
      </div>
    </section>

    ${S().renderNextHtml("lands")}
  `;

  // 1. Land explorer logic
  const drawLand = cid => {
    const c = cultures.find(x => x.culture_id === cid);
    const out = document.getElementById("land-detail-out");
    if (!c || !out) return;

    const myVars = variants.filter(v => v.culture_id === cid);
    const myVarIds = new Set(myVars.map(v => v.variant_id));
    const vById = new Map(variants.map(v => [v.variant_id, v]));

    // Classify stories in this land: earliest attested here (indigenous/origin), imported, exported
    const myStoryIds = [...new Set(myVars.map(v => v.story_id))];
    let originHere = 0, sharedHere = 0;
    const storyRows = myStoryIds.map(sid => {
      const st = storiesMap.get(sid);
      const allV = variants.filter(v => v.story_id === sid).sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
      const isEarliest = allV[0] && allV[0].culture_id === cid;
      if (isEarliest) originHere++; else sharedHere++;
      const localV = myVars.find(v => v.story_id === sid);
      return { st, localV, isEarliest, earliestCulture: allV[0]?.culture_name || "" };
    }).filter(x => x.st);

    const incoming = [];
    const outgoing = [];
    conns.forEach(cn => {
      const a = vById.get(cn.source_variant_id);
      const b = vById.get(cn.target_variant_id);
      if (!a || !b) return;
      if (myVarIds.has(b.variant_id) && !myVarIds.has(a.variant_id)) incoming.push(a.culture_name);
      if (myVarIds.has(a.variant_id) && !myVarIds.has(b.variant_id)) outgoing.push(b.culture_name);
    });
    const topCounts = arr => {
      const m = new Map();
      arr.forEach(k => m.set(k, (m.get(k) || 0) + 1));
      return [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, 6);
    };
    const topIn = topCounts(incoming);
    const topOut = topCounts(outgoing);
    const tot = Math.max(1, storyRows.length);
    const origPct = Math.round((originHere / tot) * 100);
    const sharedPct = 100 - origPct;

    out.innerHTML = `
      <div class="subcard" style="margin-bottom:16px;">
        <h3 style="margin-bottom:6px;">${esc(c.name)} <small style="font-weight:400;color:var(--ink-3);">(${esc(c.geographic_region || "")})</small></h3>
        <p style="margin:0 0 12px;color:var(--ink-2);">${esc(c.description || "تمدن و حوزهٔ فرهنگی ثبت‌شده در اطلس.")}</p>
        <div class="bars">
          <div><span>کهن‌ترین گواه اینجا</span><i style="--w:${origPct}%;--k:var(--gold)"></i><b>${fa(originHere)}</b></div>
          <div><span>روایت مشترک/همتا</span><i style="--w:${sharedPct}%;--k:var(--teal)"></i><b>${fa(sharedHere)}</b></div>
        </div>
        <div class="grid-2" style="margin-top:16px;">
          <div>
            <strong style="font-size:.9rem;">بیشترین پیوند از سمتِ:</strong>
            <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">
              ${topIn.length ? topIn.map(([n, cnt]) => `<span class="badge">${esc(n)} (${fa(cnt)})</span>`).join("") : `<span class="muted">پیوند ورودی مستقیمی ثبت نشده</span>`}
            </div>
          </div>
          <div>
            <strong style="font-size:.9rem;">بیشترین اثرگذاری به سمتِ:</strong>
            <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">
              ${topOut.length ? topOut.map(([n, cnt]) => `<span class="badge teal">${esc(n)} (${fa(cnt)})</span>`).join("") : `<span class="muted">پیوند خروجی مستقیمی ثبت نشده</span>`}
            </div>
          </div>
        </div>
      </div>

      <h3 style="margin:0 0 10px;">قصه‌های ثبت‌شده در ${esc(c.name)} (${fa(storyRows.length)} قصه)</h3>
      <div class="card-grid">
        ${storyRows.map(({ st, localV, isEarliest, earliestCulture }) => `
          <a class="story-card" href="#story/${esc(st.story_id)}">
            <div class="story-card-body">
              <div class="story-card-meta">
                <span class="${isEarliest ? "gold" : "teal"}">${isEarliest ? "کهن‌ترین گواه این قصه" : "همتا با " + esc(earliestCulture)}</span>
              </div>
              <h3>${esc(st.canonical_title)}</h3>
              <p>${esc(localV?.variant_title || st.core_summary || "")}</p>
              <div class="story-card-foot">
                <span>${esc(localV?.historical_period || "")}</span>
                <span style="color:var(--teal);font-weight:700;">بررسی قصه ←</span>
              </div>
            </div>
          </a>
        `).join("")}
      </div>`;
  };

  const sel = document.getElementById("land-culture-select");
  if (sel) {
    sel.addEventListener("change", () => drawLand(sel.value));
    drawLand(sel.value);
  }

  // 2. Religions tabs
  const drawReligions = cat => {
    const grid = document.getElementById("rel-cards-grid");
    if (!grid) return;
    const list = cat === "همه" ? religions : religions.filter(r => r.category_fa === cat);
    grid.innerHTML = list.map(r => {
      const links = (r.story_ids || []).map(id => storiesMap.get(id)).filter(Boolean)
        .map(st => `<a class="badge gold" href="#story/${esc(st.story_id)}">${esc(st.canonical_title)}</a>`).join(" ");
      return `
        <article class="subcard" style="display:flex;flex-direction:column;gap:8px;">
          <div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:.84rem;color:var(--ink-3);">
            <span class="badge teal">${esc(r.category_fa)}</span>
            <span>${esc(r.origin_region)} · ${esc(r.era_label)}</span>
          </div>
          <h3>${esc(r.name_fa)}</h3>
          <p style="margin:0;color:var(--ink-2);font-size:.92rem;">${esc(r.summary_fa)}</p>
          ${r.core_texts_fa ? `<p style="margin:0;font-size:.86rem;color:var(--ink-3);"><strong>متون شاخص:</strong> ${esc(r.core_texts_fa)}</p>` : ""}
          ${links ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:4px;">${links}</div>` : ""}
        </article>`;
    }).join("");
  };
  const rTabs = document.getElementById("rel-cat-tabs");
  if (rTabs) {
    rTabs.addEventListener("click", e => {
      const b = e.target.closest("[data-rcat]");
      if (!b) return;
      rTabs.querySelectorAll("[role=tab]").forEach(x => x.setAttribute("aria-selected", String(x === b)));
      drawReligions(b.dataset.rcat);
    });
    drawReligions("همه");
  }

  // 3. Etymologies search
  const drawEtyms = q => {
    const grid = document.getElementById("etym-grid");
    if (!grid) return;
    const nq = S().normFa(q);
    const list = !nq ? etymologies : etymologies.filter(e =>
      S().normFa(`${e.name_fa} ${e.ancient_form} ${e.language_chain} ${e.meaning_fa} ${e.cognates_fa}`).includes(nq)
    );
    grid.innerHTML = list.length ? list.map(e => {
      const links = (e.story_ids || []).map(id => storiesMap.get(id)).filter(Boolean)
        .map(st => `<a class="badge gold" href="#story/${esc(st.story_id)}">${esc(st.canonical_title)}</a>`).join(" ");
      return `
        <article class="subcard" style="display:flex;flex-direction:column;gap:6px;">
          <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px;">
            <h3>${esc(e.name_fa)}</h3>
            <span class="badge">${esc(e.ancient_form || "")}</span>
          </div>
          <div style="font-size:.86rem;color:var(--teal);font-weight:600;">${esc(e.language_chain || "")}</div>
          <p style="margin:0;color:var(--ink);font-size:.94rem;"><strong>معنا:</strong> ${esc(e.meaning_fa || "")}</p>
          ${e.evolution_chain ? `<p style="margin:0;color:var(--ink-2);font-size:.88rem;"><strong>سیر تحول:</strong> ${esc(e.evolution_chain)}</p>` : ""}
          ${e.cognates_fa ? `<p style="margin:0;color:var(--ink-3);font-size:.86rem;"><strong>هم‌ریشه‌ها:</strong> ${esc(e.cognates_fa)}</p>` : ""}
          ${links ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:4px;">${links}</div>` : ""}
        </article>`;
    }).join("") : `<p class="muted">نامی با این عبارت پیدا نشد.</p>`;
  };
  const eInp = document.getElementById("etym-search");
  if (eInp) {
    eInp.addEventListener("input", () => drawEtyms(eInp.value));
    drawEtyms("");
  }

  if (window.AtlasLessons) {
    window.AtlasLessons.renderCosmicCalendar(document.getElementById("cosmos-calendar-host"));
    window.AtlasLessons.renderExtinctionLab(document.getElementById("cosmos-extinction-host"));
  }
  S().mountSteps(el);
  S().annotateTerms(el);
}

/* ==========================================================================
   فصل ۵: این حرف‌ها چقدر سند دارد؟ (#sources)
   ========================================================================== */
function renderSourcesPage(DATA) {
  const el = document.getElementById("page-sources");
  if (!el || !DATA) return;

  const h = DATA.myth.atlasHealth || {};
  const counts = h.counts || {};
  const queue = h.expansionQueue || [];
  const variants = DATA.myth.variants || [];
  const confCounts = { A: 0, B: 0, C: 0, D: 0 };
  variants.forEach(v => { if (confCounts[v.confidence_level] !== undefined) confCounts[v.confidence_level]++; });
  const totalV = Math.max(1, variants.length);

  el.innerHTML = `
    <header class="ma-head">
      <p class="q">پرسش ۵ از ۵ · این حرف‌ها چقدر سند دارد؟</p>
      <h1>شواهد، روش علمی و سلامت زندهٔ اطلس</h1>
      <p class="ans">در این اطلس هیچ شباهتی بدون تفکیک «گواه مکتوب»، «تفسیر تطبیقی» و «فرضیهٔ ریشه» کنار هم گذاشته نمی‌شود. هر ادعا درجهٔ اطمینان (A تا D) دارد و اگر مدرک تازه‌ای پیدا شود قابل اصلاح است.</p>
    </header>

    <section data-ma-step="درجهٔ اطمینان">
      <div class="panel-box">
        <h2>تفکیک سه لایهٔ علمی و ترکیب اطمینان ${fa(variants.length)} روایت</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">هر نسخهٔ یک قصه بر پایهٔ مستند بودنِ متن اولیه و اجماع پژوهشی یکی از چهار درجهٔ زیر را می‌گیرد:</p>
        <div class="stack-bar" style="max-width:560px;" role="img" aria-label="نسبت درجه‌های اطمینان روایات">
          <i style="--w:${Math.max(1, confCounts.A)};--k:var(--ok)" title="درجه A"></i>
          <i style="--w:${Math.max(1, confCounts.B)};--k:var(--gold)" title="درجه B"></i>
          <i style="--w:${Math.max(1, confCounts.C)};--k:var(--ac)" title="درجه C"></i>
          ${confCounts.D ? `<i style="--w:${confCounts.D};--k:var(--err)" title="درجه D"></i>` : ""}
        </div>
        <div class="stack-legend" style="margin-bottom:18px;">
          <span><i style="background:var(--ok)"></i>درجه A (${fa(confCounts.A)})</span>
          <span><i style="background:var(--gold)"></i>درجه B (${fa(confCounts.B)})</span>
          <span><i style="background:var(--ac)"></i>درجه C (${fa(confCounts.C)})</span>
          ${confCounts.D ? `<span><i style="background:var(--err)"></i>درجه D (${fa(confCounts.D)})</span>` : ""}
        </div>
        <div class="grid-2">
          <div class="subcard"><h3>درجهٔ A — سند دست‌اول</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">متن کهن مستقیماً موجود است (مثل لوح گیلگمش، پاپیروس دوربینی، اوستا، ریگ‌ودا، تورات، شاهنامه).</p></div>
          <div class="subcard"><h3>درجهٔ B — اجماع تطبیقی</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">پیوند ساختاری میان دو سنت با پشتیبانی پژوهشگران اسطوره‌شناسی و زبان‌شناسی تأیید شده است.</p></div>
          <div class="subcard"><h3>درجهٔ C — فرضیهٔ محتمل</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">شباهت چشمگیر است اما مسیر دقیق انتقال (تماس فرهنگی یا پیدایش مستقل) هنوز محل بحث است.</p></div>
          <div class="subcard"><h3>درجهٔ D — گمانه‌زنی اولیه</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">شباهت موضوعی کلی بدون گواه مستقیم تماس تاریخی.</p></div>
        </div>
      </div>
      <div class="obs-charter" aria-label="منشور علمی و اخلاقی اطلس">
        <h3 style="margin-bottom:6px;">منشور علمی و اخلاقی اطلس قصه‌های جهان</h3>
        <ul>
          <li><strong>محوریت ایران = نقطهٔ شروع جغرافیایی، نه برتری فرهنگی:</strong> همهٔ تمدن‌ها و اقوام ۵ قاره با تراز علمی یکسان بررسی می‌شوند.</li>
          <li><strong>کهن‌ترین گواه ≠ خاستگاه قطعی:</strong> بسیاری از قصه‌ها پیش از خط به شکل شفاهی زیسته‌اند؛ هرجا مدرک قطعی نداریم صادقانه می‌گوییم «نمی‌دانیم».</li>
          <li><strong>احترام به سنت‌های زنده:</strong> هیچ دین، مذهب یا فرهنگ زنده‌ای صرفاً اثر باستانی نیست؛ میان دادهٔ تاریخی، باور دینی و تفسیر علمی تفکیک روشن برقرار است.</li>
          <li><strong>حق اصلاح و چندصدایی:</strong> هر ادعا تاریخ بررسی و منبع دارد و با یافته‌های علمی تازه قابل بازبینی است.</li>
        </ul>
      </div>
    </section>

    <section data-ma-step="منابع باز">
      <div class="panel-box">
        <h2>پایگاه‌های علمی و منابع بازِ استفاده‌شده</h2>
        <div class="card-grid-2">
          <div class="subcard"><h3>فهرست جهانی قصه‌ها (ATU و تامپسون)</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">استاندارد بین‌المللی شماره‌گذاری تیپ قصه‌ها (آرنه–تامپسون–اوتر) و کدهای بن‌مایهٔ استیث تامپسون.</p></div>
          <div class="subcard"><h3>کاتالوگ برزکین (Berezkin)</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">پراکنش جغرافیایی و تاریخی بیش از ۳٬۰۰۰ بن‌مایهٔ اسطوره‌ای در پنج قاره.</p></div>
          <div class="subcard"><h3>فهرست مارزلف و پایگاه گنجور</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">تیپ‌شناسی قصه‌های عامیانهٔ فارسی (مارزلف) و ابیات اصلی شاهنامه و متون کهن فارسی در گنجور.</p></div>
          <div class="subcard"><h3>سفاریا (Sefaria) و پلیادس (Pleiades)</h3><p style="margin:0;color:var(--ink-2);font-size:.92rem;">ارجاع مستقیم به متون کهن سنت ابراهیمی و مختصات باستان‌شناسی شهرها و سرزمین‌های جهان باستان.</p></div>
        </div>
      </div>
    </section>

    <section data-ma-step="سلامت اطلس">
      <div class="panel-box">
        <h2>سلامت زندهٔ پایگاه داده و صف توسعهٔ بعدی</h2>
        <p style="margin:0 0 14px;color:var(--ink-2);">این اطلس پویا و خودتوسعه‌دهنده است؛ وضعیت واقعی داده‌های امروز و خلأهایی که برای دور بعدی شناسایی شده:</p>
        <div class="grid-3" style="margin-bottom:18px;">
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--ac);">${fa(counts.stories || 130)}</strong><div class="muted">پروندهٔ قصهٔ جهان</div></div>
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--gold);">${fa(counts.variants || variants.length)}</strong><div class="muted">نسخهٔ تاریخی و بومی</div></div>
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--teal);">${fa(counts.motifBridges || 621)}</strong><div class="muted">پیوند خودکار موتیف</div></div>
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--ok);">${fa(counts.fkErrors ?? 0)}</strong><div class="muted">خطای پیوند پایگاه داده</div></div>
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--ok);">${fa(counts.orphanStories ?? 0)}</strong><div class="muted">قصهٔ بی‌نسخه یا جداافتاده</div></div>
          <div class="subcard"><strong style="font-size:1.6rem;color:var(--ac);">${fa(counts.etymologies || 32)}</strong><div class="muted">ریشه‌شناسی نام‌ها</div></div>
        </div>
        ${queue.length ? `
          <details class="ma-more" open>
            <summary>صف اولویت‌دار توسعهٔ بعدی اطلس <small>${fa(queue.length)} حوزهٔ پیشنهادی</small></summary>
            <div class="ma-more-body">
              <ol style="margin:0;padding-inline-start:22px;color:var(--ink-2);">
                ${queue.map(q => `<li style="margin-bottom:8px;"><strong>${esc(q.title || q.target || "")}:</strong> ${esc(q.reason || q.description || "")}</li>`).join("")}
              </ol>
            </div>
          </details>` : ""}
      </div>
    </section>

    ${S().renderNextHtml("sources")}
  `;

  if (window.AtlasLessons) {
    window.AtlasLessons.renderCosmicCalendar(document.getElementById("cosmos-calendar-host"));
    window.AtlasLessons.renderExtinctionLab(document.getElementById("cosmos-extinction-host"));
  }
  S().mountSteps(el);
  S().annotateTerms(el);
}

window.AtlasCosmos = {
  renderCosmosPage,
  renderLandsPage,
  renderSourcesPage
};
})();
