/* هشت تصویر «کیک و انصاف»، کاغذِ بریده: برای هر جمله یک صحنه. آدم‌ها ثابت‌اند: تو = پیراهن آجری؛ بقیه آبی، خردلی، خاکستری. متن ویدیو بالای تصویر می‌نشیند (تا y≈560) و پایین‌تر از ۱۳۷۰ چیز مهمی نیست. */
(() => {
const P = { cream: "#f3ecdf", cream2: "#e6dac5", wood: "#d8c3a0", woodD: "#b99f78", cake: "#b4532a", sponge: "#f0d79b", icing: "#fff8ea", teal: "#2c5d6b", must: "#c98f2e", slate: "#5d6673", brick: "#b0492a", ink: "#25211f", skin: "#e3b58d", skinD: "#c98f68", block: "#8a6a45", plate: "#fffdf7" };
const YOU = { shirt: P.brick, hair: "short", skin: P.skin }, A = { shirt: P.teal, hair: "long", skin: "#ecc3a0" }, B = { shirt: P.must, hair: "crop", skin: "#c98f68" }, C = { shirt: P.slate, hair: "bun", skin: "#dfae86" };
let grain;
const paper = () => { if (!grain) { grain = document.createElement("canvas"); grain.width = grain.height = 256; const q = grain.getContext("2d"), d = q.createImageData(256, 256); let s = 7; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s % 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 20; } q.putImageData(d, 0, 0); } g.save(); g.globalCompositeOperation = "soft-light"; g.fillStyle = g.createPattern(grain, "repeat"); g.fillRect(0, 0, W, H); g.restore(); };
/* یک تکه کاغذ: سایهٔ نرم زیر آن و لبهٔ روشن */
const cut = (c, f, z = 1) => { g.save(); g.shadowColor = "rgba(70,40,20,.38)"; g.shadowBlur = 18 * z; g.shadowOffsetX = 4 * z; g.shadowOffsetY = 10 * z; g.fillStyle = c; g.beginPath(); f(); g.fill(); g.restore(); g.save(); g.beginPath(); f(); g.clip(); g.strokeStyle = "rgba(255,255,255,.33)"; g.lineWidth = 4; g.beginPath(); f(); g.stroke(); g.restore(); };
const R = (x, y, w, h, r = 10) => () => g.roundRect(x, y, w, h, r), O = (x, y, a, b = a, t = 0) => () => g.ellipse(x, y, a, b, t, 0, 7), poly = p => () => { p.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); g.closePath(); };
const back = (a = P.cream, b = P.cream2) => { const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, a); q.addColorStop(1, b); g.fillStyle = q; g.fillRect(0, 0, W, H); };
const stroke = (p, w, c, z = 1) => { g.save(); g.shadowColor = "rgba(70,40,20,.32)"; g.shadowBlur = 12 * z; g.shadowOffsetY = 8 * z; g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = "round"; g.beginPath(); g.moveTo(...p[0]); p.length === 3 ? g.quadraticCurveTo(...p[1], ...p[2]) : p.slice(1).forEach(q => g.lineTo(...q)); g.stroke(); g.restore(); };
/* آدم کاغذی از روبه‌رو؛ (x,y) = جای نشستن شانه روی میز، s = اندازه؛ mood: 1 آرام، 0 ساده، -1 ناراحت؛ look: جهت نگاه */
function bust(x, y, s, o) {
  g.save(); g.translate(x, y); g.scale(s, s); const m = o.mood || 0, lx = (o.look || 0) * 14, ly = o.down ? 16 : 0, hx = (o.look || 0) * 6;
  if (o.hair === "long") cut(P.ink, () => { g.moveTo(-98, -330); g.bezierCurveTo(-120, -480, 120, -480, 98, -330); g.bezierCurveTo(118, -250, 122, -190, 96, -150); g.lineTo(-96, -150); g.bezierCurveTo(-122, -190, -118, -250, -98, -330); });
  if (o.hair === "bun") cut(P.ink, O(0, -424, 50));
  cut(o.shirt, () => { g.moveTo(-150, 60); g.bezierCurveTo(-160, -90, -130, -150, -48, -166); g.lineTo(48, -166); g.bezierCurveTo(130, -150, 160, -90, 150, 60); g.closePath(); });
  cut(o.skin, R(-28, -212, 56, 72, 22), .5); cut(o.skin, O(hx, -292 + ly * .5, 78, 94));
  const top = o.hair === "crop" ? -345 : -335;
  cut(P.ink, () => { g.moveTo(-84 + hx, top + 46 + ly); g.bezierCurveTo(-104 + hx, -420 + ly, 100 + hx, -432 + ly, 86 + hx, top + 46 + ly); if (o.hair === "short") { g.bezierCurveTo(60 + hx, top - 6 + ly, -10 + hx, top + 22 + ly, -40 + hx, top - 12 + ly); } else if (o.hair === "crop") g.bezierCurveTo(50 + hx, top - 18 + ly, -50 + hx, top - 18 + ly, -84 + hx, top + 46 + ly); else g.bezierCurveTo(70 + hx, top - 12 + ly, 20 + hx, top - 26 + ly, -6 + hx, top - 30 + ly); g.closePath(); }, .5);
  g.strokeStyle = P.ink; g.lineWidth = 7; g.lineCap = "round"; const L = (...p) => { g.beginPath(); g.moveTo(p[0], p[1]); g.quadraticCurveTo(p[2], p[3], p[4], p[5]); g.stroke(); }, e = -286 + ly, q = lx + hx;
  if (o.down || m > 0) { L(-44 + q, e, -31 + q, e + (m > 0 && !o.down ? -11 : 9), -18 + q, e); L(18 + q, e, 31 + q, e + (m > 0 && !o.down ? -11 : 9), 44 + q, e); } else { g.fillStyle = P.ink; g.beginPath(); g.arc(-30 + q, e, 7.5, 0, 7); g.arc(30 + q, e, 7.5, 0, 7); g.fill(); }
  const b = e - 28; m < 0 ? (L(-52 + q, b - 8, -34 + q, b, -15 + q, b + 12), L(52 + q, b - 8, 34 + q, b, 15 + q, b + 12)) : (L(-48 + q, b, -32 + q, b - 10, -16 + q, b), L(48 + q, b, 32 + q, b - 10, 16 + q, b));
  L(-22 + q, -238 + ly - m * 3, q, -238 + ly + m * 20, 22 + q, -238 + ly - m * 3); g.restore();
}
const arm = (p, c, sk, w = 58) => { stroke(p, w, c); const [a, b] = p[p.length - 1]; cut(sk, O(a, b, w * .52), .5); };
/* برش کیک از پهلو، k = اندازه */
function slice(x, y, k) { const w = 190 * k, h = 118 * k; cut(P.sponge, poly([[x - w / 2, y - h * .62], [x + w / 2, y - h], [x + w / 2, y], [x - w / 2, y]]), k); g.fillStyle = P.cake; g.beginPath(); poly([[x - w / 2, y - h * .3], [x + w / 2, y - h * .5], [x + w / 2, y - h * .36], [x - w / 2, y - h * .19]])(); g.fill(); cut(P.cake, poly([[x - w / 2, y - h * .62], [x + w / 2, y - h], [x + w / 2, y - h * 1.24], [x - w / 2, y - h * .82]]), .5 * k); cut(P.icing, O(x + w * .3, y - h * 1.2, 15 * k), .4 * k); }
const plate = (x, y, w = 130) => { cut(P.plate, O(x, y, w, w * .2)); g.strokeStyle = "rgba(120,90,60,.25)"; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y - 2, w * .74, w * .12, 0, 0, 7); g.stroke(); };
const blocks = (x, y, n, w = 92, h = 48) => { for (let i = 0; i < n; i++) cut(i % 2 ? "#a07e55" : P.block, R(x - w / 2 + (i % 2 ? 4 : -3), y - (i + 1) * h, w, h - 4, 7), .5); };
const table = (y, c = P.wood) => { cut(c, R(-40, y, W + 80, 54, 16)); g.fillStyle = "rgba(90,60,30,.14)"; g.fillRect(0, y + 54, W, 26); cut(P.woodD, R(120, y + 54, 60, H, 4), .6); cut(P.woodD, R(W - 180, y + 54, 60, H, 4), .6); };
function cake(x, y, w, h, gone) { cut(P.plate, O(x, y, w * .66, 24)); cut(P.woodD, poly([[x - 26, y], [x + 26, y], [x + 60, y + 60], [x - 60, y + 60]]), .5); const l = x - w / 2; cut(P.sponge, R(l, y - h, w, h, 12)); g.fillStyle = P.cake; g.fillRect(l, y - h * .58, w, h * .16); cut(P.cake, () => { g.moveTo(l - 6, y - h - 12); g.lineTo(l + w + 6, y - h - 12); g.lineTo(l + w + 6, y - h * .72); for (let i = 5; i >= 0; i--) g.quadraticCurveTo(l + (i + .5) * w / 6, y - h * (i % 2 ? .46 : .6), l + i * w / 6 - (i ? 0 : 6), y - h * .74); g.closePath(); }, .5); for (let i = 0; i < 5; i++) cut(P.icing, O(l + (i + .5) * w / 5, y - h - 22, 17), .4); }
const tag = (s, x, y, z = 50, c = P.ink, f = P.plate) => { g.font = `800 ${z}px Vazirmatn`; const w = g.measureText(s).width + 56; cut(f, R(x - w / 2, y - z * .85, w, z * 1.7, 18), .6); text(s, x, y, z, { w: 800, c, sh: 0 }); };
/* از بالا: میز گرد، بشقاب و برش */
const disc = (y, r) => { cut(P.wood, O(540, y, r)); g.strokeStyle = "rgba(120,85,45,.25)"; g.lineWidth = 5; for (const q of [.94, .5]) { g.beginPath(); g.arc(540, y, r * q, 0, 7); g.stroke(); } };
const wedge = (x, y, r, a, dir) => { cut(P.plate, O(x, y, 118)); const cx = x - Math.cos(dir) * r * .5, cy = y - Math.sin(dir) * r * .5; cut(P.cake, () => { g.moveTo(cx, cy); g.arc(cx, cy, r, dir - a, dir + a); g.closePath(); }, .7); g.fillStyle = P.icing; g.beginPath(); g.arc(cx + Math.cos(dir) * r * .76, cy + Math.sin(dir) * r * .76, Math.max(7, r * a * .16), 0, 7); g.fill(); };
window.UP = 230;
window.ART = [
  () => {                                                 // ۱. کیک بریده شد؛ سه تکهٔ بزرگ، یک تکهٔ کوچک جلوی تو
    back(); cut("#eadfca", O(540, 940, 520), .4); bust(150, 1180, .86, { ...A, mood: 1, look: 1 }); bust(930, 1180, .86, { ...C, mood: 1, look: -1 }); bust(410, 1180, .86, { ...B, mood: 1, look: 1 }); bust(675, 1180, .96, { ...YOU, mood: -1, down: 1 });
    table(1210); [[150, 1], [410, 1], [930, 1]].forEach(([x, k]) => { plate(x, 1206, 118); slice(x, 1198, k); }); plate(675, 1206, 118); slice(675, 1198, .3);
  },
  () => {                                                 // ۲. از نزدیک: مغزت می‌جوشد، بشقاب دست‌نخورده کنار رفته
    back("#f4e3d0", "#e8c4a4"); for (let i = 0; i < 9; i++) { const a = -Math.PI * (.12 + i * .095), r = 330; stroke([[540 + Math.cos(a) * r, 850 + Math.sin(a) * r * .72], [540 + Math.cos(a) * (r + 62), 850 + Math.sin(a) * (r + 62) * .72]], 20, i % 2 ? "#d9763f" : P.brick, .5); }
    bust(540, 1290, 1.42, { ...YOU, mood: -1 }); [[455, 690, 30], [520, 655, 40], [592, 662, 34], [640, 700, 24], [492, 612, 18], [570, 598, 22]].forEach(([x, y, r]) => { cut("#e98a4c", O(x, y, r), .6); g.fillStyle = "rgba(255,255,255,.55)"; g.beginPath(); g.arc(x - r * .3, y - r * .35, r * .24, 0, 7); g.fill(); });
    arm([[330, 1210], [430, 1330], [690, 1240]], P.brick, P.skin, 84); arm([[750, 1210], [650, 1340], [400, 1262]], "#9c3f23", P.skin, 84); table(1340); plate(165, 1336, 130); slice(165, 1326, .34);
  },
  () => {                                                 // ۳. از بالا: تکه‌ها نابرابر، و وسط میز برگهٔ خالی: معیار کجاست؟
    back("#e9dcc6", "#dcc9a9"); disc(985, 400); [[540, 690, .62, -1.57, 100], [250, 985, .62, 3.14, 100], [830, 985, .62, 0, 100], [540, 1275, .16, 1.57, 84]].forEach(([x, y, a, d, r]) => wedge(x, y, r + 40, a, d));
    g.save(); g.translate(540, 985); g.rotate(-.05); cut(P.plate, R(-105, -132, 210, 264, 8)); g.restore(); text("؟", 540, 985, 190, { w: 900, c: P.brick, sh: 0 });
    arm([[-30, 1330], [90, 1180], [128, 1080]], A.shirt, A.skin, 74); arm([[1110, 1330], [1000, 1180], [956, 1080]], C.shirt, C.skin, 74); arm([[250, 1560], [350, 1450], [416, 1352]], YOU.shirt, YOU.skin, 80); arm([[840, 1560], [740, 1450], [668, 1352]], YOU.shirt, YOU.skin, 80);
  },
  () => {                                                 // ۴. همان میز، کیک هنوز درسته؛ قاعده و کار هر کس روی میز است
    back("#eef0e4", "#d9dccb"); cut("#e2e5d4", O(540, 940, 520), .4); bust(140, 1180, .8, { ...A, mood: 1, look: 1 }); bust(345, 1180, .8, { ...B, mood: 1, look: 1 }); bust(735, 1180, .8, { ...YOU, mood: 1, look: -1 }); bust(940, 1180, .8, { ...C, mood: 1, look: -1 });
    cut(P.plate, R(400, 610, 280, 190, 12)); text("قاعدهٔ ما:", 540, 665, 50, { w: 800, c: P.brick, sh: 0 }); text("سهم = کار", 540, 740, 54, { w: 800, c: P.ink, sh: 0 }); stroke([[540, 800], [540, 1000]], 12, P.woodD, .5);
    table(1210); cake(540, 1150, 210, 130); [[140, 3], [345, 2], [735, 4], [940, 1]].forEach(([x, n]) => blocks(x, 1210, n, 88, 34));
  },
  () => {                                                 // ۵. بالا: کارِ یکسان، سهم نابرابر = ناراحت. پایین: کارِ متفاوت، سهم متفاوت = آرام
    back(); cut("#f0d3c0", R(40, 590, 1000, 375, 30), .8); cut("#dbe3d3", R(40, 990, 1000, 385, 30), .8);
    const row = (y, n1, n2, m, s) => { bust(330, y, .66, { ...B, mood: m, look: 1 }); bust(760, y, .66, { ...YOU, mood: m, look: -1 }); cut(P.wood, R(70, y + 6, 860, 26, 10), .7); blocks(180, y + 6, n1, 80, 36); blocks(905 - 5, y + 6, n2, 80, 36); plate(330, y + 4, 86); slice(330, y, .78); plate(760, y + 4, 86); slice(760, y, .3); tag(s, 545, y - 262, 44, P.ink); };
    row(925, 2, 2, -1, "کارِ برابر"); row(1330, 4, 1, 1, "کارِ متفاوت");
  },
  () => {                                                 // ۶. از نزدیک: هر چه کار بیشتر، تکه بزرگ‌تر
    back("#eef0e4", "#cfd6c4"); [[165, 4, A], [415, 3, YOU], [665, 2, B], [900, 1, C]].forEach(([x, n, o]) => { cut(o.shirt, R(x - 105, 1010 - n * 82 - 40, 210, n * 82 + 40, 16), .7); blocks(x, 1010, n, 150, 80); }); table(1010); 
    cut("#e7eadb", R(-40, 1230, W + 80, 40, 10), .6); [[165, 1.12], [415, .86], [665, .6], [900, .34]].forEach(([x, k]) => { plate(x, 1232, 112); slice(x, 1224, k); });
  },
  () => {                                                 // ۷. پیش از شروع: همه با هم قاعده را می‌نویسند
    back("#e9dcc6", "#dcc9a9"); disc(985, 410); g.save(); g.translate(540, 960); g.rotate(-.03); cut(P.plate, R(-215, -250, 430, 480, 10)); text("قاعدهٔ ما", 0, -180, 62, { w: 900, c: P.brick, sh: 0 }); [["کی چه کرد؟", -75], ["چقدر وقت؟", 15]].forEach(([s, y]) => text(s, 0, y, 52, { w: 700, c: P.ink, sh: 0 })); g.strokeStyle = P.ink; g.lineWidth = 7; g.beginPath(); g.moveTo(130, 105); g.quadraticCurveTo(90, 85, 60, 108); g.quadraticCurveTo(30, 128, 5, 104); g.stroke(); g.restore();
    stroke([[548, 1066], [640, 1210]], 24, "#d9a441", .7); stroke([[545, 1062], [552, 1073]], 10, P.ink, .2);
    arm([[-40, 760], [90, 800], [250, 850]], A.shirt, A.skin, 78); arm([[1120, 760], [990, 800], [832, 850]], C.shirt, C.skin, 78); arm([[-40, 1330], [110, 1270], [268, 1160]], B.shirt, B.skin, 78); arm([[880, 1600], [800, 1400], [640, 1212]], YOU.shirt, YOU.skin, 90);
  },
  () => {                                                 // ۸. آرامش بعد از تقسیم: میز خلوت، برگهٔ قاعده، چهار فنجان
    back("#f6ead2", "#e3cfa9"); cut("#fbf3de", R(330, 620, 420, 380, 14), .6); g.fillStyle = "#f5cf86"; g.fillRect(352, 642, 376, 336); cut("#fff3cf", O(610, 760, 58), .5); g.fillStyle = "#e0a95c"; g.beginPath(); g.moveTo(352, 978); g.quadraticCurveTo(470, 850, 580, 920); g.quadraticCurveTo(660, 960, 728, 890); g.lineTo(728, 978); g.fill(); cut("#fbf3de", R(531, 636, 18, 350, 3), .3); cut("#fbf3de", R(345, 800, 390, 18, 3), .3);
    table(1240); [[150, A], [325, B], [755, YOU], [930, C]].forEach(([x, o]) => { cut(o.shirt, () => { g.moveTo(x - 50, 1150); g.lineTo(x + 50, 1150); g.lineTo(x + 38, 1238); g.lineTo(x - 38, 1238); g.closePath(); }, .7); g.strokeStyle = o.shirt; g.lineWidth = 14; g.beginPath(); g.arc(x + 54, 1188, 22, -1.4, 1.5); g.stroke(); g.save(); g.globalAlpha = .55; g.strokeStyle = "#fff"; g.lineWidth = 9; g.lineCap = "round"; g.beginPath(); g.moveTo(x, 1125); g.bezierCurveTo(x - 26, 1095, x + 26, 1075, x, 1040); g.stroke(); g.restore(); });
    plate(540, 1236, 125); g.fillStyle = P.cake; [[500, 1228, 6], [530, 1222, 9], [566, 1230, 5], [590, 1224, 7]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }); stroke([[470, 1216], [620, 1200]], 9, "#a9aeb3", .4);
  }
].map(f => () => { f(); paper(); });
})();
