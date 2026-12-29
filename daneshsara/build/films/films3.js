/* ۱۱ تا ۱۹: ویدیوهایی که هر کدام یک قسمت از یک صفحه را روشن می‌کند (خودشیفتگی، حافظه، دوباره نگاه کن) */
const night3 = (w = 0) => { bg(mixc("#10172c", "#40567c", w), mixc("#22334d", "#eeb083", w)); stars(0, .4 * (1 - w)); };
const WARM = [[48, 55, 60, 64], [45, 52, 60, 64], [41, 53, 57, 60], [43, 50, 59, 62]], SAD = [[45, 52, 60, 64], [41, 53, 57, 60], [38, 53, 57, 62], [40, 52, 55, 59]];
const O3 = "#5a2f45", M3 = "#2c6660";

/* دو دعوا: شروع یکسان، پایان متفاوت */
FILMS.quarrel = {
  T: 33.5, view: [.78, 60, 105], accent: "#ffc27a", coat: TEAL, hair: "short", name: ["دعوا یا کنترل؟", "A fight, or control?"], topic: "psy",
  def: ["همه دعوا می‌کنند. ببین بعدش چه می‌شود، و آیا همیشه یک نفر کوچک‌تر می‌شود.", "Everyone fights. Watch what comes after, and whether it is always the same person who shrinks."],
  src: ["پروندهٔ خودشیفتگی و کنترل، ویکی روان‌شناسی", "From the dossier on narcissism and control"],
  cap: [[.4, 3.4, "دو خانه.\nیک جور دعوا.", "Two homes.\nThe same fight."], [8.2, 11, "حالا ببین\nبعدش چه می‌شود.", "Now watch\nwhat comes after."], [17.6, 21.2, "بالا، هر دو برگشتند.\nپایین، یکی کوچک‌تر شد.", "Above, both came back.\nBelow, one got smaller."], [21.8, 26.6, "یک بار، هر کسی.\nهر بار؟ آن دیگر دعوا نیست.", "Once can happen to anyone.\nEvery time? That's not a fight.", { s: FA ? 76 : 62 }]],
  music: { ch: SAD, warm: 17, dyn: [[0, .6], [8, .5], [12, .7], [22, .8], [33, .8]] },
  cues: [[3.8, "low"], [11.6, "warm"], [14.6, "low"], [19, "heart"], [22, "heart"]],
  draw(t) {
    bg("#17142a", "#120f1f");
    const room = (y, lv, f) => { g.save(); rr(70, y, 940, 560, 46); g.clip(); g.fillStyle = mixc("#1b1a2c", "#6b4730", lv); g.fillRect(70, y, 940, 560); glow(540, y + 60, 640, "#ffb765", .6 * lv); g.fillStyle = mixc("#131220", "#3b261d", lv); g.fillRect(70, y + 490, 940, 80); line([[540, y], [540, y + 52]], 6, "#8a6a50"); dot(540, y + 70, 24, mixc("#5a4a50", "#ffe9b8", lv)); f(y + 520); g.restore(); };
    const fight = env(t, 3.6, 11.4, .5), A = P(t, 11.6, 14), B = P(t, 16.8, 19.2), la = .75 - .5 * fight + .2 * A, lb = .75 - .5 * P(t, 3.6, 4.4) - .12 * B;
    room(480, la, y => { person(mix(330, 430, A), y, 315, { col: TEAL, hair: "short", dir: 1, lean: .3 * fight, arm: fight > .3 ? [105, -205 - 10 * Math.sin(t * 9)] : A > .5 ? [80, -185] : null, dark: .3 * fight }); person(mix(750, 650, A), y, 315, { col: PLUM, hair: "long", dir: -1, lean: -.3 * fight, arm: fight > .3 ? [-105, -198 - 10 * Math.sin(t * 8 + 1)] : A > .5 ? [-80, -185] : null, dark: .3 * fight }); });
    room(1100, lb, y => { person(330, y, mix(315, 215, B), { col: RED, dir: 1, lean: .3 * fight * (1 - B), bow: 1.3 * B, arm: fight > .3 && B < .1 ? [105, -205 - 10 * Math.sin(t * 9 + 2)] : null, dark: .3 * fight + .35 * B }); person(740, y, mix(315, 400, B), { col: "#3f4a63", sc: "#8d94a8", hair: "short", dir: -1, lean: -.3 * fight, arm: fight > .3 ? [-105, -198 - 10 * Math.sin(t * 8)] : null, dark: .3 * (1 - lb) }); });
    const q = { s: 42, max: 400 };
    bubble(L("چرا گوش نمی‌دهی؟", "Why won't you listen?"), 320, 640, env(t, 4, 7.6), M3, 330, q); bubble(L("تو چرا داد می‌زنی؟", "Why are you shouting?"), 770, 640, env(t, 5.2, 7.8), "#57407a", 750, q);
    bubble(L("چرا گوش نمی‌دهی؟", "Why won't you listen?"), 320, 1260, env(t, 4.2, 7.6), "#86402f", 330, q); bubble(L("تو چرا داد می‌زنی؟", "Why are you shouting?"), 770, 1260, env(t, 5.4, 7.8), O3, 740, q);
    bubble(L("حق داشتی. بد گفتم.", "You were right. I said it badly."), 720, 640, env(t, 11.8, 16.8), "#57407a", 660, q);
    bubble(L("اصلاً تو شروع کردی.", "You're the one who started it."), 740, 1260, env(t, 14.6, 17), O3, 740, q); bubble(L("باشه. ببخشید.", "Okay. I'm sorry."), 300, 1375, env(t, 17.6, 21), "#6b4a48", 330, q);
  }
};

/* مثلث نقش‌ها: برچسب‌ها ثابت‌اند، آدم‌ها می‌چرخند */
const TRI = [[540, 1010], [820, 1490], [260, 1490]], TRP = [{ col: "#3f4a63", sc: "#8d94a8", hair: "short" }, { col: TEAL, hair: "long" }, { col: RED, hair: "bun" }];
FILMS.roles = {
  T: 35, view: [.85, 50, 40], accent: "#e59ac0", name: ["مثلث نقش‌ها", "The drama triangle"], topic: "psy",
  def: ["در دعوای تکراری، آدم‌ها بین سه نقش می‌چرخند: قربانی، ظالم، ناجی.", "In a repeating fight, people rotate through three roles: victim, persecutor, rescuer."],
  src: ["کارپمن، ۱۹۶۸. این مدل برای دعواهای تکراری است. در خشونت، مسئولیت با کسی است که آسیب می‌زند.", "Karpman, 1968. A model for repeating quarrels. In violence, the one who harms is responsible."],
  cap: [[.4, 3.6, "یک دعوای خانوادگی.\nسه نقش.", "A family quarrel.\nThree roles."], [11.4, 14.2, "ولی صبر کن.\nجاها عوض می‌شود.", "But wait.\nThe places change."], [20, 23.2, "نقش‌ها ماندند.\nآدم‌ها چرخیدند.", "The roles stayed.\nThe people rotated."], [23.8, 28.2, "یک نفر می‌پرسد:\n«الان چه از من برمی‌آید؟»\nو بیرون می‌آید.", "One of them asks:\n“What can I do now?”\nand steps out."]],
  music: { ch: SAD, warm: 24, dyn: [[0, .6], [12, .8], [20, .6], [25, 1], [35, .8]] },
  cues: [[4, "low"], [6.4, "low"], [8.6, "warm"], [14.2, "whoosh"], [17.2, "whoosh"], [24.4, "chime"], [25.4, "step"], [26, "step"], [26.6, "rise"]],
  draw(t) {
    const out = P(t, 24.6, 27.2), rot = P(t, 14, 15.4) + P(t, 17, 18.4); night3(.75 * out); hill(1650, 14, 1, mixc("#131a2e", "#4a5470", out));
    glow(540, 1230, 620, "#d9709f", .22 * (1 - out)); g.save(); g.globalAlpha = 1 - .75 * out; line([...TRI.map(p => [p[0], p[1] + 16]), [TRI[0][0], TRI[0][1] + 16]], 9, "#e59ac0", .6); g.restore();
    [["ظالم", "Persecutor"], ["ناجی", "Rescuer"], ["قربانی", "Victim"]].forEach((n, i) => text(L(...n), TRI[i][0], TRI[i][1] + 78, FA ? 46 : 40, { a: P(t, 3.8 + [0, 4.4, 2.2][i], 4.6 + [0, 4.4, 2.2][i]) * (1 - .6 * out), c: "#ffd3e6", w: 750 }));
    const at = u => { u = ((u % 3) + 3) % 3; const i = Math.floor(u), f = u - i, a = TRI[i], b = TRI[(i + 1) % 3]; return [mix(a[0], b[0], f), mix(a[1], b[1], f)]; };
    const L3 = TRP.map((p, i) => { let [x, y] = at(i + rot); if (i === 2) { x = mix(x, 860, out); y = mix(y, 1690, out); } const role = (i + Math.round(rot)) % 3, mv = env(t, 14, 15.4, .1) + env(t, 17, 18.4, .1); return { p, i, x, y, role, mv }; }).sort((a, b) => a.y - b.y);
    for (const { p, i, x, y, role, mv } of L3) { const me = i === 2, k = me ? out : 0; person(x, y, 330 + 60 * k + (role === 0 ? 40 : role === 2 ? -45 : 0) * (1 - k), { ...p, dir: x > 540 ? -1 : 1, bow: role === 2 ? 1.1 * (1 - k) : 0, walk: mv > .1 ? t : 0, arm: role === 0 && !mv && t > 4 && !k ? [105, -205 - 10 * Math.sin(t * 7)] : null, light: me && k > .05 ? .7 * k : null, dark: .15 * (1 - out) }); }
    const q = { s: 44, max: 320 }; bubble(L("همه‌اش تقصیر توست.", "It's all your fault."), 640, 610, env(t, 4, 7.4), O3, 560, q); bubble(L("همیشه من.", "It's always me."), 250, 1140, env(t, 6.4, 9.6), "#86402f", 262, q); bubble(L("بس کنید، من درستش می‌کنم.", "Stop. I'll fix it."), 870, 1125, env(t, 8.6, 11.4), M3, 818, q);
    bubble(L("این همه کمک کردم، این جوابم است؟", "After all I did for you?"), 870, 1125, env(t, 15.4, 17, .3), [O3, "#3f4a63"][1], 818, q); bubble(L("حالا من شدم آدم بده؟", "So I'm the bad one now?"), 540, 610, env(t, 18.4, 20.4, .3), M3, 540, q);
  }
};

/* سکوی «از همه بهتر» در برابر گرمای بی‌شرط */
FILMS.pedestal = {
  T: 35.5, view: [.85, 40, -110], accent: "#f3c667", coat: GOLD, hair: "short", name: ["ستایش یا گرما؟", "Praise or warmth?"], topic: "psy",
  def: ["«تو از همه بهتری» با «دوستت دارم» یکی نیست.", "“You're better than everyone” is not the same as “I love you”."],
  src: ["بروملمن و همکاران، ۲۰۱۵، پژوهش طولی روی ۵۶۵ کودک. این یک عامل است، نه همهٔ ماجرا.", "Brummelman et al., 2015, a longitudinal study of 565 children. One factor, not the whole story."],
  cap: [[.4, 3.2, "دو کودک.\nدو جور دوست داشتن.", "Two children.\nTwo ways of being loved."], [9.8, 13, "هر بار بالاتر.\nهر بار تنهاتر.", "Higher each time.\nLonelier each time."], [13.5, 16.6, "و حالا می‌ترسد\nپایین بیفتد.", "And now they are\nafraid of falling."], [23.8, 28.6, "به‌جای «تو بهترینی» بگو:\n«دوستت دارم،\nحتی وقتی نشد.»", "One must always be above.\nThe other can simply be."]],
  music: { ch: WARM, warm: 17.4, dyn: [[0, .6], [13, .4], [18, .9], [35, .8]] },
  cues: [[4, "pop"], [6, "pop"], [8, "pop"], [13.8, "low"], [15, "heart"], [18.2, "thump"], [20, "warm"], [22, "chime"]],
  draw(t) {
    const sc = P(t, 17, 17.8), end = P(t, 23.2, 24.6), up = .34 * P(t, 4.4, 5.4) + .33 * P(t, 6.4, 7.4) + .33 * P(t, 8.4, 9.6), w = Math.max(sc * .8, 0); night3(w); hill(1500, 18, 2, mixc("#1a2740", "#8a7a92", w)); hill(1620, 10, 1, mixc("#111a2b", "#4d5a70", w));
    const kid = (x, k) => { const h = 560 * up, sh = Math.sin(t * 16) * 5 * P(t, 13.6, 14.4), y = 1640 - h; g.save(); g.globalAlpha *= k; for (let i = 0; i < Math.ceil(h / 62); i++) { const by = 1640 - i * 62, bh = Math.min(62, h - i * 62); g.fillStyle = i % 2 ? "#c99a45" : "#e0b45a"; g.fillRect(x - 92 + Math.sin(i * 2.1) * 8 + sh * i / 9, by - bh, 184, bh - 3); } g.restore();
      person(x + sh, y, 270, { a: k, col: GOLD, hair: "short", dir: 1, bow: P(t, 13.4, 14.4) * .9, light: null, dark: .15 * (1 - w) }); glow(x, y - 230, 190, "#ffdc7a", .5 * up * k * (1 - .5 * P(t, 13.5, 15))); };
    const k1 = 1 - sc + end; kid(mix(540, 290, end), cl(k1));
    if (t < 17.8) { person(870, 1650, 430, { a: 1 - sc, col: PLUM, hair: "long", dir: -1, arm: up < 1 || t < 10 ? [-120, -330] : null }); [[150, RED, "bun"], [270, TEAL, "short"]].forEach(([x, c, h], i) => person(x - 90 * up, 1650, 235, { a: (1 - sc) * (1 - .55 * up), col: c, hair: h, dir: 1, dark: .5 * up })); }
    const q = { s: 48, max: 300 }; [["تو از همه باهوش‌تری.", "You're the smartest of all."], ["تو با بقیه فرق داری.", "You're not like the others."], ["حق تو بیشتر است.", "You deserve more than them."]].forEach((b, i) => bubble(L(...b), 850, 1130, env(t, 3.8 + i * 2, 5.7 + i * 2, .3), "#6a4a7c", 850, q));
    if (sc) { const f = env(t, 18, 20.6, .35), by = 1650, x = mix(480, 740, end); person(x, by, 270, { a: sc, col: TEAL, hair: "bun", dir: 1, sit: f, bow: f * 1.2, light: null }); person(x + 180, by, 430, { a: sc, col: RED, hair: "short", dir: -1, lean: -.25 * f, arm: t > 19.4 ? [-120, -235] : null }); glow(x + 60, 1420, 420, "#ffd08a", .2 * P(t, 20, 22)); }
    bubble(L("نشد؟ عیبی ندارد. من کنارت هستم.", "It didn't work? That's okay. I'm here."), 640, 1130, env(t, 19.8, 23.2), "#86402f", 660, { s: 48, max: 460 });
  }
};

/* حباب شیشه‌ای: کنترل به اسم دلسوزی */
FILMS.glass = {
  T: 35, view: [.85, 150, -100], accent: "#a6d98b", coat: PLUM, hair: "long", name: ["کنترل به اسم دلسوزی", "Control that calls itself care"], topic: "psy",
  def: ["از خودت بپرس: کنار من قوی‌تر می‌شود یا وابسته‌تر؟", "Ask yourself: next to me, do they grow stronger or more dependent?"],
  src: ["محک استقلال، الهام از اریک فروم، «هنر عشق ورزیدن»، ۱۹۵۶", "The independence test, after Erich Fromm, The Art of Loving, 1956"],
  cap: [[.4, 3, "نهالی را\nدوست داشتی.", "You loved it."], [3.6, 6.4, "باد آمد. ترسیدی.", "The wind came.\nYou got scared."], [7, 10, "رویش شیشه گذاشتی.\nاسمش را گذاشتی محافظت.", "You put glass over it.\nYou called it protection."], [12.4, 15.6, "قد کشید.\nشیشه نکشید.", "It grew.\nThe glass didn't."], [16.2, 19.4, "حالا به‌جای نهال،\nبچه‌ات یا همسرت را\nبگذار.", "Next to you, does it\ngrow or shrink?"], [21.2, 23.8, "باد هنوز هست.", "The wind is still there."], [24.4, 28.2, "ولی حالا ریشه دارد.\nو تو هنوز کنارشی.", "But now it has roots.\nAnd you're still beside it."]],
  music: { ch: WARM, warm: 20.4, dyn: [[0, .7], [8, .5], [16, .35], [21, 1], [35, .8]] },
  cues: [[3.6, "whoosh"], [7.6, "chime"], [12.6, "low"], [16.4, "heart"], [17.6, "heart"], [20, "rise"], [21.4, "whoosh"], [22.4, "chime"]],
  draw(t) {
    const on = P(t, 7, 8), off = P(t, 19.6, 21), gl = on * (1 - off), w = mix(mix(.55, .15, P(t, 4, 14)), .95, P(t, 20.5, 24)); bg(mixc("#1a2440", "#6fa6c4", w), mixc("#2c3b52", "#f4d2a2", w)); if (w > .7) glow(840, 880, 420, "#fff0c0", (w - .7) * 2);
    hill(1500, 22, 3, mixc("#22344a", "#8fb184", w)); hill(1600, 12, 1, mixc("#17242f", "#5d8a5e", w));
    const gr = .28 + .3 * P(t, 9.5, 13.5) + .75 * P(t, 21, 26.5), cr = P(t, 12, 16) * (1 - P(t, 20.4, 22.5)), wind = (env(t, 3.4, 7, .4) + .4 * env(t, 21, 28, .6)), bx = 420, by = 1620;
    if (wind > .02) for (let i = 0; i < 9; i++) { const u = (t * .7 + i * .37) % 1; line([[u * 1300 - 150, 800 + i * 90], [u * 1300 - 30, 790 + i * 90]], 5, "#fff", .25 * wind * Math.sin(u * 3.14)); }
    const h = 620 * gr, sway = Math.sin(t * 3.2) * .1 * wind * (1.3 - gr * .5) + .14 * wind, pts = [], N = 16, dead = cr * .55; for (let i = 0; i <= N; i++) { const u = i / N, b = cr * Math.sin(u * 5.2) * 95 * u; pts.push([bx + b + sway * h * u * u, by - h * u * (1 - .38 * cr * u)]); }
    const leaf = mixc("#6fb05c", "#a19a5a", dead); line(pts, 10 + 16 * gr, mixc("#5d7a45", "#7a5a3c", cl(gr - .5)));
    for (let i = 3; i <= N; i++) { const [x, y] = pts[i], s = (1 - Math.abs(i / N - .7)) * 62 * (.45 + gr * .75), d = i % 2 ? 1 : -1; g.save(); g.translate(x, y); g.rotate(d * (.6 + .6 * dead) + sway); g.fillStyle = mixc(leaf, "#ffffff", i % 3 * .06); g.beginPath(); g.ellipse(d * s * .8, 0, s, s * .42, 0, 0, 7); g.fill(); g.restore(); }
    const cr2 = P(t, 23, 26.5); if (cr2) [[-110, 40, 120], [105, 30, 125], [0, -70, 150], [-60, 130, 105], [70, 135, 105]].forEach(([dx, dy, r], i) => dot(pts[N][0] + dx, pts[N][1] + 90 + dy, r * cr2, mixc("#6fb05c", "#8cc873", i / 5), .96));
    if (gr > .9) for (let i = 0; i < 7; i++) { const [x, y] = pts[Math.min(N, 12 + i)]; dot(x + [-120, 90, -20, 130, -70, 40, 0][i], y + [120, 20, 60, 110, 30, 160, -40][i], 15, "#f6a5a0", P(t, 25 + i * .15, 26 + i * .15)); }
    if (gl > .01 || (t > 7 && t < 21.4)) { const gy = -520 * (1 - on) - 700 * off, a = cl(on * 3) * (1 - P(t, 20.4, 21.2)); g.save(); g.globalAlpha = a; g.translate(0, gy); g.beginPath(); g.moveTo(bx - 175, by + 8); g.lineTo(bx - 175, by - 280); g.arc(bx, by - 280, 175, Math.PI, 0); g.lineTo(bx + 175, by + 8); g.closePath(); g.fillStyle = "rgba(200,228,240,.16)"; g.fill(); g.strokeStyle = "rgba(230,245,255,.75)"; g.lineWidth = 7; g.stroke(); line([[bx - 125, by - 330], [bx - 132, by - 120]], 13, "#fff", .35); dot(bx, by - 474, 20, "#dbeef5"); g.restore(); }
    person(790, 1650, 480, { col: PLUM, hair: "long", dir: -1, arm: env(t, 6.6, 9, .3) > .2 || env(t, 19.4, 21, .3) > .2 ? [-170, -370] : [-60, -230], bow: .6 * P(t, 15.5, 17) * (1 - P(t, 19.4, 20)), dark: .35 * (1 - w) });
  }
};

/* خط روشن: «نه» یک جملهٔ کامل است */
FILMS.line = {
  T: 37, view: [1, 0, -270], accent: "#ffd37a", name: ["مرز یعنی این", "What a boundary is"], topic: "psy",
  def: ["مرز، تنبیه دیگری نیست. حرف کوتاهی است دربارهٔ کاری که خودت می‌کنی.", "A boundary doesn't punish anyone. It's a short sentence about what you will do."],
  src: ["اگر از واکنشش می‌ترسی، این تمرین برای تو نیست؛ اول با یک آدم مطمئن یا خط کمک حرف بزن.", "If you fear their reaction, don't practise this alone; talk to someone safe or a helpline first."],
  cap: [[.4, 3, "گفتی «نه».", "You said “no”."], [7.4, 10.6, "هر توضیح،\nیک دستگیره شد.", "Every explanation\nbecame a handle."], [15.4, 18.4, "این بار کوتاه بگو.", "This time, keep it short."], [22.8, 25.4, "همان جمله.\nآرام. دوباره.", "The same sentence.\nCalm. Again."], [26, 30.2, "مرز دیوار نیست.\nدر دارد،\nو کلیدش دست توست.", "A boundary isn't a wall.\nIt has a door,\nand you hold the key."]],
  music: { ch: SAD, warm: 19, dyn: [[0, .6], [8, .7], [14.6, .35], [19, .8], [26, 1], [37, .8]] },
  cues: [[1.2, "chime"], [3.4, "low"], [8, "low"], [11, "low"], [15.6, "heart"], [16.8, "heart"], [18.8, "chime"], [22.2, "chime"], [26.4, "rise"], [28, "warm"]],
  draw(t) {
    const push = P(t, 4, 14), re = P(t, 18.6, 19.8), lx = mix(mix(600, 300, push), 600, P(t, 18.6, 20)), th = mix(mix(1, .12, push), 1.15, re) * P(t, .9, 1.8), w = P(t, 25, 28.5); night3(.8 * w); house(170, 1520, 2.6, mixc("#26324e", "#7a6880", w), cl(.75 - .5 * push + .5 * re)); hill(1530, 10, 1, mixc("#141c30", "#4e5872", w));
    glow(lx, 1600, 330, "#ffd37a", .5 * th * (1 - .75 * w)); line([[lx + 40, 1530], [lx - 48, 1860]], 6 + 20 * th, "#ffe2a0", cl(.25 + th)); 
    if (w) { g.save(); g.globalAlpha = w; g.translate(lx, 1590); line([[-78, 0], [-78, -430], [78, -430], [78, 0]], 14, "#ffe2a0"); glow(0, -210, 330, "#ffd37a", .16); g.restore(); }
    const gx = mix(mix(840, 620, push), 900, P(t, 19.4, 24.6)) + 420 * P(t, 24.6, 27), big = mix(mix(520, 640, push), 500, P(t, 19.4, 24));
    person(gx, 1680, big, { col: "#3f4a63", sc: "#8d94a8", hair: "short", dir: -1, lean: -.3 * push * (1 - re), arm: push > .05 && !re ? [-150, -330 - 10 * Math.sin(t * 6)] : null, a: 1 - P(t, 25.6, 27), walk: env(t, 19.4, 27, .2) > .5 ? t * .8 : 0, dark: .3 * (1 - w) });
    person(mix(mix(360, 215, push), 330, re), 1690, mix(mix(470, 370, push), 480, re), { col: RED, dir: 1, bow: 1.1 * push * (1 - re), light: mix(mix(.7, .15, push), .85, re), dark: .4 * push * (1 - re) });
    const f = P(t, 27.4, 29.4); if (f) person(mix(1000, 760, f), 1690, 440, { a: f, col: TEAL, hair: "long", dir: -1, light: .6, walk: f < 1 ? t : 0 });
    const q = { s: 46, max: 470 }, me = "#86402f", o = (s, a, b, y = 960) => bubble(s, 760, y, env(t, a, b, .3), O3, gx, q), m = (s, a, b, y = 1130) => bubble(s, 330, y, env(t, a, b, .3), me, 300, q);
    m(L("امشب نمی‌آیم.", "I'm not coming tonight."), 1, 3.4); o(L("چرا؟", "Why?"), 3.4, 5.2); m(L("چون خسته‌ام...", "Because I'm tired…"), 4.6, 7.2); o(L("خسته از چی؟", "Tired from what?"), 6.4, 9); m(L("آخر هفتهٔ سختی بود، بعد هم...", "It was a hard week, and then…"), 8.6, 11.4, 1170); o(L("پس من مهم نیستم.", "So I don't matter."), 10.8, 14.6);
    m(L("امشب نمی‌آیم.", "I'm not coming tonight."), 18.7, 21, 1080); o(L("باید توضیح بدهی!", "You owe me an explanation!"), 20.4, 22.6); m(L("امشب نمی‌آیم.", "I'm not coming tonight."), 22.1, 25.2, 1080);
  }
};

/* خطای منبع: دیدی یا شنیدی؟ */
FILMS.balloon = {
  T: 38, view: [.85, 40, 0], accent: "#8fc7ff", coat: TEAL, name: ["دیدی یا شنیدی؟", "Did you see it, or hear it?"], topic: "psy",
  def: ["گاهی خود خاطره می‌ماند، ولی یادمان می‌رود از کجا آمده.", "Sometimes the memory stays, but we forget where it came from."],
  src: ["پایش منبع: جانسون، هاشترودی و لیندزی، ۱۹۹۳", "Source monitoring: Johnson, Hashtroudi & Lindsay, 1993"],
  cap: [[.4, 3, "این عکس را\nخوب ببین.", "Look carefully\nat this photo."], [9.6, 13.6, "یک روز آفتابی،\nیک سگ کوچک،\nیک بادکنک قرمز.", "A sunny day,\na little dog,\na red balloon."], [14.2, 16.4, "حالا بگو.", "Now tell me."], [23.4, 26.4, "عکس را دوباره ببین.", "Look at the photo again."], [27, 31.4, "قرمز را ندیدی.\nمن گفتم قرمز.", "You never saw red.\nI told you red."]],
  music: { ch: WARM, warm: 27, dyn: [[0, .6], [9, .5], [17, .3], [24, .6], [28, 1], [38, .8]] },
  cues: [[3.2, "pop"], [8.8, "whoosh"], [16.8, "tick"], [18, "tick"], [19.2, "tick"], [20.4, "tick"], [21.6, "tick"], [26.2, "low"], [27, "rise"]],
  draw(t) {
    bg("#1c2038", "#12131f"); glow(540, 1050, 800, "#5c78b8", .3);
    const photo = (a, zoom) => { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(540, 1090); g.rotate(-.025); g.scale(mix(.95, 1, a), mix(.95, 1, a)); g.translate(-540, -1090); g.fillStyle = "#f6f1e6"; g.fillRect(150, 560, 780, 1010); g.beginPath(); g.rect(190, 600, 700, 830); g.clip();
      const s = g.createLinearGradient(0, 600, 0, 1430); s.addColorStop(0, "#9fd0e8"); s.addColorStop(1, "#fbe6bd"); g.fillStyle = s; g.fillRect(190, 600, 700, 830); glow(770, 720, 220, "#fff2b8", .9); g.fillStyle = "#8fb878"; g.beginPath(); g.ellipse(540, 1450, 620, 200, 0, 0, 7); g.fill(); house(300, 1290, 1.7, "#c98a68", .2, { flat: 1 });
      person(560, 1390, 330, { col: GOLD, hair: "bun", dir: 1, arm: [78, -240] }); line([[638, 1150], [668, 960]], 4, "#555"); g.fillStyle = "#3f7fd0"; g.beginPath(); g.ellipse(672, 890, 58, 72, 0, 0, 7); g.fill(); dot(652, 864, 13, "#cfe3ff", .8); if (zoom) { g.strokeStyle = `rgba(255,255,255,${zoom})`; g.lineWidth = 9; g.beginPath(); g.arc(672, 890, 108, 0, 7); g.stroke(); }
      g.fillStyle = "#7a5238"; g.beginPath(); g.ellipse(770, 1370, 54, 27, 0, 0, 7); g.fill(); dot(822, 1340, 22, "#7a5238"); [735, 760, 785, 808].forEach(x => g.fillRect(x - 5, 1380, 10, 32)); line([[718, 1362], [692, 1330]], 9, "#7a5238"); g.restore(); };
    photo(env(t, 3, 9), 0); photo(P(t, 23.2, 24), P(t, 25.6, 26.4) * (.7 + .3 * Math.sin(t * 4)));
    const q = env(t, 16.4, 23, .4); if (q) { text(L("بادکنک چه رنگی بود؟", "What colour was the balloon?"), 540, 760, 70, { a: q, w: 750 }); [["#3f7fd0", 300], ["#d04a43", 540], ["#e0b545", 780]].forEach(([c, x]) => { g.save(); g.globalAlpha = q; g.translate(0, Math.sin(t * 2 + x) * 14); line([[x, 1170], [x, 1330]], 4, "#8b90a8"); g.fillStyle = c; g.beginPath(); g.ellipse(x, 1080, 88, 106, 0, 0, 7); g.fill(); dot(x - 30, 1040, 18, "#fff", .5); g.restore(); }); for (let i = 0; i < 5; i++) dot(460 + i * 40, 1450, 9, "#8fc7ff", q * (t > 16.8 + i * 1.2 ? 1 : .25)); }
  }
};

/* اثر حقیقت توهمی: جمله عوض نمی‌شود، فقط تکرار می‌شود */
const EC = [[270, 1120, RED, "bun"], [810, 1180, TEAL, "short"], [200, 1440, PLUM, "long"], [860, 1500, GOLD, "bun"], [430, 1330, SLATE, "short"], [650, 1400, OLIVE, "long"], [330, 1690, "#8a5a6b", "short"], [730, 1720, "#5a7a8a", "bun"]];
FILMS.echo = {
  T: 34, view: [.85, 40, 0], accent: "#f0a7d0", name: ["اثر حقیقت توهمی", "The illusory truth effect"], topic: "psy",
  def: ["جمله‌ای که بارها شنیده‌ایم، درست‌تر به نظر می‌رسد؛ حتی اگر درست نباشد.", "A sentence we've heard many times feels truer, even when it isn't."],
  src: ["ولانی و همکاران، ۲۰۲۳: تکرار، هم باور را بیشتر می‌کند و هم میل به فرستادن برای دیگران را.", "Vellani et al., 2023: repetition raises both belief and the urge to share."],
  cap: [[17.2, 20, "کم‌کم درست‌تر\nبه نظر آمد؟", "Did it start\nto feel truer?"], [20.6, 23.4, "ولی درست نیست.", "But it isn't true."], [24, 27.4, "دلیل تازه‌ای نیامد.\nفقط تکرار شد.", "No new evidence came.\nIt was only repeated."]],
  music: { ch: SAD, warm: 9, dyn: [[0, .4], [8, .7], [16, 1.1], [20.4, .3], [25, .8], [34, .8]] },
  cues: [[.8, "tick"], ...[3.6, 6, 8, 9.6, 10.9, 12, 12.9, 13.7].map(a => [a, "pop"]), [20.5, "low"], [24.2, "chime"]],
  draw(t) {
    let n = 0; const st = [3.6, 6, 8, 9.6, 10.9, 12, 12.9, 13.7]; st.forEach(a => n += P(t, a, a + .5)); const k = n / 8, off = P(t, 20.3, 21); bg(mixc(mixc("#1b1a26", "#4a2c4c", k), "#2c2c40", off), mixc(mixc("#15141e", "#a65a78", k), "#242436", off)); glow(540, 760, 700, "#ffb4dc", .45 * k * (1 - off));
    EC.map((e, i) => [...e, i]).sort((a, b) => a[1] - b[1]).forEach(([x, y, c, h, i]) => { const a = P(t, st[i] - .3, st[i] + .4); if (!a) return; person(x, y + 60, 260, { a, col: c, hair: h, dir: x > 540 ? -1 : 1, dark: .55 * off }); const s = env(t, st[i], Math.max(st[i] + 1.8, 15.5), .3) * (.7 + .3 * Math.sin(t * 5 + i)); g.save(); g.globalAlpha = s; g.fillStyle = "#ffe3f2"; rr(x - 52, y - 268, 104, 58, 24); g.fill(); for (let j = 0; j < 3; j++) dot(x - 24 + j * 24, y - 239, 6, "#8a4a6e"); g.restore(); });
    const a = P(t, .5, 1.2) * (1 - P(t, 27.2, 28)), pulse = st.reduce((m, b) => Math.max(m, env(t, b, b + .5, .22)), 0), s = mix(56, 86, k) * (1 + .05 * pulse), y = 700;
    text(L("«دیوار چین\nاز ماه دیده می‌شود.»", "“The Great Wall\ncan be seen from the Moon.”"), 540, y, FA ? s : s * .72, { a: a * mix(mix(.45, 1, k), .55, off), w: Math.round(mix(500, 850, k)), max: 900, c: mixc("#cfc8d4", "#fff4d8", k) });
    if (off) for (const d of [-1, 1]) { const yy = y + d * (FA ? s * .75 : s * .72 * .65) + 4; line([[540 - 370 * off, yy], [540 + 370 * off, yy]], 8, "#ff8fa6", a * .9); }
  }
};

/* لغزش تدریجی: دروغ بزرگ‌تر، آژیر ساکت‌تر */
const LI = [3.4, 7.4, 11, 14.2];
FILMS.slide = {
  T: 36, view: t => [.85, 162, 20 - 330 * P(t, 6.5, 14.5) * (1 - P(t, 21.4, 24.6))], accent: "#ff9d8a", coat: SLATE, hair: "short", name: ["لغزش آرام", "The slow slide"], topic: "psy",
  def: ["به دروغ خودمان هم عادت می‌کنیم؛ هر بار آسان‌تر، و گاهی بزرگ‌تر.", "We get used to our own lies too: easier each time, and sometimes bigger."],
  src: ["گرت، لاتزارو، اریلی و شاروت، ۲۰۱۶. آزمایش در یک بازی پولی بود، نه در زندگی روزمره.", "Garrett, Lazzaro, Ariely & Sharot, 2016. Tested in a money game, not in daily life."],
  cap: [[.4, 3, "یک دروغ کوچک.", "One small lie."], [4.2, 6.8, "قلبت تند زد.", "Your heart raced."], [8.2, 10.6, "دومی آسان‌تر بود.", "The second was easier."], [11.6, 13.8, "سومی\nفقط یک جمله بود.", "The third was\njust a sentence."], [15.2, 18.6, "دروغ بزرگ‌تر شد.\nآژیر ساکت‌تر.", "The lie got bigger.\nThe alarm got quieter."], [19.2, 22, "برگرد. راستش را بگو.", "Turn around.\nTell the truth."], [23.4, 29.4, "سخت است؟\nیعنی آژیر\nدوباره کار می‌کند.", "Is it hard?\nThen the alarm\nis working again."]],
  music: { ch: SAD, warm: 23, dyn: [[0, .6], [11, .5], [15, .3], [22, .5], [24, 1], [36, .8]] },
  cues: [[3.8, "heart"], [4.6, "heart"], [5.4, "heart"], [6.2, "heart"], [7.8, "heart"], [9, "heart"], [11.6, "heart"], [14.6, "low"], [22.6, "heart"], [23.4, "heart"], [24.2, "heart"], [25, "chime"], [26, "rise"]],
  draw(t) {
    const st = LI.reduce((s, a) => s + P(t, a, a + .9), 0), bk = P(t, 21.4, 24.6), d = st / 4 * (1 - bk); bg(mixc("#5a7596", "#20263f", d), mixc("#e9b790", "#1b1a2a", d));
    const S = [[930, 990], [760, 1110], [590, 1260], [400, 1450], [170, 1680]], C = ["#6d7c94", "#56647e", "#414c66", "#2e364e", "#1d2236"];
    for (let i = 0; i < 5; i++) { g.fillStyle = mixc(C[i], "#e9b790", .18 * bk); g.fillRect(i ? S[i][0] - 110 : S[0][0] - 90, S[i][1], W, H); }
    g.fillStyle = "#1d2236"; g.fillRect(0, S[4][1], W, H); const u = st * (1 - bk), i = Math.min(3, Math.floor(u)), f = u - i, x = mix(S[i][0], S[i + 1][0], f), y = mix(S[i][1], S[i + 1][1], f * f), mv = f > .02 && f < .98;
    const al = [1, .62, .32, .1, .02], n = cl(st, 0, 4), z = Math.min(3, Math.floor(n)), alarm = t < 3.5 ? 0 : bk > .1 ? bk : mix(al[Math.max(0, z - 1)], al[Math.max(0, Math.min(3, z - 1 + (n % 1 ? 1 : 0)))], n % 1), sz = 1 + st * .7;
    const bt = Math.pow(Math.max(0, Math.sin(t * 7.8)), 6); for (let r = 0; r < 3; r++) { g.strokeStyle = `rgba(255,140,120,${alarm * (.7 - r * .2) * (.5 + .5 * bt)})`; g.lineWidth = 9; g.beginPath(); g.arc(x, y - 190, 90 + r * 48 * (1 + .15 * bt), 0, 7); g.stroke(); } glow(x, y - 190, 260, "#ff8c78", alarm * .55 * (.6 + .4 * bt));
    person(x, y, 330, { col: SLATE, hair: "short", dir: bk > .05 ? 1 : -1, walk: mv ? t : 0, dark: .55 * d, bow: .5 * d, light: bk > .5 ? (bk - .5) : null });
    if (st > .1 && bk < .98) { const a = cl(st) * (1 - bk), bx = cl(x + 210, 200, 880), w = 62 * sz; g.save(); g.globalAlpha = a; g.fillStyle = "#2b1c30"; rr(bx - w * .5, y - w * .8, w, w * .8, 12); g.fill(); g.strokeStyle = "#c78a9a"; g.lineWidth = 5; g.stroke(); g.restore(); text(L("دروغ", "lie"), bx, y - w * .4, 15 * sz + 4, { a, sh: 0, w: 750, c: "#ffd5dc" }); line([[x + 30, y - 120], [bx - w * .5, y - w * .5]], 5, "#c78a9a", a); }
  }
};

/* وقفه: خوشی را قطع کن تا برگردد */
FILMS.pause = {
  T: 34, view: [.85, 30, -30], accent: "#ffcf86", coat: OLIVE, hair: "long", name: ["قدرت وقفه", "The power of a pause"], topic: "psy",
  def: ["وقفه‌ای کوتاه، چیزِ خوشایند را دوباره تازه می‌کند.", "A short break makes a pleasant thing feel new again."],
  src: ["نلسون و میویس، ۲۰۰۸. مردم خودشان پیش‌بینی می‌کنند که وقفه لذت را کم کند.", "Nelson & Meyvis, 2008. People themselves expect the break to spoil the pleasure."],
  cap: [[.4, 3.4, "صدا را روشن کن.\nبه این آهنگ گوش بده.", "Turn the sound on.\nListen to this tune."], [6.4, 9.4, "کم‌کم کمتر\nمی‌شنوی‌اش.", "Little by little,\nyou hear it less."], [10.4, 12.8, "حالا قطع.", "Now, stop."], [16.2, 19, "برگشت.", "It's back."], [19.6, 23, "همان آهنگ بود.\nولی تو تازه شنیدی.", "It was the same tune.\nBut you heard it anew."], [23.6, 27.4, "خوشی‌ها را\nیک‌نفس تمام نکن.", "Don't finish good things\nin one breath."]],
  music: { ch: WARM, warm: 0, dyn: [[0, .9], [6, .75], [10.2, .6], [10.5, 0], [15.6, 0], [15.9, 1.15], [34, .9]] },
  cues: [[15.8, "warm"], [16, "chime"]],
  draw(t) {
    const stp = P(t, 10.2, 10.7) * (1 - P(t, 15.7, 16.3)), lv = mix(mix(1, .3, P(t, 3, 10)), 1, P(t, 15.7, 16.6)) * (1 - stp); bg(mixc("#12131f", "#3c4f74", lv), mixc("#191a28", "#d98f68", lv)); stars(t, .3);
    hill(1500, 20, 2, mixc("#181b2b", "#7b6582", lv)); hill(1630, 10, 1, mixc("#10121e", "#46506c", lv)); glow(330, 1330, 520, "#ffcf86", .6 * lv);
    g.fillStyle = mixc("#2a2730", "#8c5c3e", lv); rr(230, 1470, 230, 170, 18); g.fill(); dot(345, 1555, 48, mixc("#17151d", "#3b2620", lv)); g.save(); g.translate(345, 1430); g.fillStyle = mixc("#3a343c", "#e0b060", lv); g.beginPath(); g.moveTo(-18, 42); g.quadraticCurveTo(-30, -60, -130, -150); g.lineTo(110, -190); g.quadraticCurveTo(20, -70, 22, 42); g.fill(); g.restore();
    for (let i = 0; i < 16; i++) { const u = (t * .16 + i / 16) % 1, x = 330 + u * 620 + Math.sin(i * 5) * 60, y = 1240 - u * 560 + Math.sin(t * 2 + i * 2) * 46, a = Math.sin(u * 3.14) * lv, c = ["#ffe0a0", "#ffb38a", "#b8e0d4", "#f3b7d0"][i % 4], s = 24 + i % 3 * 7; dot(x, y, s, c, a); line([[x + s * .85, y], [x + s * .85, y - s * 3.4], [x + s * 2, y - s * 2.6]], 8, c, a); }
    person(770, 1690, 500, { col: OLIVE, hair: "long", dir: -1, lean: Math.sin(t * 2.6) * .28 * lv, dark: .65 * (1 - lv), bow: .5 * stp, arm: lv > .75 ? [-120, -330 - 26 * Math.sin(t * 2.6)] : null });
    if (stp > .1) for (let i = 0; i < 5; i++) dot(460 + i * 40, 1060, 9, "#ffcf86", stp * (t > 11.2 + i * .9 ? 1 : .2));
  }
};
