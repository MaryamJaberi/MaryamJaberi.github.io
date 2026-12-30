/* ده تصویر «چراغ راه‌پله»: برای هر جمله یک صحنه. آدم‌ها ثابت‌اند: مرد با پالتوی آبی و ساک، زن با پالتوی قرمز، پیرمرد سبز. متن ویدیو بالای تصویر می‌نشیند (تا y≈560). */
(() => {
const MAN = { col: "#4d6a94", sc: "#d9e2f0", hair: "short" }, WOM = { col: RED, hair: "long" }, OLD = { col: OLIVE, sc: "#e9e4c8", hair: "short" }, KID = { col: GOLD, hair: "short" }, NB = { col: PLUM, sc: "#efd9f2", hair: "bun" };
const lit = (d, l, lv) => mixc(d, l, lv);
const wall = lv => { bg(lit("#0d1226", "#7a4a2a", lv), lit("#1b2347", "#e0a35c", lv)); };
const bag = (x, y, s = 1) => { line([[x - 26 * s, y + 8], [x - 18 * s, y - 42 * s], [x + 18 * s, y - 42 * s], [x + 26 * s, y + 8]], 8 * s, "#c9a56a"); g.fillStyle = "#e0c08a"; g.beginPath(); g.moveTo(x - 46 * s, y); g.lineTo(x + 46 * s, y); g.lineTo(x + 56 * s, y + 110 * s); g.lineTo(x - 56 * s, y + 110 * s); g.fill(); };
/* پله‌ها: از (x,y) با n پله به طرف dir بالا می‌رود */
function stairs(x, y, n, w, h, dir, lv, rail = 1) {
  const c = lit("#262e58", "#8a5230", lv), e = lit("#4a5590", "#ffd79a", lv); g.fillStyle = c; g.beginPath(); g.moveTo(x, H); g.lineTo(x, y); for (let i = 0; i < n; i++) { g.lineTo(x + dir * i * w, y - (i + 1) * h); g.lineTo(x + dir * (i + 1) * w, y - (i + 1) * h); } g.lineTo(x + dir * n * w, H); g.fill();
  for (let i = 0; i < n; i++) line([[x + dir * i * w, y - (i + 1) * h], [x + dir * (i + 1) * w, y - (i + 1) * h]], 7, e, .8);
  if (rail) { const rc = lit("#5d4a44", "#5a2f1c", lv); for (let i = 0; i < n; i++) line([[x + dir * (i + .5) * w, y - (i + 1) * h], [x + dir * (i + .5) * w, y - (i + 1) * h - 210]], 9, rc); line([[x, y - h - 180], [x + dir * n * w, y - n * h - 240]], 20, rc); }
}
function bulb(x, y, r, on, top = 0) {
  line([[x, top], [x, y - r * 1.75]], Math.max(6, r * .07), "#0a0d1c"); if (on) { glow(x, y, r * 9, "#ffc45e", .75); glow(x, y, r * 4, "#ffe9a8", .9); }
  g.fillStyle = on ? "#7d5a3b" : "#3b4266"; rr(x - r * .42, y - r * 1.8, r * .84, r * .85, r * .12); g.fill(); for (let i = 0; i < 3; i++) line([[x - r * .4, y - r * (1.55 - i * .2)], [x + r * .4, y - r * (1.5 - i * .2)]], r * .06, on ? "#4e3726" : "#23294a");
  g.fillStyle = on ? "#fff3c9" : "#6a7299"; g.beginPath(); g.moveTo(x - r * .4, y - r * .98); g.bezierCurveTo(x - r * .5, y - r * .6, x - r * 1.02, y - r * .55, x - r, y + r * .05); g.arc(x, y + r * .05, r, Math.PI, 0, true); g.bezierCurveTo(x + r * 1.02, y - r * .55, x + r * .5, y - r * .6, x + r * .4, y - r * .98); g.fill();
}
const win = (x, y, w, h) => { glow(x + w / 2, y + h / 2, w * 2.2, "#9fb4e8", .35); g.fillStyle = "#8fa3d8"; rr(x, y, w, h, 14); g.fill(); dot(x + w * .62, y + h * .3, w * .15, "#f6f1dc"); line([[x + w / 2, y], [x + w / 2, y + h]], 9, "#1a2142"); line([[x, y + h / 2], [x + w, y + h / 2]], 9, "#1a2142"); };
const sheet = (x, y, w, h, rows) => { g.save(); g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 24; g.shadowOffsetY = 10; g.fillStyle = "#fbf3df"; g.fillRect(x, y, w, h); g.restore(); rows.forEach(([s, dy, z, c, b]) => { if (b) { g.fillStyle = "#ffd98a"; rr(x + 24, y + dy - z * .85, w - 48, z * 1.7, 16); g.fill(); } text(s, x + w / 2, y + dy, z, { w: 800, c: c || "#2a2430", sh: 0 }); }); };
/* خانهٔ عروسکی: پنج طبقه، ده خانه، راه‌پلهٔ وسط */
function block(top, fh, open, st) {
  const x0 = 90, x1 = 990, sx = 440, sw = 200; g.fillStyle = "#2a2440"; g.fillRect(x0 - 20, top - 30, x1 - x0 + 40, fh * 5 + 50); g.beginPath(); g.moveTo(x0 - 50, top - 24); g.lineTo(540, top - 120); g.lineTo(x1 + 50, top - 24); g.fill();
  g.fillStyle = lit("#0a0e20", "#ffcf7d", st); g.fillRect(sx, top, sw, fh * 5); if (st) glow(540, top + fh * 2.5, 620, "#ffc45e", .55);
  for (let f = 0; f < 5; f++) { const y = top + f * fh; line(f % 2 ? [[sx + 14, y + fh - 8], [sx + sw - 14, y + 14]] : [[sx + sw - 14, y + fh - 8], [sx + 14, y + 14]], 14, lit("#2d3763", "#8a5230", st)); [[x0, 0], [sx + sw, 1]].forEach(([x, k], j) => open(x + 12, y + 12, sx - x0 - 24, fh - 20, f * 2 + j, k)); }
}
const people = [MAN, WOM, OLD, NB, { col: TEAL, hair: "short" }, { col: GOLD, hair: "long" }, { col: SLATE, hair: "bun" }, { col: "#8c4a5c", hair: "short" }, { col: "#5b7f4f", hair: "long" }, { col: "#a5683a", hair: "bun" }], rooms = ["#e8a95c", "#d98f4e", "#e6b56e", "#cf8450", "#eab870", "#d99a58", "#e3a860", "#d28c52", "#ecbd78", "#d6934f"];
window.UP = 230;                                            // پخش‌کننده تصویر را پایین می‌آورد؛ صحنه‌ها این‌قدر بالا می‌روند تا زیر دکمه‌های یوتیوب نمانند
window.ART = [
  () => {                                                 // ۱. لامپ سوخته، از نزدیک
    bg("#0c1022", "#1a2145"); g.save(); g.globalAlpha = .9; for (let i = 0; i < 7; i++) { g.fillStyle = mixc("#141a38", "#242c58", i / 7); g.beginPath(); g.moveTo(0, 1180 + i * 105); g.lineTo(W, 900 + i * 130); g.lineTo(W, H); g.lineTo(0, H); g.fill(); line([[0, 1180 + i * 105], [W, 900 + i * 130]], 5, "#3b4579", .7); } g.restore();
    bulb(540, 960, 190, 0); line([[480, 870], [490, 965], [512, 925], [520, 960]], 7, "#2a3054"); line([[600, 870], [592, 968], [570, 930]], 7, "#2a3054"); dot(540, 1070, 95, "#2a2f4c", .5); g.save(); g.globalAlpha = .3; g.fillStyle = "#fff"; g.beginPath(); g.ellipse(460, 900, 22, 62, .5, 0, 7); g.fill(); g.restore();
    const wx = 720, wy = 640; for (let a = 0; a < 6; a++) line([[545, 640], [545 + Math.cos(a * .27 - .1) * 330, 640 + Math.sin(a * .27 - .1) * 330]], 3, "#aab4dc", .55); for (let r = 90; r < 330; r += 60) { const p = []; for (let a = 0; a < 6; a++) p.push([545 + Math.cos(a * .27 - .1) * r, 640 + Math.sin(a * .27 - .1) * r]); line(p, 3, "#aab4dc", .5); }
  },
  () => {                                                 // ۲. مرد در تاریکی بالا می‌رود، دست به دیوار
    wall(0); win(110, 640, 190, 280); g.save(); g.globalAlpha = .1; g.fillStyle = "#cfdcff"; g.beginPath(); g.moveTo(110, 920); g.lineTo(300, 640); g.lineTo(900, 1500); g.lineTo(420, 1640); g.fill(); g.restore();
    stairs(60, 1560, 7, 145, 82, 1, 0, 0); person(500, 1232, 560, { ...MAN, dir: 1, bow: 1.1, lean: .5, arm: [170, -430], dark: .18 }); bag(425, 1035, 1.05); g.save(); g.globalAlpha = .35; g.strokeStyle = "#cfdcff"; g.lineWidth = 6; [58, 92].forEach(q => { g.beginPath(); g.arc(688, 800, q, -1.1, 1.1); g.stroke(); }); g.restore();
  },
  () => {                                                 // ۳. ده خانهٔ روشن، یک راه‌پلهٔ تاریک
    bg("#0c1130", "#222a55"); stars(0, .7); block(690, 164, (x, y, w, h, i, k) => { g.fillStyle = rooms[i]; g.fillRect(x, y, w, h); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); glow(x + w / 2, y + 10, 210, "#fff0c0", .5); person(x + (k ? 92 : w - 92), y + h, 138, { ...people[i], dir: k ? -1 : 1 }); const cx = x + (k ? 215 : w - 215), cy = y + 56; dot(cx, cy, 38, "#fff8ea"); dot(cx - 30, cy + 8, 26, "#fff8ea"); dot(cx + 32, cy + 8, 26, "#fff8ea"); dot(cx + (k ? -54 : 54), cy + 40, 9, "#fff8ea"); for (let q = 0; q < 5; q++) { const z = Math.PI * (1 + q / 4); line([[cx + Math.cos(z) * 22, cy - 2 + Math.sin(z) * 22], [cx + Math.cos(z) * 30, cy - 2 + Math.sin(z) * 30]], 4, "#e08a1e"); } dot(cx, cy - 2, 15, "#f5a623"); g.fillStyle = "#5a628c"; rr(cx - 8, cy + 13, 16, 12, 3); g.fill(); g.restore(); }, 0); bulb(540, 790, 20, 0, 690);
  },
  () => {                                                 // ۴. دو درِ نیمه‌باز، هر کدام منتظر دیگری
    wall(0); g.fillStyle = "#12173a"; g.fillRect(0, 1400, W, H); bulb(540, 800, 62, 0); [[60, 1, WOM], [690, -1, OLD]].forEach(([x, d, p], i) => { g.fillStyle = "#0a0e20"; rr(x - 18, 690, 366, 720, 12); g.fill(); g.fillStyle = "#f0b765"; g.fillRect(x, 708, 330, 692); g.save(); g.beginPath(); g.rect(x, 708, 330, 692); g.clip(); person(x + (d > 0 ? 215 : 115), 1400, 570, { ...p, dir: d }); g.restore(); const dx = d > 0 ? x : x + 200; g.fillStyle = "#6b4530"; g.fillRect(dx, 708, 130, 692); g.fillStyle = "#553523"; g.fillRect(dx + 22, 750, 86, 270); g.fillRect(dx + 22, 1070, 86, 270); dot(d > 0 ? dx + 112 : dx + 18, 1050, 13, "#e0c08a"); glow(x + (d > 0 ? 300 : 30), 1180, 360, "#ffb860", .3); });
    g.fillStyle = "#86402f"; rr(424, 950, 180, 104, 34); g.fill(); g.beginPath(); g.moveTo(430, 975); g.lineTo(396, 968); g.lineTo(430, 1015); g.fill(); text("شما؟", 514, 1000, 54, { w: 800, sh: 0 }); g.fillStyle = "#4f6535"; rr(476, 1084, 180, 104, 34); g.fill(); g.beginPath(); g.moveTo(650, 1109); g.lineTo(684, 1102); g.lineTo(650, 1149); g.fill(); text("شما؟", 566, 1134, 54, { w: 800, sh: 0 });
  },
  () => {                                                 // ۵. مهربان‌اند، فقط نمی‌دانند نوبت کیست
    wall(.1); g.fillStyle = "#1a2048"; g.fillRect(0, 1400, W, H); line([[0, 1400], [W, 1400]], 8, "#4a5590"); stairs(760, 1400, 4, 110, 80, 1, .05, 1); bulb(520, 900, 46, 0);
    person(290, 1400, 590, { ...MAN, dir: 1, arm: [170, -330], dark: 0 }); person(720, 1400, 560, { ...WOM, dir: -1, arm: [-160, -320] }); bag(190, 1180, 1.1);
    bubble("نوبت کیست؟", 310, 640, 1, "#2f4668", 300, { s: 56, max: 400 }); bubble("من هم نمی‌دانم!", 760, 690, 1, "#86402f", 730, { s: 56, max: 460 });
  },
  () => {                                                 // ۶. برگهٔ نوبت روی دیوار
    wall(.12); glow(560, 930, 620, "#ffd58a", .55); for (let i = 0; i < 4; i++) { g.fillStyle = "#59435a"; rr(60, 690 + i * 165, 210, 140, 12); g.fill(); g.fillStyle = "#1d1830"; rr(95, 725 + i * 165, 140, 16, 8); g.fill(); dot(165, 785 + i * 165, 11, "#e0c08a"); }
    sheet(360, 640, 520, 640, [["نوبت چراغ راه‌پله", 90, 54], ["این ماه: طبقهٔ ۲", 230, 56, "#7a2f1c", 1], ["ماه بعد: طبقهٔ ۳", 370, 50, "#4b4560"], ["بعدش: طبقهٔ ۴", 500, 50, "#4b4560"]]); dot(620, 655, 20, "#c5533b");
    line([[1080, 1420], [985, 1330], [925, 1260]], 110, "#4d6a94"); line([[930, 1265], [890, 1215]], 62, "#e4b18c"); dot(880, 1205, 46, "#e4b18c"); line([[868, 1195], [820, 1168]], 30, "#e4b18c");
  },
  () => {                                                 // ۷. زن لامپ را می‌بندد، مرد چهارپایه را نگه می‌دارد
    wall(.8); g.fillStyle = "#6b3f26"; g.fillRect(0, 1450, W, H); bulb(560, 700, 60, 1); const sx = 420, sy = 1210; line([[sx - 90, 1450], [sx - 60, sy]], 22, "#4a2a1a"); line([[sx + 90, 1450], [sx + 60, sy]], 22, "#4a2a1a"); line([[sx - 78, 1350], [sx + 78, 1350]], 16, "#4a2a1a"); g.fillStyle = "#5a3522"; rr(sx - 110, sy - 24, 220, 34, 12); g.fill();
    person(sx, sy - 22, 480, { ...WOM, dir: 1, arm: [122, -462] }); person(760, 1450, 560, { ...MAN, dir: -1, bow: .5, lean: -.25, arm: [-225, -270] });
  },
  () => {                                                 // ۸. راه‌پلهٔ روشن، همه راحت می‌روند و می‌آیند
    wall(.95); bulb(300, 700, 46, 1); sheet(500, 610, 210, 250, [["نوبت", 60, 46], ["طبقهٔ ۲", 150, 46, "#7a2f1c", 1]]); stairs(-40, 1530, 8, 150, 74, 1, .9, 0);
    person(180, 1382, 430, { ...OLD, dir: 1, walk: .2 }); person(480, 1234, 260, { ...KID, dir: 1, lean: .8, walk: .25, arm: [90, -190] }); person(790, 1086, 430, { ...NB, hair: "bun", dir: -1, walk: .2 }); person(985, 940, 400, { ...WOM, dir: 1, walk: .2 });
  },
  () => {                                                 // ۹. یک اسم، یک روز
    wall(.85); g.fillStyle = "#6b3f26"; g.fillRect(0, 1450, W, H); g.save(); g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 24; g.fillStyle = "#fbf3df"; rr(330, 610, 420, 430, 16); g.fill(); g.restore(); g.fillStyle = "#b5472f"; rr(330, 610, 420, 84, 16); g.fill(); text("نوبت‌ها", 540, 654, 50, { w: 800, sh: 0 });
    for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { g.fillStyle = r === 1 && c === 1 ? "#ffd98a" : "#e6dcc4"; rr(354 + c * 76, 716 + r * 78, 66, 66, 10); g.fill(); } g.strokeStyle = "#c5533b"; g.lineWidth = 10; g.beginPath(); g.arc(463, 827, 50, 0, 7); g.stroke();
    person(230, 1450, 600, { ...MAN, dir: 1, arm: [190, -585] }); person(850, 1450, 570, { ...WOM, dir: -1, bow: .7, arm: [-20, -370] }); bubble("شنبه، با من.", 800, 1100 - 330, 0, "#86402f", 850, { s: 56, max: 400 }); g.fillStyle = "#86402f"; rr(400, 1110, 300, 110, 34); g.fill(); g.beginPath(); g.moveTo(690, 1140); g.lineTo(750, 1130); g.lineTo(690, 1185); g.fill(); text("شنبه، با من!", 550, 1166, 52, { w: 800, sh: 0 });
  },
  () => {                                                 // ۱۰. ساختمان از خیابان، راه‌پلهٔ روشن
    bg("#0c1130", "#2a2f5c"); stars(0, .9); dot(880, 660, 46, "#f2ead0"); hill(1560, 12, 1, "#121735"); block(760, 158, (x, y, w, h, i) => { g.fillStyle = "#3a3358"; g.fillRect(x - 10, y - 10, w + 20, h + 20); for (let j = 0; j < 2; j++) { const on = (i * 3 + j * 5) % 4 < 2; g.fillStyle = on ? "#e8a95c" : "#232848"; rr(x + 40 + j * 140, y + 30, 90, 84, 8); g.fill(); line([[x + 85 + j * 140, y + 30], [x + 85 + j * 140, y + 114]], 6, "#2a2440"); } }, 1);
    g.fillStyle = "#4a2a1a"; rr(485, 1470, 110, 80, 8); g.fill(); person(660, 1610, 230, { ...MAN, dir: -1, back: 1 });
  }
];
})();
