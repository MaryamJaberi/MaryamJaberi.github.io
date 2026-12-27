// =========================================================================
// ابزار جریان تاریخی و فانل انتقال قصه‌ها (v4.1 — Pixel-Perfect RTL SVG)
// =========================================================================

let funnelMode = 'story'; // 'story' | 'macro' | 'motif'
let funnelStoryId = 'MYTH-0002';
let selectedMacroCulture = 'ایران باستان';
let selectedMotifCode = 'M375';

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

function shortCultureName(name, maxLen = 19) {
  const clean = (name || '').split('(')[0].trim();
  return clean.length > maxLen ? clean.slice(0, maxLen - 1) + '…' : clean;
}

// =========================================================================
// 1. SINGLE-STORY FUNNEL & FLOW DIAGRAM
// =========================================================================
function renderStoryFunnelSvg(svgSelector, story, vars, conns, detailBoxSelector) {
  const svgEl = document.querySelector(svgSelector);
  if (!svgEl) return;
  const svg = d3.select(svgEl);
  svg.selectAll('*').remove();

  if (!vars || !vars.length) return;

  const sorted = [...vars].sort((a, b) => (a.estimated_composition_year ?? 9999) - (b.estimated_composition_year ?? 9999));
  const origin = sorted[0];

  // Group variants into chronological funnel tiers
  const bucketMap = new Map();
  sorted.forEach(v => {
    const bi = getEraBucketIndex(v.estimated_composition_year);
    if (!bucketMap.has(bi)) bucketMap.set(bi, []);
    bucketMap.get(bi).push(v);
  });
  const usedBuckets = [...bucketMap.keys()].sort((a, b) => a - b);

  let tiers = [];
  if (usedBuckets.length >= 2) {
    tiers = usedBuckets.map(bi => ({
      label: ERA_BUCKETS[bi].label,
      sub: ERA_BUCKETS[bi].sub,
      items: bucketMap.get(bi)
    }));
  } else {
    tiers = sorted.map((v, idx) => ({
      label: formatYearShort(v.estimated_composition_year),
      sub: idx === 0 ? 'سرچشمه نخستین' : `گام ${(idx + 1).toLocaleString('fa-IR')}`,
      items: [v]
    }));
  }

  // Split any tier with > 4 items into 2 sub-rows so cards NEVER collide
  const layoutRows = [];
  tiers.forEach((t, ti) => {
    if (t.items.length <= 4) {
      layoutRows.push({ label: t.label, sub: ti === 0 ? '★ کهن‌ترین گواه شناخته‌شده' : t.sub, isOriginTier: ti === 0, items: t.items });
    } else {
      const mid = Math.ceil(t.items.length / 2);
      layoutRows.push({ label: t.label, sub: ti === 0 ? '★ کهن‌ترین گواه شناخته‌شده' : t.sub, isOriginTier: ti === 0, items: t.items.slice(0, mid) });
      layoutRows.push({ label: '', sub: '', isOriginTier: false, items: t.items.slice(mid) });
    }
  });

  const W = 1040;
  const tierH = 114;
  const topPad = 54;
  const H = Math.max(300, topPad + layoutRows.length * tierH + 28);
  svg.attr('viewBox', `0 0 ${W} ${H}`).attr('direction', 'rtl');

  // Defs with markerUnits="userSpaceOnUse" so arrowheads stay crisp & never bloat!
  const defs = svg.append('defs');
  [
    ['f-arr-orig', '#2dd4bf'],
    ['f-arr-diff', '#f59e0b'],
    ['f-arr-ind', '#a78bfa'],
    ['f-arr-seq', '#94a3b8']
  ].forEach(([id, col]) => {
    defs.append('marker')
      .attr('id', id)
      .attr('viewBox', '0 0 10 10')
      .attr('refX', 8).attr('refY', 5)
      .attr('markerWidth', 9).attr('markerHeight', 9)
      .attr('markerUnits', 'userSpaceOnUse')
      .attr('orient', 'auto')
      .append('path').attr('d', 'M 0 1.2 L 9.5 5 L 0 8.8 z').attr('fill', col);
  });

  const grad = defs.append('linearGradient').attr('id', 'funnel-bg-grad').attr('x1', '0%').attr('y1', '0%').attr('x2', '0%').attr('y2', '100%');
  grad.append('stop').attr('offset', '0%').attr('stop-color', '#f59e0b').attr('stop-opacity', 0.13);
  grad.append('stop').attr('offset', '50%').attr('stop-color', '#2dd4bf').attr('stop-opacity', 0.06);
  grad.append('stop').attr('offset', '100%').attr('stop-color', '#a78bfa').attr('stop-opacity', 0.08);

  // Reserve right column [845..1026] for RTL Era Labels (anchored at x=1022 with text-anchor="start" in RTL -> grows leftward!)
  const plotLeft = 24;
  const plotRight = 830;
  const plotMid = (plotLeft + plotRight) / 2;
  const availW = plotRight - plotLeft;

  // Expanding funnel backdrop silhouette
  const funnelPoly = layoutRows.map((r, i) => {
    const y = topPad + i * tierH + 34;
    const halfSpan = Math.min(availW / 2 - 8, 170 + (i / Math.max(1, layoutRows.length - 1)) * (availW / 2 - 185));
    return { y, xL: plotMid - halfSpan, xR: plotMid + halfSpan };
  });
  if (funnelPoly.length >= 2) {
    const first = funnelPoly[0], last = funnelPoly[funnelPoly.length - 1];
    const polyPath = [
      `M ${first.xL} ${first.y - 30}`,
      `L ${first.xR} ${first.y - 30}`,
      ...funnelPoly.map(p => `L ${p.xR} ${p.y + 26}`),
      `L ${last.xL} ${last.y + 26}`,
      ...[...funnelPoly].reverse().map(p => `L ${p.xL} ${p.y - 30}`),
      'Z'
    ].join(' ');
    svg.append('path')
      .attr('d', polyPath)
      .attr('fill', 'url(#funnel-bg-grad)')
      .attr('stroke', 'rgba(245, 158, 11, 0.22)')
      .attr('stroke-dasharray', '4,4')
      .attr('stroke-width', 1.2);
  }

  // Compute guaranteed non-overlapping node positions
  const nodePos = new Map();
  const nodeH = 58;
  const gapX = 16;

  layoutRows.forEach((row, ri) => {
    const cy = topPad + ri * tierH + 34;

    svg.append('line')
      .attr('x1', plotLeft).attr('x2', W - 18)
      .attr('y1', cy).attr('y2', cy)
      .attr('stroke', 'rgba(148,163,184,0.12)').attr('stroke-width', 1);

    // RTL Era Label on the right column: direction="rtl" + text-anchor="start" places the right edge at x=W-18 and grows LEFTWARD!
    if (row.label) {
      svg.append('text')
        .attr('x', W - 18).attr('y', cy - 5)
        .attr('direction', 'rtl').attr('text-anchor', 'start')
        .attr('fill', row.isOriginTier ? '#f59e0b' : 'var(--text)')
        .attr('font-size', 12.5).attr('font-weight', 800)
        .text(row.label);
      svg.append('text')
        .attr('x', W - 18).attr('y', cy + 14)
        .attr('direction', 'rtl').attr('text-anchor', 'start')
        .attr('fill', 'var(--muted)')
        .attr('font-size', 10.5)
        .text(row.sub);
    }

    const n = row.items.length;
    const nodeW = Math.min(200, Math.floor((availW - (n - 1) * gapX) / n));
    const totalRowW = n * nodeW + (n - 1) * gapX;
    const startX = plotMid - totalRowW / 2;

    row.items.forEach((v, idx) => {
      const cx = startX + idx * (nodeW + gapX) + nodeW / 2;
      nodePos.set(v.variant_id, { x: cx, y: cy, w: nodeW, tier: ri, v });
    });
  });

  // Draw directional flow ribbons
  const connectedPairs = new Set();
  const drawRibbon = (p1, p2, type, desc, conf) => {
    const color = type === 'common_origin' ? '#2dd4bf' : type === 'diffusion' ? '#f59e0b' : type === 'independent' ? '#a78bfa' : '#94a3b8';
    const marker = type === 'common_origin' ? 'url(#f-arr-orig)' : type === 'diffusion' ? 'url(#f-arr-diff)' : type === 'independent' ? 'url(#f-arr-ind)' : 'url(#f-arr-seq)';
    const dash = type === 'diffusion' ? '7,4' : type === 'independent' ? '2,4' : 'none';

    const sameRow = p1.tier === p2.tier;
    const y1 = sameRow ? p1.y - nodeH / 2 : p1.y + nodeH / 2;
    const y2 = sameRow ? p2.y - nodeH / 2 - 3 : p2.y - nodeH / 2 - 4;
    const x1 = p1.x;
    const x2 = p2.x;
    const my = (y1 + y2) / 2;
    const d = sameRow
      ? `M ${x1} ${y1} Q ${(x1 + x2) / 2} ${y1 - 30} ${x2} ${y2}`
      : `M ${x1} ${y1} C ${x1} ${my}, ${x2} ${my}, ${x2} ${y2}`;

    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', color).attr('stroke-width', 8).attr('opacity', 0.13);

    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', color).attr('stroke-width', 2.2)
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
    const [src, dst] = (pA.v.estimated_composition_year ?? 0) <= (pB.v.estimated_composition_year ?? 0) ? [pA, pB] : [pB, pA];
    connectedPairs.add(`${src.v.variant_id}->${dst.v.variant_id}`);
    drawRibbon(src, dst, c.relationship_type, c.connection_description, c.confidence_level);
  });

  sorted.forEach((v, idx) => {
    if (idx === 0) return;
    const hasIncoming = [...connectedPairs].some(k => k.endsWith(`->${v.variant_id}`));
    if (!hasIncoming) {
      const prev = sorted[idx - 1];
      const p1 = nodePos.get(prev.variant_id), p2 = nodePos.get(v.variant_id);
      if (p1 && p2) drawRibbon(p1, p2, 'sequence', 'تداوم تاریخی ثبت‌شده در خط زمان', '');
    }
  });

  // Detail inspector below funnel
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
          ${isOrigin ? `<span class="chip chip-origin">★ سرچشمه کهن‌ترین گواه</span>` : ''}
          <span class="chip ${v.is_iran ? 'chip-iran' : ''}">${v.culture_name}</span>
          ${v.place_name ? `<span class="chip">📍 ${v.place_name}</span>` : ''}
        </div>
        <span class="chip" style="font-weight:700;">⏱ ${v.estimated_composition_date || formatYearShort(v.estimated_composition_year)}</span>
      </div>
      <h3 style="margin:8px 0 4px; font-size:15.5px;">${v.translated_title}</h3>
      <p class="variant-text" style="margin:0 0 10px;">${v.documented_level_1}</p>
      <div class="grid-2 text-xs">
        <div class="subcard">
          <strong style="color:var(--diffusion);">⬅ از کدام اقوام قبلی گرفته یا هم‌ریشه است؟</strong>
          <div class="muted" style="margin-top:4px; line-height:1.8;">
            ${incoming.length ? incoming.map(c => {
              const otherId = c.source_variant_id === v.variant_id ? c.target_variant_id : c.source_variant_id;
              const ov = DATA.myth.variants.find(x => x.variant_id === otherId);
              return `• <strong>${ov?.culture_name || ''}</strong> (${formatYearShort(ov?.estimated_composition_year)}): ${c.connection_description}`;
            }).join('<br>') : (isOrigin ? 'این روایت کهن‌ترین گواه مکتوب موجود در این پرونده است.' : 'تداوم تاریخی یا همگرایی مستقل با روایت‌های پیشین.')}
          </div>
        </div>
        <div class="subcard">
          <strong style="color:var(--origin);">➡ به کدام اقوام بعدی منتقل شده است؟</strong>
          <div class="muted" style="margin-top:4px; line-height:1.8;">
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

  // Draw Culture Nodes with PERFECT centered text inside each box (zero overflow!)
  sorted.forEach((v, idx) => {
    const pos = nodePos.get(v.variant_id);
    if (!pos) return;
    const isOrigin = idx === 0;
    const nw = pos.w;

    const g = svg.append('g')
      .attr('transform', `translate(${pos.x - nw / 2}, ${pos.y - nodeH / 2})`)
      .style('cursor', 'pointer')
      .on('click', () => updateDetailBox(v))
      .on('mouseenter', evt => showTip(evt, `<strong>${v.culture_name}</strong> (${v.place_name || ''})<br>${v.translated_title}<br><span style="color:#f59e0b;">برای دیدن ورودی و خروجی کلیک کن</span>`))
      .on('mouseleave', hideTip);

    g.append('rect')
      .attr('width', nw).attr('height', nodeH).attr('rx', 12)
      .attr('fill', v.is_iran ? 'rgba(245, 158, 11, 0.16)' : (isOrigin ? 'rgba(45, 212, 191, 0.14)' : 'var(--surface-2)'))
      .attr('stroke', v.is_iran ? '#f59e0b' : (isOrigin ? '#2dd4bf' : 'var(--border)'))
      .attr('stroke-width', (v.is_iran || isOrigin) ? 2 : 1.2);

    // Small step badge cleanly tucked in top-right inside card
    g.append('circle').attr('cx', nw - 13).attr('cy', 13).attr('r', 8.5)
      .attr('fill', v.is_iran ? '#f59e0b' : '#2dd4bf');
    g.append('text').attr('x', nw - 13).attr('y', 16.5).attr('text-anchor', 'middle')
      .attr('fill', '#060a13').attr('font-size', 9.5).attr('font-weight', 900)
      .text((idx + 1).toLocaleString('fa-IR'));

    // Centered Culture Name (100% inside rect in RTL & LTR!)
    g.append('text')
      .attr('x', (nw - 16) / 2).attr('y', 23)
      .attr('text-anchor', 'middle')
      .attr('fill', v.is_iran ? '#fbbf24' : 'var(--text)')
      .attr('font-size', 11.5).attr('font-weight', 800)
      .text(shortCultureName(v.culture_name, 19));

    // Centered Date + Place subtitle
    const placeShort = v.place_name ? v.place_name.split('(')[0].trim() : '';
    const subText = `${formatYearShort(v.estimated_composition_year)}${placeShort ? ' · ' + placeShort : ''}`;
    g.append('text')
      .attr('x', nw / 2).attr('y', 43)
      .attr('text-anchor', 'middle')
      .attr('fill', 'var(--muted)').attr('font-size', 10)
      .text(subText.length > 25 ? subText.slice(0, 24) + '…' : subText);
  });

  // Top centered summary title
  svg.append('text')
    .attr('x', plotMid).attr('y', 24)
    .attr('text-anchor', 'middle')
    .attr('fill', 'var(--iran)').attr('font-size', 13.5).attr('font-weight', 800)
    .text(`کهن‌ترین گواه شناخته‌شده: ${shortCultureName(origin.culture_name, 22)} (${formatYearShort(origin.estimated_composition_year)}) · ${sorted.length.toLocaleString('fa-IR')} روایت (کهن‌ترین گواه الزاماً خاستگاه قطعی نیست)`);

  updateDetailBox(origin);
}

// =========================================================================
// 2. FULL-PAGE FUNNEL & MACRO CIVILIZATIONAL FLOW TOOL (#page-funnel)
// =========================================================================
function openFunnelForStory(sid) {
  funnelMode = 'story';
  funnelStoryId = sid;
  if (typeof setPage === 'function') setPage('funnel', null, true);
  else { history.pushState(null, '', '#funnel'); if (typeof showPage === 'function') showPage('funnel'); renderFunnelPage(); }
}

function openMotifGraphView(mcode) {
  funnelMode = 'motif';
  if (mcode) selectedMotifCode = mcode;
  if (typeof setPage === 'function') setPage('funnel', null, true);
  else { history.pushState(null, '', '#funnel'); if (typeof showPage === 'function') showPage('funnel'); renderFunnelPage(); }
}

function setFunnelMode(mode) {
  funnelMode = mode;
  renderFunnelPage();
}

function renderFunnelPage() {
  const container = document.getElementById('funnel-lab-host') || document.getElementById('page-funnel');
  if (!container || !DATA) return;

  const storiesSorted = [...DATA.myth.stories].sort((a, b) => {
    const ca = DATA.myth.variants.filter(v => v.story_id === a.story_id).length;
    const cb = DATA.myth.variants.filter(v => v.story_id === b.story_id).length;
    return cb - ca;
  });

  container.innerHTML = `
    <div class="section-card">
      <div class="section-title" style="margin-bottom:10px;">
        <div>
          <span style="font-size:18px;">🔻 ابزار جریان تاریخی و فانل انتقال قصه‌ها در میان اقوام</span>
          <div class="text-xs muted" style="font-weight:400; margin-top:4px;">
            ببین هر قصه دقیقاً از <strong>کدام قوم، کدام زمان و کدام مکان</strong> شروع شده، به چه سمتی جریان یافته و هر تمدن چه قصه‌هایی را از اقوام قبلی گرفته یا به اقوام بعدی داده است.
          </div>
        </div>
        <div class="ma-tabs" role="tablist" style="margin-bottom:14px;">
          <button type="button" class="ma-tab" role="tab" aria-selected="${funnelMode === 'story'}" onclick="setFunnelMode('story')">قیف زمانی یک قصه</button>
          <button type="button" class="ma-tab" role="tab" aria-selected="${funnelMode === 'macro'}" onclick="setFunnelMode('macro')">شبکهٔ کلان اقوام</button>
          <button type="button" class="ma-tab" role="tab" aria-selected="${funnelMode === 'motif'}" onclick="setFunnelMode('motif')">گراف خودکار موتیف‌ها</button>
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
          <span><strong style="color:#a78bfa;">···</strong> پیدایش مستقل</span>
          <span>(روی هر قوم کلیک کن تا ورودی و خروجی‌هایش را ببینی)</span>
        </div>

        <div class="map-stage" style="padding:8px;">
          <svg id="funnel-main-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="funnel-node-detail" class="subcard" style="margin-top:12px; border-color:var(--border-strong);"></div>
      ` : funnelMode === 'macro' ? `
        <div class="text-xs muted" style="margin-bottom:12px;">
          در این نمودار کلان، تمام <strong>${DATA.myth.connections.length.toLocaleString('fa-IR')} پیوند علمی</strong> میان اقوام از کهن‌ترین تمدن‌ها (بالا) تا سنت‌های متأخرتر (پایین) تجمیع شده است. روی هر قوم کلیک کن تا دقیقاً ببینی <strong>چه قصه‌هایی از اقوام قبلی گرفته</strong> و <strong>چه قصه‌هایی به اقوام بعدی داده است</strong>!
        </div>
        <div class="map-stage" style="padding:8px;">
          <svg id="macro-funnel-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="macro-culture-detail" class="subcard" style="margin-top:12px; border-color:var(--border-strong);"></div>
      ` : `
        <div class="text-xs muted" style="margin-bottom:12px;">
          موتور <strong>اتصال خودکار موتیف (Motif-Graph)</strong> بر پایه نمایه تامپسون و کاتالوگ برزکین: روی هر موتیف کلیک کن تا تمام قصه‌هایی را که در سراسر جهان و ادیان دقیقاً همین بن‌مایه را دارند به‌طور خودکار متصل ببینی!
        </div>
        <div id="motif-pills-bar" style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:14px;"></div>
        <div class="map-stage" style="padding:8px;">
          <svg id="motif-graph-svg" style="width:100%; height:auto; display:block;"></svg>
        </div>
        <div id="motif-graph-detail" class="subcard" style="margin-top:12px; border-color:var(--border-strong);"></div>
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
  } else if (funnelMode === 'macro') {
    renderMacroCivilizationalFlow();
  } else {
    renderMotifGraphTab();
  }
}

// =========================================================================
// 4. INTERACTIVE MOTIF-GRAPH EXPLORER (AUTO-DISCOVERED CROSS-STORY BRIDGES)
// =========================================================================
function renderMotifGraphTab() {
  const mg = DATA?.myth?.motifGraph;
  if (!mg?.catalog?.length) return;

  const linksByMotif = new Map();
  mg.links.forEach(l => {
    if (!linksByMotif.has(l.motif_code)) linksByMotif.set(l.motif_code, []);
    linksByMotif.get(l.motif_code).push(l.story_id);
  });

  const pillsBar = document.getElementById('motif-pills-bar');
  pillsBar.innerHTML = mg.catalog.map(m => {
    const cnt = (linksByMotif.get(m.motif_code) || []).length;
    const isAct = m.motif_code === selectedMotifCode;
    return `<button class="cat-pill ${isAct ? 'active' : ''}" onclick="selectedMotifCode='${m.motif_code}'; renderMotifGraphTab();">
      <span>${m.motif_code}</span> · <span>${m.title_fa.slice(0, 26)}${m.title_fa.length > 26 ? '…' : ''}</span>
      <span style="opacity:0.75;">(${cnt.toLocaleString('fa-IR')})</span>
    </button>`;
  }).join('');

  const motif = mg.catalog.find(m => m.motif_code === selectedMotifCode) || mg.catalog[0];
  const sids = linksByMotif.get(motif.motif_code) || [];

  const svg = d3.select('#motif-graph-svg');
  svg.selectAll('*').remove();
  const W = 980, H = 370;
  svg.attr('viewBox', `0 0 ${W} ${H}`).attr('direction', 'rtl');

  const cx = W / 2, cy = H / 2;
  const rx = Math.min(340, 210 + sids.length * 22);
  const ry = 128;

  // Draw glowing spokes from center Motif to each connected story
  const nodes = sids.map((sid, i) => {
    const angle = (2 * Math.PI * i) / Math.max(1, sids.length) - Math.PI / 2;
    return { sid, x: cx + rx * Math.cos(angle), y: cy + ry * Math.sin(angle) };
  });

  nodes.forEach(n => {
    svg.append('line').attr('x1', cx).attr('y1', cy).attr('x2', n.x).attr('y2', n.y)
      .attr('stroke', '#2dd4bf').attr('stroke-width', 2.2).attr('stroke-dasharray', '6,4').attr('opacity', 0.75);
  });

  // Center Motif Hub
  const hubW = 240, hubH = 66;
  const hub = svg.append('g').attr('transform', `translate(${cx - hubW / 2}, ${cy - hubH / 2})`);
  hub.append('rect').attr('width', hubW).attr('height', hubH).attr('rx', 16)
    .attr('fill', 'rgba(245, 158, 11, 0.22)').attr('stroke', '#f59e0b').attr('stroke-width', 2.4);
  hub.append('text').attr('x', hubW / 2).attr('y', 24).attr('text-anchor', 'middle')
    .attr('fill', '#fbbf24').attr('font-size', 13).attr('font-weight', 900).text(`${motif.motif_code} · ${motif.system}`);
  hub.append('text').attr('x', hubW / 2).attr('y', 46).attr('text-anchor', 'middle')
    .attr('fill', 'var(--text)').attr('font-size', 11).attr('font-weight', 700)
    .text(motif.title_fa.length > 34 ? motif.title_fa.slice(0, 33) + '…' : motif.title_fa);

  // Story Satellite Nodes
  const nw = 196, nh = 48;
  nodes.forEach(n => {
    const m = STORY_META[n.sid] || { title: n.sid, icon: '📖' };
    const vars = DATA.myth.variants.filter(v => v.story_id === n.sid);
    const hasIran = vars.some(v => v.is_iran);
    const g = svg.append('g')
      .attr('transform', `translate(${n.x - nw / 2}, ${n.y - nh / 2})`)
      .style('cursor', 'pointer')
      .on('click', () => openStory(n.sid, true));
    g.append('rect').attr('width', nw).attr('height', nh).attr('rx', 12)
      .attr('fill', hasIran ? 'rgba(245, 158, 11, 0.14)' : 'var(--surface-2)')
      .attr('stroke', hasIran ? '#f59e0b' : '#2dd4bf').attr('stroke-width', 1.6);
    g.append('text').attr('x', nw / 2).attr('y', 21).attr('text-anchor', 'middle')
      .attr('fill', 'var(--text)').attr('font-size', 11).attr('font-weight', 800)
      .text(`${m.icon || '📖'} ${m.title.length > 22 ? m.title.slice(0, 21) + '…' : m.title}`);
    g.append('text').attr('x', nw / 2).attr('y', 38).attr('text-anchor', 'middle')
      .attr('fill', 'var(--muted)').attr('font-size', 9.5)
      .text(`${vars.length.toLocaleString('fa-IR')} روایت در تمدن‌ها · کلیک برای ورود ←`);
  });

  // Detail card below Motif Graph
  document.getElementById('motif-graph-detail').innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
      <strong style="color:var(--iran); font-size:15.5px;">🕸 ${motif.motif_code} — ${motif.title_fa}</strong>
      <div style="display:flex; gap:6px; flex-wrap:wrap;">
        <span class="chip">${motif.system}</span>
        ${motif.reference_url ? `<a class="chip chip-origin" href="${motif.reference_url}" target="_blank" rel="noopener" style="text-decoration:none;">مرجع برزکین / تامپسون ↗</a>` : ''}
      </div>
    </div>
    <p class="text-xs muted" style="margin:0 0 10px;">${motif.description_fa}</p>
    <div class="grid-3">
      ${sids.map(sid => {
        const st = DATA.myth.stories.find(s => s.story_id === sid);
        const m = STORY_META[sid] || { title: st?.canonical_title || sid, icon: '📖' };
        return `<div style="padding:10px 12px; border-radius:10px; background:var(--surface); border:1px solid var(--border); cursor:pointer;" onclick="openStory('${sid}', true)">
          <div style="font-weight:800; font-size:13px; margin-bottom:4px;">${m.icon || '📖'} ${m.title}</div>
          <div class="text-xs muted">${m.hook || ''}</div>
        </div>`;
      }).join('')}
    </div>
  `;
}

// =========================================================================
// 3. MACRO CIVILIZATIONAL FLOW (PIXEL-PERFECT RTL + NO OVERLAPS + CRISP ARROWS)
// =========================================================================
function renderMacroCivilizationalFlow() {
  const svgEl = document.getElementById('macro-funnel-svg');
  if (!svgEl || !DATA) return;
  const svg = d3.select(svgEl);
  svg.selectAll('*').remove();

  const vMap = new Map(DATA.myth.variants.map(v => [v.variant_id, v]));
  const sMap = new Map(DATA.myth.stories.map(s => [s.story_id, s]));

  const edgeMap = new Map();
  const cultureEarliest = new Map();
  const incomingByCulture = new Map();
  const outgoingByCulture = new Map();

  DATA.myth.variants.forEach(v => {
    const c = v.culture_name;
    const y = v.estimated_composition_year ?? 1000;
    if (!cultureEarliest.has(c) || y < cultureEarliest.get(c)) cultureEarliest.set(c, y);
  });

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

  const activeCultures = [...new Set([...incomingByCulture.keys(), ...outgoingByCulture.keys()])]
    .sort((a, b) => (cultureEarliest.get(a) ?? 0) - (cultureEarliest.get(b) ?? 0));

  const rawTiers = [
    { label: 'لایه ۱: کهن‌ترین سرچشمه‌ها (پیش از ۱۵۰۰ پ.م.)', items: [] },
    { label: 'لایه ۲: عصر آهن و هندوایرانی (۱۵۰۰ تا ۵۰۰ پ.م.)', items: [] },
    { label: 'لایه ۳: عصر کلاسیک، ابراهیمی و آسیا (۵۰۰ پ.م. تا ۵۰۰ م.)', items: [] },
    { label: 'لایه ۴: سده‌های میانه و سنت‌های جهانی (پس از ۵۰۰ م.)', items: [] }
  ];
  activeCultures.forEach(c => {
    const y = cultureEarliest.get(c) ?? 1000;
    if (y < -1500) rawTiers[0].items.push(c);
    else if (y < -500) rawTiers[1].items.push(c);
    else if (y < 500) rawTiers[2].items.push(c);
    else rawTiers[3].items.push(c);
  });

  // Wrap any tier with > 6 cultures into 2 clean rows so ZERO pills overlap!
  const rows = [];
  rawTiers.filter(t => t.items.length > 0).forEach(t => {
    if (t.items.length <= 6) {
      rows.push({ label: t.label, items: t.items });
    } else {
      const mid = Math.ceil(t.items.length / 2);
      rows.push({ label: t.label, items: t.items.slice(0, mid) });
      rows.push({ label: '', items: t.items.slice(mid) });
    }
  });

  const W = 1080;
  const rowH = 112;
  const H = 34 + rows.length * rowH + 22;
  svg.attr('viewBox', `0 0 ${W} ${H}`).attr('direction', 'rtl');

  const defs = svg.append('defs');
  defs.append('marker')
    .attr('id', 'm-arr')
    .attr('viewBox', '0 0 10 10')
    .attr('refX', 8).attr('refY', 5)
    .attr('markerWidth', 9).attr('markerHeight', 9)
    .attr('markerUnits', 'userSpaceOnUse')
    .attr('orient', 'auto')
    .append('path').attr('d', 'M 0 1.2 L 9.5 5 L 0 8.8 z').attr('fill', '#f59e0b');

  const posMap = new Map();
  const pillW = 148;
  const pillH = 40;
  const pillGap = 16;

  rows.forEach((r, ri) => {
    const cy = 54 + ri * rowH;

    // RTL Layer label anchored cleanly at right edge (direction="rtl" + text-anchor="start" grows LEFTWARD inside SVG!)
    if (r.label) {
      svg.append('text')
        .attr('x', W - 20).attr('y', cy - 30)
        .attr('direction', 'rtl').attr('text-anchor', 'start')
        .attr('fill', 'var(--muted)').attr('font-size', 11.5).attr('font-weight', 700)
        .text(r.label);
    }
    svg.append('line').attr('x1', 20).attr('x2', W - 20).attr('y1', cy).attr('y2', cy)
      .attr('stroke', 'rgba(148,163,184,0.11)');

    const n = r.items.length;
    const totalW = n * pillW + (n - 1) * pillGap;
    const startX = (W - totalW) / 2;
    r.items.forEach((c, idx) => {
      posMap.set(c, { x: startX + idx * (pillW + pillGap) + pillW / 2, y: cy, tier: ri });
    });
  });

  // Draw aggregated Sankey/Funnel flow ribbons (crisp userSpaceOnUse arrows!)
  const allEdges = [...edgeMap.values()].sort((a, b) => a.items.length - b.items.length);
  allEdges.forEach(e => {
    const p1 = posMap.get(e.src), p2 = posMap.get(e.dst);
    if (!p1 || !p2) return;
    const isSelected = e.src === selectedMacroCulture || e.dst === selectedMacroCulture;
    const strokeW = Math.min(8, 1.4 + e.items.length * 0.85);
    const my = (p1.y + p2.y) / 2;
    const d = p1.tier === p2.tier
      ? `M ${p1.x} ${p1.y - pillH / 2} Q ${(p1.x + p2.x) / 2} ${p1.y - 54} ${p2.x} ${p2.y - pillH / 2 - 2}`
      : `M ${p1.x} ${p1.y + pillH / 2} C ${p1.x} ${my}, ${p2.x} ${my}, ${p2.x} ${p2.y - pillH / 2 - 3}`;

    svg.append('path')
      .attr('d', d).attr('fill', 'none')
      .attr('stroke', isSelected ? '#f59e0b' : '#2dd4bf')
      .attr('stroke-width', strokeW)
      .attr('opacity', isSelected ? 0.65 : 0.14)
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

    const g = svg.append('g')
      .attr('transform', `translate(${p.x - pillW / 2}, ${p.y - pillH / 2})`)
      .style('cursor', 'pointer')
      .on('click', () => { selectedMacroCulture = c; renderMacroCivilizationalFlow(); })
      .on('mouseenter', evt => showTip(evt, `<strong>${c}</strong><br>⬅ ${inCnt.toLocaleString('fa-IR')} ورودی · ➡ ${outCnt.toLocaleString('fa-IR')} خروجی`))
      .on('mouseleave', hideTip);

    g.append('rect')
      .attr('width', pillW).attr('height', pillH).attr('rx', 11)
      .attr('fill', isSel ? '#f59e0b' : (isIran ? 'rgba(245,158,11,0.2)' : 'var(--surface-2)'))
      .attr('stroke', isSel ? '#fff' : (isIran ? '#f59e0b' : 'var(--border)'))
      .attr('stroke-width', isSel ? 2.2 : 1.2);

    g.append('text')
      .attr('x', pillW / 2).attr('y', 17).attr('text-anchor', 'middle')
      .attr('fill', isSel ? '#060a13' : (isIran ? '#fbbf24' : 'var(--text)'))
      .attr('font-size', 11).attr('font-weight', 800)
      .text(shortCultureName(c, 18));

    g.append('text')
      .attr('x', pillW / 2).attr('y', 32).attr('text-anchor', 'middle')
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
            return `<div style="padding:7px 9px; border-radius:8px; background:var(--surface); border:1px solid var(--border); cursor:pointer;" onclick="openFunnelForStory('${x.story?.story_id}')">
              <div><strong>${m.title}</strong> <span class="chip" style="font-size:10px;">از ${shortCultureName(x.from, 16)} (${formatYearShort(x.srcV.estimated_composition_year)})</span></div>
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
            return `<div style="padding:7px 9px; border-radius:8px; background:var(--surface); border:1px solid var(--border); cursor:pointer;" onclick="openFunnelForStory('${x.story?.story_id}')">
              <div><strong>${m.title}</strong> <span class="chip chip-iran" style="font-size:10px;">به ${shortCultureName(x.to, 16)} (${formatYearShort(x.dstV.estimated_composition_year)})</span></div>
              <div class="muted" style="margin-top:2px;">${x.conn.connection_description}</div>
            </div>`;
          }).join('') : '<div class="muted">از جدیدترین حلقه‌های ثبت‌شده در این شبکه است.</div>'}
        </div>
      </div>
    </div>
  `;
}
