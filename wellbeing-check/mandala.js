/* Teamweather mandala generator. Pure function: options in, SVG string out.
   It accepts only completed steps (levels 0-3), a motif, a palette and a symmetry.
   It has no input for survey scores, response counts or group size, so a picture cannot reveal them. */
(function (root) {
  "use strict";

  const PALETTES = {
    sea:    { deep: "#0f4a52", main: "#1d6d74", mid: "#6fb3b2", light: "#e3f1ee", accent: "#e8a33d" },
    plum:   { deep: "#43264f", main: "#7a3f77", mid: "#c08bb4", light: "#f7eaf2", accent: "#f0b45a" },
    tile:   { deep: "#17366b", main: "#2b62ac", mid: "#8bb6e2", light: "#eaf2fb", accent: "#f2c14b" },
    saffron:{ deep: "#6a3412", main: "#bb6a1c", mid: "#ecb867", light: "#fdf3df", accent: "#24707a" }
  };

  /* Motifs are drawn in a box from -10 to 10, y pointing down. s = stroke colour, f = fill colour. */
  const MOTIFS = {
    code:  (s, f) => `<path d="M-4-6-9 0l5 6M4-6 9 0 4 6M1.8-7.5-1.8 7.5" fill="none" stroke="${s}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>`,
    care:  (s, f) => `<path d="M0 8C-11 1-9-7-4.6-7-2-7 0-5 0-3 0-5 2-7 4.6-7 9-7 11 1 0 8Z" fill="${f}" stroke="${s}" stroke-width="1.6"/>`,
    box:   (s, f) => `<path d="M0-9 8.5-4.5V4.5L0 9-8.5 4.5V-4.5Z" fill="${f}" stroke="${s}" stroke-width="1.6" stroke-linejoin="round"/><path d="M-8.5-4.5 0 0 8.5-4.5M0 0V9" fill="none" stroke="${s}" stroke-width="1.6"/>`,
    cup:   (s, f) => `<path d="M-7-3H5V2a6 6 0 0 1-12 0Z" fill="${f}" stroke="${s}" stroke-width="1.6"/><path d="M5-2h1.5a2.7 2.7 0 0 1 0 5.4H4.4M-3.5-9q2 2 0 4M1-9q2 2 0 4" fill="none" stroke="${s}" stroke-width="1.6" stroke-linecap="round"/>`,
    leaf:  (s, f) => `<path d="M0-9.5C8-4 7 5 0 9.5-7 5-8-4 0-9.5Z" fill="${f}" stroke="${s}" stroke-width="1.6"/><path d="M0-5V9M0 0l3.6-3M0 0l-3.6-3M0 4.4l3.4-3M0 4.4l-3.4-3" fill="none" stroke="${s}" stroke-width="1.2" stroke-linecap="round"/>`,
    book:  (s, f) => `<path d="M0-5C-3-8-7-7.5-9.5-6.5V6.5C-7 5.500-3 5 0 8 3 5 7 5.500 9.5 6.500V-6.500C7-7.500 3-8 0-5Z" fill="${f}" stroke="${s}" stroke-width="1.6" stroke-linejoin="round"/><path d="M0-5V8" stroke="${s}" stroke-width="1.6"/>`,
    sun:   (s, f) => `<circle r="4.300" fill="${f}" stroke="${s}" stroke-width="1.6"/><path d="M0-9.500v2.400M0 7.100v2.400M-9.500 0h2.400M7.100 0h2.400M-6.700-6.700l1.700 1.700M5 5l1.700 1.700M-6.700 6.700 -5 5M5-5l1.700-1.700" stroke="${s}" stroke-width="1.8" stroke-linecap="round"/>`,
    wave:  (s, f) => `<path d="M-9-3.500q3-5 6 0t6 0 6 0M-9 3.500q3-5 6 0t6 0 6 0" fill="none" stroke="${s}" stroke-width="2.200" stroke-linecap="round"/>`
  };

  const n1 = x => Math.round(x * 10) / 10;
  const around = (n, r, draw, off) => {
    let o = "";
    for (let i = 0; i < n; i++) o += `<g transform="rotate(${n1((i + (off || 0)) * 360 / n)}) translate(0 ${n1(-r)})">${draw(i)}</g>`;
    return o;
  };
  const petal = (w, h) => `M0 0C${n1(-w)} ${n1(-h * .3)} ${n1(-w * .7)} ${n1(-h * .72)} 0 ${n1(-h)}C${n1(w * .7)} ${n1(-h * .72)} ${n1(w)} ${n1(-h * .3)} 0 0Z`;
  const half = (r, n) => r * Math.sin(Math.PI / n);

  /* One ring type per step, so a step always looks the same wherever it is ticked. lv = 1..3 adds detail. */
  const RINGS = [
    function petals(r, w, n, p, m, lv) {
      const c = half(r + w * .5, n) * .98;
      return around(n, r, () => `<path d="${petal(c * 1.15, w * .96)}" fill="${p.mid}"/>`, .5)
        + around(n, r, () => `<path d="${petal(c * 1.15, w * .9)}" fill="${p.light}" stroke="${p.main}" stroke-width="2.500"/><path d="${petal(c * .55, w * .58)}" fill="${p.accent}"/>`);
    },
    function motifs(r, w, n, p, m, lv) {
      const c = Math.min(w * .038, half(r + w * .5, n) * .072);
      return around(n, r + w * .5, i => `<g transform="scale(${n1(c * 10) / 10})">${m[i % m.length](p.light, p.main)}</g>`)
        + around(n, r + w * .5, () => `<circle r="${n1(w * .06)}" fill="${p.accent}"/>`, .5);
    },
    function weave(r, w, n, p) {
      const R = r + w * .5, k = 180, pts = s => { let d = ""; for (let i = 0; i <= k; i++) { const a = i / k * 2 * Math.PI, q = R + s * w * .3 * Math.cos(a * n); d += (i ? "L" : "M") + n1(q * Math.sin(a)) + " " + n1(-q * Math.cos(a)); } return d + "Z"; };
      return `<path d="${pts(1)}" fill="none" stroke="${p.main}" stroke-width="${n1(w * .12)}"/><path d="${pts(-1)}" fill="none" stroke="${p.accent}" stroke-width="${n1(w * .075)}"/>`
        + around(n, R, () => `<circle r="${n1(w * .1)}" fill="${p.deep}"/>`) + around(n, R, () => `<circle r="${n1(w * .1)}" fill="${p.deep}"/>`, .5);
    },
    function facets(r, w, n, p, m, lv) {
      const c = half(r + w * .5, n) * .92, h = w * .43;
      let o = around(n, r + w * .5, () => `<path d="M0 ${n1(-h)}L${n1(c)} 0 0 ${n1(h)} ${n1(-c)} 0Z" fill="${p.mid}"/><path d="M0 ${n1(-h * .62)}L${n1(c * .62)} 0 0 ${n1(h * .62)} ${n1(-c * .62)} 0Z" fill="${p.light}"/>`);
      if (lv > 1) o += around(n, r + w * .5, () => `<path d="M0 ${n1(-h * .34)}L${n1(c * .34)} 0 0 ${n1(h * .34)} ${n1(-c * .34)} 0Z" fill="${p.accent}"/>`);
      if (lv > 2) o += around(n, r + w * .84, () => `<circle r="${n1(w * .07)}" fill="${p.accent}"/>`, .5) + around(n, r + w * .16, () => `<circle r="${n1(w * .06)}" fill="${p.light}"/>`, .5);
      return o;
    },
    function arches(r, w, n, p) {
      const c = half(r + w * .3, n) * .94;
      return around(n, r, () => `<path d="M${n1(-c)} 0V${n1(-w * .36)}Q${n1(-c)} ${n1(-w * .72)} 0 ${n1(-w * .94)}Q${n1(c)} ${n1(-w * .72)} ${n1(c)} ${n1(-w * .36)}V0Z" fill="${p.light}" stroke="${p.main}" stroke-width="2.500"/><circle cy="${n1(-w * .4)}" r="${n1(Math.min(c * .5, w * .2))}" fill="${p.mid}"/><circle cy="${n1(-w * .4)}" r="${n1(Math.min(c * .22, w * .09))}" fill="${p.deep}"/>`);
    },
    function crown(r, w, n, p) {
      const c = half(r + w * .4, n);
      return around(n, r, () => `<path d="${petal(c * .9, w * .8)}" fill="${p.main}"/>`, .5)
        + around(n, r, () => `<path d="${petal(c * 1.250, w)}" fill="${p.accent}"/><path d="${petal(c * .78, w * .72)}" fill="${p.deep}"/><circle cy="${n1(-w * .34)}" r="${n1(w * .07)}" fill="${p.light}"/>`);
    }
  ];

  function mandala(opt) {
    const p = PALETTES[opt.palette] || PALETTES.sea, sym = [8, 10, 12].includes(opt.sym) ? opt.sym : 8;
    const names = (Array.isArray(opt.motif) ? opt.motif : [opt.motif]).filter(k => MOTIFS[k]);
    const m = (names.length ? names : ["sun"]).map(k => MOTIFS[k]);
    const done = (opt.levels || []).slice(0, RINGS.length).map((v, i) => ({ i, lv: Math.max(0, Math.min(3, Math.floor(+v || 0))) })).filter(x => x.lv);
    const core = 92, w = 66, R = core + w * done.length, k = 484 / R;   // always fills the disc: fewer steps are bolder, never broken
    let o = "";
    for (let j = done.length - 1; j >= 0; j--) {
      const r = core + w * j, { i, lv } = done[j], n = sym * (r > 150 ? 2 : 1);
      const ground = [p.deep, p.main, p.light, p.deep, p.mid, p.light][i];
      o += `<circle r="${r + w}" fill="${ground}"/>` + RINGS[i](r, w, n, p, m, lv) + `<circle r="${r + w}" fill="none" stroke="${p.deep}" stroke-width="3"/>`;
    }
    o += `<circle r="${core}" fill="${p.light}" stroke="${p.deep}" stroke-width="3"/>`
      + around(sym, 30, () => `<path d="${petal(half(62, sym) * 1.200, 56)}" fill="${p.mid}"/>`, .5)
      + around(sym, 30, () => `<path d="${petal(half(62, sym) * 1.100, 50)}" fill="${p.main}"/>`)
      + `<circle r="37" fill="${p.deep}"/><g transform="scale(2.300)">${m[0](p.light, p.accent)}</g>`;
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-500 -500 1000 1000" width="1000" height="1000"><g transform="scale(${Math.round(k * 1000) / 1000})">${o}</g></svg>`;
  }

  root.TWMandala = { mandala, PALETTES, MOTIFS };
})(typeof window !== "undefined" ? window : globalThis);
