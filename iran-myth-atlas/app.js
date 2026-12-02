// Iran-Zamin & Earth Myth Atlas — Creative DataViz Edition
// Incorporates: Animated Streamline Flows (Earth Nullschool / Bird Migration),
// Granular Event Dot-Matrix with Brushing & Linking (Histography),
// Guided Editorial Tours (The Pudding / Atlas Obscura),
// Auto-rewound D3 GeoJSON Territories, AADR Ancient DNA, Iran Zoom Map & D3 Force Network.

let DATA = null;
let IS_STATIC = false;
let activeEraIndex = 5; // Default: Achaemenid Era
let activeStoryId = 'ALL';
let activeMech = 'all';
let selectedVariantId = 'VAR-0102'; // Fereydun & Zahhak
let hoveredVariantId = null;
let selectedIranSiteId = 'SITE-DAMAVAND';
let graphInitialized = false;
let playTimer = null;

const MECH_META = {
  common_origin: { label: 'ریشه مشترک (ارثی)', color: 'var(--origin)', dash: 'none', marker: 'url(#arr-orig)' },
  diffusion:     { label: 'انتقال فرهنگی (تماس)', color: 'var(--diffusion)', dash: '7,5', marker: 'url(#arr-diff)' },
  independent:   { label: 'پیدایش مستقل / همگرایی', color: 'var(--independent)', dash: '2,5', marker: 'none' }
};

const worldProj = d3.geoEquirectangular()
  .rotate([-53, 0])
  .scale(156)
  .translate([500, 240]);
const worldPath = d3.geoPath(worldProj);

// Helper: Fix D3 spherical polygon winding order automatically so territories NEVER invert!
function safePolygonFeature(coords) {
  const feat = { type: 'Feature', geometry: { type: 'Polygon', coordinates: coords } };
  if (d3.geoArea(feat) > 2 * Math.PI) {
    feat.geometry.coordinates = coords.map(ring => [...ring].reverse());
  }
  return feat;
}

const IRAN_TERRITORIES = {
  elam_pilot: { label: 'قلمرو عیلام و فلات غربی ایران', coords: [[[46,34],[54,33],[56,28],[50,29],[47,31],[46,34]]] },
  medes: { label: 'پادشاهی ماد (هگمتانه تا آناتولی و خراسان)', coords: [[[35,40],[49,40],[62,38],[60,30],[48,30],[41,35],[35,40]]] },
  achaemenid_pilot: { label: 'شاهنشاهی هخامنشی (از رود سند و سیردریا تا نیل و تراکیه)', coords: [[[24,41],[37,42],[48,42],[68,42],[74,34],[70,24],[56,26],[48,30],[36,31],[30,22],[25,31],[27,37],[24,41]]] },
  parthian_pilot: { label: 'شاهنشاهی اشکانی (از فرات تا هندوکش و سیستان)', coords: [[[39,38],[49,40],[66,40],[68,28],[56,26],[46,30],[39,35],[39,38]]] },
  sasanian_pilot: { label: 'شاهنشاهی ساسانی (ایرانشهر)', coords: [[[38,38],[48,42],[67,41],[70,25],[57,24],[48,29],[40,32],[38,38]]] },
  tahirid_saffarid_samanid: { label: 'ایران فرهنگی عصر سامانی و صفاری (خراسان، ماوراءالنهر و فارس)', coords: [[[45,39],[68,42],[71,35],[62,27],[50,29],[45,34],[45,39]]] },
  seljuk: { label: 'قلمرو سلجوقی (آسیای میانه تا آناتولی)', coords: [[[30,40],[48,41],[69,41],[65,28],[50,29],[36,33],[30,40]]] },
  safavid_pilot: { label: 'دولت صفوی (فلات ایران، قفقاز و هرات)', coords: [[[44,41],[50,41],[64,37],[63,26],[52,26],[45,32],[44,41]]] },
  qajar_pahlavi_modern: { label: 'ایران معاصر در قلب چهارراه اوراسیا', coords: [[[44.5,39.5],[49,38.5],[54,37.5],[61,36],[63,27],[56,26],[48,30],[44.5,36],[44.5,39.5]]] }
};

const HISTORIC_ROADS = [
  { name: 'راه شاهی هخامنشی (شوش ← سارد)', color: 'var(--iran)', coords: [[48.2,32.2],[44.0,36.2],[43.1,36.3],[38.3,38.3],[32.8,39.9],[28.0,38.5]] },
  { name: 'جاده ابریشم (چانگان ← سمرقند ← نیشابور ← ری ← مدیترانه)', color: 'var(--primary)', coords: [[108.9,34.3],[94.6,40.1],[76.0,39.5],[66.9,39.6],[58.8,36.2],[51.4,35.6],[48.5,34.8],[44.4,33.3],[36.1,36.2]] }
];

const DNA_MIGRATIONS = [
  { name: 'گسترش استپ‌های پونتیک-کاسپین (یامنایا / سینتاشتا ← ایران و هند)', coords: [[40.0,47.5],[50.0,49.0],[60.0,52.0],[64.0,42.0],[58.0,36.5],[74.0,31.5]] },
  { name: 'گسترش استپ‌ها به غرب (آناتولی و اروپا)', coords: [[40.0,47.5],[30.0,47.0],[22.0,44.0],[11.0,51.0]] },
  { name: 'گذرگاه زاگرس و کشاورزان نوسنگی فلات ایران', coords: [[47.4,34.4],[52.0,33.0],[61.5,31.0],[67.0,29.5]] }
];

const IRAN_LANDMARKS = [
  { id: 'SITE-DAMAVAND', name: 'کوه دماوند و البرز', lat: 35.95, lon: 52.11, kind: 'اسطوره‌ای / طبیعی', arch: 'بلندترین آتشفشان آسیا؛ کانون دیرینه فرهنگ‌های البرز و طبرستان.', myth: 'محل به بند کشیدن ضحاک توسط فریدون؛ نقطه پرتاب تیر مرزآفرین آرش کمانگیر؛ آشیانه سیمرغ.', linkedVariants: ['VAR-0102', 'VAR-IRN-04', 'VAR-IRN-06'] },
  { id: 'SITE-SUSA', name: 'شوش و چغازنبیل (عیلام)', lat: 32.19, lon: 48.24, kind: 'باستان‌شناسی / تمدنی', arch: 'پایتخت سه‌هزارساله عیلام (از ۳۲۰۰ پ.م.) و زیگورات چغازنبیل؛ آغازگاه راه شاهی.', myth: 'کانون تعامل فرهنگی ایران با سومر و بابل (گیلگمش، درخت مقدس، آفرینش).', linkedVariants: ['VAR-0201', 'VAR-0501'] },
  { id: 'SITE-BISOTUN', name: 'بیستون و غارهای زاگرس (گنج‌دره)', lat: 34.39, lon: 47.44, kind: 'پارینه‌سنگی / هخامنشی', arch: 'غارهای پارینه‌سنگی نئاندرتال و انسان خردمند (ویکی تبار)، تپه گنج‌دره (۸۰۰۰ پ.م.) و کتیبه بیستون.', myth: 'کلید رمزگشایی خط میخی کل خاورنزدیک باستان و پیوندگاه آیین‌های کهن زاگرس.', linkedVariants: ['VAR-IRN-08'] },
  { id: 'SITE-PERSEPOLIS', name: 'تخت جمشید و پاسارگاد (پارس)', lat: 29.93, lon: 52.89, kind: 'تمدنی / اسطوره‌ای', arch: 'پایتخت آیینی هخامنشیان (۵۱۸ پ.م.) و آرامگاه کوروش بزرگ؛ کانون جشن نوروز.', myth: 'در حافظه اسطوره‌ای ایران به نام «تخت جمشید» با جمشید (وَرجمکرد) و کاوه آهنگر پیوند خورده است.', linkedVariants: ['VAR-IRN-01', 'VAR-IRN-05'] },
  { id: 'SITE-SISTN', name: 'سیستان، هامون و شهر سوخته', lat: 30.85, lon: 61.33, kind: 'تمدنی / حماسی', arch: 'شهر سوخته (۳۲۰۰ پ.م.) با کهن‌ترین انیمیشن سفالی جهان، چشم مصنوعی و خط‌کش دقیق.', myth: 'خاستگاه خاندان پهلوانی سیستان (گرشاسپ، زال، رستم) و دریاچه مقدس کیانسه در اوستا.', linkedVariants: ['VAR-IRN-06', 'VAR-0602'] },
  { id: 'SITE-JIROFT', name: 'جیرفت و تمدن هلیل‌رود', lat: 28.67, lon: 57.74, kind: 'عصر مفرغ', arch: 'تمدن هزاره سوم پ.م. با ظروف سنگ صابون منقوش به نبرد انسان با مار و درخت زندگی.', myth: 'قدیمی‌ترین شواهد تصویری فلات ایران از تقابل انسان با مار و نمادهای کیهانی.', linkedVariants: ['VAR-0102', 'VAR-0502'] },
  { id: 'SITE-SIALK', name: 'تپه سیلک کاشان', lat: 33.97, lon: 51.40, kind: 'نوسنگی / عصر آهن', arch: 'زیستگاه پیوسته از ۶۰۰۰ پ.م. با نخستین کوره‌های ذوب فلز و سازه پلکانی کهن.', myth: 'پل ارتباطی فرهنگ‌های نوسنگی فلات مرکزی با اقوام هندوایرانی عصر آهن.', linkedVariants: ['VAR-0903'] },
  { id: 'SITE-TAKHT', name: 'تخت سلیمان (آذرگشنسب)', lat: 36.60, lon: 47.23, kind: 'آیینی / اسطوره‌ای', arch: 'آتشکده شاهنشاهی ساسانی گرداگرد دریاچه آتشفشانی در آذربایجان.', myth: 'کانون آیین‌های آب و آتش، تیشتر (ایزد باران) و سنت عاشیقی آذربایجان (کوراوغلو).', linkedVariants: ['VAR-IRN-02', 'VAR-IRN-07'] },
  { id: 'SITE-HAWRAMAN', name: 'اورامانات و پیر شالیار', lat: 35.25, lon: 46.26, kind: 'سنت زنده شفاهی', arch: 'معماری پلکانی هزارساله در قلب زاگرس میانی.', myth: 'تداوم زنده آیین‌های باران‌خواهی (بووکه بارانه) و مراسم کهن پیر شالیار.', linkedVariants: ['VAR-IRN-08'] },
  { id: 'SITE-TUS', name: 'توس و خراسان بزرگ', lat: 36.48, lon: 59.52, kind: 'حماسی / فرهنگی', arch: 'کانون زبان فارسی دری در عصر سامانی و مسیر اصلی جاده ابریشم.', myth: 'زادگاه شاهنامه فردوسی که کل حافظه اسطوره‌ای ایران باستان را جاودانه کرد.', linkedVariants: ['VAR-IRN-03', 'VAR-0602', 'VAR-0804'] }
];

// Rich Floating Tooltip Helpers (Pillar 3)
const tipEl = document.getElementById('floating-tip');
function showTip(evt, html) {
  tipEl.innerHTML = html;
  tipEl.classList.remove('hidden');
  const x = Math.min(window.innerWidth - 300, evt.clientX + 14);
  const y = Math.min(window.innerHeight - 140, evt.clientY + 14);
  tipEl.style.left = Math.max(10, x) + 'px';
  tipEl.style.top = Math.max(10, y) + 'px';
}
function hideTip() { tipEl.classList.add('hidden'); }

function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.remove('hidden');
  setTimeout(() => el.classList.add('hidden'), 3200);
}

// Guided Discovery Tours (The Pudding / Atlas Obscura)
function launchTour(id) {
  switchTab('hub');
  document.getElementById('sync-era-filter').checked = false;
  if (id === 'dragon') {
    activeStoryId = 'MYTH-0001'; activeEraIndex = 3; selectedVariantId = 'VAR-0102';
    document.getElementById('layer-dna').checked = false;
    document.getElementById('tour-caption').textContent = 'سفر اژدهاکشی: از ایندرا و فریدون تا تارحونت هیتی و زئوس — تفکیک ریشه مشترک هندواروپایی از انتقال خاورنزدیک.';
  } else if (id === 'flood') {
    activeStoryId = 'MYTH-0002'; activeEraIndex = 4; selectedVariantId = 'VAR-IRN-01';
    document.getElementById('layer-dna').checked = false;
    document.getElementById('tour-caption').textContent = 'از کشتی اوتناپیشتیم و نوح تا وَرجمکرد جمشید: چگونه بلای سیل در اقلیم سرد ایران به یخبندان بزرگ تبدیل شد؟';
  } else if (id === 'hero') {
    activeStoryId = 'MYTH-0006'; activeEraIndex = 8; selectedVariantId = 'VAR-0602';
    document.getElementById('layer-dna').checked = false;
    document.getElementById('tour-caption').textContent = 'راز رویین‌تنی: مقایسه انتقادی اسفندیار (چوب گَز)، بالدر (دارواش)، آشیل (پاشنه) و زیگفرید (کتف).';
  } else if (id === 'dna') {
    activeStoryId = 'MYTH-0001'; activeEraIndex = 2; selectedVariantId = 'VAR-0101';
    document.getElementById('layer-dna').checked = true;
    document.getElementById('tour-caption').textContent = 'لایه DNA باستانی (AADR) فعال شد: همپوشانی مهاجرت استپ‌های پونتیک-کاسپین و زاگرس با شبکه اسطوره‌ها.';
  } else {
    activeStoryId = 'ALL'; activeEraIndex = 5; selectedVariantId = 'VAR-0102';
    document.getElementById('layer-dna').checked = false;
    document.getElementById('tour-caption').textContent = 'نمای کلان جهان حول کانون ایران‌زمین در عصر هخامنشی.';
  }
  document.getElementById('story-select').value = activeStoryId;
  document.getElementById('iran-slider').value = String(activeEraIndex);
  renderAll();
}

async function loadUnified() {
  try {
    const res = await fetch('/api/unified');
    if (!res.ok) throw new Error('API unavailable');
    DATA = await res.json();
    IS_STATIC = false;
  } catch (_) {
    const res = await fetch('data/unified-data.json');
    DATA = await res.json();
    IS_STATIC = true;
  }

  document.getElementById('top-stats').textContent =
    `${DATA.kpis.iranEras.toLocaleString('fa-IR')} دوره ایران · ${DATA.kpis.stories.toLocaleString('fa-IR')} پرونده · ${DATA.kpis.variants.toLocaleString('fa-IR')} روایت (${DATA.kpis.iranVariants.toLocaleString('fa-IR')} ایرانی) · ${DATA.kpis.connections.toLocaleString('fa-IR')} پیوند`;

  const slider = document.getElementById('iran-slider');
  slider.max = String(DATA.iran.timeline.length - 1);
  slider.value = String(activeEraIndex);

  renderBaseNaturalEarth();
  populateSelects();
  renderAll();
}

function renderBaseNaturalEarth() {
  const gratG = d3.select('#map-graticule');
  gratG.selectAll('*').remove();
  gratG.append('path').datum(d3.geoGraticule10()).attr('d', worldPath)
    .attr('fill', 'none').attr('stroke', 'var(--border)').attr('stroke-width', 0.45).attr('opacity', 0.35);

  const [ix, iy] = worldProj([53, 33]);
  [70, 165, 285].forEach((r, idx) => {
    gratG.append('circle').attr('cx', ix).attr('cy', iy).attr('r', r)
      .attr('fill', 'none').attr('stroke', 'var(--iran)').attr('stroke-dasharray', '3,5').attr('opacity', 0.42 - idx * 0.11);
  });

  const landG = d3.select('#map-land');
  landG.selectAll('*').remove();
  if (window.LAND && window.LAND.features) {
    landG.selectAll('path').data(window.LAND.features).join('path')
      .attr('d', worldPath).attr('fill', 'var(--surface)').attr('stroke', 'var(--border)').attr('stroke-width', 0.7);
  }
}

function getFilteredVariants() {
  return activeStoryId === 'ALL' ? DATA.myth.variants : DATA.myth.variants.filter(v => v.story_id === activeStoryId);
}
function getFilteredConnections() {
  const base = activeStoryId === 'ALL' ? DATA.myth.connections : DATA.myth.connections.filter(c => c.story_id === activeStoryId);
  return base.filter(c => activeMech === 'all' || c.relationship_type === activeMech);
}

// Histography-Style Granular Dot-Matrix Timeline (with Brushing & Linking!)
function renderHistographyTimeline() {
  const list = DATA.iran.timeline;
  const era = list[activeEraIndex];
  document.getElementById('era-label-badge').textContent = `${era.nameFa} (${era.periodDisplay})`;

  document.getElementById('era-strip').innerHTML = list.map((e, i) => `
    <button class="era-pill ${i === activeEraIndex ? 'active' : ''}" onclick="setIranEra(${i})">${e.nameFa}</button>
  `).join('');

  document.getElementById('era-sync-bar').innerHTML = `
    <div class="subcard text-xs" style="border-color:var(--iran);">
      <div style="display:flex; justify-content:space-between; gap:6px;">
        <strong style="color:var(--iran);">در ایران‌زمین (${era.periodDisplay}):</strong>
        <a style="color:var(--primary);" href="${era.earthLink}" target="_blank">کاوش در زمین/تبار ↗</a>
      </div>
      <div>${era.keyAchievementFa || ''}</div>
    </div>
    <div class="subcard text-xs">
      <strong style="color:var(--primary);">هم‌زمان در جهان:</strong>
      <div>${era.worldSyncFa || ''}</div>
    </div>
  `;

  // Draw granular event dot-matrix from 4000 BCE to 1950 CE
  const svg = d3.select('#histography-svg');
  svg.selectAll('*').remove();
  const xScale = d3.scaleLinear().domain([-4200, 1950]).range([28, 932]);

  // Axis ticks
  [-4000, -3000, -2000, -1000, 0, 1000, 1900].forEach(yr => {
    const x = xScale(yr);
    svg.append('line').attr('x1', x).attr('x2', x).attr('y1', 6).attr('y2', 48)
      .attr('stroke', 'var(--border)').attr('stroke-width', 0.6).attr('stroke-dasharray', '2,2');
    svg.append('text').attr('x', x).attr('y', 61).attr('text-anchor', 'middle')
      .attr('fill', 'var(--muted)').attr('font-size', 9.5)
      .text(yr < 0 ? `${Math.abs(yr)} پ.م.` : (yr === 0 ? 'میلاد' : `${yr} م.`));
  });

  // Active Era Highlight Bracket
  const eStart = Math.max(-4200, era.startYear ?? -4000);
  const eEnd = Math.min(1950, era.endYear ?? 1950);
  if (eEnd > -4200) {
    svg.append('rect')
      .attr('x', xScale(eStart)).attr('y', 4)
      .attr('width', Math.max(8, xScale(eEnd) - xScale(eStart))).attr('height', 44)
      .attr('fill', 'var(--iran)').attr('opacity', 0.18).attr('rx', 4);
  }

  // Plot every variant as a luminous dot (stacked vertically if close in time)
  const variants = getFilteredVariants();
  const buckets = {};
  variants.forEach(v => {
    const yr = Math.max(-4100, Math.min(1920, v.estimated_composition_year ?? 0));
    const b = Math.round(yr / 140);
    const row = buckets[b] || 0;
    buckets[b] = row + 1;
    const cx = xScale(yr);
    const cy = Math.max(10, 42 - (row % 5) * 7.5);
    const isSel = v.variant_id === selectedVariantId;
    const isHov = v.variant_id === hoveredVariantId;

    svg.append('circle')
      .attr('class', 'hist-dot')
      .attr('cx', cx).attr('cy', cy)
      .attr('r', (isSel || isHov) ? 5.5 : (v.is_iran ? 4.2 : 3.2))
      .attr('fill', v.is_iran ? 'var(--iran)' : (isSel ? 'var(--primary)' : 'var(--origin)'))
      .attr('stroke', (isSel || isHov) ? 'var(--text)' : 'none').attr('stroke-width', 1.4)
      .on('mouseenter', (evt) => {
        hoveredVariantId = v.variant_id;
        showTip(evt, `<strong>${v.translated_title}</strong><br><span class="muted">${v.culture_name} · ${v.estimated_composition_date || ''}</span>`);
        highlightNodeOnMap(v.variant_id);
      })
      .on('mouseleave', () => { hoveredVariantId = null; hideTip(); highlightNodeOnMap(null); })
      .on('click', () => focusVariant(v.variant_id));
  });
}

function highlightNodeOnMap(vid) {
  d3.selectAll('#map-nodes .node-ring').attr('opacity', function () {
    return this.dataset.vid === vid ? 0.9 : 0;
  });
}

function renderMap() {
  const variants = getFilteredVariants();
  const conns = getFilteredConnections();
  const era = DATA.iran.timeline[activeEraIndex];
  const syncOnly = document.getElementById('sync-era-filter').checked;
  const showBorders = document.getElementById('layer-borders').checked;
  const showRoads = document.getElementById('layer-roads').checked;
  const showDna = document.getElementById('layer-dna').checked;

  // 1. Historical Iran Territory (auto-rewound GeoJSON — bug fixed!)
  const terrG = d3.select('#map-iran-territory');
  terrG.selectAll('*').remove();
  const terr = IRAN_TERRITORIES[era.id];
  if (showBorders && terr) {
    terrG.append('path')
      .datum(safePolygonFeature(terr.coords))
      .attr('d', worldPath)
      .attr('fill', 'var(--iran)').attr('fill-opacity', 0.22)
      .attr('stroke', 'var(--iran)').attr('stroke-width', 1.7).attr('stroke-dasharray', '4,3')
      .on('mouseenter', evt => showTip(evt, `<strong style="color:var(--iran);">قلمرو تاریخی ایران‌زمین</strong><br>${terr.label}`))
      .on('mouseleave', hideTip);
  }

  // 2. Animated Royal Road & Silk Road
  const roadsG = d3.select('#map-roads');
  roadsG.selectAll('*').remove();
  if (showRoads) {
    HISTORIC_ROADS.forEach(road => {
      roadsG.append('path')
        .datum({ type: 'LineString', coordinates: road.coords })
        .attr('d', worldPath).attr('class', 'road-flow')
        .attr('fill', 'none').attr('stroke', road.color).attr('stroke-width', 1.7)
        .attr('stroke-dasharray', '6,6').attr('opacity', 0.72)
        .on('mouseenter', evt => showTip(evt, `<strong>مسیر تمدنی</strong><br>${road.name}`))
        .on('mouseleave', hideTip);
    });
  }

  // 3. Ancient DNA (AADR) + Animated Steppe Migration Flows
  const dnaG = d3.select('#map-dna');
  dnaG.selectAll('*').remove();
  if (showDna && Array.isArray(window.AADR)) {
    const samples = window.AADR.filter((row, idx) => row[3] === 'Iran' || idx % 22 === 0);
    dnaG.selectAll('circle').data(samples).join('circle')
      .attr('cx', d => { const p = worldProj([d[1], d[0]]); return p ? p[0] : -999; })
      .attr('cy', d => { const p = worldProj([d[1], d[0]]); return p ? p[1] : -999; })
      .attr('r', d => d[3] === 'Iran' ? 3.2 : 1.9)
      .attr('fill', d => d[3] === 'Iran' ? 'var(--iran)' : 'var(--dna)')
      .attr('opacity', d => d[3] === 'Iran' ? 0.92 : 0.48)
      .on('mouseenter', (evt, d) => showTip(evt, `<strong style="color:var(--dna);">نمونه DNA باستانی (AADR)</strong><br>${d[3]} · ${d[2]} سال پیش<br>Y: ${d[5] || '—'} | mt: ${d[6] || '—'}`))
      .on('mouseleave', hideTip);

    DNA_MIGRATIONS.forEach(mig => {
      dnaG.append('path')
        .datum({ type: 'LineString', coordinates: mig.coords })
        .attr('d', worldPath).attr('class', 'dna-flow')
        .attr('fill', 'none').attr('stroke', 'var(--dna)').attr('stroke-width', 2.1)
        .attr('stroke-dasharray', '6,4').attr('opacity', 0.88).attr('marker-end', 'url(#arr-dna)')
        .on('mouseenter', evt => showTip(evt, `<strong style="color:var(--dna);">مسیر مهاجرت ژنتیکی</strong><br>${mig.name}`))
        .on('mouseleave', hideTip);
    });
  }

  if (!selectedVariantId || !variants.some(v => v.variant_id === selectedVariantId)) {
    const iranFirst = variants.find(v => v.is_iran) || variants[0];
    selectedVariantId = iranFirst ? iranFirst.variant_id : null;
  }

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const start = (era.startYear ?? -5000) - 350;
  const end = (era.endYear ?? 2026) + 350;

  // 4. Animated Myth Connection Arcs
  const arcsG = d3.select('#map-arcs');
  arcsG.selectAll('*').remove();
  conns.forEach(c => {
    const v1 = vMap.get(c.source_variant_id);
    const v2 = vMap.get(c.target_variant_id);
    if (!v1 || !v2 || v1.latitude == null || v2.latitude == null) return;
    const p1 = worldProj([v1.longitude, v1.latitude]);
    const p2 = worldProj([v2.longitude, v2.latitude]);
    if (!p1 || !p2 || Math.abs(p2[0] - p1[0]) > 650) return;
    const mx = (p1[0] + p2[0]) / 2;
    const my = (p1[1] + p2[1]) / 2;
    const lift = Math.min(82, Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) * 0.22);
    const meta = MECH_META[c.relationship_type];
    const touchesIran = v1.is_iran || v2.is_iran;
    const isHi = selectedVariantId && (c.source_variant_id === selectedVariantId || c.target_variant_id === selectedVariantId);
    const opacity = isHi ? 0.96 : (touchesIran ? 0.70 : (activeStoryId === 'ALL' ? 0.22 : 0.45));

    arcsG.append('path')
      .attr('d', `M ${p1[0]} ${p1[1]} Q ${mx} ${Math.max(10, my - lift)} ${p2[0]} ${p2[1]}`)
      .attr('class', isHi ? 'arc-flow' : '')
      .attr('fill', 'none').attr('stroke', meta.color)
      .attr('stroke-width', isHi ? 2.8 : (touchesIran ? 2.0 : 1.4))
      .attr('stroke-dasharray', isHi ? '8,4' : meta.dash)
      .attr('opacity', opacity)
      .attr('marker-end', meta.marker)
      .style('cursor', 'pointer')
      .on('mouseenter', evt => showTip(evt, `<strong style="color:${meta.color};">${meta.label} (اطمینان ${c.confidence_level})</strong><br>${v1.culture_name} ↔ ${v2.culture_name}<br><span class="muted">${c.connection_description}</span>`))
      .on('mouseleave', hideTip);
  });

  // 5. Story Nodes with Pulse Ring & Rich Tooltip
  const nodesG = d3.select('#map-nodes');
  nodesG.selectAll('*').remove();
  const coordCount = {};
  variants.forEach(v => {
    if (v.latitude == null || v.longitude == null) return;
    const p = worldProj([v.longitude, v.latitude]);
    if (!p) return;
    const key = `${v.latitude.toFixed(1)},${v.longitude.toFixed(1)}`;
    const idx = coordCount[key] || 0;
    coordCount[key] = idx + 1;
    const angle = idx * 1.4;
    const jitter = idx === 0 ? 0 : 7.5;
    const x = p[0] + Math.cos(angle) * jitter;
    const y = p[1] + Math.sin(angle) * jitter;
    const isSel = v.variant_id === selectedVariantId;
    const inEra = !syncOnly || (v.estimated_composition_year != null && v.estimated_composition_year >= start && v.estimated_composition_year <= end);
    const fill = v.is_iran ? 'var(--iran)' : (isSel ? 'var(--primary)' : 'var(--origin)');
    const r = isSel ? 8.5 : (v.is_iran ? 6.6 : (activeStoryId === 'ALL' ? 4.5 : 6.0));

    const g = nodesG.append('g').attr('class', 'map-node').attr('opacity', inEra ? 1 : 0.16)
      .on('click', () => focusVariant(v.variant_id))
      .on('mouseenter', evt => showTip(evt, `<strong>${v.translated_title}</strong><br><span style="color:var(--iran);">${v.culture_name}</span> · ${v.estimated_composition_date || ''}<br><span class="muted">${v.story_title}</span>`))
      .on('mouseleave', hideTip);

    if (isSel) {
      g.append('circle').attr('cx', x).attr('cy', y).attr('class', 'pulse-ring').attr('fill', 'none').attr('stroke', fill).attr('stroke-width', 2);
    }
    g.append('circle').attr('class', 'node-ring').attr('data-vid', v.variant_id)
      .attr('cx', x).attr('cy', y).attr('r', 13).attr('fill', 'none').attr('stroke', 'var(--text)').attr('stroke-width', 2).attr('opacity', 0);

    g.append('circle').attr('cx', x).attr('cy', y).attr('r', r)
      .attr('fill', fill).attr('stroke', 'var(--bg)').attr('stroke-width', 1.6);

    if (isSel || (activeStoryId !== 'ALL' && (v.is_iran || idx === 0))) {
      g.append('text').attr('x', x).attr('y', y - 10).attr('text-anchor', 'middle')
        .attr('fill', v.is_iran ? 'var(--iran)' : 'var(--text)')
        .attr('font-size', v.is_iran ? 11 : 9.5).attr('font-weight', (isSel || v.is_iran) ? 800 : 500)
        .style('paint-order', 'stroke').style('stroke', 'var(--bg)').style('stroke-width', '3px')
        .text(v.is_iran ? v.translated_title.split(' ')[0] : v.culture_name);
    }
  });

  renderInspector();
}

function renderInspector() {
  const panel = document.getElementById('inspector');
  const v = DATA.myth.variants.find(item => item.variant_id === selectedVariantId);
  if (!v) { panel.innerHTML = `<div class="muted text-xs">روی یکی از نقاط نقشه یا ماتریس زمانی کلیک کنید.</div>`; return; }

  const conns = DATA.myth.connections.filter(c => c.source_variant_id === v.variant_id || c.target_variant_id === v.variant_id);
  const vMap = new Map(DATA.myth.variants.map(item => [item.variant_id, item]));
  const mMap = new Map(DATA.myth.motifs.map(m => [m.motif_id, m]));

  panel.innerHTML = `
    <div style="border-bottom:1px solid var(--border); padding-bottom:10px;">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;">
        ${v.is_iran ? `<span class="badge badge-iran">روایت ایران‌زمین</span>` : `<span class="badge">${v.culture_name}</span>`}
        <span class="badge">اطمینان: ${v.confidence_level}</span>
      </div>
      <h2 style="margin-top:6px;">${v.translated_title}</h2>
      <div class="text-xs muted">${v.story_title} · ${v.place_name || ''} · ${v.language_name || ''}</div>
    </div>
    <div class="subcard text-xs">
      <div><strong>کهن‌ترین گواه مکتوب:</strong> ${v.estimated_composition_date || 'نامشخص'}</div>
      ${v.oral_tradition_note ? `<div class="muted">${v.oral_tradition_note}</div>` : ''}
      <div style="margin-top:6px; padding-top:6px; border-top:1px solid var(--border);"><strong>منبع اولیه:</strong> ${v.source_title || '—'}</div>
    </div>
    <div class="subcard text-xs"><div style="font-weight:700; color:var(--origin); margin-bottom:3px;">سطح ۱: داده مستند</div><div>${v.documented_level_1}</div></div>
    ${v.interpretation_level_2 ? `<div class="subcard text-xs"><div style="font-weight:700; color:var(--primary); margin-bottom:3px;">سطح ۲: تفسیر علمی</div><div>${v.interpretation_level_2}</div></div>` : ''}
    ${v.hypothesis_level_3 ? `<div class="subcard text-xs"><div style="font-weight:700; color:var(--diffusion); margin-bottom:3px;">سطح ۳: فرضیه ریشه‌شناسی</div><div>${v.hypothesis_level_3}</div></div>` : ''}
    ${v.motif_ids?.length ? `<div style="display:flex; flex-wrap:wrap; gap:5px;">${v.motif_ids.map(id => `<span class="badge">${mMap.get(id)?.canonical_label || id}</span>`).join('')}</div>` : ''}
    <div>
      <div class="text-xs" style="font-weight:700; margin-bottom:6px;">پیوندها با سایر تمدن‌ها (${conns.length.toLocaleString('fa-IR')}):</div>
      <div style="display:flex; flex-direction:column; gap:6px;">
        ${conns.length === 0 ? `<div class="text-xs muted">ارتباط مستقیمی ثبت نشده است.</div>` : conns.map(c => {
          const other = vMap.get(c.source_variant_id === v.variant_id ? c.target_variant_id : c.source_variant_id);
          const meta = MECH_META[c.relationship_type];
          return `<button onclick="focusVariant('${other.variant_id}')" style="text-align:right; width:100%; display:block;">
            <div style="display:flex; justify-content:space-between; gap:6px;">
              <strong>${other.translated_title} (${other.culture_name})</strong>
              <span style="color:${meta.color}; font-size:11px;">${meta.label} · ${c.confidence_level}</span>
            </div>
            <div class="text-xs muted" style="margin-top:2px;">${c.connection_description}</div>
          </button>`;
        }).join('')}
      </div>
    </div>
  `;
}

function renderIranZoomMap() {
  const svg = d3.select('#iran-zoom-svg');
  svg.selectAll('*').remove();
  const iranProj = d3.geoMercator().center([53.8, 32.8]).scale(1520).translate([410, 280]);
  const iranPath = d3.geoPath(iranProj);

  if (window.LAND && window.LAND.features) {
    svg.append('g').selectAll('path').data(window.LAND.features).join('path')
      .attr('d', iranPath).attr('fill', 'var(--surface)').attr('stroke', 'var(--border)').attr('stroke-width', 1.1);
  }
  svg.append('path')
    .datum(safePolygonFeature(IRAN_TERRITORIES.qajar_pahlavi_modern.coords))
    .attr('d', iranPath).attr('fill', 'var(--iran)').attr('fill-opacity', 0.14)
    .attr('stroke', 'var(--iran)').attr('stroke-width', 1.8).attr('stroke-dasharray', '5,3');

  HISTORIC_ROADS.forEach(r => {
    svg.append('path').datum({ type: 'LineString', coordinates: r.coords })
      .attr('d', iranPath).attr('class', 'road-flow').attr('fill', 'none').attr('stroke', r.color)
      .attr('stroke-width', 2).attr('stroke-dasharray', '5,5').attr('opacity', 0.7);
  });

  const g = svg.append('g');
  IRAN_LANDMARKS.forEach(site => {
    const [x, y] = iranProj([site.lon, site.lat]);
    const isSel = site.id === selectedIranSiteId;
    const node = g.append('g').attr('class', 'map-node')
      .on('click', () => { selectedIranSiteId = site.id; renderIranZoomMap(); })
      .on('mouseenter', evt => showTip(evt, `<strong style="color:var(--iran);">${site.name}</strong><br><span class="muted">${site.kind}</span>`))
      .on('mouseleave', hideTip);

    if (isSel) node.append('circle').attr('cx', x).attr('cy', y).attr('class', 'pulse-ring').attr('fill', 'none').attr('stroke', 'var(--iran)').attr('stroke-width', 2);
    node.append('circle').attr('cx', x).attr('cy', y).attr('r', isSel ? 9 : 6.8)
      .attr('fill', isSel ? 'var(--iran)' : 'var(--primary)').attr('stroke', 'var(--bg)').attr('stroke-width', 2);
    node.append('text').attr('x', x).attr('y', y - 12).attr('text-anchor', 'middle')
      .attr('fill', isSel ? 'var(--iran)' : 'var(--text)').attr('font-size', isSel ? 12.5 : 11).attr('font-weight', isSel ? 800 : 600)
      .style('paint-order', 'stroke').style('stroke', 'var(--bg)').style('stroke-width', '3px').text(site.name);
  });

  const site = IRAN_LANDMARKS.find(s => s.id === selectedIranSiteId) || IRAN_LANDMARKS[0];
  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const linked = (site.linkedVariants || []).map(id => vMap.get(id)).filter(Boolean);

  document.getElementById('iran-site-inspector').innerHTML = `
    <div style="border-bottom:1px solid var(--border); padding-bottom:10px;">
      <span class="badge badge-iran">${site.kind}</span>
      <h2 style="margin-top:6px;">${site.name}</h2>
      <div class="text-xs muted">مختصات: ${site.lat}°N, ${site.lon}°E</div>
    </div>
    <div class="subcard text-xs"><div style="font-weight:700; color:var(--primary); margin-bottom:4px;">باستان‌شناسی و تاریخ واقعی</div><div>${site.arch}</div></div>
    <div class="subcard text-xs" style="border-color:var(--iran);"><div style="font-weight:700; color:var(--iran); margin-bottom:4px;">اسطوره، حماسه و آیین</div><div>${site.myth}</div></div>
    <div>
      <div class="text-xs" style="font-weight:700; margin-bottom:6px;">روایت‌های متصل:</div>
      <div style="display:flex; flex-direction:column; gap:6px;">
        ${linked.map(v => `<button onclick="focusVariant('${v.variant_id}'); switchTab('hub');" style="text-align:right; width:100%; display:block;">
          <strong>${v.translated_title}</strong><div class="text-xs muted">${v.story_title} · ${v.estimated_composition_date || ''}</div>
        </button>`).join('')}
      </div>
    </div>
  `;
}

function renderD3Network() {
  const svg = d3.select('#d3-network-svg');
  svg.selectAll('*').remove();
  const W = 1100, H = 560;

  const culSet = new Map();
  DATA.myth.variants.forEach(v => {
    if (!culSet.has(v.culture_id)) culSet.set(v.culture_id, { id: v.culture_id, name: v.culture_name, isIran: v.culture_id === 'CUL-IRN', count: 0 });
    culSet.get(v.culture_id).count++;
  });
  const nodes = Array.from(culSet.values());
  const iranNode = nodes.find(n => n.isIran);
  if (iranNode) { iranNode.fx = W / 2; iranNode.fy = H / 2; }

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const edgeMap = new Map();
  DATA.myth.connections.forEach(c => {
    const v1 = vMap.get(c.source_variant_id), v2 = vMap.get(c.target_variant_id);
    if (!v1 || !v2 || v1.culture_id === v2.culture_id) return;
    const key = [v1.culture_id, v2.culture_id, c.relationship_type].sort().join('|');
    if (!edgeMap.has(key)) edgeMap.set(key, { source: v1.culture_id, target: v2.culture_id, type: c.relationship_type, weight: 0, labels: [] });
    const e = edgeMap.get(key); e.weight++; e.labels.push(c.connection_description);
  });
  const links = Array.from(edgeMap.values());

  const sim = d3.forceSimulation(nodes)
    .force('link', d3.forceLink(links).id(d => d.id).distance(145))
    .force('charge', d3.forceManyBody().strength(-330))
    .force('center', d3.forceCenter(W / 2, H / 2))
    .force('collide', d3.forceCollide().radius(36));

  const linkEl = svg.append('g').selectAll('line').data(links).join('line')
    .attr('stroke', d => MECH_META[d.type].color).attr('stroke-width', d => 1.5 + d.weight * 0.9)
    .attr('stroke-dasharray', d => MECH_META[d.type].dash).attr('opacity', 0.78)
    .on('mouseenter', (evt, d) => showTip(evt, `<strong style="color:${MECH_META[d.type].color};">${MECH_META[d.type].label}</strong><br>${d.labels.slice(0, 3).join('<br>')}`))
    .on('mouseleave', hideTip);

  const nodeEl = svg.append('g').selectAll('g').data(nodes).join('g').style('cursor', 'grab')
    .call(d3.drag()
      .on('start', (event, d) => { if (!event.active) sim.alphaTarget(0.3).restart(); d.fx = d.x; d.fy = d.y; })
      .on('drag', (event, d) => { d.fx = event.x; d.fy = event.y; })
      .on('end', (event, d) => { if (!event.active) sim.alphaTarget(0); if (!d.isIran) { d.fx = null; d.fy = null; } })
    )
    .on('mouseenter', (evt, d) => showTip(evt, `<strong>${d.name}</strong><br>${d.count.toLocaleString('fa-IR')} روایت ثبت‌شده`))
    .on('mouseleave', hideTip);

  nodeEl.append('circle')
    .attr('r', d => d.isIran ? 28 : (9 + Math.sqrt(d.count) * 4.5))
    .attr('fill', d => d.isIran ? 'var(--iran)' : 'var(--primary)')
    .attr('stroke', 'var(--bg)').attr('stroke-width', 2.2);

  nodeEl.append('text').attr('text-anchor', 'middle').attr('dy', d => d.isIran ? 4 : -15)
    .attr('fill', d => d.isIran ? '#1c1917' : 'var(--text)').attr('font-size', d => d.isIran ? 12 : 11)
    .attr('font-weight', d => d.isIran ? 800 : 600).text(d => d.isIran ? 'ایران‌زمین' : d.name);

  sim.on('tick', () => {
    linkEl.attr('x1', d => d.source.x).attr('y1', d => d.source.y).attr('x2', d => d.target.x).attr('y2', d => d.target.y);
    nodeEl.attr('transform', d => `translate(${Math.max(32, Math.min(W - 32, d.x))},${Math.max(32, Math.min(H - 32, d.y))})`);
  });
  graphInitialized = true;
}

function renderIranSection() {
  document.getElementById('iran-panels').innerHTML = DATA.iran.thematicPanels.map(p => `
    <div class="subcard" style="display:flex; flex-direction:column; gap:8px;">
      <h3 style="color:var(--iran);">${p.titleFa || p.titleEn}</h3>
      ${(p.items || []).map(it => `<div style="border-top:1px solid var(--border); padding-top:6px;">
        <div style="font-weight:700; font-size:13px;">${it.nameFa || it.nameEn}</div>
        <div class="text-xs muted">${it.detailFa || it.detailEn}</div>
      </div>`).join('')}
    </div>`).join('');

  document.getElementById('iran-dynasties-table').innerHTML = DATA.iran.timeline.map((d, idx) => `
    <tr style="cursor:pointer;" onclick="setIranEra(${idx}); switchTab('hub');">
      <td><strong style="color:var(--iran);">${d.nameFa}</strong></td>
      <td class="text-xs">${d.periodDisplay}</td>
      <td class="text-xs muted">${d.capitals || '—'}</td>
      <td class="text-xs">${d.keyAchievementFa || ''}</td>
      <td class="text-xs muted">${d.worldSyncFa || ''}</td>
    </tr>`).join('');
}

function renderCompare() {
  const variants = getFilteredVariants();
  const usedMotifIds = [...new Set(variants.flatMap(v => v.motif_ids || []))];
  const mMap = new Map(DATA.myth.motifs.map(m => [m.motif_id, m]));
  document.getElementById('motif-matrix').innerHTML = usedMotifIds.length === 0
    ? `<tr><td class="muted">موتیفی ثبت نشده است.</td></tr>`
    : `<thead><tr><th>روایت</th>${usedMotifIds.map(id => `<th class="center">${mMap.get(id)?.canonical_label || id}</th>`).join('')}</tr></thead>
       <tbody>${variants.map(v => `<tr style="${v.is_iran ? 'background:var(--iran-soft);' : ''}">
         <td><strong>${v.translated_title}</strong> <span class="text-xs muted">(${v.culture_name})</span></td>
         ${usedMotifIds.map(id => `<td class="center">${(v.motif_ids || []).includes(id) ? '✓' : '—'}</td>`).join('')}
       </tr>`).join('')}</tbody>`;

  const selA = document.getElementById('cmp-a'), selB = document.getElementById('cmp-b');
  const opts = variants.map(v => `<option value="${v.variant_id}">${v.translated_title} (${v.culture_name})</option>`).join('');
  selA.innerHTML = opts; selB.innerHTML = opts;
  const iranVar = variants.find(v => v.is_iran) || variants[0];
  const otherVar = variants.find(v => v.variant_id !== iranVar?.variant_id) || variants[1];
  if (iranVar) selA.value = iranVar.variant_id;
  if (otherVar) selB.value = otherVar.variant_id;
  renderSideBySide();
}

function renderSideBySide() {
  const vA = DATA.myth.variants.find(v => v.variant_id === document.getElementById('cmp-a').value);
  const vB = DATA.myth.variants.find(v => v.variant_id === document.getElementById('cmp-b').value);
  if (!vA || !vB) return;
  const conn = DATA.myth.connections.find(c =>
    (c.source_variant_id === vA.variant_id && c.target_variant_id === vB.variant_id) ||
    (c.source_variant_id === vB.variant_id && c.target_variant_id === vA.variant_id)
  );
  const box = (v) => `<div class="subcard text-xs" style="${v.is_iran ? 'border-color:var(--iran);' : ''}">
    <h3 style="${v.is_iran ? 'color:var(--iran);' : ''}">${v.translated_title} (${v.culture_name})</h3>
    <div><strong>دوره:</strong> ${v.estimated_composition_date || '—'} · <strong>زبان:</strong> ${v.language_name || '—'}</div>
    <div><strong>قهرمان:</strong> ${v.hero_role || '—'} | <strong>رقیب:</strong> ${v.antagonist_role || '—'}</div>
    <div><strong>ابزار/روش:</strong> ${v.weapon_or_method || '—'}</div>
    <div><strong>منبع:</strong> ${v.source_title || '—'}</div>
  </div>`;
  const banner = conn
    ? `<div class="subcard text-xs" style="grid-column:1/-1;"><strong>رابطه ثبت‌شده:</strong> ${conn.connection_description} <span style="color:${MECH_META[conn.relationship_type].color}; font-weight:700;">(${MECH_META[conn.relationship_type].label} · ${conn.confidence_level})</span></div>`
    : `<div class="subcard text-xs muted" style="grid-column:1/-1;">ارتباط مستقیم ثبت‌شده‌ای میان این دو روایت وجود ندارد.</div>`;
  document.getElementById('cmp-body').innerHTML = banner + box(vA) + box(vB);
}

function renderSearchAndHypotheses() {
  const q = (document.getElementById('search-q').value || '').trim().toLowerCase();
  const cul = document.getElementById('search-culture').value;
  const mot = document.getElementById('search-motif').value;
  const res = DATA.myth.variants.filter(v => {
    if (cul && v.culture_id !== cul) return false;
    if (mot && !(v.motif_ids || []).includes(mot)) return false;
    if (q && !`${v.translated_title} ${v.culture_name} ${v.story_title} ${v.documented_level_1} ${v.source_title}`.toLowerCase().includes(q)) return false;
    return true;
  });
  document.getElementById('search-count').textContent = `${res.length.toLocaleString('fa-IR')} روایت یافت شد`;
  document.getElementById('search-results').innerHTML = res.map(v => `
    <tr style="cursor:pointer; ${v.is_iran ? 'background:var(--iran-soft);' : ''}" onclick="focusVariant('${v.variant_id}'); switchTab('hub');">
      <td><strong>${v.translated_title}</strong></td><td class="text-xs muted">${v.story_title}</td><td class="text-xs">${v.culture_name}</td>
      <td class="text-xs">${v.estimated_composition_date || '—'}</td><td class="text-xs muted">${v.source_title || '—'}</td><td><span class="badge">${v.confidence_level}</span></td>
    </tr>`).join('');

  document.getElementById('hypotheses-grid').innerHTML = DATA.myth.hypotheses.map(h => {
    const sup = (h.evidences || []).filter(e => e.supports_or_challenges === 'supports');
    const opp = (h.evidences || []).filter(e => e.supports_or_challenges === 'challenges');
    return `<div class="subcard text-xs" style="display:flex; flex-direction:column; gap:8px;">
      <div style="display:flex; justify-content:space-between; gap:6px; flex-wrap:wrap;"><strong>${h.title}</strong><span class="badge">${h.hypothesis_type} · ${h.confidence_level}</span></div>
      <div>${h.claim}</div>
      <div class="grid-2">
        <div><strong style="color:var(--origin);">موافق:</strong><ul style="margin:4px 0; padding-right:16px;">${sup.map(e => `<li>${e.observation}</li>`).join('')}</ul></div>
        <div><strong style="color:var(--diffusion);">مخالف:</strong><ul style="margin:4px 0; padding-right:16px;">${opp.map(e => `<li>${e.observation}</li>`).join('')}</ul></div>
      </div>
    </div>`;
  }).join('');
}

function populateSelects() {
  const storyOpts = DATA.myth.stories.map(s => `<option value="${s.story_id}">${s.story_id} — ${s.canonical_title}</option>`).join('');
  document.getElementById('story-select').innerHTML = `<option value="ALL">همه ۱۱ پرونده (شبکه جهانی حول ایران)</option>` + storyOpts;
  document.getElementById('story-select').value = activeStoryId;
  document.getElementById('f-story').innerHTML = storyOpts;
  document.getElementById('fc-story').innerHTML = storyOpts;

  const culOpts = DATA.myth.cultures.map(c => `<option value="${c.culture_id}">${c.name}</option>`).join('');
  document.getElementById('f-culture').innerHTML = culOpts; document.getElementById('f-culture').value = 'CUL-IRN';
  document.getElementById('search-culture').innerHTML = `<option value="">همه فرهنگ‌ها</option>` + culOpts;
  document.getElementById('f-location').innerHTML = DATA.myth.locations.map(l => `<option value="${l.location_id}">${l.place_name}</option>`).join('');
  document.getElementById('f-location').value = 'LOC-IRN';
  document.getElementById('f-language').innerHTML = DATA.myth.languages.map(l => `<option value="${l.language_id}">${l.language_name}</option>`).join('');
  document.getElementById('f-language').value = 'LNG-AVE';
  document.getElementById('search-motif').innerHTML = `<option value="">همه موتیف‌ها</option>` + DATA.myth.motifs.map(m => `<option value="${m.motif_id}">${m.canonical_label}</option>`).join('');
  const varOpts = DATA.myth.variants.map(v => `<option value="${v.variant_id}">${v.translated_title} (${v.culture_name})</option>`).join('');
  document.getElementById('fc-src').innerHTML = varOpts; document.getElementById('fc-tgt').innerHTML = varOpts;
}

function setIranEra(i) {
  activeEraIndex = Math.max(0, Math.min(DATA.iran.timeline.length - 1, i));
  document.getElementById('iran-slider').value = String(activeEraIndex);
  renderHistographyTimeline();
  renderMap();
}
function focusVariant(vid) { selectedVariantId = vid; renderHistographyTimeline(); renderMap(); }

function togglePlay() {
  const btn = document.getElementById('era-play');
  if (playTimer) {
    clearInterval(playTimer); playTimer = null; btn.textContent = '▶ پخش سفر زمانی';
  } else {
    btn.textContent = '⏸ توقف';
    playTimer = setInterval(() => {
      setIranEra((activeEraIndex + 1) % DATA.iran.timeline.length);
    }, 2400);
  }
}

function switchTab(tab) {
  ['hub', 'iranzoom', 'network', 'iran', 'compare', 'research', 'earth', 'tabar', 'genealogy', 'add'].forEach(t => {
    document.getElementById(`view-${t}`).classList.toggle('hidden', t !== tab);
  });
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tab));
  if (tab === 'iranzoom') renderIranZoomMap();
  if (tab === 'network' && !graphInitialized) renderD3Network();
}

function renderAll() {
  renderHistographyTimeline();
  renderMap();
  renderIranSection();
  renderCompare();
  renderSearchAndHypotheses();
}

// Event Listeners
document.querySelectorAll('.tab-btn').forEach(b => b.addEventListener('click', () => switchTab(b.dataset.tab)));
document.querySelectorAll('.mech-btn').forEach(b => b.addEventListener('click', () => {
  activeMech = b.dataset.mech;
  document.querySelectorAll('.mech-btn').forEach(x => x.classList.toggle('active-teal', x.dataset.mech === activeMech));
  renderMap();
}));
document.getElementById('story-select').addEventListener('change', e => {
  activeStoryId = e.target.value; selectedVariantId = null;
  renderHistographyTimeline(); renderMap(); renderCompare();
});
document.getElementById('iran-slider').addEventListener('input', e => setIranEra(Number(e.target.value)));
document.getElementById('era-prev').addEventListener('click', () => setIranEra(activeEraIndex - 1));
document.getElementById('era-next').addEventListener('click', () => setIranEra(activeEraIndex + 1));
document.getElementById('era-play').addEventListener('click', togglePlay);
['sync-era-filter', 'layer-borders', 'layer-roads', 'layer-dna'].forEach(id => {
  document.getElementById(id).addEventListener('change', renderMap);
});
document.getElementById('theme-toggle').addEventListener('click', () => document.body.classList.toggle('light'));
document.getElementById('btn-reset-graph').addEventListener('click', () => { graphInitialized = false; renderD3Network(); });
document.querySelectorAll('.gen-sub-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.getElementById('iframe-genealogy').src = btn.dataset.src;
    document.getElementById('genealogy-open-full').href = btn.dataset.src;
    document.querySelectorAll('.gen-sub-btn').forEach(x => x.classList.toggle('active-teal', x === btn));
  });
});
document.getElementById('search-q').addEventListener('input', renderSearchAndHypotheses);
document.getElementById('search-culture').addEventListener('change', renderSearchAndHypotheses);
document.getElementById('search-motif').addEventListener('change', renderSearchAndHypotheses);
document.getElementById('cmp-a').addEventListener('change', renderSideBySide);
document.getElementById('cmp-b').addEventListener('change', renderSideBySide);

document.getElementById('form-variant').addEventListener('submit', async (e) => {
  e.preventDefault();
  if (IS_STATIC) { showToast('در نسخه استاتیک GitHub Pages امکان ذخیره روی سرور نیست؛ از نسخه محلی python server.py استفاده کنید.'); return; }
  const payload = Object.fromEntries(new FormData(e.target).entries());
  const res = await fetch('/api/variants', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
  const data = await res.json();
  if (data.ok) { showToast(`روایت جدید (${data.variant_id}) ذخیره شد!`); e.target.reset(); selectedVariantId = data.variant_id; graphInitialized = false; await loadUnified(); switchTab('hub'); }
  else showToast('خطا: ' + data.error);
});

document.getElementById('form-connection').addEventListener('submit', async (e) => {
  e.preventDefault();
  if (IS_STATIC) { showToast('در نسخه استاتیک GitHub Pages امکان ذخیره نیست.'); return; }
  const payload = Object.fromEntries(new FormData(e.target).entries());
  const res = await fetch('/api/connections', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
  const data = await res.json();
  if (data.ok) { showToast(`ارتباط جدید (${data.connection_id}) ثبت شد!`); e.target.reset(); graphInitialized = false; await loadUnified(); switchTab('hub'); }
  else showToast('خطا: ' + data.error);
});

loadUnified();
