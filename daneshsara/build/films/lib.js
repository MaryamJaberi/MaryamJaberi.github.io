/* فیلم‌های مفهومی دانش‌سرا — ابزار مشترک نقاشی. همه‌چیز تابعی از زمان t است؛ هیچ حالت پنهانی ندارد. */
const W = 1080, H = 1920, cv = document.getElementById("c"), g = cv.getContext("2d");
const LANG = new URLSearchParams(location.search).get("l") || "fa", FA = LANG === "fa";
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const P = (t, a, b) => { const x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x); };          // گذر نرم ۰→۱
const lin = (t, a, b) => cl((t - a) / (b - a));
const mix = (a, b, p) => a + (b - a) * p;
const env = (t, a, b, f = .5) => Math.min(P(t, a, a + f), 1 - P(t, b - f, b));
const rnd = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mixc = (a, b, p) => { const A = hex(a), B = hex(b); return "#" + A.map((v, i) => Math.round(mix(v, B[i], cl(p))).toString(16).padStart(2, "0")).join(""); };
const rgba = (h, a) => `rgba(${hex(h)},${a})`;
const num = n => FA ? String(n).replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]) : String(n);
const L = (fa, en) => FA ? fa : en;

const glowC = {};
function glow(x, y, r, col, a = 1, add = true) {            // هاله با اسپرایت آماده
  if (a <= .003 || r < 1) return;
  const s = glowC[col] || (glowC[col] = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const q = c.getContext("2d"), G = q.createRadialGradient(128, 128, 0, 128, 128, 128); for (let i = 0; i <= 10; i++) { const u = i / 10; G.addColorStop(u, rgba(col, Math.pow(1 - u, 2.2))); } q.fillStyle = G; q.fillRect(0, 0, 256, 256); return c; })());
  g.save(); g.globalAlpha *= cl(a); if (add) g.globalCompositeOperation = "lighter"; g.drawImage(s, x - r, y - r, 2 * r, 2 * r); g.restore();
}
function bg(top, bot) { const G = g.createLinearGradient(0, 0, 0, H); G.addColorStop(0, top); G.addColorStop(1, bot); g.fillStyle = G; g.fillRect(0, 0, W, H); }
function rr(x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function dot(x, y, r, c, a = 1) { g.save(); g.globalAlpha *= a; g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.restore(); }
function line(pts, w, c, a = 1) { g.save(); g.globalAlpha *= a; g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = "round"; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); g.restore(); }

/* آدمک به سبک «چراغت را روشن نگه دار»: پالتو، شال، صورت بی‌جزئیات، گاهی فانوس.
   x,y جای پا، h قد. col رنگ پالتو، sc شال، hair: bun|short|long، light نور فانوس (null یعنی فانوس ندارد)، dir طرف دست (۱ راست)،
   arm=[x,y] دست دراز، bow سر پایین، sit نشستن، dark تاریکی ۰..۱، back از پشت، walk گام. جای فانوس را برمی‌گرداند. */
const RED = "#c5533b", TEAL = "#2e7f79", GOLD = "#d68b3a", PLUM = "#7a5288", SLATE = "#4f6f8f", OLIVE = "#6f8a4a";
function person(x, y, h, o = {}) {
  const { col = RED, sc = "#f5dfae", hair = "bun", light = null, dir = -1, arm, bow = 0, sit = 0, a = 1, dark = 0, back = 0, lean = 0, walk = 0, skin = "#e4b18c", night = "#10142a" } = o;
  if (a <= .003) return [x, y]; const D = c => dark ? mixc(c, night, dark * .85) : c;
  g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(lean * .14); 
  if (light !== null) glow(dir * h * .27, -h * .485 + sit * h * .24, h * (.35 + .8 * light), "#ffc45e", cl(light * 1.1));
  g.fillStyle = "rgba(0,0,0,.22)"; g.beginPath(); g.ellipse(0, 0, h * .24, h * .022, 0, 0, 7); g.fill();
  const drop = sit * h * .24, hair_ = D("#291a1d"), st = Math.sin(walk * 9) * (walk ? .035 : 0) * h;
  if (!sit) { line([[-h * .05 + st, -h * .16], [-h * .05 + st * 1.6, -h * .025]], h * .05, hair_); line([[h * .05 - st, -h * .16], [h * .05 - st * 1.6, -h * .025]], h * .05, hair_); }
  else { line([[-h * .1, -h * .04], [dir * h * .27, -h * .03]], h * .055, hair_); }
  g.translate(0, drop);
  const top = -h * .74, bot = sit ? -h * .25 : -h * .105, hw = h * (.2 + .05 * sit);
  g.fillStyle = D(col); g.beginPath(); g.moveTo(-h * .092, top); g.lineTo(h * .092, top); g.quadraticCurveTo(h * .155, (top + bot) / 2, hw, bot); g.quadraticCurveTo(0, bot + h * .035, -hw, bot); g.quadraticCurveTo(-h * .155, (top + bot) / 2, -h * .092, top); g.fill();
  const hx = bow * h * .045 * (dir || 1), hy = -h * .855 + bow * h * .035, r = h * .108;
  if (hair === "long") { g.fillStyle = hair_; rr(hx - r * 1.12, hy - r * .3, r * 2.24, r * 2.1, r * .6); g.fill(); }
  dot(hx, hy, r, back ? hair_ : D(skin));
  g.save(); g.translate(hx, hy); g.rotate(bow * .28 * (dir || 1)); g.fillStyle = hair_; g.beginPath(); g.arc(0, 0, r * 1.13, Math.PI, 0); g.fill(); if (back) { g.beginPath(); g.arc(0, 0, r * 1.08, 0, 7); g.fill(); } if (hair === "bun") { g.beginPath(); g.arc(-r * .8 * -(dir || 1) * -1, -r * 1.0, r * .52, 0, 7); g.fill(); } g.restore();
  g.fillStyle = D(sc); rr(-h * .092, top - h * .03, h * .184, h * .064, h * .032); g.fill();
  let lp = null; const A = arm || (light !== null ? [dir * h * .27, -h * .6] : [dir * h * .1, -h * .36]), sh = [dir * h * .045, -h * .665];
  if (!o.noarm) { g.strokeStyle = mixc(D(col), "#000000", .17); g.lineWidth = h * .062; g.lineCap = "round"; g.beginPath(); g.moveTo(...sh); g.quadraticCurveTo(light !== null || arm ? (sh[0] + A[0]) / 2 : dir * h * .16, light !== null || arm ? Math.max(sh[1], A[1]) + h * .05 : -h * .52, ...A); g.stroke(); dot(A[0], A[1], h * .034, D(skin)); }
  if (light !== null) { const lx = A[0], ly = A[1] + h * .115, w = h * .1, H2 = h * .145; lp = [x + lx, y + drop + ly]; line([[lx, A[1]], [lx, ly - H2 / 2]], h * .013, hair_); glow(lx, ly, h * (.16 + .2 * light), "#ffc45e", cl(light * .5)); g.fillStyle = "#54302a"; rr(lx - w / 2 - h * .012, ly - H2 / 2 - h * .012, w + h * .024, H2 + h * .024, h * .034); g.fill(); g.fillStyle = mixc("#3a2c30", "#ffe9a8", cl(light * 1.6)); rr(lx - w / 2, ly - H2 / 2, w, H2, h * .024); g.fill(); }
  g.restore(); return lp || [x, y - h * .5];
}
/* منظره */
function hill(y, amp, ph, c, k = 1) { g.fillStyle = c; g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W; x += 30) g.lineTo(x, y + Math.sin(x / 330 * k + ph) * amp + Math.sin(x / 140 * k + ph * 2) * amp * .25); g.lineTo(W, H); g.fill(); }
function house(x, y, s, c, win = 1, o = {}) { const w = 100 * s, h = 95 * s; g.fillStyle = mixc(c, "#000000", .25); g.beginPath(); g.moveTo(x - w * .66, y - h); g.lineTo(x, y - h * 1.62); g.lineTo(x + w * .66, y - h); g.fill(); g.fillStyle = c; g.fillRect(x - w / 2, y - h, w, h); const ws = 28 * s, wc = o.wc || "#ffd98a"; if (win > .05 && !o.flat) glow(x, y - h * .55, 95 * s, wc, .5 * win); g.fillStyle = mixc(mixc(c, "#000000", .4), wc, win); g.fillRect(x - ws / 2, y - h * .72, ws, ws); }

/* متن */
const font = (s, w = 650) => `${w} ${s}px ${FA ? "Vaz" : "VazL"}`;
// سطرها را هم‌اندازه می‌کند تا یک کلمه تنها در سطر آخر نماند
function even(str, s, w, max) {
  g.save(); g.font = font(s, w); const wrap = m => { const o = [""]; for (const q of str.replace(/\n/g, " ").split(" ")) { const n = (o.at(-1) + " " + q).trim(); if (g.measureText(n).width > m && o.at(-1)) o.push(q); else o[o.length - 1] = n; } return o; };
  let m = max, n = wrap(max).length; while (n > 1 && m > max * .55 && wrap(m - 14).length === n) m -= 14; const r = wrap(m); g.restore(); return r;
}
function text(str, x, y, s, o = {}) {
  const { c = "#f7f1e6", w = 650, a = 1, max = 930, lh = FA ? 1.5 : 1.3, sh = .55, al = "center" } = o; if (a <= .004) return 0;
  g.save(); g.globalAlpha *= a; g.direction = FA ? "rtl" : "ltr"; g.textAlign = al; g.textBaseline = "middle"; g.font = font(s, w);
  const out = []; for (const para of str.split("\n")) { let cur = ""; for (const wd of para.split(" ")) { const n = cur ? cur + " " + wd : wd; if (g.measureText(n).width > max && cur) { out.push(cur); cur = wd; } else cur = n; } out.push(cur); }
  const y0 = y - (out.length - 1) * s * lh / 2;
  out.forEach((l, i) => { if (sh) { g.fillStyle = `rgba(0,0,0,${sh * .5})`; g.fillText(l, x, y0 + i * s * lh + s * .045); } g.fillStyle = c; g.fillText(l, x, y0 + i * s * lh); });
  g.restore(); return out.length;
}
function bubble(str, x, y, a, col, tipx, o = {}) {               // گفتهٔ یک آدمک
  if (a <= .004) return; const s = o.s || 54, max = o.max || 640; g.save(); g.globalAlpha *= a; g.font = font(s, 650);
  const ws = []; let cur = ""; for (const wd of str.split(" ")) { const n = cur ? cur + " " + wd : wd; if (g.measureText(n).width > max && cur) { ws.push(cur); cur = wd; } else cur = n; } ws.push(cur);
  g.direction = FA ? "rtl" : "ltr"; const w = Math.max(...ws.map(l => g.measureText(l).width)) + 84, h = ws.length * s * 1.45 + 48; x = cl(x, w / 2 + 40, W - w / 2 - 40); y += (1 - a) * 16;
  g.fillStyle = col; rr(x - w / 2, y - h, w, h, 40); g.fill(); g.beginPath(); const tx = cl(tipx, x - w / 2 + 60, x + w / 2 - 60); g.moveTo(tx - 24, y - 4); g.lineTo(tx + 24, y - 4); g.lineTo(tx + (tipx - tx) * .3, y + 34); g.fill();
  g.restore(); text(ws.join("\n"), x, y - h / 2, s, { a, c: o.tc || "#fff", sh: 0, max: 2000, lh: 1.45 });
}
function captions(t, list, o = {}) {
  for (const [a, b, fa, en, q = {}] of list) if (t > a && t < b) { const e = Math.min(P(t, a, a + .5), 1 - P(t, b - .4, b)); { const s = q.s || (FA ? 76 : 72), n = L(fa, en).split("\n").length; text(L(fa, en), FA ? 980 : 100, (q.y || o.y || 290) + (n - 1) * s * .72 + (1 - P(t, a, a + .6)) * 22, s, { a: e, c: q.c || o.c, sh: o.sh, w: q.w || 700, al: FA ? "right" : "left", max: 890 }); } }
}
const grain = (() => { const c = document.createElement("canvas"); c.width = c.height = 360; const q = c.getContext("2d"), d = q.createImageData(360, 360), r = rnd(7); for (let i = 0; i < d.data.length; i += 4) { d.data[i] = d.data[i + 1] = d.data[i + 2] = r() < .5 ? 0 : 255; d.data[i + 3] = r() * 11; } q.putImageData(d, 0, 0); return c; })();
function endcard(t, T, f) {
  const t0 = T - 6.2, a = P(t, t0, t0 + .7); if (!a) return;
  g.save(); g.globalAlpha = a; bg("#15121c", "#0c0a11"); glow(540, 430, 560, f.accent, .2); hill(600, 22, 1, "#221c2c"); g.restore();
  const A = d => P(t, t0 + d, t0 + d + .7);
  person(540, 588, 290, { light: .8 + .06 * Math.sin(t * 2), a, col: f.coat || RED, hair: f.hair || "bun" });
  text(L(...f.name), 540, 735, FA ? f.ns || 104 : f.name[1].length > 22 ? 68 : 84, { a: A(.3), w: 850, c: "#fff" });
  let ds = FA ? 54 : 50, D = even(L(...f.def), ds, 480, 780); if (D.length > 2) { ds = 48; D = even(L(...f.def), ds, 480, 780); }
  const S = even(L(...f.src), 42, 560, 800), dy = 870 + (D.length - 1) * ds * .8, sy = 870 + D.length * ds * 1.6 + 20 + (S.length - 1) * 42 * .8, by = sy + (S.length - 1) * 42 * .8 + 82;
  text(D.join("\n"), 540, dy, ds, { a: A(.7), w: 480, c: "#e6dfd2", max: 2000, lh: 1.6 });
  text(S.join("\n"), 540, sy, 42, { a: A(1.1), w: 560, c: "#e3dccf", max: 2000, lh: 1.6 });
  text(L("دانش‌سرا", "Daneshsara"), 540, by, 58, { a: A(1.2), w: 800, c: f.accent });
  g.save(); g.globalAlpha = A(1.3); g.direction = "ltr"; g.textAlign = "center"; g.font = "600 42px VazL"; g.fillStyle = "#ece5d8"; g.fillText("maryamjaberi.github.io/daneshsara", 540, by + 72); g.restore();
}
const FILMS = {};
/* جای امن یوتوب: پایینِ y=1370 زیر نام کانال و عنوان است و از y=930 به پایین، راستِ x=930 زیر دکمه‌ها.
   هر فیلم با view(t) = [بزرگی، x، y] صحنه‌اش را بالاتر می‌برد؛ کناره‌ها با ادامهٔ لبهٔ خود صحنه پر می‌شوند. */
const VW = document.createElement("canvas"); VW.width = W; VW.height = H; const vw = VW.getContext("2d");
function view([s, x, y]) {
  const w = W * s, h = H * s, x1 = x + w, y1 = y + h; vw.drawImage(cv, 0, 0); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.imageSmoothingQuality = "high";
  if (x > 0) g.drawImage(VW, 1, 0, 1, H, 0, y, x + 1, h); if (x1 < W) g.drawImage(VW, W - 2, 0, 1, H, x1 - 1, y, W - x1 + 1, h);
  g.drawImage(VW, x, y, w, h);
  if (y > 0) { vw.drawImage(cv, 0, 0); g.drawImage(VW, 0, y + 1, W, 1, 0, 0, W, y + 1); } if (y1 < H) { vw.drawImage(cv, 0, 0); g.drawImage(VW, 0, y1 - 2, W, 1, 0, y1 - 1, W, H - y1 + 1); }
  g.restore();
}
let grainP;
function R(id, t) {
  const f = FILMS[id]; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none";
  if (t < f.T - 5.4) { f.draw(t); if (f.view) view(typeof f.view === "function" ? f.view(t) : f.view); captions(t, f.cap, f.capo); }
  endcard(t, f.T, f);
  if (!f.clean) { g.fillStyle = grainP || (grainP = g.createPattern(grain, "repeat")); g.fillRect(0, 0, W, H); }
  const fo = P(t, 0, .35) * (1 - P(t, f.T - .5, f.T)); if (fo < 1) { g.fillStyle = `rgba(8,7,12,${1 - fo})`; g.fillRect(0, 0, W, H); }
}
