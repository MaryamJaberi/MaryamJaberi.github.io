// =========================================================================
// ابزار جریان تاریخی و فانل انتقال قصه‌ها (Story Funnel & Macro Civilizations Flow)
// =========================================================================

let funnelMode = 'story'; // 'story' | 'macro'
let funnelStoryId = 'MYTH-0002'; // Default flagship: Flood / Noah / Varjamkard
let selectedMacroCulture = 'ایران باستان';

const ERA_BUCKETS = [
  { id: 'era0', label: 'پیش از ۱۵۰۰ پ.م.', sub: 'سرچشمه‌های آغازین', min: -100000, max: -1500 },
  { id: 'era1', label: '۱۵۰۰ تا ۵۰۰ پ.م.', sub: 'عصر مفرغ و آهن', min: -1500, max: -500 },
  { id: 'era2', label: '۵۰۰ پ.م. تا ۵۰۰ م.', sub: 'عصر کلاسیک و هخامنشی–ساسانی', min: -500, max: 500 },
  { id: 'era3', label: '۵۰۰ تا ۱۵۰۰ م.', sub: 'سده‌های میانه و شاهنامه', min: 500, max: 1500 },
  { id: 'era4', label: 'پس از ۱۵۰۰ م.', sub: 'تدوین‌های متأخر و مدرن', min: 1500, max: 3000 }
];

function getEraBucketIndex(year) {
  const y = year == null ? 1000 : year;
  for (let i = 0; i < ERA_BUCKETS.length; i++) {
    if (y < ERA_BUCKETS[i].max) return i;
  }
  return ERA_BUCKETS.length - 1;
}

function formatYearShort(y) {
  if (y == null) return 'نامشخص';
  if (y < 0) return `${Math.abs(y).toLocaleString('fa-IR')} پ.م.`;
  return `${y.toLocaleString('fa-IR')} م.`;
}

// =========================================================================
// 1. SINGLE-STORY FUNNEL & FLOW DIAGRAM (Reusable in #funnel AND #story)
// =========================================================================
function renderStoryFunnelSvg(svgSelector, story, vars, conns, detailBoxSelector) {
  const svgEl = document.querySelector(svgSelector);
  if (!svgEl) return;
  const svg = d3.select(svgEl);
  svg.selectAll('*').remove();

  if (!vars || !vars.length) return;

  const sorted = [...vars].sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
  const origin = sorted[0];

  // Group variants into chronological funnel tiers (only non-empty eras, or chronological chunks if all in 1 era)
  let tiers = [];
  const bucketMap = new Map();
  sorted.forEach(v => {
    const bi = getEraBucketIndex(v.estimated_composition_year);
    if (!bucketMap.has(bi)) bucketMap.set(bi, []);
    bucketMap.get(bi).push(v);
  });
  const usedBuckets = [...bucketMap.keys()].sort((a, b) => a - b);

  if (usedBuckets.length >= 2) {
    tiers = usedBuckets.map(bi => ({
      label: ERA_BUCKETS[bi].label,
      sub: ERA_BUCKETS[bi].sub,
      items: bucketMap.get(bi)
    }));
  } else {
    // Split chronologically into individual steps if all fall in the same era
    tiers = sorted.map((v, idx) => ({
      label: formatYearShort(v.estimated_composition_year),
      sub: idx === 0 ? 'سرچشمه نخستین' : `گام ${(idx + 1).toLocaleString('fa-IR')}`,
      items: [v]
    }));
  }

  const W = 920;
  const tierH = 112;
  const topPad = 48;
  const H = Math.max(290, topPad + tiers.length * tierH + 30);
  svg.attr('viewBox', `0 0 ${W} ${H}`);

  // Defs for gradients & directional arrowheads
  const defs = svg.append('defs');
  [
    ['f-arr-orig', '#2dd4bf'],
    ['f-arr-diff', '#f59e0b'],
    ['f-arr-ind', '#818cf8'],
    ['f-arr-seq', '#94a3b8']
  ].forEach(([id, col]) => {
    defs.append('marker').attr('id', id).attr('viewBox', '0 0 10 10')
      .attr('refX', 8).attr('refY', 5).attr('markerWidth', 6).attr('markerHeight', 6)
      .attr('orient', 'auto')
      .append('path').attr('d', 'M 0 1 L 10 5 L 0 9 z').attr('fill', col);
  });

  // Funnel backdrop silhouette (wide at origin or expanding downward to show cultural spread!)
  const funnelPolyPoints = [];
  const leftMargin = 168; // Reserve right/left space for era labels (RTL-friendly: put era labels on right)
  const plotLeft = 36;
  const plotRight = W - 178;
  const plotMid = (plotLeft + plotRight) / 2;

  tiers.forEach((t, i) => {
    const y = topPad + i * tierH + 34;
    const halfSpan = Math.min((plotRight - plotLeft) / 2 - 12, 130 + (i / Math.max(1, tiers.length - 1)) * ((plotRight - plotLeft) / 2 - 150));
    funnelPolyPoints.push({ y, xL: plotMid - halfSpan, xR: plotMid + halfSpan });
  });

  if (funnelPolyPoints.length >= 2) {
    const first = funnelPolyPoints[0], last = funnelPolyPoints[funnelPolyPoints.length - 1];
    const polyPath = [
      `M ${first.xL} ${first.y - 30}`,
      `L ${first.xR} ${first.y - 30}`,
      ...funnelPolyPoints.map(p => `L ${p.xR} ${p.y + 24}`),
      `L ${last.xL} ${last.y + 24}`,
      ...[...funnelPolyPoints].reverse().map(p => `L ${p.xL} ${p.y - 30}`),
      'Z'
    ].join(' ');
    svg.append('path')
      .attr('d', polyPath)
      .attr('fill', 'url(#funnel-bg-grad)')
      .attr('stroke', 'rgba(245, 158, 11, 0.22)')
      .attr('stroke-dasharray', '4,4')
      .attr('stroke-width', 1.2);

    const grad = defs.append('linearGradient').attr('id', 'funnel-bg-grad').attr('x1', '0%').attr('y1', '0%').attr('x2', '0%').attr('y2', '100%');
    grad.append('stop').attr('offset', '0%').attr('stop-color', '#f59e0b').attr('stop-opacity', 0.14);
    grad.append('stop').attr('offset', '50%').attr('stop-color', '#2dd4bf').attr('stop-opacity', 0.06);
    grad.append('stop').attr('offset', '100%').attr('stop-color', '#818cf8').attr('stop-opacity', 0.09);
  }

  // Compute node positions
  const nodePos = new Map();
  const nodeW = 192;
  const nodeH = 54;

  tiers.forEach((tier, ti) => {
    const cy = topPad + ti * tierH + 34;

    // Horizontal era guide line
    svg.append('line')
      .attr('x1', plotLeft).attr('x2', plotRight + 8)
      .attr('y1', cy).attr('y2', cy)
      .attr('stroke', 'rgba(148,163,184,0.14)').attr('stroke-width', 1);

    // Era label on the right side (RTL reading start)
    svg.append('text')
      .attr('x', W - 18).attr('y', cy - 4)
      .attr('text-anchor', 'end').attr('fill', ti === 0 ? '#f59e0b' : 'var(--text)')
      .attr('font-size', 12).attr('font-weight', 800)
      .text(tier.label);
    svg.append('text')
      .attr('x', W - 18).attr('y', cy + 13)
      .attr('text-anchor', 'end').attr('fill', 'var(--muted)')
      .attr('font-size', 10.5)
      .text(ti === 0 ? '★ سرچشمه کهن‌ترین گواه' : tier.sub);

    const n = tier.items.length;
    const availW = plotRight - plotLeft;
    const stepX = availW / (n + 1);
    tier.items.forEach((v, idx) => {
      const cx = plotLeft + stepX * (idx + 1);
      nodePos.set(v.variant_id, { x: cx, y: cy, tier: ti, v });
    });
  });

  // Draw directional flow ribbons:
  // 1) Explicit scientific connections from DB
  const connectedPairs = new Set();
  const drawRibbon = (p1, p2, type, desc, conf) => {
    const color = type === 'common_origin' ? '#2dd4bf' : type === 'diffusion' ? '#f59e0b' : type === 'independent' ? '#818cf8' : '#94a3b8';
    const marker = type === 'common_origin' ? 'url(#f-arr-orig)' : type === 'diffusion' ? 'url(#f-arr-diff)' : type === 'independent' ? 'url(#f-arr-ind)' : 'url(#f-arr-seq)';
    const dash = type === 'diffusion' ? '7,4' : type === 'independent' ? '2,4' : 'none';

    const y1 = p1.y + (p1.tier === p2.tier ? 0 : nodeH / 2);
    const y2 = p2.y - (p1.tier === p2.tier ? 0 : nodeH / 2 + 4);
    const x1 = p1.x + (p1.tier === p2.tier ? (p2.x > p1.x ? nodeW / 2 : -nodeW / 2) : 0);
    const x2 = p2.x - (p1.tier === p2.tier ? (p2.x > p1.x ? nodeW / 2 + 4 : -nodeW / 2 - 4) : 0);
    const my = (y1 + y2) / 2;
    const d = p1.tier === p2.tier
      ? `M ${x1} ${y1} Q ${(x1 + x2) / 2} ${y1 - 36} ${x2} ${y2}`
      : `M ${x1} ${y1} C ${x1} ${my}, ${x2} ${my}, ${x2} ${y2}`;

    // Soft glowing ribbon
    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', color).attr('stroke-width', 9).attr('opacity', 0.14);

    // Crisp directional flow line
    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', color).attr('stroke-width', 2.4)
      .attr('stroke-dasharray', dash)
      .attr('marker-end', marker)
      .style('cursor', 'pointer')
      .on('mouseenter', evt => {
        const label = MECH_META[type]?.label || 'سیر زمانی متوالی';
        const km = haversineKm(p1.v.latitude, p1.v.longitude, p2.v.latitude, p2.v.longitude);
        const gap = formatYearGap(p1.v.estimated_composition_year, p2.v.estimated_composition_year);
        showTip(evt, `<strong style="color:${color};">${label} ${conf ? '(' + conf + ')' : ''}</strong><br>${p1.v.culture_name} ← ${p2.v.culture_name}<br><span style="color:#94a3b8;">⏱ ${gap}${km != null ? ' · 📍 ' + km.toLocaleString('fa-IR') + ' کیلومتر' : ''}</span><br>${desc || ''}`);
      })
      .on('mouseleave', hideTip);
  };

  conns.forEach(c => {
    const pA = nodePos.get(c.source_variant_id);
    const pB = nodePos.get(c.target_variant_id);
    if (!pA || !pB) return;
    // Always flow from older -> newer visually
    const [src, dst] = (pA.v.estimated_composition_year ?? 0) <= (pB.v.estimated_composition_year ?? 0) ? [pA, pB] : [pB, pA];
    connectedPairs.add(`${src.v.variant_id}->${dst.v.variant_id}`);
    drawRibbon(src, dst, c.relationship_type, c.connection_description, c.confidence_level);
  });

  // 2) If any variant has no incoming connection from an earlier tier, connect it softly from the origin or previous tier
  sorted.forEach((v, idx) => {
    if (idx === 0) return;
    const hasIncoming = [...connectedPairs].some(k => k.endsWith(`->${v.variant_id}`));
    if (!hasIncoming) {
      const prev = sorted[idx - 1];
      const p1 = nodePos.get(prev.variant_id), p2 = nodePos.get(v.variant_id);
      if (p1 && p2) drawRibbon(p1, p2, 'sequence', 'تداوم تاریخی ثبت‌شده در خط زمان', '');
    }
  });

  // Draw Culture Nodes
  const updateDetailBox = (v) => {
    if (!detailBoxSelector) return;
    const box = document.querySelector(detailBoxSelector);
    if (!box) return;
    const incoming = conns.filter(c => {
      const s = DATA.myth.variants.find(x => x.variant_id === c.source_variant_id);
      const t = DATA.myth.variants.find(x => x.variant_id === c.target_variant_id);
      if (!s || !t) return false;
      const newer = (s.estimated_composition_year ?? 0) <= (t.estimated_composition_year ?? 0) ? t : s;
      return newer.variant_id === v.variant_id;
    });
    const outgoing = conns.filter(c => {
      const s = DATA.myth.variants.find(x => x.variant_id === c.source_variant_id);
      const t = DATA.myth.variants.find(x => x.variant_id === c.target_variant_id);
      if (!s || !t) return false;
      const older = (s.estimated_composition_year ?? 0) <= (t.estimated_composition_year ?? 0) ? s : t;
      return older.variant_id === v.variant_id;
    });

    const isOrigin = v.variant_id === origin.variant_id;
    box.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
          ${isOrigin ? `<span class="chip chip-iran">★ سرچشمه کهن‌ترین گواه</span>` : ''}
          <span class="chip ${v.is_iran ? 'chip-iran' : ''}">${v.culture_name}</span>
          ${v.place_name ? `<span class="chip">📍 ${v.place_name}</span>` : ''}
        </div>
        <span class="chip" style="font-weight:700;">⏱ ${v.estimated_composition_date || formatYearShort(v.estimated_composition_year)}</span>
      </div>
      <h3 style="margin:6px 0 4px; font-size:15.5px;">${v.translated_title}</h3>
      <p class="variant-text" style="margin:0 0 8px;">${v.documented_level_1}</p>
      <div class="grid-2 text-xs">
        <div class="subcard">
          <strong style="color:var(--diffusion);">⬅ از کدام اقوام قبلی گرفته یا هم‌ریشه است؟</strong>
          <div class="muted" style="margin-top:4px;">
            ${incoming.length ? incoming.map(c => {
              const otherId = c.source_variant_id === v.variant_id ? c.target_variant_id : c.source_variant_id;
              const ov = DATA.myth.variants.find(x => x.variant_id === otherId);
              return `• <strong>${ov?.culture_name || ''}</strong> (${formatYearShort(ov?.estimated_composition_year)}): ${c.connection_description}`;
            }).join('<br>') : (isOrigin ? 'این روایت کهن‌ترین گواه مکتوب موجود در این پرونده است.' : 'تداوم تاریخی یا همگرایی مستقل با روایت‌های پیشین.')}
          </div>
        </div>
        <div class="subcard">
          <strong style="color:var(--origin);">➡ به کدام اقوام بعدی منتقل شده است؟</strong>
          <div class="muted" style="margin-top:4px;">
            ${outgoing.length ? outgoing.map(c => {
              const otherId = c.source_variant_id === v.variant_id ? c.target_variant_id : c.source_variant_id;
              const ov = DATA.myth.variants.find(x => x.variant_id === otherId);
              return `• <strong>${ov?.culture_name || ''}</strong> (${formatYearShort(ov?.estimated_composition_year)}): ${c.connection_description}`;
            }).join('<br>') : 'از متأخرترین حلقه‌های ثبت‌شده این قصه در تاریخ است.'}
          </div>
        </div>
      </div>
    `;
  };

  sorted.forEach((v, idx) => {
    const pos = nodePos.get(v.variant_id);
    if (!pos) return;
    const isOrigin = idx === 0;
    const g = svg.append('g')
      .attr('transform', `translate(${pos.x - nodeW / 2}, ${pos.y - nodeH / 2})`)
      .style('cursor', 'pointer')
      .on('click', () => updateDetailBox(v))
      .on('mouseenter', evt => showTip(evt, `<strong>${v.culture_name}</strong> (${v.place_name || ''})<br>${v.translated_title}<br><span style="color:#f59e0b;">برای دیدن ورودی و خروجی کلیک کن</span>`))
      .on('mouseleave', hideTip);

    g.append('rect')
      .attr('width', nodeW).attr('height', nodeH).attr('rx', 12)
      .attr('fill', v.is_iran ? 'rgba(245, 158, 11, 0.16)' : (isOrigin ? 'rgba(45, 212, 191, 0.14)' : 'var(--surface-2)'))
      .attr('stroke', v.is_iran ? '#f59e0b' : (isOrigin ? '#2dd4bf' : 'var(--border)'))
      .attr('stroke-width', (v.is_iran || isOrigin) ? 2 : 1.2);

    // Step number badge
    g.append('circle').attr('cx', nodeW - 14).attr('cy', 14).attr('r', 9)
      .attr('fill', v.is_iran ? '#f59e0b' : '#2dd4bf');
    g.append('text').attr('x', nodeW - 14).attr('y', 17.5).attr('text-anchor', 'middle')
      .attr('fill', '#070d19').attr('font-size', 10).attr('font-weight', 900)
      .text((idx + 1).toLocaleString('fa-IR'));

    // Culture name
    g.append('text')
      .attr('x', nodeW - 28).attr('y', 18).attr('text-anchor', 'end')
      .attr('fill', v.is_iran ? '#fbbf24' : 'var(--text)')
      .attr('font-size', 11.5).attr('font-weight', 800)
      .text(v.culture_name.length > 22 ? v.culture_name.slice(0, 21) + '…' : v.culture_name);

    // Place + Date
    const subLine = `${formatYearShort(v.estimated_composition_year)}${v.place_name ? ' · ' + v.place_name.split('(')[0].trim() : ''}`;
    g.append('text')
      .attr('x', nodeW - 12).attr('y', 37).attr('text-anchor', 'end')
      .attr('fill', 'var(--muted)').attr('font-size', 10)
      .text(subLine.length > 29 ? subLine.slice(0, 28) + '…' : subLine);
  });

  // Top summary header inside SVG
  svg.append('text')
    .attr('x', plotMid).attr('y', 22).attr('text-anchor', 'middle')
    .attr('fill', 'var(--iran)').attr('font-size', 13).attr('font-weight', 800)
    .text(`آغاز از ${origin.culture_name} (${formatYearShort(origin.estimated_composition_year)} · ${origin.place_name || '—'}) ← گسترش در ${sorted.length.toLocaleString('fa-IR')} روایت`);

  // Initialize detail box with the oldest origin
  updateDetailBox(origin);
}

// =========================================================================
// 2. FULL-PAGE FUNNEL & MACRO CIVILIZATIONAL FLOW TOOL (#page-funnel)
// =========================================================================
function openFunnelForStory(sid) {
  funnelMode = 'story';
  funnelStoryId = sid;
  history.pushState(null, '', '#funnel');
  showPage('funnel');
  renderFunnelPage();
}

function setFunnelMode(mode) {
  funnelMode = mode;
  renderFunnelPage();
}

function renderFunnelPage() {
  const container = document.getElementById('page-funnel');
  if (!container || !DATA) return;

  const storiesSorted = [...DATA.myth.stories].sort((a, b) => {
    const ca = DATA.myth.variants.filter(v => v.story_id === a.story_id).length;
    const cb = DATA.myth.variants.filter(v => v.story_id === b.story_id).length;
    return cb - ca;
  });

  container.innerHTML = `
    <div class="section-card">
      <div class="section-title" style="margin-bottom:8px;">
        <div>
          <span style="font-size:18px;">🔻 ابزار جریان تاریخی و فانل انتقال قصه‌ها در میان اقوام</span>
          <div class="text-xs muted" style="font-weight:400; margin-top:4px;">
            ببین هر قصه دقیقاً از <strong>کدام قوم، کدام زمان و کدام مکان</strong> شروع شده، به چه سمتی جریان یافته و هر تمدن چه قصه‌هایی را از اقوام قبلی گرفته یا به اقوام بعدی داده است.
          </div>
        </div>
        <div style="display:flex; gap:6px; flex-wrap:wrap;">
          <button class="${funnelMode === 'story' ? 'active' : ''}" onclick="setFunnelMode('story')">🔻 فانل زمانی یک قصه</button>
          <button class="${funnelMode === 'macro' ? 'active' : ''}" onclick="setFunnelMode('macro')">🌐 شبکه کلان اقوام (کی از کی گرفت؟)</button>
        </div>
      </div>

      ${funnelMode === 'story' ? `
        <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin-bottom:14px;">
          <label class="text-xs muted" for="funnel-story-sel"><strong>انتخاب قصه:</strong></label>
          <select id="funnel-story-sel" style="min-width:300px; max-width:100%;">
            ${storiesSorted.map(s => {
              const m = STORY_META[s.story_id] || { title: s.canonical_title, icon: '📖' };
              const cnt = DATA.myth.variants.filter(v => v.story_id === s.story_id).length;
              return `<option value="${s.story_id}" ${s.story_id === funnelStoryId ? 'selected' : ''}>${m.icon || '📖'} ${m.title} (${cnt.toLocaleString('fa-IR')} روایت)</option>`;
            }).join('')}
          </select>
          <button onclick="openStory(funnelStoryId, true)">ورود به صفحه کامل این قصه ←</button>
        </div>

        <div class="text-xs muted" style="display:flex; gap:14px; flex-wrap:wrap; margin-bottom:10px;">
          <span><strong style="color:#f59e0b;">■</strong> ایران‌زمین</span>
          <span><strong style="color:#2dd4bf;">━━</strong> ریشه مشترک (ارثی)</span>
          <span><strong style="color:#f59e0b;">┅┅</strong> انتقال فرهنگی (گرفته از قوم قبلی)</span>
          <span><strong style="color:#818cf8;">···</strong> پیدایش مستقل</span>
          <span>(روی هر قوم کلیک کن تا ورودی و خروجی‌هایش را ببینی)</span>
        </div>

        <div class="map-stage" style="padding:8px;">
          <svg id="funnel-main-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="funnel-node-detail" class="subcard" style="margin-top:12px; border-color:var(--iran);"></div>
      ` : `
        <div class="text-xs muted" style="margin-bottom:12px;">
          در این نمودار کلان، تمام <strong>${DATA.myth.connections.length.toLocaleString('fa-IR')} پیوند علمی</strong> میان اقوام از کهن‌ترین تمدن‌ها (بالا) تا سنت‌های متأخرتر (پایین) تجمیع شده است. روی هر قوم کلیک کن تا دقیقاً ببینی <strong>چه قصه‌هایی از اقوام قبلی گرفته</strong> و <strong>چه قصه‌هایی به اقوام بعدی داده است</strong>!
        </div>
        <div class="map-stage" style="padding:8px;">
          <svg id="macro-funnel-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="macro-culture-detail" class="subcard" style="margin-top:12px; border-color:var(--iran);"></div>
      `}
    </div>
  `;

  if (funnelMode === 'story') {
    const sel = document.getElementById('funnel-story-sel');
    sel.addEventListener('change', () => {
      funnelStoryId = sel.value;
      const st = DATA.myth.stories.find(s => s.story_id === funnelStoryId);
      const vs = DATA.myth.variants.filter(v => v.story_id === funnelStoryId);
      const cs = DATA.myth.connections.filter(c => c.story_id === funnelStoryId);
      renderStoryFunnelSvg('#funnel-main-svg', st, vs, cs, '#funnel-node-detail');
    });
    const st = DATA.myth.stories.find(s => s.story_id === funnelStoryId) || storiesSorted[0];
    funnelStoryId = st.story_id;
    const vs = DATA.myth.variants.filter(v => v.story_id === funnelStoryId);
    const cs = DATA.myth.connections.filter(c => c.story_id === funnelStoryId);
    renderStoryFunnelSvg('#funnel-main-svg', st, vs, cs, '#funnel-node-detail');
  } else {
    renderMacroCivilizationalFlow();
  }
}

// =========================================================================
// 3. MACRO CIVILIZATIONAL FLOW (WHICH CULTURE INHERITED FROM WHICH?)
// =========================================================================
function renderMacroCivilizationalFlow() {
  const svgEl = document.getElementById('macro-funnel-svg');
  if (!svgEl || !DATA) return;
  const svg = d3.select(svgEl);
  svg.selectAll('*').remove();

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const sMap = new Map(DATA.myth.stories.map(s => [s.story_id, s]));

  // Aggregate directed edges: older culture -> newer culture across all connections
  const edgeMap = new Map();
  const cultureEarliest = new Map();
  const cultureStories = new Map();

  DATA.myth.variants.forEach(v => {
    const c = v.culture_name;
    const y = v.estimated_composition_year ?? 1000;
    if (!cultureEarliest.has(c) || y < cultureEarliest.get(c)) cultureEarliest.set(c, y);
    if (!cultureStories.has(c)) cultureStories.set(c, new Set());
    cultureStories.get(c).add(v.story_id);
  });

  const incomingByCulture = new Map();
  const outgoingByCulture = new Map();

  DATA.myth.connections.forEach(conn => {
    const v1 = vMap.get(conn.source_variant_id);
    const v2 = vMap.get(conn.target_variant_id);
    if (!v1 || !v2 || v1.culture_name === v2.culture_name) return;
    const y1 = v1.estimated_composition_year ?? 0;
    const y2 = v2.estimated_composition_year ?? 0;
    const [srcV, dstV] = y1 <= y2 ? [v1, v2] : [v2, v1];
    const key = `${srcV.culture_name}|||${dstV.culture_name}`;
    if (!edgeMap.has(key)) edgeMap.set(key, { src: srcV.culture_name, dst: dstV.culture_name, items: [] });
    edgeMap.get(key).items.push({ conn, srcV, dstV, story: sMap.get(conn.story_id) });

    if (!incomingByCulture.has(dstV.culture_name)) incomingByCulture.set(dstV.culture_name, []);
    incomingByCulture.get(dstV.culture_name).push({ from: srcV.culture_name, srcV, dstV, conn, story: sMap.get(conn.story_id) });

    if (!outgoingByCulture.has(srcV.culture_name)) outgoingByCulture.set(srcV.culture_name, []);
    outgoingByCulture.get(srcV.culture_name).push({ to: dstV.culture_name, srcV, dstV, conn, story: sMap.get(conn.story_id) });
  });

  // Select top connected cultures (sorted chronologically by earliest attestation)
  const activeCultures = [...new Set([...incomingByCulture.keys(), ...outgoingByCulture.keys()])]
    .sort((a, b) => (cultureEarliest.get(a) ?? 0) - (cultureEarliest.get(b) ?? 0));

  // Arrange into 4 chronological horizontal tiers (Funnel of Civilizations)
  const tiers = [
    { label: 'لایه ۱: کهن‌ترین سرچشمه‌ها (پیش از ۱۵۰۰ پ.م.)', items: [] },
    { label: 'لایه ۲: تمدن‌های عصر آهن و هندوایرانی (۱۵۰۰ تا ۵۰۰ پ.م.)', items: [] },
    { label: 'لایه ۳: عصر کلاسیک، ابراهیمی و آسیا (۵۰۰ پ.م. تا ۵۰۰ م.)', items: [] },
    { label: 'لایه ۴: سده‌های میانه و سنت‌های جهانی (پس از ۵۰۰ م.)', items: [] }
  ];
  activeCultures.forEach(c => {
    const y = cultureEarliest.get(c) ?? 1000;
    if (y < -1500) tiers[0].items.push(c);
    else if (y < -500) tiers[1].items.push(c);
    else if (y < 500) tiers[2].items.push(c);
    else tiers[3].items.push(c);
  });
  const nonEmptyTiers = tiers.filter(t => t.items.length > 0);

  const W = 940;
  const tierH = 118;
  const H = 40 + nonEmptyTiers.length * tierH + 24;
  svg.attr('viewBox', `0 0 ${W} ${H}`);

  const defs = svg.append('defs');
  defs.append('marker').attr('id', 'm-arr').attr('viewBox', '0 0 10 10')
    .attr('refX', 8).attr('refY', 5).attr('markerWidth', 5).attr('markerHeight', 5).attr('orient', 'auto')
    .append('path').attr('d', 'M 0 1 L 10 5 L 0 9 z').attr('fill', '#f59e0b');

  const posMap = new Map();
  nonEmptyTiers.forEach((t, ti) => {
    const cy = 48 + ti * tierH;
    svg.append('text').attr('x', W - 14).attr('y', cy - 28).attr('text-anchor', 'end')
      .attr('fill', 'var(--muted)').attr('font-size', 11).attr('font-weight', 700).text(t.label);
    svg.append('line').attr('x1', 16).attr('x2', W - 16).attr('y1', cy).attr('y2', cy)
      .attr('stroke', 'rgba(148,163,184,0.12)');

    const step = (W - 40) / (t.items.length + 1);
    t.items.forEach((c, idx) => {
      posMap.set(c, { x: 20 + step * (idx + 1), y: cy, tier: ti });
    });
  });

  // Draw aggregated Sankey/Funnel flow ribbons between cultures
  const allEdges = [...edgeMap.values()].sort((a, b) => a.items.length - b.items.length);
  allEdges.forEach(e => {
    const p1 = posMap.get(e.src), p2 = posMap.get(e.dst);
    if (!p1 || !p2) return;
    const isSelected = e.src === selectedMacroCulture || e.dst === selectedMacroCulture;
    const strokeW = Math.min(14, 1.5 + e.items.length * 1.35);
    const my = (p1.y + p2.y) / 2;
    const d = p1.tier === p2.tier
      ? `M ${p1.x} ${p1.y - 18} Q ${(p1.x + p2.x) / 2} ${p1.y - 52} ${p2.x} ${p2.y - 18}`
      : `M ${p1.x} ${p1.y + 18} C ${p1.x} ${my}, ${p2.x} ${my}, ${p2.x} ${p2.y - 20}`;

    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', isSelected ? '#f59e0b' : '#2dd4bf')
      .attr('stroke-width', strokeW)
      .attr('opacity', isSelected ? 0.65 : 0.16)
      .attr('marker-end', isSelected ? 'url(#m-arr)' : null)
      .style('cursor', 'pointer')
      .on('click', () => { selectedMacroCulture = e.dst; renderMacroCivilizationalFlow(); })
      .on('mouseenter', evt => showTip(evt, `<strong>${e.src} ➡ ${e.dst}</strong><br>${e.items.length.toLocaleString('fa-IR')} پیوند قصه ثبت‌شده`))
      .on('mouseleave', hideTip);
  });

  // Draw culture pills
  activeCultures.forEach(c => {
    const p = posMap.get(c);
    if (!p) return;
    const isIran = c.includes('ایران');
    const isSel = c === selectedMacroCulture;
    const inCnt = (incomingByCulture.get(c) || []).length;
    const outCnt = (outgoingByCulture.get(c) || []).length;
    const w = Math.min(144, Math.max(96, c.length * 6.5 + 24));

    const g = svg.append('g')
      .attr('transform', `translate(${p.x - w / 2}, ${p.y - 18})`)
      .style('cursor', 'pointer')
      .on('click', () => { selectedMacroCulture = c; renderMacroCivilizationalFlow(); });

    g.append('rect')
      .attr('width', w).attr('height', 36).attr('rx', 10)
      .attr('fill', isSel ? '#f59e0b' : (isIran ? 'rgba(245,158,11,0.2)' : 'var(--surface-2)'))
      .attr('stroke', isSel ? '#fff' : (isIran ? '#f59e0b' : 'var(--border)'))
      .attr('stroke-width', isSel ? 2.2 : 1.2);

    g.append('text')
      .attr('x', w / 2).attr('y', 15).attr('text-anchor', 'middle')
      .attr('fill', isSel ? '#070d19' : (isIran ? '#fbbf24' : 'var(--text)'))
      .attr('font-size', 10.5).attr('font-weight', 800)
      .text(c.length > 18 ? c.slice(0, 17) + '…' : c);

    g.append('text')
      .attr('x', w / 2).attr('y', 29).attr('text-anchor', 'middle')
      .attr('fill', isSel ? '#1e293b' : 'var(--muted)')
      .attr('font-size', 9.5)
      .text(`⬅${inCnt.toLocaleString('fa-IR')} · ➡${outCnt.toLocaleString('fa-IR')}`);
  });

  // Render detailed breakdown for selectedMacroCulture
  const detailBox = document.getElementById('macro-culture-detail');
  if (!detailBox) return;
  const inc = incomingByCulture.get(selectedMacroCulture) || [];
  const out = outgoingByCulture.get(selectedMacroCulture) || [];
  const earliest = formatYearShort(cultureEarliest.get(selectedMacroCulture));

  detailBox.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
      <strong style="font-size:16px; color:var(--iran);">🏛 ${selectedMacroCulture}</strong>
      <div style="display:flex; gap:6px; flex-wrap:wrap;">
        <span class="chip">کهن‌ترین گواه: ${earliest}</span>
        <span class="chip">⬅ ${inc.length.toLocaleString('fa-IR')} پیوند از اقوام قبلی</span>
        <span class="chip chip-iran">➡ ${out.length.toLocaleString('fa-IR')} پیوند به اقوام بعدی</span>
      </div>
    </div>
    <div class="grid-2 text-xs">
      <div class="subcard" style="max-height:320px; overflow-y:auto;">
        <strong style="color:var(--diffusion); font-size:13px;">⬅ قصه‌هایی که از اقوام قبلی گرفته (یا هم‌ریشه است):</strong>
        <div style="margin-top:8px; display:flex; flex-direction:column; gap:7px;">
          ${inc.length ? inc.map(x => {
            const m = STORY_META[x.story?.story_id] || { title: x.story?.canonical_title };
            return `<div style="padding:6px 8px; border-radius:8px; background:var(--surface); border:1px solid var(--border); cursor:pointer;" onclick="openFunnelForStory('${x.story?.story_id}')">
              <div><strong>${m.title}</strong> <span class="chip" style="font-size:10px;">از ${x.from} (${formatYearShort(x.srcV.estimated_composition_year)})</span></div>
              <div class="muted" style="margin-top:2px;">${x.conn.connection_description}</div>
            </div>`;
          }).join('') : '<div class="muted">در این پایگاه داده، این تمدن خود از سرچشمه‌های آغازین قصه‌هاست!</div>'}
        </div>
      </div>
      <div class="subcard" style="max-height:320px; overflow-y:auto;">
        <strong style="color:var(--origin); font-size:13px;">➡ قصه‌هایی که به اقوام بعدی منتقل کرده (یا هم‌ریشه داده):</strong>
        <div style="margin-top:8px; display:flex; flex-direction:column; gap:7px;">
          ${out.length ? out.map(x => {
            const m = STORY_META[x.story?.story_id] || { title: x.story?.canonical_title };
            return `<div style="padding:6px 8px; border-radius:8px; background:var(--surface); border:1px solid var(--border); cursor:pointer;" onclick="openFunnelForStory('${x.story?.story_id}')">
              <div><strong>${m.title}</strong> <span class="chip chip-iran" style="font-size:10px;">به ${x.to} (${formatYearShort(x.dstV.estimated_composition_year)})</span></div>
              <div class="muted" style="margin-top:2px;">${x.conn.connection_description}</div>
            </div>`;
          }).join('') : '<div class="muted">از جدیدترین حلقه‌های ثبت‌شده در این شبکه است.</div>'}
        </div>
      </div>
    </div>
  `;
}
