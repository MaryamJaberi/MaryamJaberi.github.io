// رندر ویدیو از films.json + packages.json.  R(id, t) یک فریم را روی بوم می‌کشد؛ بی‌حالت است، پس هر لحظه را جدا می‌شود کشید.
const cv = document.getElementById("c"), X = cv.getContext("2d"), W = 1080, H = 1920;
const F = {}, P = {}, ART = {}, TEX = {};
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;
const rnd = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const layer = (w = W, h = H) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return [c, c.getContext("2d")]; };
const FONTS = { Marhey: ["marhey", 700], Gulzar: ["gulzar", 400], Lalezar: ["lalezar", 400], "El Messiri": ["el-messiri", 700], Mikhak: ["mikhak", 600], Estedad: ["estedad", 600], Vazirmatn: ["../../../core/fonts/vazirmatn", 600] };
// اندازه و فاصلهٔ سطر هر فونت تیتر (نستعلیق سطر بلندتری می‌خواهد)
const TITLE = { Marhey: [84, 1.42], Gulzar: [88, 1.95], Lalezar: [112, 1.22], "El Messiri": [92, 1.36] };
const SPEED = { clay: 10, felt: 12, risograph: 8, cyanotype: 30 };     // تعداد حرکت در ثانیه؛ عدد کم = حس دست‌ساز
window.ready = (async () => {
  Object.assign(F, await (await fetch("films.json")).json()); Object.assign(P, await (await fetch("packages.json")).json()); delete F._;
  for (const [n, [f, w]] of Object.entries(FONTS)) for (const [s, r] of [["arabic", "U+0600-06FF,U+200C-200F,U+FB50-FEFF"], ["latin", "U+0000-00FF,U+2000-200B,U+2010-206F"]]) {
    const u = n === "Vazirmatn" ? `${f}-${s}-wght-normal.woff2` : `fonts/${f}-${s}.woff2`, face = new FontFace(n, `url(${u})`, { weight: n === "Marhey" || n === "Gulzar" || n === "Lalezar" ? "400" : "100 900", unicodeRange: r });
    document.fonts.add(await face.load());
  }
  for (const id in F) ART[id] = await Promise.all([1, 2].map(async k => createImageBitmap(await (await fetch(`art/${id}-${k}.jpg`)).blob())));
  const [g, x] = layer(270, 480), d = x.createImageData(270, 480); for (let i = 0; i < d.data.length; i += 4) { const v = 255 * rnd(i * .37); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); TEX.grain = g;
})();
const cam = (K, t) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[Math.min(i + 1, K.length - 1)], k = b[0] > a[0] ? sm((t - a[0]) / (b[0] - a[0])) : 0; return [1, 2, 3].map(j => mix(a[j], b[j], k)); };
function place([cx, cy, z]) { const w = W / z, h = H / z; return [cl(cx - w / 2, 0, W - w), cl(cy - h / 2, 0, H - h), z]; }
function img(c, im, [x, y, z]) { const s = im.width / W; c.drawImage(im, x * s, y * s, W / z * s, H / z * s, 0, 0, W, H); }
// لبهٔ ناهموار از بالا تا y، برای پاره شدن کاغذ و بریدن نمد
function edge(c, y, amp, step, seed) { c.beginPath(); c.moveTo(-50, H + 50); c.lineTo(-50, y); for (let x = -50; x <= W + 50; x += step) c.lineTo(x, y + (rnd(x + seed) - .5) * amp + Math.sin(x / 170 + seed) * amp * .5); c.lineTo(W + 50, H + 50); c.closePath(); }
const wrap = (c, s, w) => { const o = [""]; for (const q of s.split(" ")) { const n = (o.at(-1) + " " + q).trim(); if (c.measureText(n).width > w && o.at(-1)) o.push(q); else o[o.length - 1] = n; } return o; };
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

// چیزهای ویژهٔ هر سبک، در مختصات تصویر
const EXTRA = {
  clay(f, p, t, C) {                                  // نوار نیرو: هرچه بیشتر مقاومت می‌کند زودتر خالی می‌شود
    const after = t > f.swap, v = after ? mix(1, .86, cl((t - f.swap) / 14)) : 1 - .93 * sm((t - 4) / 9.5), a = sm((t - 3.4) / .6) * (1 - sm((t - f.end + .4) / .4)); if (!a) return;
    const x = 190, y = 1590, w = 700, h = 86, r = 43; X.save(); X.globalAlpha = a; X.shadowColor = "#0007"; X.shadowBlur = 22; X.shadowOffsetY = 12;
    X.fillStyle = p.colors[3]; X.beginPath(); X.roundRect(x, y, w, h, r); X.fill(); X.shadowColor = "transparent";
    const q = Math.max((w - 24) * v, 62), col = after ? p.colors[0] : p.colors[2]; X.beginPath(); X.roundRect(x + 12, y + 12, q, h - 24, 31); X.fillStyle = col; X.fill(); X.clip();
    X.fillStyle = "#fff5"; X.fillRect(x + 30, y + 18, q - 40, 9); X.fillStyle = "#0002"; for (let i = 0; i < 14; i++) { X.beginPath(); X.ellipse(x + 30 + rnd(i) * 650, y + 24 + rnd(i + 9) * 40, 16, 5, rnd(i + 4) * 3, 0, 7); X.fill(); }
    X.restore();
  },
  felt(f, p, t, C) {                                  // حلقهٔ نخ دور میانهٔ شل
    const k = sm((t - 10.6) / 1.6) * (1 - sm((t - 19.6) / .7)); if (!k) return; const [x, y, z] = C;
    X.save(); X.translate((462 - x) * z, (985 - y) * z); X.scale(z, z); X.strokeStyle = p.colors[2]; X.lineWidth = 6; X.lineCap = "round"; X.shadowColor = "#000a"; X.shadowBlur = 6; X.shadowOffsetY = 4; X.setLineDash([20, 13]); X.beginPath(); X.ellipse(0, 0, 205, 275, .12, -1.6, -1.6 + 6.283 * k); X.stroke(); X.restore();
  },
  risograph(f, p, t, C) {                             // هاله‌ای دور جوانه وقتی تصویر به آن می‌رسد
    const k = sm((t - 11) / 1) * (1 - sm((t - 13.9) / .4)); if (!k) return; const [x, y, z] = C;
    X.save(); X.globalAlpha = k * .8; X.globalCompositeOperation = "multiply"; X.fillStyle = p.colors[2]; const cx = (776 - x) * z, cy = (1556 - y) * z; for (let i = 0; i < 26; i++) for (let j = 0; j < 26; j++) { const dx = (i - 12.5) * 22 + (j % 2) * 11, dy = (j - 12.5) * 19, d = Math.hypot(dx, dy) / 260; if (d < 1 && d > .38) { X.beginPath(); X.arc(cx + dx, cy + dy, 8.5 * (1 - d) * k + 1, 0, 7); X.fill(); } } X.restore();
  },
  cyanotype(f, p, t, C) {                             // راه‌ها با مداد کشیده می‌شوند
    const [x, y, z] = C;
    for (const [a, b, pts, hot] of f.lines) { const k = sm((t - a) / 1.5), o = 1 - sm((t - b + .3) / .4); if (k <= 0 || o <= 0) continue;
      const q = []; for (let i = 0; i <= 60; i++) { const u = i / 60 * (pts.length - 1), n = Math.min(Math.floor(u), pts.length - 2), v = u - n, g = j => pts[cl(j, 0, pts.length - 1)], cr = c => { const [A, B, D, E] = [g(n - 1), g(n), g(n + 1), g(n + 2)].map(e => e[c]); return .5 * (2 * B + (D - A) * v + (2 * A - 5 * B + 4 * D - E) * v * v + (3 * B - A - 3 * D + E) * v * v * v); }; q.push([(cr(0) - x) * z, (cr(1) - y) * z]); }
      X.save(); X.globalAlpha = o; X.strokeStyle = X.fillStyle = hot ? p.colors[2] : p.colors[3]; X.lineWidth = hot ? 9 : 6; X.lineCap = "round"; X.setLineDash([22, 18]); X.beginPath(); const m = Math.max(1, Math.round(k * 60)); q.slice(0, m + 1).forEach((e, i) => i ? X.lineTo(...e) : X.moveTo(...e)); X.stroke(); X.setLineDash([]);
      if (k >= 1) { const e = q[60]; X.lineWidth = 6; X.beginPath(); X.arc(e[0], e[1], 26 + 5 * Math.sin(t * 4), 0, 7); X.stroke(); } X.beginPath(); X.arc(q[0][0], q[0][1], 11, 0, 7); X.fill(); X.restore(); }
  }
};
function scene(f, id, p, t) {
  const st = f.style, fps = SPEED[st] || 12, ts = Math.floor(t * fps + 1e-6) / fps, n = Math.round(ts * fps), [A, B] = ART[id], j = { clay: 2.2, felt: .9, risograph: 2.6 }[st] || 0;
  const at = u => { const c = cam(f.cam, u); return place([c[0] + (rnd(n) - .5) * j, c[1] + (rnd(n + 50) - .5) * j, c[2]]); };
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
  EXTRA[st]?.(f, p, t, C);
  // نور و بافت
  if (st === "clay") { X.fillStyle = `rgba(37,49,34,${.03 + .05 * rnd(n + 9)})`; X.fillRect(0, 0, W, H); if (d < 0) { const k = sm((t - 6) / 7), g = X.createRadialGradient(540, 1050, 420, 540, 1050, 1150); g.addColorStop(0, "#25312200"); g.addColorStop(1, "#253122" + Math.round(k * 190).toString(16).padStart(2, "0")); X.fillStyle = g; X.fillRect(0, 0, W, H); } }
  if (st === "risograph" || st === "cyanotype") { X.save(); X.globalAlpha = st === "risograph" ? .13 : .06; X.globalCompositeOperation = "overlay"; X.translate(-rnd(n) * 200, -rnd(n + 3) * 300); X.imageSmoothingEnabled = false; X.drawImage(TEX.grain, 0, 0, 1350, 2400); X.restore(); }
}
function endcard(f, id, p, t) {
  const k = sm((t - f.end) / .9), st = f.style, y = mix(H + 160, 770, k), c = p.colors, dark = st === "cyanotype" || st === "felt"; if (k <= 0) return;
  X.save(); X.shadowColor = "#0008"; X.shadowBlur = 40; X.shadowOffsetY = -10; X.fillStyle = c[0]; if (st === "clay") { X.beginPath(); X.roundRect(-40, y, W + 80, H, 90); } else if (st === "cyanotype") { X.beginPath(); X.rect(-9, y, W + 18, H); } else edge(X, y, st === "risograph" ? 60 : 16, st === "risograph" ? 13 : 30, 11); X.fill(); X.restore();
  X.save(); X.translate(0, y - 770); X.globalAlpha = .1; X.globalCompositeOperation = "overlay"; X.drawImage(TEX.grain, 0, 850, W, 1400); X.globalAlpha = 1; X.globalCompositeOperation = "source-over";
  if (st === "felt") { X.strokeStyle = c[1]; X.lineWidth = 7; X.lineCap = "round"; X.setLineDash([28, 18]); X.beginPath(); X.moveTo(30, 818); X.lineTo(1050, 818); X.stroke(); X.setLineDash([]); }
  if (st === "cyanotype") { X.strokeStyle = c[3]; X.lineWidth = 3; X.strokeRect(46, 816, W - 92, 1010); X.fillStyle = c[2]; X.fillRect(46, 816, 160, 12); }
  const [T, B] = p.fonts; X.direction = "rtl"; X.textAlign = "center"; X.fillStyle = c[3]; let q = sm((t - f.end - .7) / .5); X.globalAlpha = q; const s = { Gulzar: 104, Lalezar: 140, Marhey: 108, "El Messiri": 128 }[T];
  X.font = `${T === "El Messiri" ? 700 : 400} ${s}px "${T}"`; if (st === "risograph") { X.fillStyle = c[1]; X.fillText(f.name, 533, 1026); X.fillStyle = c[3]; } X.fillText(f.name, 540, T === "Gulzar" ? 990 : 1020);
  X.globalAlpha = sm((t - f.end - 1.2) / .5); X.font = `600 50px "${B}"`; let yy = 1150; for (const l of wrap(X, f.def, 880)) { X.fillText(l, 540, yy); yy += 78; }
  X.font = `500 33px "${B}"`; yy += 14; for (const l of wrap(X, f.src, 900)) { X.fillText(l, 540, yy); yy += 50; }
  X.font = `400 62px "${T}"`; X.fillStyle = dark ? c[st === "felt" ? 1 : 2] : c[3]; X.fillText("دانش‌سرا", 540, 1690); X.fillStyle = c[3]; X.direction = "ltr"; X.font = `500 31px "Vazirmatn"`; X.fillText("maryamjaberi.github.io/daneshsara", 540, 1750); X.restore();
}
function R(id, t) {
  const f = F[id], p = P[f.style]; X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.filter = "none"; X.imageSmoothingEnabled = true; X.imageSmoothingQuality = "high";
  scene(f, id, p, Math.min(t, f.end + 1.2)); if (t < f.end) { veil(p, f.style === "cyanotype" ? 640 : 760, f.style === "cyanotype" ? .55 : .93); text(f, p, t); } endcard(f, id, p, t);
  const o = sm((t - f.T + .5) / .5); if (o) { X.fillStyle = p.colors[0]; X.globalAlpha = o; X.fillRect(0, 0, W, H); X.globalAlpha = 1; }
}
const q = new URLSearchParams(location.search); if (q.get("c")) ready.then(() => { const s = performance.now(); (function l(n) { R(q.get("c"), ((n - s) / 1000) % F[q.get("c")].T); requestAnimationFrame(l); })(s); });
