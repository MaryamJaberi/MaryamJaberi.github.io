/* ۶ تا ۱۰: تحریف ترجیحات، درماندگی و کنترل، نشخوار، غار افلاطون، مدل شلینگ */
const COATS = [RED, TEAL, GOLD, PLUM, SLATE, OLIVE], HAIRS = ["bun", "short", "long"];
const CR = rnd(5), CROWD = []; for (let r = 0; r < 7; r++) for (let c = 0; c < 6; c++) CROWD.push({ x: 85 + c * 167 + (r % 2) * 40 - 20 + (CR() - .5) * 26, y: 900 + r * 135, r, c, col: COATS[Math.floor(CR() * 6)], hair: HAIRS[Math.floor(CR() * 3)], th: 0, t: 1e9 });
const ME = CROWD[3 * 6 + 2], NB = CROWD[3 * 6 + 3];
(() => {                                              // آبشار آستانه‌ها: هر کس وقتی می‌آید که به‌اندازهٔ آستانه‌اش آمده باشند
  const others = CROWD.filter(p => p !== ME); const ord = others.map((p, i) => [CR(), p]).sort((a, b) => a[0] - b[0]).map(z => z[1]); ord.forEach((p, i) => p.th = 1 + Math.floor(i * .93)); ME.th = 0;
  let out = 0, now = 20.6; for (let k = 0; k < 60 && out < CROWD.length; k++) { const w = CROWD.filter(p => p.t > 1e8 && p.th <= out); w.forEach((p, i) => p.t = now + i * .05); out += w.length; now += out < 4 ? 1.15 : out < 10 ? .45 : .16; }
})();
FILMS.crowd = {
  T: 46.5, view: [.85, 40, -20], accent: "#7fd8c0", coat: TEAL, name: ["تحریف ترجیحات", "Preference falsification"], topic: "soc",
  def: ["گفتن چیزی که باور نداری، چون گفتن حقیقت هزینه دارد.", "Saying what you don't believe, because the truth has a price."],
  src: ["تیمور کوران، ۱۹۹۱ و ۱۹۹۵", "Timur Kuran, 1991 and 1995"],
  cap: [[.4, 3.4, "جلسه است. می‌پرسند:\n«همه موافق‌اید؟»", "Everyone agrees."], [4, 7, "تو موافق نیستی.\nولی ساکتی.", "You don't.\nBut you stay quiet."], [7.6, 10.6, "فکر می‌کنی تنهایی.", "You think you're the only one."], [11.2, 14.4, "نفر کناری هم\nهمین فکر را می‌کند.", "So does the person\nnext to you."], [15, 18.2, "و کناری‌اش.\nو کناری‌اش.", "And the next one.\nAnd the next."], [18.9, 22, "تا یک نفر می‌گوید:\n«من موافق نیستم.»", "Until one person…"], [23.4, 27.2, "هر کس منتظر\nچند نفر دیگر بود.", "Each was waiting\nfor a few others."], [29.4, 33.4, "معلوم شد خیلی‌ها\nمثل تو بودند.", "Yesterday, no one\nwould have believed it."], [34, 39.8, "سکوت جمع\nنشانهٔ رضایت نیست.", "A silent crowd\nis not a crowd that agrees."]],
  music: { ch: [[45, 52, 57, 64], [41, 53, 57, 60], [48, 55, 60, 64], [43, 55, 59, 62]], warm: 22, dyn: [[0, .5], [12, .4], [20, .3], [28, 1.1], [46, .8]] },
  cues: [[4.4, "heart"], [5.6, "heart"], [6.8, "heart"], [12, "chime"], [15.4, "tick"], [16, "tick"], [16.5, "tick"], [20.6, "chime"], ...CROWD.slice().sort((a, b) => a.t - b.t).filter((_, i) => i && i % 3 == 0).map(p => [p.t, "pop"]), [28.6, "rise"]],
  draw(t) {
    const day = P(t, 26, 31); bg(mixc("#2a2d38", "#2b5c7a", day), mixc("#3a3b45", "#f2b98a", day)); hill(840, 20, 1, mixc("#30323d", "#7a7f96", day)); g.fillStyle = mixc("#292b34", "#4a5a6c", day); g.fillRect(0, 870, W, H);
    const foc = env(t, 3.8, 19.5, .8), foc2 = P(t, 11, 12), wave = lin(t, 14.8, 17.6) * 1100, hide = 1 - P(t, 18, 19.4);
    for (const p of CROWD) {
      const on = P(t, p.t, p.t + .5), isM = p === ME, isN = p === NB, d = Math.hypot(p.x - ME.x, p.y - ME.y), inner = hide * (isM ? P(t, 4, 5) : isN ? P(t, 11.4, 12.4) : cl((wave - d) / 60));
      const lit = isM ? 1 : isN ? foc2 : cl((wave - d) / 60); const dk = foc * (1 - lit) * .55 * (1 - on), hop = on < 1 && on > 0 ? Math.sin(on * 3.14) * 20 : 0;
      person(p.x, p.y - hop, 250, { col: mixc("#7d808c", p.col, Math.max(on, inner * .9)), sc: mixc("#9a9da8", "#f5dfae", on), skin: mixc("#b5aeb0", "#e4b18c", Math.max(on, inner)), hair: p.hair, dark: dk, night: "#1c1e27", light: on > .02 ? on * .5 : null, dir: 1, arm: on > .02 ? [70, -190 - 14 * Math.sin(t * 3 + p.x)] : null });
      if (on < .98) { g.save(); g.globalAlpha = (1 - on) * (1 - dk); const cy = p.y - 275 - hop; line([[p.x + 34, p.y - 120], [p.x + 34, cy]], 7, "#55575f"); g.fillStyle = "#e9e6df"; rr(p.x - 14, cy - 52, 96, 62, 10); g.fill(); line([[p.x + 14, cy - 22], [p.x + 28, cy - 8], [p.x + 54, cy - 38]], 8, "#55575f"); g.restore(); }
      if (inner > .05 && on < .5) glow(p.x, p.y - 120, 95, "#7fd8c0", inner * .75);
    }
  }
};
FILMS.step = {
  T: 47, view: [1, 0, -260], accent: "#9fd28a", name: ["کنترل آموختنی است", "Control can be learned"], topic: "psy",
  def: ["بی‌حرکت ماندن پس از رنج طولانی، پاسخ پیش‌فرض مغز است. چیزی که یاد می‌گیریم، «اثر داشتن» است.", "Going still after long pain is the brain's default. What we learn is that our actions can matter."],
  src: ["بازنگری «درماندگی آموخته‌شده»: مایر و سلیگمن، ۲۰۱۶", "Learned helplessness revisited: Maier & Seligman, 2016"],
  cap: [[.4, 3.2, "دنبال کار گشتی.\nنشد.", "You tried. It didn't work."], [3.8, 7.4, "دوباره. نشد.\nدوباره. نشد.", "Again. No.\nAgain. No."], [8, 10.8, "پس نشستی.", "So you sat down."], [11.4, 15, "یک شب،\nمانع از سر راه رفت.", "One night,\nthe wall was taken away."], [15.6, 18.8, "ولی تو هنوز نشسته‌ای.", "But you're still sitting."], [19.4, 23.6, "این ضعف نیست.\nمغز بعد از رنج طولانی\nبی‌حرکت می‌ماند.", "This is not weakness.\nAfter long pain,\nthe brain goes still."], [24.2, 27.4, "راه بیرون، یک تصمیم\nبزرگ نیست.", "The way out\nisn't a big decision."], [28, 31.4, "یک کار کوچک است:\nشستن همین یک ظرف.", "It's one small thing\nyou finish."], [32, 34.8, "بعد جواب دادن\nبه یک پیام.", "Then another."], [35.4, 40.2, "هر قدم به مغزت می‌گوید:\nکار من اثر دارد.", "Each step tells your brain:\nwhat I do matters."]],
  music: { ch: [[45, 52, 57, 60], [43, 50, 55, 59], [41, 48, 57, 60], [48, 55, 60, 64]], warm: 27.5, dyn: [[0, .6], [9, .35], [24, .4], [30, .8], [36, 1.1], [47, .8]] },
  cues: [[2.2, "thump"], [5, "thump"], [6.9, "thump"], [12.6, "whoosh"], [28.9, "step"], [29, "chime"], [32.3, "chime"], [33.6, "chime"], [34.7, "chime"], [35.7, "chime"], [36.6, "chime"], [35.4, "rise"]],
  draw(t) {
    const dawn = P(t, 27, 38), wall = 1 - P(t, 12.2, 14.2); bg(mixc("#131a2c", "#4c6f96", dawn), mixc("#25304a", "#f6c08c", dawn)); stars(t, .5 * (1 - dawn)); if (dawn) { glow(880, 1180 - 180 * dawn, 520, "#ffe2a8", .7 * dawn); dot(880, 1240 - 230 * dawn, 82, "#fff1cf", dawn); }
    hill(1250, 40, 3, mixc("#1b2438", "#a77f86", dawn)); hill(1340, 30, 5, mixc("#161e30", "#7b8f7a", dawn)); g.fillStyle = mixc("#0f1524", "#3f5a4e", dawn); g.fillRect(0, 1590, W, H);
    const go = 200 * P(t, 28.3, 29) + 100 * P(t, 32, 32.6) + 85 * P(t, 33.3, 33.9) + 75 * P(t, 34.4, 35) + 65 * P(t, 35.4, 36) + 55 * P(t, 36.3, 37);
    const hit = k => { const p = lin(t, k - .7, k); return t < k ? p * p : 1 - P(t, k, k + .8); }, b = Math.max(hit(2.2), hit(5), hit(6.9)), sit = P(t, 8, 8.8) * (1 - P(t, 27.4, 28.2)), sx = 250 + 130 * b * (t < 7.8 ? 1 : 0);
    [420, 520, 605, 680, 745, 800].forEach((x, i) => { const at = [28.9, 32.5, 33.8, 34.9, 35.9, 36.8][i], a = P(t, at - .1, at + .5); if (a) { glow(x + 30, 1600, 130, "#d9f0a0", .55 * a); g.save(); g.globalAlpha = a; g.fillStyle = "#e8f3b8"; g.beginPath(); g.ellipse(x + 30, 1606, 52 - i * 3, 13, 0, 0, 7); g.fill(); line([[x + 62, 1596], [x + 62, 1596 - 60 * a]], 6, "#8fc27a"); dot(x + 62, 1530 + 60 * (1 - a), 16, ["#f3a3a0", "#ffd98a", "#f7f1e6"][i % 3]); g.restore(); } });
    if (wall > 0) { const s = Math.max(...[2.2, 5, 6.9].map(k => t > k ? Math.exp(-(t - k) * 6) * Math.sin((t - k) * 50) : 0)) * 10, up = (1 - wall) * -190; g.save(); g.globalAlpha = wall; g.beginPath(); g.rect(0, 0, W, 1592); g.clip(); for (let r = 0; r < 12; r++) for (let c = 0; c < 2; c++) { g.fillStyle = ["#59627e", "#4d5570", "#636c8a"][(r * 2 + c * 5) % 3]; rr(455 + c * 92 - (r % 2) * 40 + s + 40, 1592 - (r + 1) * 66 + up, 88, 62, 8); g.fill(); } g.restore(); }
    person(sx + go, 1610, 460, { sit, bow: .9 * sit + .25 * (1 - P(t, 35, 37)) * P(t, 27, 28), dir: 1, dark: .5 * P(t, 7, 9) * (1 - P(t, 28, 34)), walk: (b > .02 && b < .98 && t < 8) || (t > 28.2 && t < 37 && Math.sin(t * 5) > -.6) ? t : 0, arm: b > .75 && t < 7.8 ? [100, -330] : null });
  }
};
FILMS.loop = {
  T: 45.5, view: [.85, 60, -20], accent: "#c3a6f0", coat: PLUM, name: ["نشخوار فکری", "Rumination"], topic: "psy",
  def: ["چرخیدن دور علت ناراحتی، بی‌آنکه به کاری برسد. حال بد را طولانی‌تر می‌کند.", "Circling the cause of the hurt without reaching any action. It makes low mood last longer."],
  src: ["نولن‌هوکسما، ۱۹۹۱. درمان متمرکز بر نشخوار: واتکینز", "Nolen-Hoeksema, 1991. Rumination-focused therapy: Watkins"],
  cap: [[18, 21.8, "هزار قدم رفته‌ای.\nهنوز همان‌جایی.", "A thousand steps.\nStill in the same place."], [22.4, 25.6, "این فکر کردن نیست.\nچرخیدن است.", "This isn't thinking.\nIt's circling."], [26.2, 29.2, "به‌جای «چرا این‌طور شد؟»", "Instead of\n“Why did this happen?”"], [29.6, 33.2, "بپرس: «قدم بعدی چیست؟»", "ask: “What is\nthe next step?”"], [33.8, 38.8, "کوچک. مشخص.\nهمین امروز.", "Small. Specific.\nToday."]],
  music: { ch: [[45, 57, 60, 64], [45, 56, 60, 64], [45, 55, 60, 64], [45, 54, 60, 62]], warm: 29.5, dyn: [[0, .5], [16, 1], [17.6, .15], [22, .3], [31, .9], [45, .8]] },
  cues: [.5, 3, 5.4, 7.5, 9.3, 10.8, 12.1, 13.2, 14.1, 14.8, 15.4, 15.9, 16.4, 16.8].map(x => [x, "tick"]).concat([[17.6, "thump"], [30, "chime"], [33.8, "rise"]]),
  draw(t) {
    const w = P(t, 29.4, 33.5), sp = t < 17.6 ? t * (.5 + t * .075) : 17.6 * (.5 + 17.6 * .075) + .25 * (t - 17.6); bg(mixc("#1f1830", "#5a5f9a", w), mixc("#3a2a4c", "#f3b59c", w)); if (w) { glow(540, 1010, 620, "#ffe0b0", .7 * w); dot(540, 1070, 90, "#fff1d6", w); }
    g.fillStyle = mixc("#2a1f38", "#7f9a78", w); g.fillRect(0, 1090, W, H); hill(1090, 14, 2, mixc("#2a1f38", "#7f9a78", w));
    const deep = lin(t, 0, 17.6), cx = 540, cy = 1420, rx = 350, ry = 150;
    g.save(); g.globalAlpha = 1 - .75 * w; for (let i = 0; i < 6; i++) { g.strokeStyle = mixc("#2a1f38", "#0f0a18", deep * (i + 1) / 6); g.lineWidth = 70 - i * 9; g.beginPath(); g.ellipse(cx, cy + i * deep * 5, rx, ry, 0, 0, 7); g.stroke(); } g.restore();
    if (w) { g.save(); g.globalAlpha = w; g.fillStyle = "#f0dcae"; g.beginPath(); g.moveTo(440, H); g.quadraticCurveTo(560, 1400, 532, 1092); g.lineTo(548, 1092); g.quadraticCurveTo(640, 1400, 700, H); g.fill(); g.restore(); }
    const an = sp + 1.2, go = P(t, 31, 40), px = mix(cx + Math.cos(an) * rx, 565, P(t, 29.4, 31)), py = mix(cy + Math.sin(an) * ry, 1560, P(t, 29.4, 31)) - 330 * go, sc = .82 + .2 * (py - cy) / ry * .6;
    person(px, py + 14 * deep * (1 - w), mix(330 * sc, 210, go), { col: PLUM, bow: 1.1 * (1 - w), dir: Math.sin(an) > 0 ? -1 : 1, back: w > .6 ? 1 : 0, walk: t < 17.6 || t > 29.4 ? t * (1 + deep * .8) : t * .5, dark: .25 * (1 - w) });
    const A = [["چرا آن حرف را زدم؟", "Why did I say that?"], ["کاش نمی‌گفتم.", "I wish I hadn't."]], ts = [.5, 3, 5.4, 7.5, 9.3, 10.8, 12.1, 13.2, 14.1, 14.8, 15.4, 15.9, 16.4, 16.8, 17.6];
    for (let i = 0; i < 14; i++) { const a = P(t, ts[i], ts[i] + .25) * (1 - P(t, 17.5, 17.75)) * (t > ts[i + 1] ? .28 + .3 * lin(t, 11, 17) : 1); if (a) { const k = i < 4 ? 0 : 1, r = rnd(i * 97 + 3); text(L(...A[i % 2]), 540 + (r() - .5) * 420 * k, 330 + (i % 5) * 125 + (r() - .5) * 60 * k, i < 4 ? 80 : 56 + r() * 40, { a, w: 700, c: i % 2 ? "#e3cffb" : "#f7f1e6" }); } }
  }
};
const birdS = (x, y, s, c, t, a = 1) => { const f = Math.sin(t * 7) * .6; g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.fillStyle = c; g.beginPath(); g.moveTo(-60, 0); g.quadraticCurveTo(-20, -26, 26, -12); g.lineTo(62, -20); g.lineTo(34, 6); g.quadraticCurveTo(0, 26, -60, 0); g.fill(); g.beginPath(); g.moveTo(-14, -8); g.quadraticCurveTo(-30, -70 * f - 24, -62, -84 * f - 10); g.quadraticCurveTo(6, -60 * f - 10, 18, -8); g.fill(); g.restore(); };
const treeS = (x, y, s, c, a = 1) => { g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.fillStyle = c; g.fillRect(-9, -90, 18, 90); [[0, -150, 58], [-42, -118, 42], [42, -118, 42]].forEach(q => { g.beginPath(); g.arc(q[0], q[1], q[2], 0, 7); g.fill(); }); g.restore(); };
const horseS = (x, y, s, c, t, a = 1) => { g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.fillStyle = c; g.beginPath(); g.ellipse(0, -78, 66, 30, 0, 0, 7); g.fill(); g.beginPath(); g.moveTo(34, -90); g.lineTo(78, -158); g.lineTo(88, -172); g.lineTo(96, -154); g.lineTo(124, -128); g.lineTo(114, -112); g.lineTo(88, -124); g.lineTo(62, -64); g.fill(); [-48, -34, 34, 48].forEach((q, i) => line([[q, -66], [q + Math.sin(t * 5 + i * 1.8) * 16, 0]], 12, c)); line([[-62, -88], [-92, -50]], 12, c); g.restore(); };
const parade = (t, y, s, c, a) => { const m = o => ((t * 90 + o) % 1300) - 130; treeS(m(0), y, s * 1.5, c, a); horseS(m(430), y, s * 1.35, c, t, a); birdS(m(860), y - 210, s * 1.6, c, t, a); };
FILMS.cave = {
  T: 48, accent: "#ff9d57", coat: GOLD, name: ["تمثیل غار", "The allegory of the cave"], topic: "phil",
  def: ["گاهی چیزی که «واقعیت» می‌نامیم، فقط سایه‌ای است که جلوی چشممان گذاشته‌اند.", "Sometimes what we call reality is only the shadow placed in front of us."],
  src: ["افلاطون، جمهور، کتاب هفتم", "Plato, Republic, Book VII"],
  cap: [[.4, 3.6, "همهٔ عمرت\nفقط این را دیده‌ای.", "All your life,\nthis is all you've seen."], [4.2, 7, "پس اسمش را گذاشته‌ای:\nدنیا.", "So you call it\nthe world."], [7.8, 10.8, "یک روز سرت را\nبرمی‌گردانی.", "One day\nyou turn your head."], [11.6, 15, "یک آتش.\nو چند مقوای بریده.", "A fire.\nAnd a few paper cut-outs."], [15.6, 18.6, "نور چشمت را می‌زند.\nمی‌خواهی برگردی.", "The light hurts.\nYou want to turn back."], [19.2, 21.8, "ولی بالا می‌روی.", "But you climb."], [23, 27, "و آسمان را می‌بینی.", "And you see the sky.", { c: "#fff" }], [28.2, 31.2, "برمی‌گردی که بگویی.\nباور نمی‌کنند.", "You go back to tell them.\nThey don't believe you."], [32.4, 41.4, "حالا بپرس:\nسایه‌های من کدام‌اند؟", "Now ask:\nwhich shadows are mine?"]],
  music: { ch: [[40, 52, 55, 59], [38, 50, 57, 62], [45, 52, 57, 60], [43, 55, 59, 62]], warm: 21.8, dyn: [[0, .5], [11, .7], [19, .5], [23, 1.2], [28, .5], [34, .7], [48, .8]] },
  cues: [[7.8, "whoosh"], [11.2, "low"], [15.8, "low"], [19.4, "step"], [20, "step"], [20.6, "step"], [21.8, "rise"], [23, "chime"], [27.6, "whoosh"], [32.8, "low"], [35, "chime"]],
  draw(t) {
    const wallScene = k => { const fl = .9 + .06 * Math.sin(t * 8) + .05 * Math.sin(t * 19); bg("#1c0f10", "#120a0c"); glow(540, 1010, 720, "#e8793a", .62 * fl); glow(540, 1010, 420, "#ffb469", .35 * fl); g.save(); g.beginPath(); g.ellipse(540, 1000, 520, 360, 0, 0, 7); g.clip(); parade(t, 1190, 1 + .02 * Math.sin(t * 8), "#2a1210", .85); g.restore();
      g.fillStyle = "#0d0709"; g.beginPath(); g.moveTo(0, 1480); g.quadraticCurveTo(540, 1420, W, 1480); g.lineTo(W, H); g.lineTo(0, H); g.fill();
      [140, 340, 740, 940].forEach((x, i) => person(x, 1680, 440, { sit: 1, back: 1, col: ["#3a2a33", "#2f3238", "#3b3029", "#33293a"][i], sc: "#4a3a38", skin: "#3a2826", hair: HAIRS[i % 3], dir: i % 2 ? 1 : -1 })); };
    const outA = P(t, 21.8, 23.2) * (1 - P(t, 27.2, 28.2)), turn = P(t, 7.8, 11) * (1 - P(t, 27.6, 27.7)), ph = P(t, 32.4, 35);
    if (t < 11.2 || (t > 27.4 && ph < 1)) { g.save(); g.translate(-1080 * (t < 20 ? turn : 0), 0); wallScene(); if (t < 20) person(540, 1690, 470, { sit: 1, back: turn < .15 ? 1 : 0, col: GOLD, dir: 1 }); else person(540, 1690, 520, { back: 0, col: GOLD, light: .5, dir: 1, arm: [110, -330 - 20 * Math.sin(t * 3)] }); g.restore(); }
    if (t > 7.6 && t < 23.4) { const up = P(t, 19.2, 22.4); g.save(); g.translate(1080 * (1 - turn), 0); g.beginPath(); g.rect(0, 0, W, H); g.clip(); bg("#2a1412", "#160b0c"); const fl = 1 + .08 * Math.sin(t * 9) + .05 * Math.sin(t * 21); g.translate(0, 500 * up);
      g.fillStyle = "#3d1f17"; g.beginPath(); g.moveTo(250, 1290); for (let i = 0; i < 12; i++) { g.lineTo(250 + i * 72, 1290 - (i + 1) * 80); g.lineTo(322 + i * 72, 1290 - (i + 1) * 80); } g.lineTo(W + 80, 1290); g.fill();
      glow(700, 1130, 800 * fl, "#ff8a3c", .75); g.fillStyle = "#3a1d18"; g.fillRect(0, 1290, W, 60); g.fillStyle = "#1a0d0d"; g.fillRect(0, 1350, W, 1000);
      for (let i = 0; i < 3; i++) { const w = [92, 62, 32][i] * fl, hh = [270, 190, 110][i] * (1 + .1 * Math.sin(t * 11 + i)); g.fillStyle = ["#e8652c", "#ffa640", "#ffe39a"][i]; g.beginPath(); g.moveTo(700 - w, 1290); g.quadraticCurveTo(700 - w * 1.1, 1290 - hh * .5, 700 + Math.sin(t * 7) * 14, 1290 - hh); g.quadraticCurveTo(700 + w * 1.1, 1290 - hh * .5, 700 + w, 1290); g.fill(); }
      const m = o => ((t * 90 + o) % 1300) - 130; [[0, treeS], [430, horseS], [860, birdS]].forEach(([o, f], i) => { line([[m(o), 1230], [m(o), 1430]], 9, "#8a5a3a"); f(m(o), i == 2 ? 1180 : 1240, .8, "#d9b48a", i == 0 ? 1 : t * .01); }); g.fillStyle = "#2c1614"; g.fillRect(0, 1380, W, 90);
      if (up) glow(960, 380, 700, "#dff1ff", .9 * up);
      const cl_ = P(t, 19.2, 22); person(200 + cl_ * 640, 1690 - cl_ * 1180, 420, { col: GOLD, dir: 1, walk: t > 19.2 ? t : 0, arm: t > 15.4 && t < 19 ? [30 * 1, -355] : null, lean: -.5 * env(t, 15.4, 19) }); g.restore(); }
    if (outA) { g.save(); g.globalAlpha = outA; bg("#4f9bd0", "#f9dcae"); glow(780, 760, 700, "#fff3c8", .9); dot(780, 760, 110, "#fffbe8"); hill(1300, 40, 1, "#8fb58c"); hill(1420, 30, 3, "#6b9a74"); hill(1560, 20, 5, "#4b7d62"); treeS(200, 1470, 2, "#3b6b50"); treeS(930, 1420, 1.3, "#4a7d5c"); horseS(720 + t * 4, 1540, .9, "#7a4a34", t); for (let i = 0; i < 4; i++) birdS(((t * 110 + i * 330) % 1400) - 150, 690 + i * 75 + Math.sin(t + i) * 20, .8 - i * .1, "#fdf8ec", t + i); person(430, 1700, 430, { col: GOLD, dir: 1, arm: [70, -400 - 6 * Math.sin(t * 2)] }); g.fillStyle = `rgba(255,252,240,${1 - P(t, 22.6, 24.2)})`; g.fillRect(0, 0, W, H); g.restore(); }
    if (ph) { g.save(); g.globalAlpha = P(t, 32.4, 33.2); bg("#141a2c", "#0c0f1a"); g.restore(); const s = mix(1.6, .5, ph); g.save(); g.globalAlpha = P(t, 32.4, 33); g.translate(540, mix(1080, 960, ph)); const pw = 460 * s * 1.35, phh = 900 * s * 1.1; glow(0, 0, 640, "#ff9d57", .5); g.fillStyle = "#05060a"; rr(-pw / 2 - 16, -phh / 2 - 16, pw + 32, phh + 32, 58); g.fill(); rr(-pw / 2, -phh / 2, pw, phh, 44); g.clip(); g.fillStyle = "#c9602c"; g.fillRect(-pw, -phh, 2 * pw, 2 * phh); glow(0, 0, 420 * s + 100, "#ffc27a", .8); g.scale(.6, .6); g.translate(-540, -980); parade(t, 1180, 1, "#2a1210", .9); g.restore();
      person(540, 1860, .1 + 520 * P(t, 34, 35.2), { col: GOLD, back: 1, a: P(t, 34, 35), dir: 1 }); }
  }
};
/* مدل شلینگ: شبیه‌سازی واقعی. جدول ۱۴×۱۴، ۱۲٪ خالی، خواستهٔ هر نفر: دست‌کم یک‌سوم همسایه‌ها هم‌گونه */
const SG = (() => { const n = 14, r = rnd(23), cell = []; for (let i = 0; i < n * n; i++) cell.push(i < 24 ? 0 : i % 2 + 1); for (let i = cell.length - 1; i; i--) { const j = Math.floor(r() * (i + 1)); [cell[i], cell[j]] = [cell[j], cell[i]]; }
  const nb = i => { const o = []; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (a || b) { const x = i % n + a, y = Math.floor(i / n) + b; if (x >= 0 && y >= 0 && x < n && y < n) o.push(y * n + x); } return o; };
  const share = (i, k = cell[i]) => { const v = nb(i).filter(j => cell[j] && j !== i); return v.length ? v.filter(j => cell[j] === k).length / v.length : 1; };
  const avg = () => { const v = cell.map((c, i) => c ? share(i) : -1).filter(x => x >= 0); return v.reduce((a, b) => a + b) / v.length; };
  const ag = cell.map((c, i) => c ? { k: c, path: [[0, i]] } : null).filter(Boolean), at = cell.map(() => null); ag.forEach(a => at[a.path[0][1]] = a); const start = avg(), mv = [], av = [start];
  for (let s = 0; s < 4000; s++) { const un = cell.map((c, i) => c && share(i) < 1 / 3 ? i : -1).filter(i => i >= 0); if (!un.length) break; const i = un[Math.floor(r() * un.length)], k = cell[i]; cell[i] = 0; const em = cell.map((c, j) => c || j === i ? -1 : j).filter(j => j >= 0 && share(j, k) >= 1 / 3); const d = (a, b) => Math.hypot(a % n - b % n, Math.floor(a / n) - Math.floor(b / n)); if (!em.length) { cell[i] = k; continue; } em.sort((a, b) => d(a, i) - d(b, i)); const j = em[0]; cell[j] = k; at[j] = at[i]; at[i] = null; mv.push([at[j], j]); av.push(avg()); }
  mv.forEach(([a, j], q) => a.path.push([13 + 10.5 * q / mv.length, j])); return { n, ag, av, start, end: avg(), moves: mv.length, left: cell.filter((c, i) => c && share(i) < 1 / 3).length }; })();
FILMS.neighbours = {
  T: 47.5, accent: "#f0a860", name: ["مدل شلینگ", "Schelling's model"], topic: "soc",
  def: ["ترجیح ملایم تک‌تک آدم‌ها می‌تواند جدایی شدید بسازد.", "Mild individual preferences can produce sharp separation."],
  src: ["تامس شلینگ، ۱۹۷۱. این یک مدل است؛ در شهرهای واقعی قانون، تبعیض و قیمت هم نقش دارند.", "Thomas Schelling, 1971. It is a model: in real cities law, discrimination and prices matter too."],
  cap: [[.4, 3.4, "این‌ها همسایه‌اند.", "These are neighbours."], [4, 7.2, "هیچ‌کس از دیگری\nبدش نمی‌آید.", "Nobody dislikes\nanyone."], [7.8, 12.2, "هر کس فقط می‌خواهد\nیک‌سوم همسایه‌هایش\nشبیه خودش باشند.", "Each just wants\none in three neighbours\nto be like them."], [12.8, 16, "پس بعضی‌ها\nکمی جابه‌جا می‌شوند.", "So a few of them\nmove a little."], [25, 28.2, "ببین چه ساختیم.", "Look what we made."], [28.8, 32.4, "هیچ‌کس این را\nنخواسته بود.", "Nobody\nwanted this."], [33, 40.8, "پیش از «مقصر کیست؟»\nبپرس «قاعده چیست؟»", "Before “Who is to blame?”\nask “What is the rule?”"]],
  music: { ch: [[48, 55, 60, 64], [45, 57, 60, 64], [41, 53, 57, 60], [43, 50, 55, 59]], warm: 0, dyn: [[0, .8], [13, .7], [25, .35], [33, .7], [47, .8]] },
  cues: [[8.2, "chime"], ...Array.from({ length: 26 }, (_, i) => [13 + i * .4, "pop"]), [25, "low"], [33.2, "chime"]],
  draw(t) {
    const e = P(t, 23, 27), n = SG.n, S = 68, x0 = 540 - S * n / 2, y0 = 660; bg(mixc("#24506b", "#1c2438", e), mixc("#7fb0a8", "#4b4058", e)); g.fillStyle = mixc("#5f8f7c", "#3a3850", e); rr(x0 - 26, y0 - 26, S * n + 52, S * n + 52, 40); g.fill();
    const xy = i => [x0 + (i % n + .5) * S, y0 + (Math.floor(i / n) + .5) * S], f = env(t, 7.8, 12.4), fi = SG.ag.find(a => { const i = a.path[0][1], c = i % n, r = Math.floor(i / n); return c > 4 && c < 9 && r > 4 && r < 9 && a.k === 1; }), F = xy(fi.path[0][1]);
    for (const a of SG.ag) { let p = xy(a.path[0][1]), hop = 0; for (let q = 1; q < a.path.length; q++) { const u = P(t, a.path[q][0], a.path[q][0] + .6); if (!u) break; const b = xy(a.path[q][1]); p = [mix(p[0], b[0], u), mix(p[1], b[1], u)]; hop = Math.sin(u * 3.14); }
      const near = Math.max(Math.abs(p[0] - F[0]), Math.abs(p[1] - F[1])) < S * 1.3, al = 1 - f * (near ? 0 : .75), c = a.k === 1 ? "#e07a4a" : "#3fb5a8"; g.save(); g.globalAlpha = al; house(p[0], p[1] + 28 - hop * 16, .46 * (1 + hop * .25), c, .85, { wc: "#fff0c0", flat: 1 }); g.restore(); }
    if (f) { g.strokeStyle = `rgba(255,246,224,${f})`; g.lineWidth = 7; rr(F[0] - S * 1.55, F[1] - S * 1.55, S * 3.1, S * 3.1, 26); g.stroke(); }
    const pc = Math.round(100 * SG.av[Math.round(SG.moves * lin(t, 13.4, 23.9))]), a = env(t, 12.6, 40.8); text(L(`همسایهٔ هم‌رنگ: ${num(pc)}٪`, `Same-colour neighbours: ${pc}%`), 540, 1690, 50, { a, w: 650, sh: .3 });
  }
};
