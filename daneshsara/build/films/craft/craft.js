// رندر ویدیو از films.json + packages.json.  R(id, t) یک فریم را روی بوم می‌کشد؛ بی‌حالت است، پس هر لحظه را جدا می‌شود کشید.
const cv = document.getElementById("c"), X = cv.getContext("2d"), W = 1080, H = 1920;
const F = {}, P = {}, ART = {}, TEX = {}, NOTES = {};
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;
const rnd = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const layer = (w = W, h = H) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return [c, c.getContext("2d")]; };
const FONTS = { Marhey: ["marhey", 700], Gulzar: ["gulzar", 400], Lalezar: ["lalezar", 400], "El Messiri": ["el-messiri", 700], Mikhak: ["mikhak", 600], Estedad: ["estedad", 600], Vazirmatn: ["../../../core/fonts/vazirmatn", 600] };
// اندازه و فاصلهٔ سطر هر فونت تیتر (نستعلیق سطر بلندتری می‌خواهد)
const TITLE = { Marhey: [84, 1.42], Gulzar: [88, 1.95], Lalezar: [112, 1.22], "El Messiri": [92, 1.36] };
const SPEED = { clay: 10, felt: 12, risograph: 8, cyanotype: 30, lantern: 24 };     // تعداد حرکت در ثانیه؛ عدد کم = حس دست‌ساز
window.ready = (async () => {
  Object.assign(F, await (await fetch("films.json")).json()); Object.assign(P, await (await fetch("packages.json")).json()); delete F._;
  for (const [n, [f, w]] of Object.entries(FONTS)) for (const [s, r] of [["arabic", "U+0600-06FF,U+200C-200F,U+FB50-FEFF"], ["latin", "U+0000-00FF,U+2000-200B,U+2010-206F"]]) {
    const u = n === "Vazirmatn" ? `${f}-${s}-wght-normal.woff2` : `fonts/${f}-${s}.woff2`, face = new FontFace(n, `url(${u})`, { weight: n === "Marhey" || n === "Gulzar" || n === "Lalezar" ? "400" : "100 900", unicodeRange: r });
    document.fonts.add(await face.load());
  }
  for (const id in F) NOTES[id] = await (await fetch(`notes/${id}.json`)).json();      // هر نُتی که score.py نواخته
  for (const id in F) if (!F[id].seats) ART[id] = await Promise.all([1, ...(F[id].cuts || [0]).map((_, i) => i + 2)].map(async k => createImageBitmap(await (await fetch(`art/${id}-${k}.jpg`)).blob())));
  const [g, x] = layer(270, 480), d = x.createImageData(270, 480); for (let i = 0; i < d.data.length; i += 4) { const v = 255 * rnd(i * .37); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); TEX.grain = g;
})();
const cam = (K, t) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[Math.min(i + 1, K.length - 1)], k = b[0] > a[0] ? sm((t - a[0]) / (b[0] - a[0])) : 0; return [1, 2, 3].map(j => mix(a[j], b[j], k)); };
function place([cx, cy, z]) { const w = W / z, h = H / z; return [cl(cx - w / 2, 0, W - w), cl(cy - h / 2, 0, H - h), z]; }
function img(c, im, [x, y, z]) { const s = im.width / W; c.drawImage(im, x * s, y * s, W / z * s, H / z * s, 0, 0, W, H); }
// لبهٔ ناهموار از بالا تا y، برای پاره شدن کاغذ و بریدن نمد
function edge(c, y, amp, step, seed) { c.beginPath(); c.moveTo(-50, H + 50); c.lineTo(-50, y); for (let x = -50; x <= W + 50; x += step) c.lineTo(x, y + (rnd(x + seed) - .5) * amp + Math.sin(x / 170 + seed) * amp * .5); c.lineTo(W + 50, H + 50); c.closePath(); }
const wrap = (c, s, w) => { const o = [""]; for (const q of s.split(" ")) { const n = (o.at(-1) + " " + q).trim(); if (c.measureText(n).width > w && o.at(-1)) o.push(q); else o[o.length - 1] = n; } return o; };
const wrapEven = (c, s, w) => { const n = wrap(c, s, w).length; let q = w; while (n > 1 && q > w * .55 && wrap(c, s, q - 14).length === n) q -= 14; return wrap(c, s, q); };
// اگر جمله کمی از سطر بزرگ‌تر است فونت را کمی کوچک کن؛ وگرنه دو سطر هم‌اندازه بساز، نه یک کلمهٔ تنها در سطر دوم
function fit(c, s, w) { const m = c.measureText(s).width, z = parseFloat(c.font.match(/([\d.]+)px/)[1]); if (m <= w) return [s]; if (m <= w * 1.28) { c.font = c.font.replace(/[\d.]+px/, z * w / m + "px"); return [s]; } return wrap(c, s, Math.min(w, m / Math.ceil(m / w) * 1.12)); }
function lines(f) { return f.beats.map((b, i) => ({ t0: b[0], t1: (f.beats[i + 1] || [f.end])[0] - .15, big: b[1], sub: b[2] })); }

function text(f, p, t) {
  const b = lines(f).find(b => t >= b.t0 && t < b.t1 + .15); if (!b) return;
  const [T, B] = p.fonts, [size, lh] = TITLE[T], st = f.style, right = st === "risograph" || st === "cyanotype", x0 = right ? 960 : 540;
  const a = sm((t - b.t0) / .45) * (1 - sm((t - b.t1 + .1) / .25)), ink = p.colors[3];
  X.save(); X.direction = "rtl"; X.textAlign = right ? "right" : "center"; X.textBaseline = "alphabetic";
  const rows = []; X.font = `400 ${size}px "${T}"`; if (T === "El Messiri") X.font = `700 ${size}px "${T}"`;
  for (const l of fit(X, b.big, 850)) rows.push([l, X.font, size * lh]);
  if (b.sub) { X.font = `600 58px "${B}"`; for (const l of fit(X, b.sub, 850)) rows.push([l, X.font, 82]); }
  let y = 215 + (T === "Gulzar" ? 40 : 60);
  for (const [i, [l, font, adv]] of rows.entries()) {
    X.font = font; const k = cl(a * 1.6 - i * .3), dy = (1 - k) * 26;
    if (st === "risograph") { X.globalAlpha = k * .95; X.fillStyle = p.colors[1]; X.fillText(l, x0 - 6, y + dy + 6); }
    X.globalAlpha = k; X.fillStyle = ink;
    if (st === "felt") { X.shadowColor = "#0009"; X.shadowBlur = 7; X.shadowOffsetY = 5; }
    if (st === "cyanotype" && k < 1 && t < b.t0 + 1) { const w = X.measureText(l).width; X.save(); X.beginPath(); X.rect(x0 - w * k * 1.02 - 10, y - 160, w * 1.05 + 40, 260); X.clip(); X.globalAlpha = 1; X.fillText(l, x0, y); X.restore(); }
    else X.fillText(l, x0, y + dy);
    if (st === "felt" && i === 0) { const w = Math.min(X.measureText(l).width, 700); X.shadowBlur = 3; X.strokeStyle = p.colors[1]; X.lineWidth = 7; X.lineCap = "round"; X.setLineDash([26, 17]); X.beginPath(); const e = w * sm((t - b.t0) / 1.1); X.moveTo(x0 + w / 2, y + 74); X.lineTo(x0 + w / 2 - e, y + 74); X.stroke(); X.setLineDash([]); }
    y += (i === 0 && st === "felt" ? adv - 20 : i + 1 < rows.length && rows[i + 1][1] !== font ? adv * .5 + 62 : adv);
  }
  X.restore();
}
const veil = (p, h = 720, a = .9) => { const g = X.createLinearGradient(0, 0, 0, h); g.addColorStop(0, p.colors[0] + Math.round(a * 255).toString(16).padStart(2, "0")); g.addColorStop(.6, p.colors[0] + Math.round(a * 190).toString(16).padStart(2, "0")); g.addColorStop(1, p.colors[0] + "00"); X.fillStyle = g; X.fillRect(0, 0, W, h); };

// ——— پیوند صدا و تصویر ———
// on(id, t): نُت‌هایی که همین حالا شنیده می‌شوند، با سنّشان. زیر = بالاتر، کوچک‌تر؛ بلندتر = بزرگ‌تر؛ خاموش شدن صدا = محو شدن شکل
const on = (id, t, d = 2.4) => NOTES[id].filter(e => t >= e.t && t < e.t + d).map(e => ({ ...e, a: t - e.t }));
const hit = (a, r = 3) => Math.min(1, a / .04) * Math.exp(-a * r);
const spent = (f, t) => { const [a, z] = f.syn.drain, L = NOTES[Object.keys(F).find(i => F[i] === f)].filter(e => e.k === "n" && e.t >= a && e.t <= z); let s = 0; for (const e of L) s += sm((t - e.t) / .18); return s / L.length; };
function curve(q, u) { u = cl(u) * (q.length - 1); const n = Math.min(Math.floor(u), q.length - 2), v = u - n, g = j => q[cl(j, 0, q.length - 1)]; return [0, 1].map(c => { const [A, B, D, E] = [g(n - 1), g(n), g(n + 1), g(n + 2)].map(e => e[c]); return .5 * (2 * B + (D - A) * v + (2 * A - 5 * B + 4 * D - E) * v * v + (3 * B - A - 3 * D + E) * v ** 3); }); }
function ball(x, y, r, col) { X.save(); X.shadowColor = "#0008"; X.shadowBlur = r * .7; X.shadowOffsetY = r * .35; X.fillStyle = col; X.beginPath(); X.arc(x, y, r, 0, 7); X.fill(); X.restore(); const g = X.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); g.addColorStop(0, "#fff8"); g.addColorStop(.45, "#fff0"); g.addColorStop(1, "#0003"); X.fillStyle = g; X.beginPath(); X.arc(x, y, r, 0, 7); X.fill(); }
function dots(x, y, R, col, a) { X.save(); X.globalCompositeOperation = "multiply"; X.globalAlpha = a; X.fillStyle = col; const s = 15; for (let j = -Math.ceil(R / s); j <= R / s; j++) for (let i = -Math.ceil(R / s); i <= R / s; i++) { const dx = (i + (j & 1) / 2) * s, dy = j * s * .87, d = Math.hypot(dx, dy) / R; if (d < 1) { X.beginPath(); X.arc(x + dx, y + dy, s * .62 * Math.sqrt(1 - d * d), 0, 7); X.fill(); } } X.restore(); }
function ring(x, y, r, col, a, w = 5) { X.save(); X.globalAlpha = a; X.strokeStyle = col; X.lineWidth = w; X.beginPath(); X.arc(x, y, r, 0, 7); X.stroke(); X.restore(); }
function thread(x, y, ang, len, col, a) { X.save(); X.translate(x, y); X.rotate(ang); X.globalAlpha = a; X.lineCap = "round"; X.shadowColor = "#000a"; X.shadowBlur = 7; X.shadowOffsetY = 4; X.strokeStyle = col; X.lineWidth = 11; X.beginPath(); X.moveTo(-len / 2, 0); X.lineTo(len / 2, 0); X.stroke(); X.shadowColor = "transparent"; X.strokeStyle = "#fff5"; X.lineWidth = 3; X.beginPath(); X.moveTo(-len / 2, -2); X.lineTo(len / 2, -2); X.stroke(); X.restore(); }
// امضای کارت پایانی: موسیقی هر سبک با جنس خودش زیر تعریف می‌رقصد
function signature(f, id, p, t, y) {
  for (const e of on(id, t, 1.6)) { if (e.k !== "n") continue; const x = 540 + cl((e.p - .5) * 2.2, -1, 1) * 330, h = hit(e.a, 2.6);
    if (f.style === "clay") { const b = Math.abs(Math.cos(Math.min(e.a, 1.2) * 6.5)) * Math.exp(-e.a * 2.4); X.globalAlpha = 1 - sm((e.a - .9) / .5); ball(x, y - 70 * (e.a < .02 ? 1 : b), 20 - 8 * e.p, p.colors[2]); X.globalAlpha = 1; }
    if (f.style === "felt") thread(x, y, -1.1, 46 * Math.min(1, e.a / .08), p.colors[1], h ** .5 * (1 - sm((e.a - 1) / .5)));
    if (f.style === "risograph") dots(x, y, 34 + 34 * h, p.colors[e.t > f.swap ? 1 : 2], .9 * h ** .5);
    if (f.style === "geo" && e.a < 1) guest(e.s, x, y - 50 * Math.sin(Math.PI * cl(e.a / .5)), .42, p, 0, 0, 1, t);
    if (f.style === "lantern") spark(x, y - 60 * e.a - 30 * e.p, 16 + 8 * (1 - e.p), p.colors[3], h ** .6);
    if (f.style === "cyanotype") { ring(x, y, 10 + 55 * (1 - Math.exp(-e.a * 2)), p.colors[3], h ** .6); ring(x, y, 5, p.colors[2], h ** .5, 8); } }
}

// چیزهای ویژهٔ هر سبک، در مختصات تصویر
const EXTRA = {
  clay(f, p, t, C, N) {                                  // نوار نیرو: هرچه بیشتر مقاومت می‌کند زودتر خالی می‌شود
    const after = t > f.swap, v = after ? mix(1, .86, cl((t - f.swap) / 14)) : 1 - .93 * spent(f, t), a = sm((t - 3.4) / .6) * (1 - sm((t - f.end + .4) / .4)); if (!a) return;
    const x = 190, y = 560, w = 700, h = 86, r = 43; X.save(); X.globalAlpha = a; X.shadowColor = "#0007"; X.shadowBlur = 22; X.shadowOffsetY = 12;
    X.fillStyle = p.colors[3]; X.beginPath(); X.roundRect(x, y, w, h, r); X.fill(); X.shadowColor = "transparent";
    const q = Math.max((w - 24) * v, 62), col = after ? p.colors[0] : p.colors[2]; X.beginPath(); X.roundRect(x + 12, y + 12, q, h - 24, 31); X.fillStyle = col; X.fill(); X.clip();
    X.fillStyle = "#fff5"; X.fillRect(x + 30, y + 18, q - 40, 9); X.fillStyle = "#0002"; for (let i = 0; i < 14; i++) { X.beginPath(); X.ellipse(x + 30 + rnd(i) * 650, y + 24 + rnd(i + 9) * 40, 16, 5, rnd(i + 4) * 3, 0, 7); X.fill(); }
    X.restore(); if (t > f.end) return;
    const [cx, cy, z] = C, jx = (f.syn.jar[0] - cx) * z, jy = (f.syn.jar[1] - cy) * z;
    for (const e of N) { if (e.k !== "n" || (!after && (e.t < f.syn.drain[0] || e.a > .62)) || (after && (e.t < f.swap || e.a > 1.3))) continue; const r = 50 - 32 * e.p;
      if (!after) { const u = Math.floor(e.a / .62 * 9) / 9, sx = x + 12 + q; ball(mix(sx, jx, u), mix(y, jy, u) - Math.sin(u * Math.PI) * 170, r * (1 - .45 * u), p.colors[2]); }      // هر نُت، یک تکه نیرو که سمت شیرینی می‌پرد
      else { const b = Math.abs(Math.cos(e.a * 7)) * Math.exp(-e.a * 2.6), ex = x + 60 + cl((e.p - .2) / .45) * (w - 120); X.save(); X.globalAlpha = 1 - sm((e.a - .8) / .5); ball(ex, y - r * .8 - 120 * b * e.v * Math.min(1, e.a / .03), r, p.colors[0]); X.restore(); } }       // حالا همان نیرو سبک روی نوار می‌پرد
  },
  felt(f, p, t, C, N) {                                  // حلقهٔ نخ دور میانهٔ شل
    { const [x, y, z] = C;                             // هر نُت یک کوک است: مرتب در دو سر، کج و خارج از کوک در میانه
      for (const e of N) { if (e.k !== "stitch" && e.k !== "flag") continue; if ((e.path === 1) !== (t > f.swap + .5)) continue;
        const q = f.syn.paths[e.path], a = curve(q, e.u - .012), b = curve(q, e.u + .012), c = curve(q, e.u), ang = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2 + e.loose * .9, pop = 1 + .5 * Math.exp(-e.a * 9) * Math.cos(e.a * 26), o = 1 - sm((e.a - 1.5) / .9);
        thread((c[0] + e.loose * 26 - x) * z, (c[1] + Math.abs(e.loose) * 50 * e.a * e.a - y) * z, ang + e.loose * e.a * .7, 58 * z * pop * Math.min(1, e.a / .05), p.colors[e.loose ? 2 : 3], o);
        if (e.k === "flag") for (let i = 0; i < 8; i++) { const r = 40 + 75 * (1 - Math.exp(-e.a * 6)), w = i * Math.PI / 4; thread((c[0] - x) * z + Math.cos(w) * r * z, (c[1] - y) * z + Math.sin(w) * r * z, w, 26 * z, p.colors[1], hit(e.a, 2.2)); } } }
    const k = sm((t - 10.6) / 1.6) * (1 - sm((t - 19.6) / .7)); if (!k) return; const [x, y, z] = C;
    X.save(); X.translate((462 - x) * z, (985 - y) * z); X.scale(z, z); X.strokeStyle = p.colors[2]; X.lineWidth = 6; X.lineCap = "round"; X.shadowColor = "#000a"; X.shadowBlur = 6; X.shadowOffsetY = 4; X.setLineDash([20, 13]); X.beginPath(); X.ellipse(0, 0, 205, 275, .12, -1.6, -1.6 + 6.283 * k); X.stroke(); X.restore();
  },
  risograph(f, p, t, C, N) {
    { const [x, y, z] = C, B = t > f.swap + .5, [px, py, pw, ph] = f.syn.page[+B], [gx, gy] = f.syn.plant[+B];
      for (const e of N) { if ((e.t > f.swap) !== B && e.k !== "fx") continue; const h = hit(e.a, 1.7);
        if (e.k === "n") dots((px + (e.i / 1.5 - 1) * pw - x) * z, (py + (1 - e.i / 1.5) * ph * .8 + (B ? 0 : 46 * e.a) - y) * z, (92 - 14 * e.i) * z * (.55 + .45 * Math.min(1, e.a / .08)), p.colors[B ? 2 : 1], .95 * h);       // آکورد روی کاغذ چاپ می‌شود: بم پایین و بزرگ، زیر بالا و کوچک
        if (e.k === "sprout") for (const i of [0, 1]) ring((gx - x) * z, (gy - y) * z, (30 + 150 * (1 - Math.exp(-e.a * 2.2)) - i * 26) * z, p.colors[2], h, 13);
        if (e.k === "pulse" && e.a < .5) ring((gx - x) * z, (gy - y) * z, (95 + 60 * e.a) * z, p.colors[2], e.v * (1 - e.a * 2) * .9, 9);
        if (e.k === "fx" && e.a < .6) { X.save(); X.globalCompositeOperation = "multiply"; X.globalAlpha = .4 * e.v * (1 - e.a / .6); X.drawImage(cv, 16 * Math.sin(e.a * 40), 10); X.restore(); } } }       // خش کاغذ، رنگ‌ها را از هم جابه‌جا می‌کند                             // هاله‌ای دور جوانه وقتی تصویر به آن می‌رسد
    const k = sm((t - 11) / 1) * (1 - sm((t - 13.9) / .4)); if (!k) return; const [x, y, z] = C;
    X.save(); X.globalAlpha = k * .5; X.globalCompositeOperation = "multiply"; X.fillStyle = p.colors[2]; const cx = (776 - x) * z, cy = (1556 - y) * z; for (let i = 0; i < 26; i++) for (let j = 0; j < 26; j++) { const dx = (i - 12.5) * 22 + (j % 2) * 11, dy = (j - 12.5) * 19, d = Math.hypot(dx, dy) / 260; if (d < 1 && d > .38) { X.beginPath(); X.arc(cx + dx, cy + dy, 8.5 * (1 - d) * k + 1, 0, 7); X.fill(); } } X.restore();
  },
  cyanotype(f, p, t, C, N) {
    { const [x, y, z] = C; X.save();
      for (const e of N) { const h = hit(e.a, 1.1);
        if (e.k === "n") { const [a, b] = f.syn.panes[e.i], cx = (a - x) * z, cy = (b - y) * z, g = X.createRadialGradient(cx, cy, 0, cx, cy, 60 * z); g.addColorStop(0, p.colors[3] + "e0"); g.addColorStop(.35, p.colors[3] + "70"); g.addColorStop(1, p.colors[3] + "00"); X.globalAlpha = Math.min(1, h * 1.5); X.fillStyle = g; X.fillRect(cx - 80 * z, cy - 80 * z, 160 * z, 160 * z); }       // چهار نُت، چهار شیشهٔ پنجره
        if (e.k === "voice") for (const i of [0, .22]) if (e.a > i) ring((e.at[0] - x) * z, (e.at[1] - y) * z, (16 + (70 + 190 * e.v) * (1 - Math.exp(-(e.a - i) * 1.8))) * z, p.colors[e.hot ? 2 : 3], Math.min(1, hit(e.a - i, 1.7) * (.5 + 1.2 * e.v)), 8); } X.restore(); }      // هرچه نزدیک‌تر، بلندتر و موج بزرگ‌تر                            // راه‌ها با مداد کشیده می‌شوند
    const [x, y, z] = C;
    for (const [a, b, pts, hot] of f.lines) { const k = sm((t - a) / 1.5), o = 1 - sm((t - b + .3) / .4); if (k <= 0 || o <= 0) continue;
      const q = []; for (let i = 0; i <= 60; i++) { const u = i / 60 * (pts.length - 1), n = Math.min(Math.floor(u), pts.length - 2), v = u - n, g = j => pts[cl(j, 0, pts.length - 1)], cr = c => { const [A, B, D, E] = [g(n - 1), g(n), g(n + 1), g(n + 2)].map(e => e[c]); return .5 * (2 * B + (D - A) * v + (2 * A - 5 * B + 4 * D - E) * v * v + (3 * B - A - 3 * D + E) * v * v * v); }; q.push([(cr(0) - x) * z, (cr(1) - y) * z]); }
      X.save(); X.globalAlpha = o; X.strokeStyle = X.fillStyle = hot ? p.colors[2] : p.colors[3]; X.lineWidth = hot ? 9 : 6; X.lineCap = "round"; X.setLineDash([22, 18]); X.beginPath(); const m = Math.max(1, Math.round(k * 60)); q.slice(0, m + 1).forEach((e, i) => i ? X.lineTo(...e) : X.moveTo(...e)); X.stroke(); X.setLineDash([]);
      if (k >= 1) { const e = q[60]; X.lineWidth = 6; X.beginPath(); X.arc(e[0], e[1], 26 + 5 * Math.sin(t * 4), 0, 7); X.stroke(); } X.beginPath(); X.arc(q[0][0], q[0][1], 11, 0, 7); X.fill(); X.restore(); }
  }
};
// سایه‌بازی: چند صحنه، هر کدام با منبع نور خودش. نور و صدا با هم باز و بسته می‌شوند (syn.open)
const open = (f, t) => { const K = f.syn.open; let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; return mix(K[i][1], K[i + 1][1], sm((t - K[i][0]) / (K[i + 1][0] - K[i][0]))); };
function spark(x, y, r, col, a) { if (a <= 0) return; X.save(); X.globalCompositeOperation = "lighter"; const g = X.createRadialGradient(x, y, 0, x, y, r * 3.2); g.addColorStop(0, col); g.addColorStop(.3, col + "88"); g.addColorStop(1, col + "00"); X.globalAlpha = a; X.fillStyle = g; X.fillRect(x - r * 3.2, y - r * 3.2, r * 6.4, r * 6.4); X.restore(); }
function lantern(f, id, p, t) {
  const n = f.cuts.filter(c => t >= c).length, a = n ? f.cuts[n - 1] : -9, z = f.cuts[n] ?? 1e9, C = place(cam(f.cam, Math.min(t, z - .1))), [cx, cy, s] = C, to = ([x, y]) => [(x - cx) * s, (y - cy) * s], k = open(f, t), N = on(id, t, 2).filter(e => e.k === "n" && e.t >= a);
  img(X, ART[id][n], C);
  let glow = .1 * rnd(Math.floor(t * 9)); for (const e of N) glow += .34 * e.v * hit(e.a, 3.2);      // هر نُت شعله را بلند می‌کند
  const [lx, ly] = to(f.syn.source[n]), R0 = (n === 4 && k < .5 ? 420 : 760) * s ** .5, g = X.createRadialGradient(lx, ly, 0, lx, ly, R0); g.addColorStop(0, p.colors[3]); g.addColorStop(1, p.colors[3] + "00"); X.save(); X.globalCompositeOperation = "soft-light"; X.globalAlpha = Math.min(.75, glow); X.fillStyle = g; X.fillRect(0, 0, W, H); X.restore();
  if (k < .98) { const [vx, vy] = to(n === 4 ? [232, 1270] : [540, 1080]), v = X.createRadialGradient(vx, vy, 430, vx, vy, 1180); v.addColorStop(0, p.colors[0] + "00"); v.addColorStop(1, p.colors[0] + Math.round(230 * (1 - k)).toString(16).padStart(2, "0")); X.fillStyle = v; X.fillRect(0, 0, W, H); }      // تا وقتی فقط سایه می‌بینیم، دورِ تصویر تاریک و صدا خفه است
  for (const e of N) { const r = 26 - 14 * e.p, h = hit(e.a, 1.1);
    if (n === 1) { const u = cl(e.a / 1.25), [A, B, D] = f.syn.beam, q = u < .5 ? [mix(A[0], B[0], u * 2), mix(A[1], B[1], u * 2)] : [mix(B[0], D[0], u * 2 - 1), mix(B[1], D[1], u * 2 - 1)]; if (u < 1) spark(...to(q), r * s, p.colors[u < .5 ? 3 : 1], .95); else { const [x, y] = to(D), w = (e.a - 1.25) / .75; ring(x, y, (90 + 90 * w) * s, p.colors[3], .7 * (1 - w), 6); } }      // نُت از آتش می‌آید، به اسب چوبی می‌خورد و سایه می‌شود
    else if (n === 2 || n === 4 && k > .5) spark(540 + (rnd(e.t * 7) - .5) * 900, mix(1640, 760, e.p) - 170 * e.a, r, p.colors[rnd(e.t) > .5 ? 3 : 2], h);      // بیرون غار صداها آزاد در هوا پخش می‌شوند
    else { const [x, y] = to(f.syn.source[n]); if (n === 3) spark(x + 40 * Math.sin(e.t * 9 + e.a * 3), y - (120 + 260 * e.p) * e.a, r * .7, p.colors[3], h); } }
  const d = t - a, q = n === 2 ? 1 - sm(d / 1.3) : Math.max(n ? 1 - sm(d / .45) : 1 - sm(t / .9), sm((t - z + .3) / .3) * (z < f.end ? 1 : 0)); if (q > 0) { X.globalAlpha = q; X.fillStyle = p.colors[n === 2 && d < 1.3 ? 3 : 0]; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }      // بیرون آمدن از غار: نور چشم را می‌زند
  X.save(); X.globalAlpha = .07; X.globalCompositeOperation = "overlay"; X.drawImage(TEX.grain, 0, 0, W, H); X.restore();
}
// سالن ناهار: مدل شلینگ با گردها و چهارگوش‌ها. هر نُت را یکی از خودشان می‌زند و همان لحظه می‌پرد
const CELL = 138, seat = i => [57 + (i % 7 + .5) * CELL, 610 + (Math.floor(i / 7) + .5) * CELL];
const near = i => { const o = []; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) { const x = i % 7 + a, y = Math.floor(i / 7) + b; if ((a || b) && x >= 0 && x < 7 && y >= 0 && y < 8) o.push(y * 7 + x); } return o; };
function guest(k, x, y, s, p, sad, hop, seed, t, tilt = 0) {
  X.save(); X.translate(x, y); X.fillStyle = p.colors[3] + "38"; X.beginPath(); X.ellipse(0, 52 * s, 44 * s * (1 - hop * .35), 11 * s, 0, 0, 7); X.fill(); X.translate(0, -46 * hop * s); X.rotate((rnd(seed) - .5) * .12 + tilt); X.scale(s * (1 - .06 * hop), s * (1 + .1 * hop));
  X.fillStyle = p.colors[k === "O" ? 1 : 2]; X.beginPath(); k === "O" ? X.arc(0, 0, 50, 0, 7) : X.roundRect(-47, -47, 94, 94, 12); X.fill(); X.strokeStyle = X.fillStyle = k === "O" ? p.colors[0] : p.colors[3]; X.lineWidth = 6; X.lineCap = "round";
  const b = (t * .31 + rnd(seed + 5)) % 1 < .03; for (const e of [-17, 17]) { X.beginPath(); b ? (X.moveTo(e - 6, -8), X.lineTo(e + 6, -8), X.stroke()) : (X.arc(e, -8, 6.5, 0, 7), X.fill()); }
  const m = mix(11, -8, sad); X.beginPath(); X.moveTo(-14, 16 + 5 * sad); X.quadraticCurveTo(0, 16 + 5 * sad + m, 14, 16 + 5 * sad); X.stroke(); X.restore();
}
function hall(f, id, p, t) {
  const C = place(cam(f.cam, t)), [cx, cy, z] = C, g = [...f.seats.join("")], when = {}, N = on(id, t, .7).filter(e => e.k === "n"), D = i => i < 2 ? 1.25 : .55; let fly = [];
  f.moves.forEach(([a, i, j], n) => { if (t >= a + D(n)) { g[j] = g[i]; g[i] = "."; when[j] = a + D(n); } else if (t >= a) { fly.push([g[i], i, j, (t - a) / D(n)]); g[i] = "."; } });
  const lone = i => { const o = near(i).filter(j => g[j] !== "."); return o.filter(j => g[j] === g[i]).length * 2 < o.length; }, fo = f.syn.focus.find(q => t >= q[0] && t < q[1]), fk = fo ? sm((t - fo[0]) / .6) * (1 - sm((t - fo[1] + .4) / .4)) : 0;
  X.fillStyle = p.colors[0]; X.fillRect(0, 0, W, H); X.save(); X.translate(60, 0); X.scale(.82, .82); X.scale(z, z); X.translate(-cx, -cy);      // سالن کمی کوچک‌تر و بالاتر تا زیر عنوان یوتوب نرود
  X.fillStyle = p.colors[2] + "40"; X.beginPath(); X.roundRect(30, 583, 1020, 1158, 50); X.fill();
  for (let i = 0; i < 56; i++) { const [x, y] = seat(i); X.fillStyle = p.colors[0]; X.beginPath(); X.arc(x, y + 6, 62, 0, 7); X.fill(); }
  for (let i = 0; i < 56; i++) { if (g[i] === ".") continue; const [x, y] = seat(i), n = N.find(e => e.i === i), hop = n ? Math.sin(Math.PI * cl(n.a / .34)) * Math.min(1, .5 + n.v * .5) : 0, dim = fo && i !== fo[2] ? (g[i] === g[fo[2]] && near(fo[2]).includes(i) ? 0 : near(fo[2]).includes(i) ? .35 : .8) * fk : 0;
    X.globalAlpha = 1 - dim; guest(g[i], x, y, 1 + (fo && i === fo[2] ? .1 * fk : 0), p, t > 31 ? 0 : fo && i === fo[2] ? fk : lone(i) ? .75 : 0, hop, i, t); X.globalAlpha = 1; }
  if (fk) { const [x, y] = seat(fo[2]); X.strokeStyle = p.colors[3]; X.lineWidth = 7; X.setLineDash([20, 15]); X.lineDashOffset = -t * 22; X.globalAlpha = fk; const x1 = Math.max(x - 1.5 * CELL, 50), y1 = y - 1.5 * CELL; X.beginPath(); X.roundRect(x1, y1, x + 1.5 * CELL - x1, 3 * CELL, 40); X.stroke(); X.setLineDash([]); X.globalAlpha = 1; }      // دور همسایه‌هایش خط‌چین
  for (const [k, i, j, u] of fly) { const [a, b] = seat(i), [c, d] = seat(j), v = sm(u), lift = Math.sin(Math.PI * v); guest(k, mix(a, c, v), mix(b, d, v) - 90 * lift, 1 + .22 * lift, p, 0, 0, i, t, .25 * lift * Math.sign(c - a || 1)); }
  X.restore(); const o = 1 - sm(t / .5); if (o) { X.globalAlpha = o; X.fillStyle = p.colors[0]; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }
  X.save(); X.globalAlpha = .09; X.globalCompositeOperation = "overlay"; X.drawImage(TEX.grain, 0, 0, W, H); X.restore();
}
function scene(f, id, p, t) {
  if (f.style === "lantern") return lantern(f, id, p, t);
  if (f.style === "geo") return hall(f, id, p, t);
  const st = f.style, fps = SPEED[st] || 12, ts = Math.floor(t * fps + 1e-6) / fps, n = Math.round(ts * fps), [A, B] = ART[id], j = { clay: 2.2, felt: .9, risograph: 2.6 }[st] || 0;
  const at = u => { const c = cam(f.cam, u < f.swap ? Math.min(u, f.swap - .1) : u); return place([c[0] + (rnd(n) - .5) * j, c[1] + (rnd(n + 50) - .5) * j, c[2]]); };
  const C = at(ts), d = ts - f.swap;
  img(X, d < 0 ? A : B, C);
  if (st === "clay" && d >= 0 && d < .7) { X.globalAlpha = 1 - (Math.floor(d * 10) + 1) / 8; img(X, A, at(f.swap - .1)); X.globalAlpha = 1; }   // عوض شدن قاب‌به‌قاب
  if ((st === "risograph" || st === "felt") && d >= 0 && d < 1) {                 // پاره شدن کاغذ / کنار رفتن نمد
    const [c, x] = layer(), y = mix(-140, H + 160, sm(d)); edge(x, y, st === "felt" ? 26 : 90, st === "felt" ? 34 : 13, 5); x.save(); x.clip(); img(x, A, at(f.swap - .1)); x.restore();
    X.save(); X.shadowColor = "#000a"; X.shadowBlur = 40; X.shadowOffsetY = -14; if (st === "risograph") { X.save(); X.translate(0, -20); X.fillStyle = "#fdd4bd"; edge(X, y, 90, 13, 5); X.fill(); X.restore(); X.shadowColor = "transparent"; } X.drawImage(c, 0, 0); X.restore();
  }
  if (st === "cyanotype" && d >= 0 && d < 1.8) {                                  // شسته شدن چاپ
    const [c, x] = layer(270, 480), k = sm(d / 1.8); x.fillStyle = "#000"; x.fillRect(0, 0, 270, 480); x.globalCompositeOperation = "destination-out"; x.filter = "blur(9px)"; for (let i = 0; i < 26; i++) { x.beginPath(); x.arc(rnd(i + 3) * 270, rnd(i + 70) * 480, Math.max(0, k * 1.5 - rnd(i + 7) * .5) * 110, 0, 7); x.fill(); } const [m, y] = layer(); img(y, A, at(f.swap - .1)); y.globalCompositeOperation = "destination-in"; y.drawImage(c, 0, 0, W, H); X.globalAlpha = 1 - sm((d - 1.3) / .5); X.drawImage(m, 0, 0); X.globalAlpha = 1;
  }
  if (st === "cyanotype" && t < 2) { X.globalAlpha = 1 - sm(t / 2); X.fillStyle = p.colors[3]; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }        // ظاهر شدن چاپ در نور
  EXTRA[st]?.(f, p, t, C, on(id, t)); 
  // نور و بافت
  if (st === "clay") { X.fillStyle = `rgba(37,49,34,${.03 + .05 * rnd(n + 9)})`; X.fillRect(0, 0, W, H); if (d < 0) { const k = sm((t - 6) / 7), g = X.createRadialGradient(540, 1050, 420, 540, 1050, 1150); g.addColorStop(0, "#25312200"); g.addColorStop(1, "#253122" + Math.round(k * 190).toString(16).padStart(2, "0")); X.fillStyle = g; X.fillRect(0, 0, W, H); } }
  if (st === "risograph" || st === "cyanotype") { X.save(); X.globalAlpha = st === "risograph" ? .13 : .06; X.globalCompositeOperation = "overlay"; X.translate(-rnd(n) * 200, -rnd(n + 3) * 300); X.imageSmoothingEnabled = false; X.drawImage(TEX.grain, 0, 0, 1350, 2400); X.restore(); }
}
// کارت آخر باید بالای نام کانال و عنوان یوتوب (y=1370) تمام شود
const CARD = 500;
function endcard(f, id, p, t) {
  const k = sm((t - f.end) / .9), st = f.style, y = mix(H + 160, CARD, k), c = p.colors, dark = st === "cyanotype" || st === "felt" || st === "lantern"; if (k <= 0) return;
  X.save(); X.shadowColor = "#0008"; X.shadowBlur = 40; X.shadowOffsetY = -10; X.fillStyle = c[0]; if (st === "clay") { X.beginPath(); X.roundRect(-40, y, W + 80, H, 90); } else if (st === "cyanotype") { X.beginPath(); X.rect(-9, y, W + 18, H); } else edge(X, y, st === "risograph" ? 60 : 16, st === "risograph" ? 13 : 30, 11); X.fill(); X.restore();
  X.save(); X.translate(0, y - 770); X.globalAlpha = .1; X.globalCompositeOperation = "overlay"; X.drawImage(TEX.grain, 0, 850, W, 1400); X.globalAlpha = 1; X.globalCompositeOperation = "source-over";
  if (st === "felt") { X.strokeStyle = c[1]; X.lineWidth = 7; X.lineCap = "round"; X.setLineDash([28, 18]); X.beginPath(); X.moveTo(30, 818); X.lineTo(1050, 818); X.stroke(); X.setLineDash([]); }
  if (st === "cyanotype") { X.strokeStyle = c[3]; X.lineWidth = 3; X.strokeRect(46, 816, W - 92, 1010); X.fillStyle = c[2]; X.fillRect(46, 816, 160, 12); }
  const [T, B] = p.fonts; X.direction = "rtl"; X.textAlign = "center"; X.fillStyle = c[3]; let q = sm((t - f.end - .7) / .5); X.globalAlpha = q; const s = { Gulzar: 104, Lalezar: 140, Marhey: 108, "El Messiri": 128 }[T];
  X.font = `${T === "El Messiri" ? 700 : 400} ${s}px "${T}"`; if (st === "risograph") { X.fillStyle = c[1]; X.fillText(f.name, 533, 1026); X.fillStyle = c[3]; } X.fillText(f.name, 540, T === "Gulzar" ? 990 : 1020);
  X.globalAlpha = sm((t - f.end - 1.2) / .5); X.font = `600 50px "${B}"`; let yy = 1135; for (const l of wrapEven(X, f.def, 780)) { X.fillText(l, 540, yy); yy += 72; }
  X.font = `500 33px "${B}"`; yy += 14; for (const l of wrapEven(X, f.src, 770)) { X.fillText(l, 540, yy); yy += 50; }
  signature(f, id, p, t, 1790); X.globalAlpha = sm((t - f.end - 1.2) / .5); X.direction = "rtl";
  X.font = `400 62px "${T}"`; X.fillStyle = dark ? c[st === "felt" ? 1 : 2] : c[3]; X.fillText("دانش‌سرا", 540, yy + 62); X.fillStyle = c[3]; X.direction = "ltr"; X.font = `500 31px "Vazirmatn"`; X.fillText("maryamjaberi.github.io/daneshsara", 540, yy + 116); X.restore();
}
function R(id, t) {
  const f = F[id], p = P[f.style]; X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.filter = "none"; X.imageSmoothingEnabled = true; X.imageSmoothingQuality = "high";
  scene(f, id, p, Math.min(t, f.end + 1.2)); if (t < f.end) { veil(p, f.style === "cyanotype" ? 640 : 760, f.style === "cyanotype" ? .55 : .93); text(f, p, t); } endcard(f, id, p, t);
  const o = sm((t - f.T + .5) / .5); if (o) { X.fillStyle = p.colors[0]; X.globalAlpha = o; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }
}
const q = new URLSearchParams(location.search); if (q.get("c")) ready.then(() => { const s = performance.now(); (function l(n) { R(q.get("c"), ((n - s) / 1000) % F[q.get("c")].T); requestAnimationFrame(l); })(s); });
