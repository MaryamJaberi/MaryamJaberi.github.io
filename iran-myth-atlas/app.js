// اطلس ایران‌زمین — نسخه ساده، تمیز و بدون تکرار (3-View Clean Architecture)

let DATA = null;
let mapMode = 'world'; // 'world' | 'iran'
let activeStoryId = 'MYTH-0001'; // Start cleanly on Dragon-Slayer instead of dumping 62 nodes!
let activeEraIndex = 5; // Achaemenid
let selectedVariantId = 'VAR-0102'; // Fereydun & Zahhak (Iran)
let selectedIranSiteId = 'SITE-DAMAVAND';
let activeJourneyStep = 0; // Step index in window.STORY_JOURNEYS[activeStoryId]
let playTimer = null;
let currentZoomBehavior = null;
let currentZoomTransform = d3.zoomIdentity;

// Familiar story labels: "قصه آشنا (← قبلاً چی بوده؟)"
const FAMILIAR_STORY_LABELS = {
  'MYTH-0001': 'فریدون و ضحاک (← قبلاً: ایندرا، تارحونت، مردوک، زئوس)',
  'MYTH-0002': 'طوفان نوح و کشتی (← قبلاً: زیوسودرا، گیلگمش، وَرجمکرد جمشید)',
  'MYTH-0012': 'سیاوش و سودابه (← همتا: یوسف، ابراهیم در آتش، هیپولیتوس، سیتا)',
  'MYTH-0013': 'موسی در سبد روی نیل (← قبلاً: سارگون اکدی، داراب شاهنامه، کارنا)',
  'MYTH-0014': 'رستم و سهراب (← همتا: هیلدبراند ژرمن، کوخولین ایرلندی)',
  'MYTH-0006': 'اسفندیار رویین‌تن (← همتا: آشیل، زیگفرید، بالدر)',
  'MYTH-0016': 'ادیپ شهریار (← همتا: خواب آستیاگ/کوروش، خواب ضحاک، کریشنا)',
  'MYTH-0017': 'ادیسه هومر (← قبلاً: گیلگمش؛ بعدتر: سندباد و هفت‌خوان رستم)',
  'MYTH-0008': 'هابیل و قابیل (← همتا: اوزیریس و ست، ایرج و سلم و تور، رموس)',
  'MYTH-0015': 'سد اسکندر و یأجوج و مأجوج (← همتا: بند ضحاک، گرگ فنریر)',
  'MYTH-0004': 'سفر به جهان مردگان و سووشون (← قبلاً: اینانا؛ همتا: اورفئوس و ایزاناگی)',
  'MYTH-0005': 'درخت زندگی و باغ عدن (← قبلاً: درخت آشوری، گئوکرنه، ایگدراسیل)',
  'MYTH-0007': 'پرومتئوس و دزدیدن آتش (← همتا: ماتاریشوان، مائویی، کایوت)',
  'MYTH-0003': 'آفرینش جهان از آب و آشوب (← مصر، بابل، خائوس، مائوری)',
  'MYTH-0009': 'آفرینش انسان نخستین (← گِل سومر و مصر، ریواس ایران، ذرت مایا)',
  'MYTH-0010': 'آفرینش جهان از پیکر غول نخستین (← پوروشا، یمیر، تیامت، پانگو)',
  'MYTH-0011': 'آرش کمانگیر و کاوه آهنگر (مرزآفرینی و دادخواهی ایران)',
  'MYTH-0018': 'معراج و سفر به آسمان‌ها (← ارداویراف‌نامه، اخنوخ، کمدی الهی دانته)',
  'MYTH-0019': 'منجی موعود و پایان زمان (← سوشیانت، ماشیح، مهدی، کالکی، مایتریا)',
  'MYTH-0020': 'سلیمان و جمشید (← فرمانروایی بر دیوان، باد و تخت پرنده)',
  'MYTH-0021': 'خضر و چشمه آب حیات (← اسکندرنامه و گیاه جاودانگی گیلگمش)',
  'MYTH-0022': 'وسوسه پیامبر/بیدار (← زرتشت در وندیداد، بودا و مارا، عیسی در بیابان)',
  'MYTH-0023': 'ایوب صبور و رنج بی‌گناه (← قبلاً: ایوب سومری و ایوب بابلی)',
  'MYTH-0024': 'یونس در شکم نهنگ (← همتا: هراکلس سه روز در شکم هیولای دریایی)',
  'MYTH-0025': 'اصحاب کهف و خواب سیصدساله (← همتا: اپیمنیدس یونان، اوراشیما تارو ژاپن)',
  'MYTH-0026': 'برج بابل و پیدایش زبان‌ها (← قبلاً: انمرکار سومری و زیگورات بابل)',
  'MYTH-0027': 'قربانی ابراهیم و فرود قوچ (← همتا: ایفیگنیا و آهو در یونان)',
  'MYTH-0028': 'تولد شگفت‌انگیز پیامبران (← زرتشت، میترا، بودا، عیسی مسیح)',
  'MYTH-0029': 'داوود و جالوت (← نوجوان هوشمند در برابر غول زره‌پوش)',
  'MYTH-0030': 'آدم و حوا و میوه ممنوعه (← قبلاً: باغ دیلمون سومر، آداپا و مشی و مشیانه)',
  'MYTH-0031': 'قوم لوط و ستون نمک (← همتا: باوکیس و فیلمون اووید و تابوی نگاه)',
  'MYTH-0032': 'موسی و شکافتن دریای سرخ (← قبلاً: پاپیروس وستکار مصر، ۱۸۰۰ پ.م.)',
  'MYTH-0033': 'سامسون و دلیله (← همتا: هراکلس و راز قدرت در موی نیسوس)',
  'MYTH-0034': 'دانیال در چاه شیران و شوش ایران (← پیوند با ایران هخامنشی)',
  'MYTH-0035': 'عزیر و زنده شدن پس از صد سال (← همتا: حونی دایره‌کش و اصحاب کهف)',
  'MYTH-0036': 'هاروت و ماروت در بابل (← ریشه اوستایی: خرداد و امرداد!)',
  'MYTH-0037': 'صالح، ناقه و قوم عاد و ثمود (← مدائن صالح / حجر)',
  'MYTH-0038': 'میکائیل و اژدهای هفت‌سر (← قبلاً: لوتان هفت‌سر اوگاریت، ۱۴۰۰ پ.م.)',
  'MYTH-0039': 'مرگ و رستاخیز سه روزه (← مقایسه علمی با اینانا، یونس و اوزیریس)',
  'MYTH-0040': 'لقمان حکیم (← قبلاً: احیقار آرامی در عصر هخامنشی و ازوپ یونانی)',
  'MYTH-0041': 'استر و مردخای در شوش ایران (← پیوند با دربار هخامنشی)',
  'MYTH-0042': 'یعقوب و کشتی شبانه با فرشته (← آزمون گذار و تغییر نام)',
  'MYTH-0043': 'ایستادن خورشید در آسمان (← یوشع در شام ↔ مائویی در پلینزی)'
};

const MECH_META = {
  common_origin: { label: 'ریشه مشترک (ارثی)', color: 'var(--origin)', dash: 'none', marker: 'url(#arr-orig)' },
  diffusion:     { label: 'انتقال فرهنگی (تماس)', color: 'var(--diffusion)', dash: '7,5', marker: 'url(#arr-diff)' },
  independent:   { label: 'پیدایش مستقل', color: 'var(--independent)', dash: '2,5', marker: 'none' }
};

const worldProj = d3.geoEquirectangular().rotate([-53, 0]).scale(158).translate([500, 245]);
const worldPath = d3.geoPath(worldProj);

const iranProj = d3.geoMercator().center([53.8, 32.8]).scale(1480).translate([500, 250]);
const iranPath = d3.geoPath(iranProj);

function safePolygon(coords) {
  const feat = { type: 'Feature', geometry: { type: 'Polygon', coordinates: coords } };
  if (d3.geoArea(feat) > 2 * Math.PI) {
    feat.geometry.coordinates = coords.map(ring => [...ring].reverse());
  }
  return feat;
}

const IRAN_TERRITORIES = {
  elam_pilot: [[[46,34],[54,33],[56,28],[50,29],[47,31],[46,34]]],
  medes: [[[35,40],[49,40],[62,38],[60,30],[48,30],[41,35],[35,40]]],
  achaemenid_pilot: [[[24,41],[37,42],[48,42],[68,42],[74,34],[70,24],[56,26],[48,30],[36,31],[30,22],[25,31],[27,37],[24,41]]],
  parthian_pilot: [[[39,38],[49,40],[66,40],[68,28],[56,26],[46,30],[39,35],[39,38]]],
  sasanian_pilot: [[[38,38],[48,42],[67,41],[70,25],[57,24],[48,29],[40,32],[38,38]]],
  tahirid_saffarid_samanid: [[[45,39],[68,42],[71,35],[62,27],[50,29],[45,34],[45,39]]],
  seljuk: [[[30,40],[48,41],[69,41],[65,28],[50,29],[36,33],[30,40]]],
  safavid_pilot: [[[44,41],[50,41],[64,37],[63,26],[52,26],[45,32],[44,41]]],
  qajar_pahlavi_modern: [[[44.5,39.5],[49,38.5],[54,37.5],[61,36],[63,27],[56,26],[48,30],[44.5,36],[44.5,39.5]]]
};

const HISTORIC_ROADS = [
  { name: 'راه شاهی هخامنشی (شوش ← سارد)', color: 'var(--iran)', coords: [[48.2,32.2],[44.0,36.2],[38.3,38.3],[32.8,39.9],[28.0,38.5]] },
  { name: 'جاده ابریشم (چین ← خراسان ← ری ← مدیترانه)', color: 'var(--primary)', coords: [[108.9,34.3],[76.0,39.5],[66.9,39.6],[58.8,36.2],[51.4,35.6],[44.4,33.3],[36.1,36.2]] }
];

const DNA_MIGRATIONS = [
  { name: 'گسترش استپ‌های پونتیک-کاسپین ← ایران و هند', coords: [[40,47.5],[50,49],[60,52],[64,42],[58,36.5],[74,31.5]] },
  { name: 'گسترش استپ‌ها به غرب (آناتولی و اروپا)', coords: [[40,47.5],[30,47],[22,44],[11,51]] }
];

const IRAN_LANDMARKS = [
  { id: 'SITE-DAMAVAND', name: 'دماوند و البرز', lat: 35.95, lon: 52.11, kind: 'اسطوره‌ای / طبیعی', eras: ['iran_tethys','medes','tahirid_saffarid_samanid','qajar_pahlavi_modern'], arch: 'بلندترین آتشفشان آسیا؛ کانون دیرینه فرهنگ‌های البرز.', myth: 'بند ضحاک توسط فریدون؛ پرتاب تیر آرش کمانگیر؛ آشیانه سیمرغ.', linked: ['VAR-0102', 'VAR-IRN-04', 'VAR-IRN-06'] },
  { id: 'SITE-SUSA', name: 'شوش و چغازنبیل', lat: 32.19, lon: 48.24, kind: 'عیلامی / باستان‌شناسی', eras: ['iran_neolithic','elam_pilot','achaemenid_pilot','parthian_pilot'], arch: 'پایتخت سه‌هزارساله عیلام (از ۳۲۰۰ پ.م.) و آغازگاه راه شاهی.', myth: 'کانون پیوند فرهنگی ایران با سومر و بابل.', linked: ['VAR-0201', 'VAR-0501', 'VAR-1303'] },
  { id: 'SITE-BISOTUN', name: 'بیستون و گنج‌دره', lat: 34.39, lon: 47.44, kind: 'پارینه‌سنگی / هخامنشی', eras: ['iran_paleolithic','iran_neolithic','medes','achaemenid_pilot','parthian_pilot'], arch: 'غارهای پارینه‌سنگی زاگرس، گنج‌دره (۸۰۰۰ پ.م.) و کتیبه داریوش.', myth: 'کلید رمزگشایی خط میخی خاورنزدیک و آیین‌های کهن زاگرس.', linked: ['VAR-IRN-08'] },
  { id: 'SITE-PERSEPOLIS', name: 'تخت جمشید و پارس', lat: 29.93, lon: 52.89, kind: 'هخامنشی / ساسانی', eras: ['achaemenid_pilot','sasanian_pilot'], arch: 'پایتخت آیینی هخامنشیان (۵۱۸ پ.م.) و کانون جشن نوروز.', myth: 'پیوند با جمشید (وَرجمکرد)، سیاوش و کاوه آهنگر در حافظه ایرانی.', linked: ['VAR-IRN-01', 'VAR-1201', 'VAR-IRN-05'] },
  { id: 'SITE-ISFAHAN', name: 'اصفهان (نقش جهان)', lat: 32.65, lon: 51.67, kind: 'سلجوقی / صفوی', eras: ['seljuk','safavid_pilot','qajar_pahlavi_modern'], arch: 'پایتخت باشکوه سلجوقیان و شاهنشاهی صفوی (میدان نقش جهان، عالی‌قاپو، مسجد شاه).', myth: 'مرکز پیوند هنر، معماری و نگارگری شاهنامه در دوره صفوی.', linked: ['VAR-0102', 'VAR-1201'] },
  { id: 'SITE-SISTN', name: 'سیستان و شهر سوخته', lat: 30.85, lon: 61.33, kind: 'تمدنی / حماسی', eras: ['iran_neolithic','elam_pilot','parthian_pilot','tahirid_saffarid_samanid'], arch: 'شهر سوخته (۳۲۰۰ پ.م.) با کهن‌ترین انیمیشن سفالی جهان.', myth: 'خاستگاه رستم و سهراب، زال، گرشاسپ و دریاچه مقدس کیانسه.', linked: ['VAR-1401', 'VAR-IRN-06', 'VAR-0602'] },
  { id: 'SITE-JIROFT', name: 'جیرفت (هلیل‌رود)', lat: 28.67, lon: 57.74, kind: 'عصر مفرغ', eras: ['iran_neolithic','elam_pilot'], arch: 'تمدن هزاره سوم پ.م. با نقوش نبرد انسان با مار روی سنگ صابون.', myth: 'کهن‌ترین شواهد تصویری نبرد با مار و درخت زندگی در ایران.', linked: ['VAR-0102', 'VAR-0502'] },
  { id: 'SITE-TAKHT', name: 'تخت سلیمان (آذربایجان)', lat: 36.60, lon: 47.23, kind: 'آیینی / ساسانی / صفوی', eras: ['medes','sasanian_pilot','safavid_pilot'], arch: 'آتشکده آذرگشنسب ساسانی گرداگرد دریاچه آتشفشانی و کانون آذربایجان.', myth: 'کانون آیین‌های آب و آتش، تیشتر و حماسه عاشیقی کوراوغلو.', linked: ['VAR-IRN-02', 'VAR-IRN-07', 'VAR-1501'] },
  { id: 'SITE-HAWRAMAN', name: 'اورامانات (پیر شالیار)', lat: 35.25, lon: 46.26, kind: 'سنت زنده شفاهی', eras: ['iran_paleolithic','qajar_pahlavi_modern'], arch: 'معماری پلکانی هزارساله در قلب زاگرس.', myth: 'تداوم زنده آیین‌های باران‌خواهی و پیر شالیار.', linked: ['VAR-IRN-08'] },
  { id: 'SITE-TUS', name: 'توس و خراسان', lat: 36.48, lon: 59.52, kind: 'اشکانی / سامانی / شاهنامه', eras: ['parthian_pilot','tahirid_saffarid_samanid','seljuk'], arch: 'کانون زبان فارسی دری در عصر سامانی روی جاده ابریشم.', myth: 'زادگاه شاهنامه فردوسی و جاودانه‌سازی اسطوره‌های ایران (سیاوش، رستم، اسفندیار).', linked: ['VAR-IRN-03', 'VAR-1201', 'VAR-1401'] }
];

const tipEl = document.getElementById('floating-tip');
function showTip(evt, html) {
  tipEl.innerHTML = html;
  tipEl.classList.remove('hidden');
  tipEl.style.left = Math.max(10, Math.min(window.innerWidth - 280, evt.clientX + 14)) + 'px';
  tipEl.style.top = Math.max(10, Math.min(window.innerHeight - 120, evt.clientY + 14)) + 'px';
}
function hideTip() { tipEl.classList.add('hidden'); }

async function loadData() {
  try {
    const r = await fetch('/api/unified');
    if (!r.ok) throw new Error();
    DATA = await r.json();
  } catch (_) {
    const r = await fetch('data/unified-data.json');
    DATA = await r.json();
  }

  const slider = document.getElementById('iran-slider');
  slider.max = String(DATA.iran.timeline.length - 1);
  slider.value = String(activeEraIndex);

  const storyOpts = DATA.myth.stories.map(s =>
    `<option value="${s.story_id}">${FAMILIAR_STORY_LABELS[s.story_id] || s.canonical_title}</option>`
  ).join('');
  document.getElementById('story-select').innerHTML = storyOpts + `<option value="ALL">همه ۱۱ پرونده (نمای کلان)</option>`;
  document.getElementById('story-select').value = activeStoryId;
  document.getElementById('cmp-story').innerHTML = storyOpts;
  document.getElementById('cmp-story').value = activeStoryId;

  renderAll();
}

function getStoryVariants(sid = activeStoryId) {
  return sid === 'ALL' ? DATA.myth.variants : DATA.myth.variants.filter(v => v.story_id === sid);
}
function getStoryConnections(sid = activeStoryId) {
  return sid === 'ALL' ? DATA.myth.connections : DATA.myth.connections.filter(c => c.story_id === sid);
}

function renderTimeline() {
  const era = DATA.iran.timeline[activeEraIndex];
  document.getElementById('era-title').textContent = era.nameFa;
  document.getElementById('era-period').textContent = era.periodDisplay;
  document.getElementById('era-iran-text').textContent = era.keyAchievementFa || '';
  document.getElementById('era-world-text').textContent = era.worldSyncFa || '';
}

function renderMap() {
  const rootSvg = d3.select('#main-map-svg');
  rootSvg.selectAll('*').remove();

  // Shared SVG arrow markers
  const defs = rootSvg.append('defs');
  [['arr-orig', 'var(--origin)'], ['arr-diff', 'var(--diffusion)'], ['arr-dna', 'var(--dna)']].forEach(([id, col]) => {
    defs.append('marker').attr('id', id).attr('viewBox', '0 0 10 10').attr('refX', 8).attr('refY', 5)
      .attr('markerWidth', 5.5).attr('markerHeight', 5.5).attr('orient', 'auto-start-reverse')
      .append('path').attr('d', 'M 0 1 L 10 5 L 0 9 z').attr('fill', col);
  });

  // Zoomable viewport group!
  const svg = rootSvg.append('g').attr('id', 'zoom-viewport');
  currentZoomBehavior = d3.zoom()
    .scaleExtent([1, 8])
    .on('zoom', (event) => {
      currentZoomTransform = event.transform;
      svg.attr('transform', event.transform);
    });
  rootSvg.call(currentZoomBehavior).call(currentZoomBehavior.transform, currentZoomTransform);

  document.getElementById('world-layers').classList.toggle('hidden', mapMode !== 'world');
  document.getElementById('story-select').classList.toggle('hidden', mapMode !== 'world');

  if (mapMode === 'iran') {
    renderIranZoom(svg);
    return;
  }

  // ---- WORLD MODE (CENTERED ON IRAN 53°E) ----
  const st = DATA.myth.stories.find(s => s.story_id === activeStoryId);
  document.getElementById('story-one-liner').textContent = st ? st.short_description : 'همه ۶۲ روایت در ۱۱ پرونده موضوعی';

  // 1. Subtle focus rings around Iran
  const [ix, iy] = worldProj([53, 33]);
  [80, 190].forEach((r, i) => {
    svg.append('circle').attr('cx', ix).attr('cy', iy).attr('r', r)
      .attr('fill', 'none').attr('stroke', 'var(--iran)').attr('stroke-dasharray', '3,6').attr('opacity', 0.32 - i * 0.14);
  });

  // 2. Natural Earth Coastlines
  if (window.LAND?.features) {
    svg.append('g').selectAll('path').data(window.LAND.features).join('path')
      .attr('d', worldPath).attr('fill', 'var(--surface)').attr('stroke', 'var(--border)').attr('stroke-width', 0.7);
  }

  // 3. Historical Iran Territory
  const era = DATA.iran.timeline[activeEraIndex];
  const terrCoords = IRAN_TERRITORIES[era.id];
  if (document.getElementById('layer-borders').checked && terrCoords) {
    svg.append('path').datum(safePolygon(terrCoords)).attr('d', worldPath)
      .attr('fill', 'var(--iran)').attr('fill-opacity', 0.22)
      .attr('stroke', 'var(--iran)').attr('stroke-width', 1.6).attr('stroke-dasharray', '4,3');
  }

  // 4. Optional Roads
  if (document.getElementById('layer-roads').checked) {
    HISTORIC_ROADS.forEach(r => {
      svg.append('path').datum({ type: 'LineString', coordinates: r.coords }).attr('d', worldPath)
        .attr('fill', 'none').attr('stroke', r.color).attr('stroke-width', 1.7).attr('stroke-dasharray', '5,4').attr('opacity', 0.75)
        .on('mouseenter', evt => showTip(evt, r.name)).on('mouseleave', hideTip);
    });
  }

  // 5. Optional Ancient DNA
  if (document.getElementById('layer-dna').checked && Array.isArray(window.AADR)) {
    const samples = window.AADR.filter((row, idx) => row[3] === 'Iran' || idx % 26 === 0);
    svg.append('g').selectAll('circle').data(samples).join('circle')
      .attr('cx', d => { const p = worldProj([d[1], d[0]]); return p ? p[0] : -999; })
      .attr('cy', d => { const p = worldProj([d[1], d[0]]); return p ? p[1] : -999; })
      .attr('r', d => d[3] === 'Iran' ? 3 : 1.7)
      .attr('fill', d => d[3] === 'Iran' ? 'var(--iran)' : 'var(--dna)').attr('opacity', 0.55);

    DNA_MIGRATIONS.forEach(m => {
      svg.append('path').datum({ type: 'LineString', coordinates: m.coords }).attr('d', worldPath)
        .attr('fill', 'none').attr('stroke', 'var(--dna)').attr('stroke-width', 2).attr('stroke-dasharray', '5,3')
        .attr('marker-end', 'url(#arr-dna)').attr('opacity', 0.85)
        .on('mouseenter', evt => showTip(evt, m.name)).on('mouseleave', hideTip);
    });
  }

  const variants = getStoryVariants();
  const conns = getStoryConnections();
  if (!selectedVariantId || !variants.some(v => v.variant_id === selectedVariantId)) {
    const iranFirst = variants.find(v => v.is_iran) || variants[0];
    selectedVariantId = iranFirst ? iranFirst.variant_id : null;
  }

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));

  // 6. Connection Arcs
  const arcG = svg.append('g');
  conns.forEach(c => {
    const v1 = vMap.get(c.source_variant_id), v2 = vMap.get(c.target_variant_id);
    if (!v1 || !v2 || v1.latitude == null || v2.latitude == null) return;
    const p1 = worldProj([v1.longitude, v1.latitude]), p2 = worldProj([v2.longitude, v2.latitude]);
    if (!p1 || !p2 || Math.abs(p2[0] - p1[0]) > 650) return;
    const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2;
    const lift = Math.min(78, Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) * 0.22);
    const meta = MECH_META[c.relationship_type];
    const isHi = c.source_variant_id === selectedVariantId || c.target_variant_id === selectedVariantId;

    arcG.append('path')
      .attr('d', `M ${p1[0]} ${p1[1]} Q ${mx} ${Math.max(12, my - lift)} ${p2[0]} ${p2[1]}`)
      .attr('class', isHi ? 'arc-flow' : '')
      .attr('fill', 'none').attr('stroke', meta.color)
      .attr('stroke-width', isHi ? 2.6 : 1.5)
      .attr('stroke-dasharray', isHi ? '8,4' : meta.dash)
      .attr('opacity', isHi ? 0.95 : (activeStoryId === 'ALL' ? 0.22 : 0.45))
      .attr('marker-end', meta.marker)
      .style('cursor', 'pointer')
      .on('mouseenter', evt => showTip(evt, `<strong style="color:${meta.color};">${meta.label} (${c.confidence_level})</strong><br>${c.connection_description}`))
      .on('mouseleave', hideTip);
  });

  // 7. Story Nodes
  const nodeG = svg.append('g');
  const seen = {};
  variants.forEach(v => {
    if (v.latitude == null || v.longitude == null) return;
    const p = worldProj([v.longitude, v.latitude]);
    if (!p) return;
    const key = `${v.latitude.toFixed(1)},${v.longitude.toFixed(1)}`;
    const idx = seen[key] || 0; seen[key] = idx + 1;
    const x = p[0] + (idx ? Math.cos(idx * 1.4) * 7 : 0);
    const y = p[1] + (idx ? Math.sin(idx * 1.4) * 7 : 0);
    const isSel = v.variant_id === selectedVariantId;
    const fill = v.is_iran ? 'var(--iran)' : (isSel ? 'var(--primary)' : 'var(--origin)');

    const g = nodeG.append('g').attr('class', 'map-node')
      .on('click', () => {
        selectedVariantId = v.variant_id;
        const j = window.STORY_JOURNEYS?.[activeStoryId];
        if (j) {
          const stIdx = j.stops.findIndex(s => s.variantId === v.variant_id);
          if (stIdx >= 0) activeJourneyStep = stIdx;
        }
        renderMap();
      })
      .on('mouseenter', evt => showTip(evt, `<strong>${v.translated_title}</strong><br><span style="color:var(--iran);">${v.culture_name}</span> · ${v.estimated_composition_date || ''}`))
      .on('mouseleave', hideTip);

    if (isSel) g.append('circle').attr('cx', x).attr('cy', y).attr('class', 'pulse-ring').attr('fill', 'none').attr('stroke', fill).attr('stroke-width', 2);
    g.append('circle').attr('cx', x).attr('cy', y).attr('r', isSel ? 8.5 : (v.is_iran ? 7 : 5.5))
      .attr('fill', fill).attr('stroke', 'var(--bg)').attr('stroke-width', 1.6);

    if (isSel || activeStoryId !== 'ALL') {
      g.append('text').attr('x', x).attr('y', y - 10).attr('text-anchor', 'middle')
        .attr('fill', v.is_iran ? 'var(--iran)' : 'var(--text)')
        .attr('font-size', v.is_iran ? 11 : 9.8).attr('font-weight', (isSel || v.is_iran) ? 800 : 500)
        .style('paint-order', 'stroke').style('stroke', 'var(--bg)').style('stroke-width', '3px')
        .text(v.is_iran ? v.translated_title.split(' ')[0] : v.culture_name);
    }
  });

  // 8. Illustrated Step-by-Step Story Journey Route (1 -> 2 -> 3 -> ...)
  const journey = window.STORY_JOURNEYS?.[activeStoryId];
  if (journey && journey.stops?.length) {
    if (activeJourneyStep >= journey.stops.length) activeJourneyStep = 0;
    const jG = svg.append('g');
    for (let i = 0; i < journey.stops.length - 1; i++) {
      const s1 = journey.stops[i], s2 = journey.stops[i + 1];
      const p1 = worldProj([s1.lon, s1.lat]), p2 = worldProj([s2.lon, s2.lat]);
      if (!p1 || !p2) continue;
      const mx = (p1[0] + p2[0]) / 2, my = (p1[1] + p2[1]) / 2 - 24;
      const isCurrentSeg = i === activeJourneyStep - 1 || i === activeJourneyStep;
      jG.append('path')
        .attr('d', `M ${p1[0]} ${p1[1]} Q ${mx} ${my} ${p2[0]} ${p2[1]}`)
        .attr('class', isCurrentSeg ? 'arc-flow' : '')
        .attr('fill', 'none').attr('stroke', 'var(--iran)')
        .attr('stroke-width', isCurrentSeg ? 3.2 : 1.8)
        .attr('stroke-dasharray', '7,4')
        .attr('opacity', isCurrentSeg ? 0.95 : 0.45)
        .attr('marker-end', 'url(#arr-diff)');
    }
    journey.stops.forEach((st, idx) => {
      const p = worldProj([st.lon, st.lat]);
      if (!p) return;
      const isCur = idx === activeJourneyStep;
      const badge = jG.append('g').attr('class', 'map-node')
        .on('click', () => setJourneyStep(idx))
        .on('mouseenter', evt => showTip(evt, `<strong style="color:var(--iran);">ایستگاه ${st.step.toLocaleString('fa-IR')}: ${st.label}</strong><br>${st.people} (${st.period})`))
        .on('mouseleave', hideTip);
      badge.append('circle').attr('cx', p[0]).attr('cy', p[1] + 15).attr('r', isCur ? 10.5 : 8.5)
        .attr('fill', isCur ? 'var(--iran)' : 'var(--surface)')
        .attr('stroke', 'var(--iran)').attr('stroke-width', 1.8);
      badge.append('text').attr('x', p[0]).attr('y', p[1] + 19).attr('text-anchor', 'middle')
        .attr('fill', isCur ? '#1c1917' : 'var(--iran)').attr('font-size', 10.5).attr('font-weight', 800)
        .text(st.step.toLocaleString('fa-IR'));
    });
  }

  renderVariantInspector();
}

function renderIranZoom(svg) {
  const era = DATA.iran.timeline[activeEraIndex];
  const terrCoords = IRAN_TERRITORIES[era.id] || IRAN_TERRITORIES.qajar_pahlavi_modern;
  const activeSites = IRAN_LANDMARKS.filter(s => (s.eras || []).includes(era.id));

  document.getElementById('story-one-liner').textContent =
    `دوره فعال روی نقشه: ${era.nameFa} (${era.periodDisplay}) — کانون‌های برجسته: ${activeSites.map(s => s.name).join('، ') || 'فلات ایران'}`;

  if (window.LAND?.features) {
    svg.append('g').selectAll('path').data(window.LAND.features).join('path')
      .attr('d', iranPath).attr('fill', 'var(--surface)').attr('stroke', 'var(--border)').attr('stroke-width', 1.1);
  }

  // Dynamic Historical Territory Polygon for the selected Era!
  svg.append('path').datum(safePolygon(terrCoords)).attr('d', iranPath)
    .attr('fill', 'var(--iran)').attr('fill-opacity', 0.22)
    .attr('stroke', 'var(--iran)').attr('stroke-width', 2.2).attr('stroke-dasharray', '6,3');

  // Era Banner right on the map so every slider move gives immediate visual feedback!
  svg.append('rect').attr('x', 18).attr('y', 16).attr('width', 320).attr('height', 42).attr('rx', 9)
    .attr('fill', 'var(--surface)').attr('fill-opacity', 0.9).attr('stroke', 'var(--iran)').attr('stroke-width', 1.2);
  svg.append('text').attr('x', 178).attr('y', 35).attr('text-anchor', 'middle')
    .attr('fill', 'var(--iran)').attr('font-size', 13).attr('font-weight', 800)
    .text(`${era.nameFa}`);
  svg.append('text').attr('x', 178).attr('y', 51).attr('text-anchor', 'middle')
    .attr('fill', 'var(--muted)').attr('font-size', 10.5)
    .text(`${era.periodDisplay}`);

  const g = svg.append('g');
  IRAN_LANDMARKS.forEach(site => {
    const [x, y] = iranProj([site.lon, site.lat]);
    const isSel = site.id === selectedIranSiteId;
    const isEraActive = (site.eras || []).includes(era.id);
    const node = g.append('g').attr('class', 'map-node')
      .attr('opacity', (isSel || isEraActive) ? 1 : 0.32)
      .on('click', () => { selectedIranSiteId = site.id; renderMap(); })
      .on('mouseenter', evt => showTip(evt, `<strong style="color:var(--iran);">${site.name}</strong><br>${site.kind}${isEraActive ? '<br><span style="color:var(--origin);">● فعال در دوره ' + era.nameFa + '</span>' : ''}`))
      .on('mouseleave', hideTip);
    if (isSel || isEraActive) {
      node.append('circle').attr('cx', x).attr('cy', y).attr('class', 'pulse-ring')
        .attr('fill', 'none').attr('stroke', isSel ? 'var(--iran)' : 'var(--primary)').attr('stroke-width', 2);
    }
    node.append('circle').attr('cx', x).attr('cy', y).attr('r', isSel ? 9.5 : (isEraActive ? 7.5 : 5.5))
      .attr('fill', isSel ? 'var(--iran)' : (isEraActive ? 'var(--origin)' : 'var(--primary)'))
      .attr('stroke', 'var(--bg)').attr('stroke-width', 2);
    node.append('text').attr('x', x).attr('y', y - 12).attr('text-anchor', 'middle')
      .attr('fill', isSel ? 'var(--iran)' : 'var(--text)').attr('font-size', isSel ? 12 : 10.5).attr('font-weight', (isSel || isEraActive) ? 800 : 500)
      .style('paint-order', 'stroke').style('stroke', 'var(--bg)').style('stroke-width', '3px').text(site.name);
  });

  const site = IRAN_LANDMARKS.find(s => s.id === selectedIranSiteId) || IRAN_LANDMARKS[0];
  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const linked = site.linked.map(id => vMap.get(id)).filter(Boolean);

  document.getElementById('inspector').innerHTML = `
    <div style="border-bottom:1px solid var(--border); padding-bottom:10px;">
      <span class="badge badge-iran">${site.kind}</span>
      <h2 style="margin-top:6px;">${site.name}</h2>
    </div>
    <div class="subcard text-xs"><strong style="color:var(--primary);">باستان‌شناسی و تاریخ:</strong><div style="margin-top:4px;">${site.arch}</div></div>
    <div class="subcard text-xs" style="border-color:var(--iran);"><strong style="color:var(--iran);">اسطوره و حماسه:</strong><div style="margin-top:4px;">${site.myth}</div></div>
    <div>
      <div class="text-xs" style="font-weight:700; margin-bottom:6px;">روایت‌های مرتبط:</div>
      <div style="display:flex; flex-direction:column; gap:6px;">
        ${linked.map(v => `<button onclick="jumpToVariant('${v.variant_id}', '${v.story_id}')" style="text-align:right; width:100%; display:block;">
          <strong>${v.translated_title}</strong><div class="text-xs muted">${v.story_title}</div>
        </button>`).join('')}
      </div>
    </div>
  `;
}

function setJourneyStep(idx) {
  const j = window.STORY_JOURNEYS?.[activeStoryId];
  if (!j) return;
  activeJourneyStep = (idx + j.stops.length) % j.stops.length;
  const st = j.stops[activeJourneyStep];
  if (st.variantId) selectedVariantId = st.variantId;
  renderMap();
}

function renderVariantInspector() {
  const v = DATA.myth.variants.find(item => item.variant_id === selectedVariantId);
  const panel = document.getElementById('inspector');
  const journey = window.STORY_JOURNEYS?.[activeStoryId];

  let journeyHtml = '';
  if (journey && journey.stops?.length) {
    const st = journey.stops[activeJourneyStep] || journey.stops[0];
    journeyHtml = `
      <div class="subcard" style="border-color:var(--iran); padding:0; overflow:hidden;">
        <img src="${journey.image}" alt="${journey.title}" style="width:100%; aspect-ratio:16/9; object-fit:cover; display:block;" onerror="this.style.display='none'" />
        <div style="padding:11px; display:flex; flex-direction:column; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:6px;">
            <span class="badge badge-iran">مسیر داستان · ایستگاه ${st.step.toLocaleString('fa-IR')} از ${journey.stops.length.toLocaleString('fa-IR')}</span>
            <div style="display:flex; gap:4px;">
              <button onclick="setJourneyStep(${activeJourneyStep - 1})" style="padding:2px 8px; font-size:11.5px;">قبلی</button>
              <button onclick="setJourneyStep(${activeJourneyStep + 1})" style="padding:2px 8px; font-size:11.5px;">بعدی</button>
            </div>
          </div>
          <div style="font-weight:800; font-size:13.5px;">${st.label} <span class="text-xs muted">(${st.period})</span></div>
          <div class="text-xs" style="background:var(--surface); padding:8px; border-radius:8px; border:1px solid var(--border);">
            <strong style="color:var(--primary);">خصوصیات قوم و قبیله (${st.people}):</strong>
            <div style="margin-top:2px;">${st.peopleTraits}</div>
          </div>
          <div class="text-xs" style="background:var(--surface); padding:8px; border-radius:8px; border:1px solid var(--border);">
            <strong style="color:var(--iran);">تغییر شخصیت‌ها و داستان در این ایستگاه:</strong>
            <div style="margin-top:2px;">${st.transformation}</div>
          </div>
        </div>
      </div>
    `;
  }

  if (!v) { panel.innerHTML = journeyHtml || `<div class="muted text-xs">روی یکی از نقاط نقشه کلیک کنید.</div>`; return; }

  const conns = DATA.myth.connections.filter(c => c.source_variant_id === v.variant_id || c.target_variant_id === v.variant_id);
  const vMap = new Map(DATA.myth.variants.map(item => [item.variant_id, item]));

  panel.innerHTML = journeyHtml + `
    <div style="border-bottom:1px solid var(--border); padding-bottom:10px;">
      <div style="display:flex; justify-content:space-between; gap:6px;">
        ${v.is_iran ? `<span class="badge badge-iran">ایران‌زمین</span>` : `<span class="badge">${v.culture_name}</span>`}
        <span class="badge">اطمینان: ${v.confidence_level}</span>
      </div>
      <h2 style="margin-top:6px;">${v.translated_title}</h2>
      <div class="text-xs muted">${v.estimated_composition_date || ''} · ${v.source_title || ''}</div>
    </div>
    <div class="subcard text-xs"><strong style="color:var(--origin);">داده مستند (متن اصلی):</strong><div style="margin-top:3px;">${v.documented_level_1}</div></div>
    ${v.interpretation_level_2 ? `<div class="subcard text-xs"><strong style="color:var(--primary);">تفسیر علمی:</strong><div style="margin-top:3px;">${v.interpretation_level_2}</div></div>` : ''}
    ${v.hypothesis_level_3 ? `<div class="subcard text-xs"><strong style="color:var(--diffusion);">فرضیه ریشه‌شناسی:</strong><div style="margin-top:3px;">${v.hypothesis_level_3}</div></div>` : ''}
    ${conns.length ? `
      <div>
        <div class="text-xs" style="font-weight:700; margin-bottom:6px;">پیوندها (${conns.length.toLocaleString('fa-IR')}):</div>
        <div style="display:flex; flex-direction:column; gap:6px;">
          ${conns.map(c => {
            const other = vMap.get(c.source_variant_id === v.variant_id ? c.target_variant_id : c.source_variant_id);
            const meta = MECH_META[c.relationship_type];
            return `<button onclick="jumpToVariant('${other.variant_id}', '${other.story_id}')" style="text-align:right; width:100%; display:block;">
              <div style="display:flex; justify-content:space-between; gap:6px;">
                <strong>${other.translated_title} (${other.culture_name})</strong>
                <span style="color:${meta.color}; font-size:11px;">${meta.label}</span>
              </div>
              <div class="text-xs muted" style="margin-top:2px;">${c.connection_description}</div>
            </button>`;
          }).join('')}
        </div>
      </div>` : ''}
  `;
}

function renderCompareView() {
  const sid = document.getElementById('cmp-story').value;
  const list = getStoryVariants(sid);
  const selA = document.getElementById('cmp-a'), selB = document.getElementById('cmp-b');
  const opts = list.map(v => `<option value="${v.variant_id}">${v.translated_title} (${v.culture_name})</option>`).join('');
  selA.innerHTML = opts; selB.innerHTML = opts;

  // Smart default: Iran variant vs most famous counterpart (e.g. Noah for Flood, Achilles for Hero, Joseph/Abraham for Siavash!)
  const famousIds = ['VAR-0203', 'VAR-1202', 'VAR-1203', 'VAR-1302', 'VAR-0101', 'VAR-0601', 'VAR-1601', 'VAR-1702'];
  const iranV = list.find(v => v.is_iran) || list[0];
  const famousV = list.find(v => famousIds.includes(v.variant_id) && v.variant_id !== iranV?.variant_id);
  const otherV = famousV || list.find(v => v.variant_id !== iranV?.variant_id) || list[1];
  if (iranV) selA.value = iranV.variant_id;
  if (otherV) selB.value = otherV.variant_id;

  // Quick-pick pills for ALL variants in this story (so Noah, Gilgamesh, Ziusudra, etc. are always visible at a glance!)
  document.getElementById('cmp-pills').innerHTML =
    `<span class="text-xs muted" style="align-self:center; margin-left:4px;">همه نسخه‌های این داستان:</span>` +
    list.map(v => `<button type="button" class="cmp-pill" style="${v.is_iran ? 'border-color:var(--iran); color:var(--iran);' : ''}" onclick="pickCompareB('${v.variant_id}')">${v.translated_title.split('(')[0].trim()} (${v.culture_name})</button>`).join('');

  renderSideBySide();

  const hyps = DATA.myth.hypotheses;
  document.getElementById('hypotheses-grid').innerHTML = hyps.map(h => {
    const sup = (h.evidences || []).filter(e => e.supports_or_challenges === 'supports');
    const opp = (h.evidences || []).filter(e => e.supports_or_challenges === 'challenges');
    return `<div class="subcard text-xs" style="display:flex; flex-direction:column; gap:7px;">
      <div style="display:flex; justify-content:space-between; gap:6px;"><strong>${h.title}</strong><span class="badge">${h.hypothesis_type} · ${h.confidence_level}</span></div>
      <div class="muted">${h.claim}</div>
      <div><strong style="color:var(--origin);">موافق:</strong> ${sup.map(e => e.observation).join(' | ') || '—'}</div>
      <div><strong style="color:var(--diffusion);">مخالف:</strong> ${opp.map(e => e.observation).join(' | ') || '—'}</div>
    </div>`;
  }).join('');

  renderSearch();
}

function pickCompareB(vid) {
  const selA = document.getElementById('cmp-a'), selB = document.getElementById('cmp-b');
  if (selA.value === vid) return;
  selB.value = vid;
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
  const card = (v) => `<div class="subcard text-xs" style="${v.is_iran ? 'border-color:var(--iran);' : ''}">
    <h3 style="${v.is_iran ? 'color:var(--iran);' : ''}">${v.translated_title} (${v.culture_name})</h3>
    <div class="muted" style="margin-bottom:6px;">${v.estimated_composition_date || ''} · ${v.source_title || ''}</div>
    <div><strong>قهرمان:</strong> ${v.hero_role || '—'} | <strong>رقیب:</strong> ${v.antagonist_role || '—'}</div>
    <div><strong>ابزار/روش:</strong> ${v.weapon_or_method || '—'}</div>
    <div style="margin-top:6px;">${v.documented_level_1}</div>
  </div>`;
  const banner = conn
    ? `<div class="subcard text-xs" style="grid-column:1/-1;"><strong>رابطه ثبت‌شده:</strong> ${conn.connection_description} <span style="color:${MECH_META[conn.relationship_type].color}; font-weight:700;">(${MECH_META[conn.relationship_type].label} · ${conn.confidence_level})</span></div>`
    : `<div class="subcard text-xs muted" style="grid-column:1/-1;">ارتباط مستقیم ثبت‌شده‌ای میان این دو روایت وجود ندارد.</div>`;
  document.getElementById('cmp-body').innerHTML = banner + card(vA) + card(vB);
}

function renderSearch() {
  const q = (document.getElementById('search-q').value || '').trim().toLowerCase();
  const list = DATA.myth.variants.filter(v => !q || `${v.translated_title} ${v.culture_name} ${v.story_title} ${v.documented_level_1}`.toLowerCase().includes(q));
  document.getElementById('search-results').innerHTML = list.slice(0, 12).map(v => `
    <button onclick="jumpToVariant('${v.variant_id}', '${v.story_id}')" style="text-align:right; display:block; padding:10px; ${v.is_iran ? 'border-color:var(--iran);' : ''}">
      <strong>${v.translated_title}</strong>
      <div class="text-xs muted">${v.culture_name} · ${v.story_title}</div>
    </button>
  `).join('');
}

function renderArchives() {
  document.getElementById('iran-panels').innerHTML = DATA.iran.thematicPanels.map(p => `
    <div class="subcard text-xs" style="display:flex; flex-direction:column; gap:6px;">
      <h3 style="color:var(--iran);">${p.titleFa || p.titleEn}</h3>
      ${(p.items || []).map(it => `<div><strong>${it.nameFa}:</strong> <span class="muted">${it.detailFa}</span></div>`).join('')}
    </div>
  `).join('');
}

function openArchive(src, title) {
  document.getElementById('archive-reader-title').textContent = title;
  document.getElementById('archive-iframe').src = src;
  document.getElementById('archive-reader').classList.remove('hidden');
  document.getElementById('archive-reader').scrollIntoView({ behavior: 'smooth' });
}

function jumpToVariant(vid, sid) {
  mapMode = 'world';
  activeStoryId = sid;
  selectedVariantId = vid;
  document.getElementById('story-select').value = sid;
  document.getElementById('mode-world').classList.add('active');
  document.getElementById('mode-iran').classList.remove('active');
  switchTab('map');
  renderMap();
}

function setEra(i) {
  activeEraIndex = Math.max(0, Math.min(DATA.iran.timeline.length - 1, i));
  document.getElementById('iran-slider').value = String(activeEraIndex);
  renderTimeline();
  renderMap();
}

function switchTab(tab) {
  ['map', 'compare', 'archives'].forEach(t => document.getElementById(`view-${t}`).classList.toggle('hidden', t !== tab));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tab));
}

function renderAll() {
  renderTimeline();
  renderMap();
  renderCompareView();
  renderArchives();
}

// Controls
document.querySelectorAll('.tab-btn').forEach(b => b.addEventListener('click', () => switchTab(b.dataset.tab)));
document.getElementById('mode-world').addEventListener('click', () => {
  mapMode = 'world';
  currentZoomTransform = d3.zoomIdentity;
  document.getElementById('mode-world').classList.add('active');
  document.getElementById('mode-iran').classList.remove('active');
  renderMap();
});
document.getElementById('mode-iran').addEventListener('click', () => {
  mapMode = 'iran';
  currentZoomTransform = d3.zoomIdentity;
  document.getElementById('mode-iran').classList.add('active');
  document.getElementById('mode-world').classList.remove('active');
  renderMap();
});
document.getElementById('zoom-in').addEventListener('click', () => {
  if (currentZoomBehavior) d3.select('#main-map-svg').transition().duration(220).call(currentZoomBehavior.scaleBy, 1.5);
});
document.getElementById('zoom-out').addEventListener('click', () => {
  if (currentZoomBehavior) d3.select('#main-map-svg').transition().duration(220).call(currentZoomBehavior.scaleBy, 0.67);
});
document.getElementById('zoom-reset').addEventListener('click', () => {
  currentZoomTransform = d3.zoomIdentity;
  if (currentZoomBehavior) d3.select('#main-map-svg').transition().duration(240).call(currentZoomBehavior.transform, d3.zoomIdentity);
});
document.getElementById('story-select').addEventListener('change', e => { activeStoryId = e.target.value; activeJourneyStep = 0; selectedVariantId = null; renderMap(); });
['layer-borders', 'layer-roads', 'layer-dna'].forEach(id => document.getElementById(id).addEventListener('change', renderMap));
document.getElementById('iran-slider').addEventListener('input', e => setEra(Number(e.target.value)));
document.getElementById('era-prev').addEventListener('click', () => setEra(activeEraIndex - 1));
document.getElementById('era-next').addEventListener('click', () => setEra(activeEraIndex + 1));
document.getElementById('era-play').addEventListener('click', () => {
  const btn = document.getElementById('era-play');
  if (playTimer) { clearInterval(playTimer); playTimer = null; btn.textContent = '▶ پخش'; }
  else { btn.textContent = '⏸ توقف'; playTimer = setInterval(() => setEra((activeEraIndex + 1) % DATA.iran.timeline.length), 2400); }
});
document.getElementById('cmp-story').addEventListener('change', renderCompareView);
document.getElementById('cmp-a').addEventListener('change', renderSideBySide);
document.getElementById('cmp-b').addEventListener('change', renderSideBySide);
document.getElementById('search-q').addEventListener('input', renderSearch);
document.getElementById('theme-toggle').addEventListener('click', () => document.body.classList.toggle('light'));

loadData();
