/* نُه تصویر «کیک و انصاف»، کاغذِ بریده: برای هر جمله یک صحنه. آدم‌ها ثابت‌اند: تو = پیراهن آجری؛ بقیه آبی، خردلی، خاکستری. کلاه آشپزی = کسی که کیک را پخته. متن ویدیو بالای تصویر می‌نشیند (تا y≈560) و پایین‌تر از ۱۳۷۰ چیز مهمی نیست. */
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
/* کلاه آشپزی: نشانهٔ کسی که بیشترِ کار را کرده؛ همان جا و اندازهٔ bust */
const hat = (x, y, s) => { g.save(); g.translate(x, y); g.scale(s, s); cut(P.plate, () => { g.moveTo(-74, -372); g.bezierCurveTo(-150, -440, -96, -540, -40, -510); g.bezierCurveTo(-20, -570, 60, -560, 58, -508); g.bezierCurveTo(130, -520, 140, -420, 74, -372); g.closePath(); }); cut("#efe7d6", R(-80, -392, 160, 46, 10), .4); g.restore(); };
const cook = (x, y, s, o) => { bust(x, y, s, o); hat(x, y, s); };
const bowl = (x, y, k = 1) => { cut("#f0d79b", O(x, y - 128 * k, 118 * k, 26 * k), .5); cut(P.teal, () => { g.moveTo(x - 135 * k, y - 130 * k); g.quadraticCurveTo(x - 120 * k, y, x - 50 * k, y); g.lineTo(x + 50 * k, y); g.quadraticCurveTo(x + 120 * k, y, x + 135 * k, y - 130 * k); g.quadraticCurveTo(x, y - 90 * k, x - 135 * k, y - 130 * k); g.closePath(); }); };
const mug = (x, y, c) => { cut(c, R(x - 32, y - 68, 64, 68, 10), .6); g.strokeStyle = c; g.lineWidth = 10; g.beginPath(); g.arc(x + 36, y - 36, 16, -1.4, 1.5); g.stroke(); };
window.UP = 230;
window.ART = [
  () => {                                                 // ۱. چهار نفر در آشپزخانه؛ تو هم می‌زنی، بقیه چای می‌خورند
    back(); cut("#eadfca", O(540, 940, 520), .4); bust(130, 1180, .72, { ...A, mood: 1, look: 1 }); bust(320, 1180, .72, { ...B, mood: 1, look: 1 }); bust(960, 1180, .72, { ...C, mood: 1, look: -1 }); cook(640, 1180, 1.02, { ...YOU, mood: 0, down: 1 });
    table(1210); bowl(640, 1212, 1.05); stroke([[700, 1010], [668, 1096]], 18, P.woodD, .5); arm([[770, 1090], [820, 1010], [706, 1000]], "#9c3f23", P.skin, 66); arm([[512, 1090], [450, 1130], [508, 1130]], P.brick, P.skin, 66);
    mug(150, 1212, P.must); mug(330, 1212, P.slate); mug(960, 1212, P.teal); [[830, 1190, 24], [882, 1192, 22]].forEach(([x, y, r]) => cut("#fff4e2", O(x, y, r, r * .8), .5));
  },
  () => {                                                 // ۲. کیک تقسیم شد؛ آشپز کوچک‌ترین تکه را گرفت
    back(); cut("#eadfca", O(540, 940, 520), .4); bust(150, 1180, .84, { ...A, mood: 1, look: 1 }); bust(930, 1180, .84, { ...C, mood: 1, look: -1 }); bust(400, 1180, .84, { ...B, mood: 1, look: 1 }); cook(670, 1180, .92, { ...YOU, mood: -1, down: 1 });
    table(1210); [150, 400, 930].forEach(x => { plate(x, 1206, 118); slice(x, 1198, 1); }); plate(670, 1206, 118); slice(670, 1198, .32);
  },
  () => {                                                 // ۳. از نزدیک: تو، دست به سینه، تکهٔ کوچک دست‌نخورده
    back("#f4e3d0", "#e8c4a4"); cook(560, 1290, 1.3, { ...YOU, mood: -1, look: -1 });
    arm([[360, 1210], [450, 1330], [700, 1240]], P.brick, P.skin, 84); arm([[760, 1210], [660, 1340], [420, 1262]], "#9c3f23", P.skin, 84); table(1340); plate(170, 1336, 130); slice(170, 1326, .4); text("؟", 190, 1080, 210, { w: 900, c: P.brick, sh: 0 });
  },
  () => {                                                 // ۴. هفتهٔ قبل: آشپز کس دیگری بود؛ تکهٔ کوچک، حال خوب
    back("#eef0e4", "#d9dccb"); cut("#e2e5d4", O(540, 940, 520), .4); tag("هفتهٔ قبل", 740, 650, 60, P.teal); cook(300, 1180, 1.02, { ...A, mood: 1, look: 1 }); bust(770, 1180, 1.02, { ...YOU, mood: 1, look: -1 });
    table(1210); plate(300, 1206, 140); slice(300, 1198, 1.15); plate(770, 1206, 118); slice(770, 1198, .36); bowl(538, 1212, .62);
  },
  () => {                                                 // ۵. کنار هم: همان تکه؛ هفتهٔ قبل آرام، امروز ناراحت
    back(); cut("#dbe3d3", R(36, 600, 490, 760, 30), .8); cut("#f0d3c0", R(554, 600, 490, 760, 30), .8);
    [[281, 1, "هفتهٔ قبل", P.teal, bust], [799, -1, "امروز", P.brick, cook]].forEach(([x, m, s, c, f]) => { tag(s, x, 672, 50, c); f(x, 1150, .72, { ...YOU, mood: m }); cut(P.wood, R(x - 215, 1172, 430, 40, 12), .7); plate(x, 1168, 112); slice(x, 1160, .4); });
    text("=", 540, 1140, 120, { w: 900, c: P.ink, sh: 0 });
  },
  () => {                                                 // ۶. دو نفر دیگر: سهم نابرابر ولی منصفانه؛ هر دو آرام
    back("#eef0e4", "#cfd6c4"); g.save(); cut("#fbf3de", R(130, 585, 820, 140, 24), .7); text("نابرابر، ولی منصفانه", 540, 656, 66, { w: 800, c: P.teal, sh: 0 }); g.restore(); cook(320, 1210, .8, { ...C, hair: "crop", mood: 1, look: 1 }); bust(760, 1210, .8, { ...B, mood: 1, look: -1 });
    table(1240); plate(320, 1236, 140); slice(320, 1228, 1.15); plate(760, 1236, 120); slice(760, 1228, .55);
  },
  () => {                                                 // ۷. پیش از پختن: همه با هم قرار را می‌نویسند
    back("#e9dcc6", "#dcc9a9"); disc(985, 410); g.save(); g.translate(540, 960); g.rotate(-.03); cut(P.plate, R(-225, -250, 450, 480, 10)); text("قرارِ ما", 0, -178, 66, { w: 900, c: P.brick, sh: 0 }); [["هر که بیشتر پخت،", -70], ["تکهٔ بزرگ‌تر", 10]].forEach(([s, y]) => text(s, 0, y, 50, { w: 700, c: P.ink, sh: 0 })); g.strokeStyle = P.ink; g.lineWidth = 7; g.beginPath(); g.moveTo(130, 105); g.quadraticCurveTo(90, 85, 60, 108); g.quadraticCurveTo(30, 128, 5, 104); g.stroke(); g.restore();
    stroke([[548, 1066], [640, 1210]], 24, "#d9a441", .7); stroke([[545, 1062], [552, 1073]], 10, P.ink, .2);
    arm([[-40, 760], [90, 800], [250, 850]], A.shirt, A.skin, 78); arm([[1120, 760], [990, 800], [832, 850]], C.shirt, C.skin, 78); arm([[-40, 1330], [110, 1270], [268, 1160]], B.shirt, B.skin, 78); arm([[880, 1600], [800, 1400], [640, 1212]], YOU.shirt, YOU.skin, 90);
  },
  () => {                                                 // ۸. این بار: تکه‌ها یکی نیستند، آشپز بزرگ‌ترین را دارد و همه خوش‌اند
    back("#f8ecd0", "#ead2a4"); cut("#fbf3de", O(540, 940, 520), .4); cook(420, 1180, .96, { ...YOU, mood: 1, look: 1 }); bust(150, 1180, .82, { ...C, mood: 1, look: 1 }); bust(690, 1180, .82, { ...A, mood: 1, look: -1 }); bust(935, 1180, .82, { ...B, mood: 1, look: -1 });
    table(1210); [[150, .6], [420, 1.25], [690, .75], [935, .6]].forEach(([x, k]) => { plate(x, 1206, 118); slice(x, 1198, k); });
  },
  () => {                                                 // ۹. آرامش بعد از تقسیم: میز خلوت، چهار فنجان
    back("#f6ead2", "#e3cfa9"); cut("#fbf3de", R(330, 620, 420, 380, 14), .6); g.fillStyle = "#f5cf86"; g.fillRect(352, 642, 376, 336); cut("#fff3cf", O(610, 760, 58), .5); g.fillStyle = "#e0a95c"; g.beginPath(); g.moveTo(352, 978); g.quadraticCurveTo(470, 850, 580, 920); g.quadraticCurveTo(660, 960, 728, 890); g.lineTo(728, 978); g.fill(); cut("#fbf3de", R(531, 636, 18, 350, 3), .3); cut("#fbf3de", R(345, 800, 390, 18, 3), .3);
    table(1240); [[150, A], [325, B], [755, YOU], [930, C]].forEach(([x, o]) => { cut(o.shirt, () => { g.moveTo(x - 50, 1150); g.lineTo(x + 50, 1150); g.lineTo(x + 38, 1238); g.lineTo(x - 38, 1238); g.closePath(); }, .7); g.strokeStyle = o.shirt; g.lineWidth = 14; g.beginPath(); g.arc(x + 54, 1188, 22, -1.4, 1.5); g.stroke(); g.save(); g.globalAlpha = .55; g.strokeStyle = "#fff"; g.lineWidth = 9; g.lineCap = "round"; g.beginPath(); g.moveTo(x, 1125); g.bezierCurveTo(x - 26, 1095, x + 26, 1075, x, 1040); g.stroke(); g.restore(); });
    plate(540, 1236, 125); g.fillStyle = P.cake; [[500, 1228, 6], [530, 1222, 9], [566, 1230, 5], [590, 1224, 7]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }); stroke([[470, 1216], [620, 1200]], 9, "#a9aeb3", .4);
  }
].map(f => () => { f(); paper(); });
})();
