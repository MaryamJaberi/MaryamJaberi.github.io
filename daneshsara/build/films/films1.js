/* ۱ تا ۵: گازلایتینگ، چراغت را روشن نگه دار، شاید این بار، خوگیری، حافظهٔ کاذب */
const lampOn = (lv, t) => {                                     // اتاق با یک چراغ؛ lv نور ۰ تا ۱
  bg(mixc("#0d0b12", "#5d3d22", lv), mixc("#08070b", "#33201a", lv));
  glow(540, 700, 1050, "#ffb454", .62 * lv);
  g.fillStyle = mixc("#0a090d", "#2a1a14", lv); g.fillRect(0, 1480, W, H - 1480); glow(540, 1490, 640, "#ffb454", .3 * lv);
  for (let i = 0; i < 7; i++) line([[90 + i * 150, 560], [90 + i * 150, 1476]], 3, "#ffdca8", .06 * lv);
  g.save(); g.translate(0, -165); line([[540, 630], [540, 700]], 8, mixc("#1c1820", "#6b4a30", lv));
  g.fillStyle = mixc("#1f1a22", "#8a5e37", lv); g.beginPath(); g.moveTo(480, 720); g.lineTo(600, 720); g.lineTo(625, 760); g.lineTo(455, 760); g.fill(); rr(520, 690, 40, 34, 8); g.fill();
  const fl = 1 + .03 * Math.sin(t * 9) + .02 * Math.sin(t * 23);
  g.save(); g.globalAlpha = .16 + .3 * lv; g.fillStyle = "#ffcf87"; g.beginPath(); g.moveTo(470, 762); g.lineTo(610, 762); g.quadraticCurveTo(640, 850, 585, 890); g.lineTo(495, 890); g.quadraticCurveTo(440, 850, 470, 762); g.fill(); g.restore();
  glow(540, 826, 230 * fl, "#ffd18a", .25 + .75 * lv); g.fillStyle = mixc("#e0964a", "#fff3d2", lv); g.beginPath(); const fh = (24 + 44 * lv) * fl; g.moveTo(540, 862 - fh * 1.6); g.quadraticCurveTo(540 + fh * .55, 850, 540, 866); g.quadraticCurveTo(540 - fh * .55, 850, 540, 862 - fh * 1.6); g.fill(); g.restore();
};
FILMS.gaslight = {
  T: 56.4, accent: "#ffb454", name: ["گازلایتینگ", "Gaslighting"], topic: "psy",
  def: ["کسی کاری می‌کند، بعد انکارش می‌کند، تا تو به چشم و حافظهٔ خودت شک کنی.", "Someone does a thing, then denies it, until you doubt your own eyes and memory."],
  src: ["نامش از فیلم «گازلایت» (۱۹۴۴) می‌آید: شوهر نور چراغ‌ها را کم می‌کند و انکار می‌کند.", "Named after the film Gaslight (1944): the husband dims the lamps, then denies it."],
  cap: [[.4, 3.6, "این چراغ را خوب نگاه کن.", "Look closely at this lamp."], [4.2, 7.2, "نورش کم شد؟", "Did it just get dimmer?"],
    [21.6, 25, "کم‌کم به‌جای چراغ،\nبه خودت شک می‌کنی.", "Slowly you stop\ndoubting the lamp and\nstart doubting yourself."], [25.8, 30.2, "ولی تو درست دیدی.\nنور واقعاً کم شده بود.", "But you saw it right.\nThe light really did drop."],
    [30.8, 35.4, "خودش یواشکی کمش می‌کرد\nو می‌گفت «خیال می‌کنی».", "He was turning it down\nand telling you\n“you're imagining it”.", { s: FA ? 72 : 66 }], [36, 40.2, "اسم این کار\n«گازلایتینگ» است.", "This is called\n“gaslighting”."],
    [40.8, 45.2, "اگر برایت پیش آمد:\n۱. هر بار بنویسش.", "If it happens to you:\n1. Write it down\nevery time."], [45.8, 50, "۲. به کسی بگو\nکه باورت می‌کند.", "2. Tell someone\nwho believes you."]],
  music: { ch: [[45, 52, 60, 64], [41, 53, 57, 60], [38, 53, 57, 62], [40, 52, 56, 59]], warm: 40.5, dyn: [[0, .5], [20, .8], [25, .4], [30, .7], [36, .6], [41, 1], [56, .8]] },
  cues: [[7.8, "low"], [14.8, "low"], [18.2, "low"], [25.8, "chime"], [31.6, "tick"], [32.4, "tick"], [33.2, "tick"], [33.8, "low"], [40.6, "warm"], [46.4, "chime"]],
  draw(t) {
    const MAN = { col: "#3f4a63", sc: "#8d94a8", hair: "short" }, O = "#5a2836";
    if (t < 25.5) {                                      // چراغ جلوی چشم بیننده واقعاً کم می‌شود
      const lv = mix(1, .16, Math.pow(lin(t, 3, 25), 1.15)), b = P(t, 10, 24); lampOn(lv, t);
      person(330, 1560, mix(470, 400, b), { dir: 1, bow: b * 1.2, dark: .75 * (1 - lv) }); person(770, 1560, 590, { ...MAN, dark: .75 * (1 - lv), lean: -.4 * env(t, 7.5, 21), arm: [-150, -300 - 14 * Math.sin(t * 3)] });
      bubble(L("نه. خیال می‌کنی.", "No. You're imagining it."), 720, 940, env(t, 7.8, 11), O, 760); bubble(L("ولی من دیدم...", "But I saw it…"), 350, 1040, env(t, 11.4, 14.2), "#4b4a78", 330);
      bubble(L("تو همیشه همه‌چیز را اشتباه یادت می‌ماند.", "You always remember things wrong."), 690, 940, env(t, 14.8, 18), O, 760); bubble(L("زیادی حساسی.", "You're too sensitive."), 720, 940, env(t, 18.3, 21.2), O, 760); view([.85, 40, 60]); return;
    }
    const S = [25.5, 30.5, 35.7, 40.5, 45.5, 99], n = S.findIndex((s, i) => t < S[i + 1]);
    if (n === 0) {                                       // همان چراغ، دو لحظه کنار هم
      const shot = (lv, k) => { const c = document.createElement("canvas"); c.width = 420; c.height = 700; lampOn(lv, 1); c.getContext("2d").drawImage(cv, 270, 420, 540, 900, 0, 0, 420, 700); return c; }, A = this.a || (this.a = shot(1)), B = this.b || (this.b = shot(.16)); bg("#1b1620", "#120f17");
      [[A, L("اول فیلم", "At the start"), 510], [B, L("آخرش", "At the end"), 60]].forEach(([c, s, x], i) => { x = FA ? x : 570 - x; const a = P(t, 25.8 + i * .8, 26.3 + i * .8); g.save(); g.globalAlpha = a; rr(x, 520, 420, 700, 34); g.clip(); g.drawImage(c, x, 520); g.restore(); g.save(); g.globalAlpha = a; g.lineWidth = 6; g.strokeStyle = i ? "#6a6272" : "#ffd18a"; rr(x, 520, 420, 700, 34); g.stroke(); g.restore(); text(s, x + 210, 1280, 56, { a, w: 800, c: i ? "#cfc7d6" : "#ffd18a" }); });
    } else if (n === 1) {                                // نمای نزدیک: دستش پیچ چراغ را می‌چرخاند
      const k = lin(t, 31.4, 34.2), lv = mix(1, .2, k); bg(mixc("#0d0b12", "#6a4526", lv), mixc("#08070b", "#3a241c", lv)); glow(400, 800, 760, "#ffb454", .7 * lv); g.fillStyle = mixc("#1a1519", "#5a3a26", lv); g.fillRect(0, 1190, W, H); g.fillStyle = "#b98a45"; rr(330, 1010, 140, 70, 18); g.fill(); g.beginPath(); g.moveTo(350, 1080); g.lineTo(450, 1080); g.lineTo(520, 1195); g.lineTo(280, 1195); g.fill();
      g.save(); g.globalAlpha = .2 + .35 * lv; g.fillStyle = "#ffcf87"; g.beginPath(); g.moveTo(335, 1010); g.quadraticCurveTo(240, 800, 340, 610); g.lineTo(460, 610); g.quadraticCurveTo(560, 800, 465, 1010); g.fill(); g.restore(); const fh = (45 + 130 * lv) * (1 + .03 * Math.sin(t * 9)); glow(400, 900, 330, "#ffd18a", .3 + .7 * lv); g.fillStyle = "#fff0c4"; g.beginPath(); g.moveTo(400, 1000 - fh * 1.7); g.quadraticCurveTo(400 + fh * .5, 990, 400, 1005); g.quadraticCurveTo(400 - fh * .5, 990, 400, 1000 - fh * 1.7); g.fill();
      line([[470, 1045], [560, 1045]], 16, "#94692f"); g.save(); g.translate(585, 1045); g.rotate(k * 4.5); g.fillStyle = "#e0b45a"; for (let i = 0; i < 8; i++) { g.rotate(Math.PI / 4); g.fillRect(-9, -46, 18, 20); } g.beginPath(); g.arc(0, 0, 36, 0, 7); g.fill(); g.restore();
      line([[1100, 1230], [860, 1110], [690, 1062]], 118, "#3f4a63"); line([[735, 1078], [700, 1066]], 122, "#8d94a8"); dot(655, 1052, 52, "#e4b18c"); line([[640, 1030], [602, 1006 + 10 * Math.sin(t * 6)]], 30, "#e4b18c"); line([[640, 1070], [604, 1086 - 10 * Math.sin(t * 6)]], 30, "#d9a27c");
    } else if (n === 2) {                                // مرد انکار می‌کند، پشتش دست روی پیچ چراغ است؛ زن حالا می‌بیند
      lampOn(.5, t); person(290, 1560, 500, { dir: 1, dark: .2 }); person(770, 1560, 590, { ...MAN, dark: .2, arm: [-150, -310] }); bubble(L("من کاری نکردم.", "I didn't do anything."), 720, 940, env(t, 36.2, 38.4, .3), O, 760); bubble(L("چرا. خودم دیدم.", "Yes, you did. I saw it."), 340, 1010, env(t, 38.4, 40.4, .3), "#4b4a78", 300); view([.85, 40, 60]);
    } else if (n === 3) {                                // دفترچه
      bg("#6a4a34", "#4a3226"); g.fillStyle = "#7d583e"; for (let y = 520; y < H; y += 150) g.fillRect(0, y, W, 5); glow(300, 700, 620, "#ffd18a", .4); g.save(); g.translate(500, 930); g.rotate(-.03); g.fillStyle = "rgba(0,0,0,.25)"; rr(-388, -330, 800, 700, 22); g.fill(); g.fillStyle = "#fdf6e6"; rr(-400, -345, 800, 700, 22); g.fill(); for (let i = 0; i < 6; i++) line([[-350, -210 + i * 102], [350, -210 + i * 102]], 3, "#d8cbb2");
      [["شنبه: چراغ کم‌نور شد.", "Sat: the lamp got dimmer."], ["گفت «خیال می‌کنی».", "He said “you imagine it”."], ["سه‌شنبه: دوباره کم شد.", "Tue: it dropped again."], ["خودم دیدم.", "I saw it myself."]].forEach((l, i) => { const s = L(...l), p = lin(t, 41 + i * .9, 41.8 + i * .9), y = -250 + i * 102; if (!p) return; g.save(); g.beginPath(); FA ? g.rect(350 - 700 * p, y - 60, 700 * p, 120) : g.rect(-350, y - 60, 700 * p, 120); g.clip(); text(s, FA ? 340 : -340, y, FA ? 58 : 50, { c: "#2f3a66", w: 600, sh: 0, al: FA ? "right" : "left", max: 2000 }); g.restore(); if (p < 1) { const px = FA ? 350 - 700 * p : -350 + 700 * p; line([[px, y + 20], [px + 90, y - 110]], 18, "#c5533b"); } }); g.restore();
    } else {                                             // دوستی که باور می‌کند
      bg("#33506a", "#e0a878"); hill(1080, 16, 1, "#5b6f78"); g.fillStyle = "#5a4a44"; g.fillRect(0, 1240, W, H); glow(520, 950, 560, "#ffd9a0", .45); g.fillStyle = "#7a4f36"; rr(200, 1100, 640, 36, 14); g.fill(); g.fillRect(240, 1130, 30, 120); g.fillRect(770, 1130, 30, 120); person(370, 1262, 500, { dir: 1, sit: 1, arm: [120, -250] }); person(660, 1262, 520, { col: TEAL, hair: "long", dir: -1, sit: 1, arm: [-130, -260] }); bubble(L("من باورت می‌کنم.", "I believe you."), 640, 690, env(t, 46.4, 50.1), "#1f5f5a", 660, { s: 60 });
    }
    const c = 1 - Math.min(P(t, S[n], S[n] + .22), n < 4 ? 1 - P(t, S[n + 1] - .18, S[n + 1]) : 1); if (c > 0) { g.fillStyle = `rgba(10,8,14,${c * .8})`; g.fillRect(0, 0, W, H); }
    if (n) { const G = g.createLinearGradient(0, 0, 0, 560); G.addColorStop(0, "rgba(16,12,20,.7)"); G.addColorStop(1, "rgba(16,12,20,0)"); g.fillStyle = G; g.fillRect(0, 0, W, 560); }
  }
};
const starR = rnd(11), STARS = Array.from({ length: 70 }, () => [starR() * W, starR() * 1300, 1 + starR() * 2.4, starR() * 7]);
const stars = (t, a) => STARS.forEach(s => dot(s[0], s[1], s[2], "#fff", a * (.4 + .3 * Math.sin(t * 1.3 + s[3]))));
FILMS.narcissism = {
  T: 46.5, view: t => [.85, 40 + 122 * P(t, 25, 27), -60], accent: "#ffc766", coat: TEAL, hair: "short", name: ["خودشیفتگی و کنترل", "Narcissism and control"], topic: "psy",
  def: ["رفتار را ببین، نه برچسب را:\nآیا کنارش مدام کوچک‌تر می‌شوی؟", "Look at the behaviour, not the label: do you keep getting smaller around them?"],
  src: ["پروندهٔ خودشیفتگی و کنترل، ویکی روان‌شناسی", "From the dossier on narcissism and control"],
  cap: [[.4, 3.6, "اولش راهتان را\nبا هم روشن می‌کردید.", "At first, you lit\nthe path together."], [11.2, 14, "کمی کمش کردی.\nبعد کمی کمتر.", "You turned it down a little.\nThen a little more."],
    [14.5, 17.8, "هرچه تو کوچک‌تر شدی،\nاو بزرگ‌تر شد.", "The smaller you became,\nthe bigger they grew."], [18.3, 21.8, "تا جایی که یادت رفت\nروزی روشن بودی.", "Until you forgot\nyou had ever glowed."],
    [22.4, 25.2, "ولی این فانوس مال توست.", "But this lantern is yours."], [25.8, 28.3, "یک قدم عقب.", "One step back."],
    [28.8, 33, "یک «نه».\nیک دوست.\nیک نفس.", "One “no”.\nOne friend.\nOne breath."], [33.6, 40, "لازم نیست کسی را\nخاموش کنی.\nفقط کوچک نشو.", "You don't have to\nput anyone out.\nJust don't shrink."]],
  music: { ch: [[48, 55, 64, 67], [45, 52, 60, 64], [41, 53, 60, 65], [43, 50, 59, 62]], warm: 28.4, dyn: [[0, .8], [12, .7], [19, .35], [24, .4], [33, 1.1], [46, .8]] },
  cues: [[4, "low"], [8, "low"], [21.8, "heart"], [23, "heart"], [24.2, "heart"], [26, "whoosh"], [29.1, "chime"], [30.2, "chime"], [31.3, "chime"], [33.6, "rise"]],
  draw(t) {
    const los = P(t, 5.5, 20), rec = .16 * P(t, 26, 27.4) + .22 * P(t, 29, 29.6) + .22 * P(t, 30.2, 30.8) + .2 * P(t, 31.3, 34), me = cl(mix(.72, .02, los) + rec + .035 * env(t, 21.6, 25.2) * (1 + Math.sin(t * 5.2))), warm = P(t, 31, 35.5);
    bg(mixc("#0d1a2f", "#38507a", warm), mixc("#1d3a54", "#f0a878", warm)); stars(t, .55 * (1 - .8 * warm));
    hill(1180, 40, 2, mixc("#14283c", "#a0788a", warm)); for (let i = 0; i < 8; i++) house(70 + i * 135, 1290 + (i * 37 % 40), .8 + (i % 3) * .12, mixc("#16293c", "#5b5a7c", warm), cl(.35 + .6 * P(t, 32 + i * .3, 33 + i * .3)));
    hill(1300, 26, 4, mixc("#0f2131", "#6e5f7c", warm)); hill(1545, 16, 1, mixc("#0a1722", "#3d4a63", warm), .8);
    const back = P(t, 26, 28), mx = mix(330, 300, back) + 190 * P(t, 32.5, 36), ox = 760 + 40 * back + 460 * P(t, 31, 36), mh = mix(500, 270, los) + 260 * P(t, 26.2, 34), oh = mix(510, 900, los) - 330 * P(t, 26, 33);
    if (warm) for (let i = 0; i < 4; i++) { const a = P(t, 33 + i * .55, 34.4 + i * .55); person([120, 800, 950, 680][i], [1560, 1570, 1530, 1520][i], [350, 400, 340, 330][i], { light: .34 * a, a, col: [RED, GOLD, SLATE, OLIVE][i], hair: ["bun", "short", "long", "bun"][i], dir: i ? 1 : -1 }); }
    const op = person(ox, 1640, oh, { light: mix(.5, .95, los) * (1 - .55 * P(t, 26, 31)), dir: 1, hair: "long", col: "#6b4a86", sc: "#c9a24a", a: 1 - P(t, 33.6, 36), lean: -.12 * los * (1 - back), walk: t > 31 && t < 36 ? t * .7 : 0 });
    const mp = person(mx, 1650, mh, { col: TEAL, hair: "short", light: me, dir: -1, bow: los * 1.3 * (1 - P(t, 26, 31)), dark: .45 * los * (1 - P(t, 26, 33)), walk: env(t, 26, 28, .1) ? t : 0 });
    const flow = P(t, 6, 8) * (1 - P(t, 26, 26.8)) * (1 - .6 * P(t, 18, 20)); if (flow) for (let i = 0; i < 46; i++) { const u = ((t * .3 + i * .618) % 1); glow(mix(mp[0], op[0], u), mix(mp[1], op[1], u) - Math.sin(u * 3.14) * (190 + 80 * Math.sin(i * 2.4)), 20, "#ffd27a", flow * Math.sin(u * 3.14)); }
    if (warm) glow(mx - 120, 1330, 700, "#ffd08a", .14 * warm);
    const O = "#4b3a63"; bubble(L("نورت چشمم را می‌زند.", "Your light is too bright."), 690, 980, env(t, 4, 7.4), O, 770);
    bubble(L("همیشه باید خودت را نشان بدهی؟", "Must it always be about you?"), 690, 890, env(t, 7.8, 10.9), O, 790);
  }
};
const KN = [[3.2, 1], [8, 0], [11, 0], [16.2, 1], [20, 0], [21, 0], [22, 0], [22.9, 0], [23.7, 0], [24.4, 0]];
FILMS.maybe = {
  T: 45.5, view: [1, 0, -280], accent: "#ff9a5c", name: ["تقویت نامنظم", "Intermittent reinforcement"], topic: "psy",
  def: ["پاداشی که فقط گاهی می‌آید، رفتار را ماندگارتر می‌کند تا پاداشی که همیشه می‌آید.", "A reward that comes only sometimes makes behaviour last longer than one that always comes."],
  src: ["داتن و پینتر، ۱۹۸۱. به‌کار بردن این اصل برای رابطه یک قیاس است.", "Dutton & Painter, 1981. Applying the principle to relationships is an analogy."],
  cap: [[.4, 2.9, "در زدی.", "You knocked."], [3.7, 6.7, "باز شد. گرم بود.", "It opened. It was warm."], [7.4, 9.9, "روز بعد باز نشد.", "The next day, it didn't."], [10.5, 13, "روز بعدش هم نه.", "Nor the day after."], [13.4, 15.9, "داشتی می‌رفتی...", "You were about to leave…"], [16.5, 19.2, "که باز شد.", "when it opened."],
    [19.8, 25, "از آن به بعد، هر بار:\n«شاید این بار.»", "After that, every time:\n“Maybe this time.”"], [25.6, 28.9, "اگر هیچ‌وقت باز نمی‌شد،\nرفته بودی.", "If it had never opened,\nyou would have left."], [29.4, 33.4, "شاید چیزی که نگهت داشته\nمهربانی نیست؛\nنامعلوم بودنش است.", "Maybe what keeps you\nisn't the warmth. It's\nnever knowing when."],
    [34, 38.9, "این ضعف تو نیست.\nو همهٔ درها این‌طور نیستند.", "This is not your weakness.\nAnd not every door\nis like this."]],
  music: { ch: [[45, 57, 60, 64], [43, 55, 59, 62], [41, 53, 57, 60], [40, 52, 55, 59]], warm: 34, dyn: [[0, .5], [16, .7], [24, .9], [26, .35], [34, .9], [45, .8]] },
  cues: [...KN.map(k => [k[0] - .55, "knock"]), [3.2, "warm"], [16.2, "warm"], [14, "step"], [14.6, "step"], [34.6, "step"], [35.2, "step"], [35.8, "step"], [36.6, "warm"]],
  draw(t) {
    let op = 0; for (const [k, ok] of KN) if (ok) op = Math.max(op, env(t, k, k + 3, .45)); const lv = P(t, 34, 35.4), gx = -1100 * P(t, 34, 37);
    bg(mixc("#14182a", "#3a2a2c", op * .7), mixc("#0d101c", "#241a20", op * .7));
    g.save(); g.translate(gx, 0);
    const door = (x, o, warm) => { g.fillStyle = "#1b2036"; rr(x - 190, 860, 380, 680, [190, 190, 0, 0]); g.fill(); g.fillStyle = mixc("#0b0d16", warm, o); rr(x - 160, 890, 320, 650, [160, 160, 0, 0]); g.fill(); if (o) { glow(x, 1220, 760, "#ff9a5c", .55 * o); glow(x, 1250, 300, "#ffe0b0", .8 * o); }
      const w = 320 * (1 - .8 * o); g.save(); rr(x - 160, 890, 320, 650, [160, 160, 0, 0]); g.clip(); g.fillStyle = mixc("#3a4468", "#8a5a48", o); g.fillRect(x - 160, 880, w, 670); g.fillStyle = "rgba(0,0,0,.2)"; g.fillRect(x - 160 + w * .14, 1010, w * .72, 190); g.fillRect(x - 160 + w * .14, 1260, w * .72, 210); dot(x - 160 + w * .88, 1235, 11, "#d9b98a"); g.restore(); };
    door(700, op, "#ffb06a"); door(1800, P(t, 34, 35), "#ffc98a");
    g.restore(); g.fillStyle = "#090b13"; g.fillRect(0, 1540, W, H);
    let kn = 0; for (const [k] of KN) kn = Math.max(kn, env(t, k - .75, k - .1, .2)); const turn = P(t, 13.6, 14.8) * (1 - P(t, 16.2, 16.9)), wk = P(t, 34, 37), tired = P(t, 19, 25) * (1 - P(t, 33.5, 35));
    const px = 350 - 170 * turn + 110 * wk, bob = Math.abs(Math.sin(t * 6)) * 12 * (env(t, 13.6, 14.8, .1) + env(t, 34, 37, .2));
    person(px, 1590 - bob * .3, 470, { dir: wk > 0 || turn < .4 ? 1 : -1, bow: .9 * tired + .5 * turn, dark: .5 * (1 - op) * (1 - P(t, 34.5, 36.5)), lean: .2 * op, walk: env(t, 13.6, 14.8, .1) || env(t, 34, 37, .2) ? t : 0, arm: kn ? [150 * kn, -330 - 26 * Math.sin(t * 34)] : null });
    KN.forEach(([k, ok], i) => { const a = P(t, k, k + .3) * (1 - P(t, 33.4, 34)); if (a) line([[156 + i * 78, 1612], [156 + i * 78, 1652]], 13, ok ? "#ff9a5c" : "#4b5378", a); });
  }
};
const BL = Array.from({ length: 9 }, (_, i) => { const a = i / 9 * 6.283 - 1.57; return [540 + Math.cos(a) * 395, 1010 + Math.sin(a) * 440, ["#e9a6a6", "#a9cfe9", "#e6d79a", "#b6dcb0", "#cdb4e6"][i % 5]]; });
FILMS.fade = {
  T: 46.5, accent: "#8fd0c4", name: ["خوگیری", "Habituation"], topic: "psy", clean: 1, capo: { c: "#2f2c33", sh: 0 },
  def: ["مغز به چیزهای تکراری کمتر جواب می‌دهد؛ چه خوب باشند، چه بد.", "The brain responds less and less to what repeats, good or bad."],
  src: ["شاروت و سانستین، «دوباره نگاه کن»، ۲۰۲۴. این تجربهٔ دیداری «محوشدن تروکسلر» نام دارد.", "Sharot & Sunstein, Look Again, 2024. The visual effect you just saw is called Troxler fading."],
  cap: [[.4, 4, "به نقطهٔ وسط خیره شو.\nچشمت را تکان نده.", "Stare at the dot.\nKeep your eyes still."], [22, 24.4, "حالا به اطراف نگاه کن.", "Now look around."], [24.9, 28, "هیچ رنگی نرفته بود.", "The colours never left."], [28.5, 32, "مغزت دیگر نشانت نمی‌داد.", "Your brain just stopped showing you."], [32.6, 36.4, "مثل خانه‌ات.\nمثل آدم کنارت.", "Like your home.\nLike the person beside you."], [36.9, 40, "امشب یک چیز همیشگی را\nدوباره نگاه کن.", "Tonight, look again\nat something always there."]],
  music: { ch: [[48, 60, 64, 71], [45, 60, 64, 67], [41, 60, 65, 69], [43, 59, 62, 69]], warm: 0, dyn: [[0, .6], [20, .45], [22, .9], [46, .8]] },
  cues: [[4.2, "chime"], [22, "chime"], [22.1, "rise"], [32.8, "chime"]],
  draw(t) {
    const vivid = P(t, 24.6, 28); bg("#d9d6d2", "#d9d6d2"); 
    BL.forEach((b, i) => { glow(b[0], b[1], 250, b[2], mix(.62, 1, vivid), false); if (vivid) glow(b[0], b[1], 170, mixc(b[2], "#e0603a", i % 2 ? 0 : .25), .5 * vivid, false); });
    const go = 1 - P(t, 21.6, 22.4); dot(540, 1010, 15, "#1d1b22", go); if (t > 4 && t < 22.2) { g.strokeStyle = `rgba(29,27,34,${.35 * go})`; g.lineWidth = 5; g.beginPath(); g.arc(540, 1010, 34, -1.57, -1.57 + 6.283 * lin(t, 4.2, 21.6)); g.stroke(); }
    const s = { c: "#2f2c33", sh: 0, w: 600 }; text(L("فقط نقطه", "Just the dot"), 540, 930, 34, { ...s, a: env(t, 6.5, 9) }); text(L("رنگ‌ها هنوز هستند؟", "Are the colours still there?"), 540, 930, 34, { ...s, a: env(t, 13.5, 17.5) });
    const h = P(t, 32.6, 33.8); if (h) { g.save(); g.globalAlpha = h; g.fillStyle = "#4a4453"; g.beginPath(); g.moveTo(300, 1010); g.lineTo(430, 890); g.lineTo(560, 1010); g.lineTo(535, 1010); g.lineTo(535, 1180); g.lineTo(325, 1180); g.lineTo(325, 1010); g.fill(); g.fillStyle = "#ffd27a"; g.fillRect(365, 1050, 50, 56); g.fillRect(450, 1050, 50, 56); g.restore(); glow(430, 1078, 170, "#ffd27a", .5 * h, false); person(700, 1190, 310, { a: h, col: TEAL, hair: "short" }); }
  }
};
const WD = [["تخت", "bed"], ["بالش", "pillow"], ["شب", "night"], ["رویا", "dream"], ["پتو", "blanket"], ["خمیازه", "yawn"], ["چرت", "nap"], ["لالایی", "lullaby"], ["خستگی", "tired"], ["بیداری", "awake"]];
FILMS.memory = {
  T: 49, view: t => [1, 0, -130 * P(t, 33.6, 34.2)], accent: "#a9b4ff", name: ["حافظهٔ کاذب", "False memory"], topic: "psy",
  def: ["می‌شود با اطمینان کامل چیزی را به یاد آورد که هرگز نبوده است.", "You can remember, with full confidence, something that never happened."],
  src: ["آزمایش فهرست کلمه‌ها: رودیگر و مک‌درموت، ۱۹۹۵", "Word-list experiment: Roediger & McDermott, 1995"],
  cap: [[.4, 3, "این ده کلمه را\nبه خاطر بسپار.", "Remember\nthese ten words."], [17, 19.7, "حالا بدون برگشتن:\nکدام‌ها بودند؟", "Now, no rewinding:\nwhich ones were there?"], [34.4, 38.6, "«خواب» هیچ‌وقت نبود.\nاگر یادت آمد،\nخودت ساختی‌اش.", "“Sleep” was never there.\nIf you remembered it,\nyou built it."], [39.1, 42.4, "حافظه فیلم نیست.\nهر بار از نو ساخته می‌شود.", "Memory is not a recording.\nIt is rebuilt every time."]],
  music: { ch: [[45, 57, 64, 69], [41, 57, 64, 69], [48, 55, 64, 67], [43, 55, 62, 67]], warm: 39, dyn: [[0, .5], [17, .5], [33, .3], [35, .9], [49, .8]] },
  cues: [...WD.map((_, i) => [3.4 + i * 1.32, "tick"]), [22.4, "chime"], [26.8, "low"], [32.6, "low"], [28.4, "heart"], [29.5, "heart"], [30.6, "heart"], [31.6, "heart"], [34.6, "rise"]],
  draw(t) {
    bg("#141530", "#0d0c1a"); glow(540, 1000, 800, "#5560c8", .35);
    const card = (s, y, a, sc = 1, c = "#262850") => { if (a <= 0) return; g.save(); g.globalAlpha = a; g.translate(540, y); g.scale(sc, sc); g.fillStyle = c; rr(-330, -170, 660, 340, 48); g.fill(); g.strokeStyle = "rgba(169,180,255,.35)"; g.lineWidth = 3; g.stroke(); text(s, 0, 4, 128, { w: 800, sh: 0 }); g.restore(); };
    WD.forEach((w, i) => { const a = 3.4 + i * 1.32; card(L(...w), 1000, env(t, a, a + 1.3, .18), mix(.94, 1, P(t, a, a + .3))); dot(360 + i * 40, 1260, 7, "#a9b4ff", (t > a ? 1 : .25) * env(t, 3, 17)); });
    [[20.2, 24.2, ["بالش", "pillow"], 1, 22.4], [24.6, 28, ["فیل", "elephant"], 0, 26.4], [28.4, 34, ["خواب", "sleep"], 0, 32.6]].forEach(([a, b, w, ok, r]) => {
      const e = env(t, a, b, .3); if (!e) return; text(L("این بود؟", "Was this one there?"), 540, 700, 62, { a: e, w: 550 }); const k = P(t, r, r + .25); card(L(...w), 1000, e, 1, k ? mixc("#262850", ok ? "#1f6b55" : "#7a2c44", k) : "#262850"); text(ok ? L("بود", "Yes") : L("نبود", "No"), 540, 1290, 92, { a: e * k, w: 800, c: ok ? "#8fe0bf" : "#ff9db0" });
      if (!k) for (let i = 0; i < 3; i++) dot(500 + i * 40, 1290, 9, "#a9b4ff", e * (.3 + .7 * Math.max(0, Math.sin(t * 4 - i)))); });
    const c = P(t, 34.2, 35.6); if (c) { WD.forEach((w, i) => { const an = i / 10 * 6.283 + t * .03 - 1.57, x = 540 + Math.cos(an) * 375, y = 1080 + Math.sin(an) * 400, a = P(t, 34.3 + i * .1, 35 + i * .1); line([[540 + Math.cos(an) * 150, 1080 + Math.sin(an) * 150], [540 + Math.cos(an) * 285, 1080 + Math.sin(an) * 330]], 3, "#a9b4ff", .35 * a); text(L(...w), x, y, 54, { a, w: 650 }); });
      g.save(); g.globalAlpha = c; g.setLineDash([14, 14]); g.lineDashOffset = -t * 20; g.strokeStyle = "#ff9db0"; g.lineWidth = 4; g.beginPath(); g.arc(540, 1080, 130, 0, 7); g.stroke(); g.restore(); text(L("خواب", "sleep"), 540, 1082, 76, { a: c * (.35 + .3 * Math.sin(t * 2.2)), c: "#ff9db0", w: 800, sh: 0 }); }
  }
};
