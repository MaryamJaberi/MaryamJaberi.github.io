/* نه تصویر «آشنای دور»، چاپ ریسوگراف (مرجانی، سرمه‌ای، زرد روی کاغذ کرم): برای هر جمله یک صحنه. «تو» موی فرفری و لباس مرجانی دارد، هم‌کلاسی عینک و لباس زرد. */
(() => {
const { pth, el, rr, S, L, at, tube, hand, head, person, phone, bubble, cup, steam } = kit, P = "#F5EFE6", CO = "#E84A5F", NA = "#1D3557", YE = "#F2C14E", LB = "#9FC1C9", PK = "#F4B1AC", WH = "#FFFBF3";
Object.assign(K, { ink: NA, line: 0, skin: "#F0BFA2", shade: ([x, y, w, h], c) => { g.fillStyle = c === NA ? "rgba(159,193,201,.42)" : "rgba(29,53,87,.30)"; for (let j = 0, v = y; v < y + h; v += 11, j++) for (let u = x + (j % 2) * 5.5; u < x + w; u += 11) { const k = Math.max(0, ((u - x) / w * .75 + (v - y) / h * .55 - .52)); if (k > .02) { g.beginPath(); g.arc(u, v, Math.min(4.6, k * 7), 0, 7); g.fill(); } } } });
const YOU = { style: "curly", hair: NA, top: CO }, MATE = { style: "short", hair: "#7A3B2E", top: YE, glasses: 1, skin: "#E3A886" }, F = [{ style: "bob", hair: "#7A3B2E", top: LB }, { style: "short", hair: NA, top: PK, beard: 1, skin: "#E3A886" }, { style: "bun", hair: NA, top: NA, skin: "#F0BFA2" }, { style: "long", hair: "#B5562B", top: LB }, { style: "short", hair: "#B5562B", top: NA }];
const paper = (c = P) => { g.fillStyle = c; g.fillRect(0, 0, W, H + 240); };
const sun = (x, y, r, c) => S(el(x, y, r), c, { sh: [x - r, y - r, 2 * r, 2 * r] });
/* آگهی کار: کیف کوچک و دو خط */
const ad = (x, y, s, c = WH, r = 0) => at(x, y, s, r, () => { S(rr(-150, -70, 300, 140, 22), c, { flat: 1 }); S(rr(-122, -26, 84, 62, 10), CO, { sh: [-122, -26, 84, 62] }); L("M-96,-26 v-18 h32 v18", CO, 9); L("M-8,-22 h124 M-8,14 h84", NA, 13); });
const T = (t, x, y, s, c = NA, w = 800) => text(t, x, y, s, { c, w, sh: 0 });
const mini = (o, x, y, s) => { g.save(); g.beginPath(); g.arc(x, y - 92 * s, 176 * s, 0, 7); g.clip(); g.fillStyle = o.bg || WH; g.fillRect(x - 300 * s, y - 400 * s, 600 * s, 600 * s); person(x, y + 40 * s, s, { ...o, long: 300 }); g.restore(); };
window.UP = 0;
window.ART = [
  () => {                                                 // ۱. پیام به پنج دوست
    paper("#FBE3D6"); sun(540, 1120, 470, PK); [[170, 760], [345, 660], [540, 625], [735, 660], [910, 760]].forEach(([x, y], i) => { L(`M${540 + (x - 540) * .25},1000 L${x},${y + 90}`, CO, 7); mini({ ...F[i], bg: [YE, WH, YE, WH, YE][i] }, x, y + 50, .5); });
    person(540, 1130, 1.12, { ...YOU, mood: "smile", look: [0, 8], arms: [[-1, -250, 330, -56, 330, .1], [1, 250, 330, 66, 330, 3]], props: () => phone(4, 300, .52, 0, WH, () => { S(rr(-84, -150, 168, 90, 20), PK, { flat: 1 }); S(rr(-84, -40, 120, 60, 20), LB, { flat: 1 }); }) });
  },
  () => {                                                 // ۲. پنج جوابِ یک‌جور
    paper(LB); sun(540, 1040, 560, "#C3DADD"); phone(540, 1040, 2.05, 0, P, null, NA);
    F.forEach((f, i) => { const y = 735 + i * 152; mini({ ...f, bg: i % 2 ? YE : WH }, 412, y + 34, .32); ad(610, y, .82); });
    at(262, 1240, 1.7, 0, () => { tube("M-160,240 Q-110,120 0,20", 78, CO); hand(6, 6, -.6); }); at(822, 1240, [-1.7, 1.7], 0, () => { tube("M-160,240 Q-110,120 0,20", 78, CO); hand(6, 6, -.6); });
  },
  () => {                                                 // ۳. همه دور یک میز، یک فکر
    paper("#DCE9E8"); bubble(540, 700, 760, 230, WH, null); sun(400, 850, 26, WH); sun(660, 850, 26, WH); sun(540, 866, 20, WH); ad(540, 700, 1.25);
    person(250, 1110, .74, { ...F[0], look: [6, -10] }); person(830, 1110, .74, { ...F[1], look: [-6, -10] }); person(540, 1090, .78, { ...F[3], look: [0, -12] }); person(120, 1290, .84, { ...F[2], look: [10, -10], top: YE }); person(960, 1290, .84, { ...F[4], look: [-10, -10] }); person(540, 1310, .9, { ...YOU, look: [0, -12] });
    S(pth("M-160,1560 C-160,1360 1240,1360 1240,1560 V2200 H-160 Z"), NA, { sh: [-160, 1410, 1400, 760] }); cup(300, 1500, .7, WH); cup(790, 1500, .7, YE); cup(545, 1545, .7, PK);
  },
  () => {                                                 // ۴. خیابان؛ هم‌کلاسی قدیمی دست تکان می‌دهد
    paper("#FCE9B8"); sun(780, 760, 170, CO); [[-20, 760, 210, LB], [200, 860, 170, PK], [660, 900, 150, LB], [820, 800, 280, NA]].forEach(([x, y, w, c]) => { S(rr(x, y, w, 700, 6), c, { sh: [x, y, w, 700] }); for (let r = 0; r < 4; r++) for (let q = 0; q < Math.floor(w / 66); q++) S(rr(x + 24 + q * 62, y + 44 + r * 96, 34, 50, 4), c === NA ? YE : WH, { flat: 1 }); });
    S(pth("M0,1400 H1080 V2200 H0 Z"), "#E8D9C3", { flat: 1 }); person(300, 1160, .98, { ...YOU, mood: "open", look: [14, 0], tilt: .05, arms: [[1, 280, 260, 200, 380, .8]], props: () => { L("M-120,40 L110,470", NA, 22); S(rr(60, 400, 190, 150, 20), NA, { sh: [60, 400, 190, 150] }); } });
    person(800, 1140, .98, { ...MATE, mood: "smile", look: [-14, 0], tilt: -.05, arms: [[-1, -270, 60, -250, -150, -1.7]] }); L("M476,870 l-30,-34 M462,936 h-46 M610,836 l10,-46", NA, 12);
  },
  () => {                                                 // ۵. «یک نفر لازم داریم»
    paper(YE); sun(300, 1180, 420, "#F7D684"); bubble(560, 700, 860, 230, WH, 780, 930); T("«یک نفر لازم داریم.»", 560, 698, 84);
    person(800, 1210, 1.12, { ...MATE, top: LB, mood: "open", look: [-12, 4], tilt: -.06, arms: [[-1, -300, 260, -230, 120, -1.1]] }); person(270, 1250, 1.05, { ...YOU, mood: "smile", look: [16, -8], tilt: .06, blush: 1 });
  },
  () => {                                                 // ۶. دو جمع جدا؛ خبر فقط در یکی
    paper(NA); sun(300, 820, 250, CO); sun(770, 1270, 270, YE);
    const ring = (cx, cy, r, L6) => L6.forEach((o, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / L6.length; mini({ ...o, bg: P }, cx + Math.cos(a) * r, cy + Math.sin(a) * r + 26, .36); });
    ring(300, 820, 168, [{ ...YOU }, ...F.slice(0, 5)]); ring(770, 1270, 186, [{ ...F[4], hair: "#7A3B2E", top: CO }, { ...F[0], hair: NA, top: PK }, { ...F[1], beard: 0, top: LB, hair: "#B5562B" }, { ...F[3], hair: NA, top: CO }, MATE, { ...F[2], hair: "#7A3B2E", top: LB }]);
    ad(770, 1270, .62); T("؟", 300, 820, 150, P); g.save(); g.setLineDash([4, 34]); L("M90,1200 Q470,1010 1000,860", LB, 12); g.restore();
  },
  () => {                                                 // ۷. پل میان دو جزیره، خبر از رویش رد می‌شود
    paper("#CFE3E3"); sun(540, 740, 150, YE); for (let i = 0; i < 9; i++) L(`M-20,${1290 + i * 44} ${Array.from({ length: 10 }, (_, k) => `q30,${i % 2 ? 18 : -18} 60,0 t60,0`).join(" ")}`, i % 2 ? "#8DB4BD" : "#B5D2D5", 10);
    S(pth("M-60,1500 C-60,1180 60,1130 180,1130 C320,1130 370,1220 390,1500 Z"), CO, { sh: [-60, 1130, 450, 370] }); S(pth("M690,1500 C710,1220 780,1130 920,1130 C1060,1130 1140,1190 1140,1500 Z"), NA, { sh: [690, 1130, 450, 370] });
    L("M250,1170 Q540,900 830,1170", NA, 34); L("M250,1170 Q540,900 830,1170", YE, 16); for (let i = 1; i < 8; i++) { const t = i / 8, x = 250 + 580 * t, y = (1 - t) ** 2 * 1170 + 2 * t * (1 - t) * 900 + t * t * 1170; L(`M${x},${y} V1210`, NA, 8); }
    person(90, 1050, .4, { ...F[0], long: 220 }); person(260, 1050, .4, { ...YOU, long: 220, mood: "smile", look: [12, 0], arms: [[1, 280, 60, 300, -60, -.9]] }); person(175, 1080, .42, { ...F[1], long: 200 }); person(1000, 1050, .4, { ...F[3], top: CO, long: 220 }); person(820, 1050, .4, { ...MATE, long: 220, mood: "smile", look: [-12, 0], arms: [[-1, -280, 60, -300, -60, -2.2]] }); person(910, 1080, .42, { ...F[4], top: PK, long: 200 }); ad(540, 930, .72, WH, -.05);
  },
  () => {                                                 // ۸. پیام «سلام، چه خبر؟»
    paper("#F7C9C1"); sun(540, 1040, 520, "#F9DAD2"); phone(520, 1040, 2.05, -.05, P, () => { S(rr(-104, -200, 208, 62, 0), YE, { flat: 1 }); mini({ ...MATE, bg: WH }, 66, -160, .13); }, NA);
    at(520, 1040, 1, -.05, () => { bubble(0, -90, 370, 150, CO, null); T("سلام،", 0, -122, 54, WH); T("چه خبر؟", 0, -58, 54, WH); S(rr(-186, 250, 372, 96, 48), WH, { flat: 1 }); S(el(-128, 298, 42), CO, { flat: 1 }); L("M-112,298 h-34 m14,-16 l-16,16 l16,16", WH, 9); });
    at(360, 1390, 1.75, -1.15, () => { tube("M-480,60 Q-180,40 -20,4", 86, CO); hand(-6, 0); tube("M20,-6 L66,-4", 26, K.skin); });
  },
  () => {                                                 // ۹. دو خوشه و یک خط
    paper(P); const net = (cx, cy, n, r, c) => { const q = Array.from({ length: n }, (_, i) => [cx + Math.cos(i * 6.283 / n + .4) * r * (i % 2 ? .82 : 1), cy + Math.sin(i * 6.283 / n + .4) * r]); q.forEach((a, i) => q.forEach((b, j) => j > i && (i + j) % 3 && L(`M${a} L${b}`, c + "66", 5))); return q; };
    const a = net(290, 960, 7, 170, CO), b = net(790, 1230, 7, 180, NA); L(`M${a[0]} L${b[4]}`, NA, 20); L(`M${a[0]} L${b[4]}`, YE, 10); a.forEach(([x, y], i) => sun(x, y, i ? 30 : 44, CO)); b.forEach(([x, y], i) => sun(x, y, i === 4 ? 44 : 30, i === 4 ? YE : NA));
  }
].map(f => () => { g.save(); g.translate(0, -230); f(); g.restore(); g.save(); g.globalCompositeOperation = "multiply"; let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647; for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(90,70,60,${r() * .16})`; g.fillRect(r() * W, r() * H, 3, 3); } g.restore(); g.save(); for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(255,250,240,${r() * .3})`; g.fillRect(r() * W, r() * H, 3, 3); } g.restore(); });
})();
