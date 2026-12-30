/* دوازده تصویر «کف زدن» (مدل آستانه). آدم‌ها ثابت‌اند: تو = زن سبزآبی، نفر کناری = مرد بنفش، نفر اول = جوان نارنجی، نفر دوم = زن آبی. قلب یعنی «دوست داشت». */
(() => {
const YOU = { col: "#2a9187", sc: "#d8efe9", hair: "long" }, NEI = { col: "#7a5288", sc: "#eadcf0", hair: "short" }, ONE = { col: "#ef7d32", sc: "#fff0cf", hair: "short" }, TWO = { col: "#4f7fb0", sc: "#e4eefb", hair: "bun" };
const REST = [{ col: "#5f7f86", hair: "short" }, { col: "#6b6f92", hair: "long" }, { col: "#7d8a6b", hair: "bun" }, { col: "#8a6f6a", hair: "short" }, { col: "#58788f", hair: "long" }];
const hall = lv => bg(mixc("#0d2429", "#7a2f1c", lv), mixc("#1c4850", "#e2905a", lv));
const heart = (x, y, s, a = 1) => { g.save(); g.globalAlpha = a; g.fillStyle = "#ff6f61"; g.beginPath(); g.moveTo(x, y + s * .9); g.bezierCurveTo(x - s * 1.5, y - s * .1, x - s * .8, y - s * 1.1, x, y - s * .35); g.bezierCurveTo(x + s * .8, y - s * 1.1, x + s * 1.5, y - s * .1, x, y + s * .9); g.fill(); g.restore(); };
/* تماشاگر از روبه‌رو: hands = 0 روی پا، 1 کف زدن، .5 نزدیک هم ولی جدا، "up" دست بالا */
function sit(x, y, h, p, hands = 0, o = {}) {
  const c = mixc(p.col, "#000000", .17); if (o.seat !== 0) { g.fillStyle = o.sc || "#6d2630"; rr(x - h * .2, y - h * .62, h * .4, h * .66, h * .06); g.fill(); g.fillStyle = "rgba(255,255,255,.08)"; rr(x - h * .17, y - h * .59, h * .34, h * .1, h * .04); g.fill(); }
  person(x, y, h, { ...p, noarm: 1, ...o.p }); const Y = hands === 1 ? -h * .55 : hands ? -h * .52 : -h * .3, gx = hands === 1 ? .012 : hands ? .1 : .05;
  for (const s of [-1, 1]) { g.strokeStyle = c; g.lineWidth = h * .062; g.lineCap = "round"; g.beginPath(); g.moveTo(x + s * h * .08, y - h * .665); g.quadraticCurveTo(x + s * h * .2, y - h * .47, x + s * h * gx, y + Y); g.stroke(); dot(x + s * h * gx, y + Y, h * .036, "#e4b18c"); }
  if (hands === 1) for (const a of [-2.3, -1.57, -.84]) line([[x + Math.cos(a) * h * .075, y + Y + Math.sin(a) * h * .075], [x + Math.cos(a) * h * .125, y + Y + Math.sin(a) * h * .125]], h * .014, "#ffe9a8");
}
const empty = (x, y, h) => { g.fillStyle = "#6d2630"; rr(x - h * .2, y - h * .62, h * .4, h * .66, h * .06); g.fill(); g.fillStyle = "#54202a"; rr(x - h * .2, y - h * .16, h * .4, h * .2, h * .04); g.fill(); };
const floor = (y, lv) => { g.fillStyle = mixc("#0a1a1e", "#5a2415", lv); g.fillRect(0, y, W, H); };
const badge = (n, x, y, dash) => { if (dash) { g.save(); g.setLineDash([14, 12]); g.strokeStyle = "#ffe9a8"; g.lineWidth = 6; g.beginPath(); g.arc(x, y, 46, 0, 7); g.stroke(); g.restore(); } else dot(x, y, 46, "#ffe9a8"); text(num(n), x, y + 2, 56, { w: 850, c: dash ? "#ffe9a8" : "#5a2415", sh: 0 }); };
const crowd = (hands, hearts) => { for (let r = 0; r < 4; r++) { const h = 270 + r * 55, y = 900 + r * 175, n = 5 - (r > 1), st = W / n; for (let i = 0; i < n; i++) { const x = st * (i + .5) + (r % 2 ? 22 : -22), p = r === 3 && i === 1 ? YOU : r === 3 && i === 2 ? NEI : r === 3 && i === 0 ? ONE : REST[(i * 2 + r) % 5]; sit(x, y, h, p, hands); if (hearts) heart(x + h * .02, y - h * 1.1, h * .055); } } };
const row = (hands, gap, y = 1390, h = 560) => [REST[0], ONE, TWO, YOU, NEI].forEach((p, i) => { const x = 60 + i * 235; if (gap && i === 2) return empty(x, y, h); sit(x, y, h, p, hands[i] || 0); });
const spot = (x, w = 260) => { const G = g.createLinearGradient(0, 300, 0, 1450); G.addColorStop(0, "rgba(255,214,140,.05)"); G.addColorStop(1, "rgba(255,214,140,.38)"); g.fillStyle = G; g.beginPath(); g.moveTo(x - 40, 200); g.lineTo(x + 40, 200); g.lineTo(x + w, 1430); g.lineTo(x - w, 1430); g.fill(); };
window.UP = 230;
window.ART = [
  () => { hall(.25); g.fillStyle = "#f0c27a"; g.fillRect(90, 640, 900, 430); [[380, 1, TEAL], [540, -1, GOLD], [700, -1, PLUM]].forEach(([x, d, c], i) => person(x, 1062, 300, { col: c, hair: ["short", "long", "bun"][i], dir: d, bow: 1.4, lean: d * .4 })); for (const s of [0, 1]) for (let i = 0; i < 4; i++) { g.fillStyle = i % 2 ? "#a8322f" : "#c2433a"; g.fillRect(s ? 990 - (i + 1) * 58 : 90 + i * 58, 620, 60, 470); } g.fillStyle = "#8c2826"; g.fillRect(60, 590, 960, 70); g.fillStyle = "#3a1c14"; g.fillRect(40, 1066, 1000, 60); floor(1126, .2);
    [REST[0], NEI, REST[2], REST[1]].forEach((p, i) => person([90, 760, 990, 300][i], 1560, 480, { ...p, back: 1 })); person(530, 1600, 540, { ...YOU, back: 1 }); },
  () => { hall(.15); floor(1480, 0); sit(110, 1480, 640, REST[0], 0); sit(970, 1480, 640, NEI, 0); sit(540, 1560, 860, YOU, .5); heart(540, 630, 40); },
  () => { hall(.2); floor(1480, 0); sit(300, 1480, 640, YOU, 0); sit(740, 1500, 760, NEI, .5); heart(300, 790, 36); heart(740, 690, 42); g.save(); g.fillStyle = "#fff8ea"; rr(90, 590, 560, 110, 55); g.fill(); dot(610, 716, 15, "#fff8ea"); dot(646, 742, 9, "#fff8ea"); text("بقیه چرا دست نمی‌زنند؟", 370, 646, 46, { w: 800, c: "#4b2f57", sh: 0 }); g.restore(); },
  () => { hall(0); spot(295); floor(1400, 0); glow(295, 1080, 420, "#ffb35c", .45); row([0, 1, 0, 0, 0]); },
  () => { hall(.35); floor(1440, .2); sit(230, 1300, 560, ONE, 1); sit(540, 1370, 560, TWO, 1); sit(850, 1440, 560, YOU, .5); badge(1, 230, 660); badge(2, 540, 730); badge(3, 850, 800); },
  () => { hall(1); glow(540, 1000, 900, "#ffd58a", .5); crowd(1); },
  () => { hall(0); floor(1400, 0); row([0, 0, 0, 0, 0], 1); badge(2, 530, 940, 1); },
  () => { hall(0); spot(300, 230); floor(1400, 0); sit(300, 1400, 720, ONE, .5, { p: { bow: .9, dir: 1 } }); empty(660, 1400, 720); sit(980, 1400, 640, YOU, 0); badge(2, 660, 860, 1); },
  () => { hall(0); crowd(0, 1); },
  () => { hall(.1); floor(1400, 0); [REST[0], NEI, YOU, REST[2], REST[1]].forEach((p, i) => { const x = 120 + i * 210; sit(x, 1400, 520, p, 0, { seat: 0 }); line([[x, 850], [x, 800]], 5, "#ffb3a8", .6); glow(x, 730, 120, "#ff6f61", .35); heart(x, 730, 50); }); },
  () => { bg("#cfe3dc", "#f3dcb8"); g.fillStyle = "#fff"; rr(330, 600, 420, 220, 14); g.fill(); dot(540, 690, 40, "#ffd98a"); g.fillStyle = "#c9a56a"; g.fillRect(522, 726, 36, 26); const up = (x, h, p, u) => { person(x, 1330, h, { ...p, dir: 1, arm: u ? [h * .16, -h * 1.02] : [h * .1, -h * .36] }); }; up(150, 560, REST[0], 0); up(390, 580, ONE, 1); up(660, 580, YOU, 1); up(930, 560, NEI, 0); g.fillStyle = "#a5683a"; rr(20, 1180, 1040, 70, 20); g.fill(); g.fillStyle = "#8a5230"; g.fillRect(90, 1250, 40, 230); g.fillRect(950, 1250, 40, 230); badge(1, 390, 690 - 20); badge(2, 790, 690); },
  () => { hall(0); spot(540, 300); floor(1500, 0); for (let r = 0; r < 4; r++) for (let i = 0; i < 5 - (r > 1); i++) { const n = 5 - (r > 1), x = W / n * (i + .5) + (r % 2 ? 22 : -22), h = 270 + r * 55; empty(x, 960 + r * 165, h); } glow(540, 1330, 330, "#ffc45e", .5); }
];
})();
