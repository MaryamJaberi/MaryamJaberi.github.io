/* سینمای دانش‌سرا — موتور مشترکِ کم‌توکن برای پخش و ضبط ویدیوهای ۹:۱۶ با ۸ استایل متفاوت.
   بدون وابستگی بیرونی؛ قابل استفاده هم‌زمان توسط Antigravity و Claude فقط با افزودن یک JSON کوتاه. */
(() => {
"use strict";
const $ = id => document.getElementById(id);
const fa = n => Number(n).toLocaleString("fa-IR");
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

/* ۱۶ پالت و استایل بصریِ بومِ ویدیو (۸ پایه + ۸ نسل ۲ مطابق STYLE_BIBLE) */
const STYLES = {
  "paper-collage":       { bg:"#F7F2E8", card:"rgba(250,246,238,.94)", ink:"#1F1B16", sub:"#52493D", accent:"#0A6B60", tagBg:"#0A6B60", motion:"collage", frame:"torn" },
  "clay-stopmotion":     { bg:"#F6EFE9", card:"rgba(255,250,246,.95)", ink:"#271F1A", sub:"#5E5047", accent:"#C25E3A", tagBg:"#C25E3A", motion:"clay",    frame:"soft" },
  "watercolor-tale":     { bg:"#F4F7F6", card:"rgba(252,253,252,.92)", ink:"#19262B", sub:"#465A61", accent:"#1E7A74", tagBg:"#1E7A74", motion:"wash",    frame:"wash" },
  "notebook-doodle":     { bg:"#FBF9F2", card:"rgba(255,253,245,.96)", ink:"#1E2430", sub:"#4D5566", accent:"#B45309", tagBg:"#1E3A8A", motion:"doodle",  frame:"grid" },
  "linocut-woodblock":   { bg:"#F5EFE3", card:"rgba(24,22,19,.92)",    ink:"#FAF5EB", sub:"#D8CFC0", accent:"#C85A32", tagBg:"#C85A32", motion:"collage", frame:"bold" },
  "modern-miniature":    { bg:"#F4F1EA", card:"rgba(251,248,240,.94)", ink:"#1E2A2B", sub:"#4F5D5E", accent:"#0F766E", tagBg:"#B4832C", motion:"wash",    frame:"gold" },
  "kinetic-data-craft":  { bg:"#F5F2EB", card:"rgba(255,253,249,.95)", ink:"#1B1B1B", sub:"#475569", accent:"#A8481A", tagBg:"#264653", motion:"doodle",  frame:"soft" },
  "shadow-lantern":      { bg:"#121622", card:"rgba(16,20,34,.90)",    ink:"#FDF6E7", sub:"#CBD5E1", accent:"#E5A93C", tagBg:"#B45309", motion:"wash",    frame:"lantern" },
  "risograph-print":     { bg:"#F5EFE6", card:"rgba(250,245,238,.94)", ink:"#1A1A1A", sub:"#4A4E5A", accent:"#E84A5F", tagBg:"#1D3557", motion:"collage", frame:"bold" },
  "felt-embroidery":     { bg:"#FAF3E0", card:"rgba(250,243,224,.94)", ink:"#2F3E46", sub:"#4D5D65", accent:"#4A7C59", tagBg:"#D97757", motion:"clay",    frame:"soft" },
  "cyanotype-blueprint": { bg:"#0B2545", card:"rgba(11,37,69,.92)",    ink:"#EEF4ED", sub:"#B8CBE0", accent:"#8DA9C4", tagBg:"#134074", motion:"doodle",  frame:"grid" },
  "charcoal-gold":       { bg:"#141414", card:"rgba(22,22,22,.92)",    ink:"#F2EDE4", sub:"#CFC7B8", accent:"#8A5E10", tagBg:"#8A5E10", motion:"wash",    frame:"lantern" },
  "botanical-ink":       { bg:"#F4ECD8", card:"rgba(248,243,230,.94)", ink:"#1E1E1E", sub:"#4E5047", accent:"#2D4A3E", tagBg:"#8C4A32", motion:"wash",    frame:"wash" },
  "bauhaus-poster":      { bg:"#F7F3E9", card:"rgba(252,249,242,.95)", ink:"#003049", sub:"#334E68", accent:"#D62828", tagBg:"#003049", motion:"doodle",  frame:"bold" },
  "ceramic-tile":        { bg:"#F8F4EC", card:"rgba(252,250,245,.94)", ink:"#0E4F4E", sub:"#3D6261", accent:"#0E7C7B", tagBg:"#B47B1E", motion:"wash",    frame:"gold" },
  "modern-ukiyoe":       { bg:"#F3E9DC", card:"rgba(249,243,234,.94)", ink:"#264653", sub:"#4A636E", accent:"#C8553D", tagBg:"#264653", motion:"wash",    frame:"wash" }
};

/* ۷ موتور موسیقیِ آرامِ ساخته‌شده داخل مرورگر (Web Audio API — بدون فایل MP3، قابل ضبط در .webm) */
const AUDIO_PRESETS = {
  "felt-piano":      { freqs:[220.0, 261.63, 329.63, 392.0, 293.66, 349.23, 440.0, 523.25], type:"sine",     step:2.1, decay:2.5, gain:0.055 },
  "rain-breath":     { freqs:[174.61, 220.0, 261.63, 329.63, 196.0, 246.94, 293.66, 392.0], type:"triangle", step:2.6, decay:3.0, gain:0.045, rain:true },
  "kalimba-warm":    { freqs:[261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 392.0, 329.63], type:"sine",     step:1.4, decay:1.6, gain:0.052 },
  "tick-focus":      { freqs:[329.63, 392.0, 440.0, 392.0, 293.66, 349.23, 392.0, 523.25],  type:"triangle", step:1.2, decay:1.1, gain:0.045 },
  "dramatic-pulse":  { freqs:[146.83, 174.61, 220.0, 261.63, 164.81, 196.0, 246.94, 329.63],type:"sine",     step:2.4, decay:2.8, gain:0.060 },
  "hopeful-strings": { freqs:[220.0, 277.18, 329.63, 440.0, 246.94, 329.63, 392.0, 493.88], type:"triangle", step:2.2, decay:2.9, gain:0.048 },
  "persian-santur":  { freqs:[220.0, 246.94, 261.63, 293.66, 329.63, 349.23, 415.30, 440.0],type:"triangle", step:1.5, decay:1.8, gain:0.046 }
};

let episodes = [];
let curEp = null;
let loadedImgs = [];
let totalDur = 40;
let playing = false;
let elapsed = 0;
let lastTs = 0;
let rafId = 0;
let muted = false;
let recording = false;

/* Web Audio state */
let actx = null, masterGain = null, audioDest = null, noteTimer = 0, noteIdx = 0, rainNode = null, ownMusic = null;

function initAudio() {
  if (actx) return;
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!AC) return;
  actx = new AC();
  masterGain = actx.createGain();
  masterGain.gain.value = muted ? 0 : 0.85;
  masterGain.connect(actx.destination);
  if (actx.createMediaStreamDestination) {
    audioDest = actx.createMediaStreamDestination();
    masterGain.connect(audioDest);
  }
}

function stopAudio() {
  clearInterval(noteTimer); noteTimer = 0;
  if (ownMusic) ownMusic.el.pause();
  if (rainNode) { try { rainNode.stop(); } catch (_) {} rainNode = null; }
}

function startAudio(presetKey) {
  stopAudio();
  initAudio();
  if (!actx) return;
  if (actx.state === "suspended") actx.resume().catch(() => {});
  /* An episode with its own piece plays that file, in step with the picture */
  if (curEp && curEp.music) {
    if (!ownMusic || ownMusic.src !== curEp.music) {
      const el = new Audio(curEp.music);
      actx.createMediaElementSource(el).connect(masterGain);
      ownMusic = { el, src: curEp.music };
    }
    ownMusic.el.currentTime = elapsed;
    ownMusic.el.play().catch(() => {});
    return;
  }
  const p = AUDIO_PRESETS[presetKey] || AUDIO_PRESETS["felt-piano"];
  noteIdx = 0;

  if (p.rain) {
    const buf = actx.createBuffer(1, actx.sampleRate * 2, actx.sampleRate);
    const ch = buf.getChannelData(0);
    let last = 0;
    for (let i = 0; i < ch.length; i++) {
      const w = Math.random() * 2 - 1;
      ch[i] = (last + 0.02 * w) / 1.02;
      last = ch[i];
      ch[i] *= 0.12;
    }
    const src = actx.createBufferSource();
    src.buffer = buf; src.loop = true;
    const flt = actx.createBiquadFilter();
    flt.type = "lowpass"; flt.frequency.value = 620;
    const rg = actx.createGain(); rg.gain.value = 0.25;
    src.connect(flt); flt.connect(rg); rg.connect(masterGain);
    src.start();
    rainNode = src;
  }

  const playNote = () => {
    if (!actx || !playing) return;
    const now = actx.currentTime;
    const f = p.freqs[noteIdx % p.freqs.length];
    noteIdx++;
    const osc = actx.createOscillator();
    const g = actx.createGain();
    osc.type = p.type;
    osc.frequency.setValueAtTime(f, now);
    g.gain.setValueAtTime(0.0001, now);
    g.gain.linearRampToValueAtTime(p.gain, now + 0.14);
    g.gain.exponentialRampToValueAtTime(0.0001, now + p.decay);
    osc.connect(g); g.connect(masterGain);
    osc.start(now); osc.stop(now + p.decay + 0.08);
  };
  playNote();
  noteTimer = setInterval(playNote, Math.round(p.step * 1000));
}

/* Canvas Rendering (720x1280 9:16 Vertical Cinema) */
const cv = $("cv"), ctx = cv.getContext("2d");

function wrapPersian(context, text, maxW) {
  const words = String(text || "").split(/\s+/);
  const lines = [];
  let cur = "";
  for (const w of words) {
    const test = cur ? cur + " " + w : w;
    if (context.measureText(test).width > maxW && cur) { lines.push(cur); cur = w; }
    else cur = test;
  }
  if (cur) lines.push(cur);
  return lines;
}

function roundRect(c, x, y, w, h, r) {
  c.beginPath();
  c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r); c.closePath();
}

function sceneAt(t) {
  let acc = 0;
  const scs = curEp.scenes || [];
  for (let i = 0; i < scs.length; i++) {
    const d = scs[i].dur || 10;
    if (t < acc + d || i === scs.length - 1) {
      return { idx: i, sc: scs[i], localT: Math.max(0, t - acc), dur: d, p: Math.min(1, Math.max(0, (t - acc) / d)) };
    }
    acc += d;
  }
  return { idx: 0, sc: scs[0], localT: 0, dur: 10, p: 0 };
}

function drawProceduralBackdrop(st, idx, p, sc) {
  const W = 720, H = 1280;
  const motif = (sc && sc.motif) || "";
  const ac = (curEp && curEp.accent) || st.accent;
  const bob = Math.sin(p * Math.PI * 2) * 10;
  const breathe = 1 + Math.sin(p * Math.PI * 2) * 0.04;

  /* 1. Rich style-specific paper/canvas surface */
  ctx.fillStyle = st.bg;
  ctx.fillRect(0, 0, W, H);

  if (st.frame === "grid") {
    /* Notebook graph paper + red margin line + subtle punch holes */
    ctx.strokeStyle = "rgba(30,64,175,.09)"; ctx.lineWidth = 1;
    for (let x = 32; x < W; x += 32) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 32; y < H; y += 32) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    ctx.strokeStyle = "rgba(220,38,38,.26)"; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(W - 76, 0); ctx.lineTo(W - 76, H); ctx.stroke();
    ctx.fillStyle = "rgba(30,41,59,.14)";
    for (const hy of [190, 620, 1050]) { ctx.beginPath(); ctx.arc(W - 36, hy, 12, 0, Math.PI * 2); ctx.fill(); }
  } else if (st.frame === "wash") {
    /* Soft blooming Persian watercolor washes */
    const washes = [
      [W * 0.25, H * 0.24, 300, ac + "30"],
      [W * 0.78, H * 0.42, 340, "#F59E0B26"],
      [W * 0.48, H * 0.62, 320, "#0F766E24"]
    ];
    for (const [wx, wy, wr, col] of washes) {
      const g = ctx.createRadialGradient(wx + bob, wy, 20, wx, wy, wr);
      g.addColorStop(0, col); g.addColorStop(1, "transparent");
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
  } else if (st.frame === "soft") {
    /* Warm clay studio spotlight & soft horizon backdrop */
    const g = ctx.createRadialGradient(W * 0.5, H * 0.34, 40, W * 0.5, H * 0.4, 520);
    g.addColorStop(0, "#FFF8EE"); g.addColorStop(0.6, st.bg); g.addColorStop(1, "#E4D3C3");
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = "rgba(194,94,58,.11)";
    ctx.beginPath(); ctx.ellipse(W * 0.5, H * 0.59 + ART_DOWN, 280, 56, 0, 0, Math.PI * 2); ctx.fill();
  } else if (st.frame === "lantern") {
    const g = ctx.createRadialGradient(W * 0.5, H * 0.38, 18, W * 0.5, H * 0.38, 430);
    g.addColorStop(0, "rgba(245,180,65,.48)"); g.addColorStop(0.45, "rgba(217,119,6,.16)"); g.addColorStop(1, "transparent");
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  } else {
    const g = ctx.createRadialGradient(W * 0.5, H * 0.36, 30, W * 0.5, H * 0.36, 390);
    g.addColorStop(0, ac + "36"); g.addColorStop(1, "transparent");
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }

  /* 2. Handcrafted Animated Scene Centerpiece (below the caption) */
  ctx.save();
  ctx.translate(W * 0.5, 455 + ART_DOWN + bob * 0.65);

  if (motif === "clay-shield") {
    /* Soft 3D clay shield + brass clock + drifting paper-clay clouds */
    ctx.fillStyle = "rgba(255,255,255,.88)";
    for (const [cx, cy, r] of [[-160 + p * 36, -150, 42], [-125 + p * 36, -162, 52], [150 - p * 30, -120, 40], [182 - p * 30, -132, 48]]) {
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    }
    ctx.shadowColor = "rgba(80,45,25,.24)"; ctx.shadowBlur = 26; ctx.shadowOffsetY = 16;
    const sg = ctx.createLinearGradient(-90, -110, 90, 120);
    sg.addColorStop(0, "#E07A5F"); sg.addColorStop(1, "#B84C32");
    ctx.fillStyle = sg;
    ctx.beginPath();
    ctx.moveTo(0, -120); ctx.bezierCurveTo(105, -105, 118, -30, 102, 50);
    ctx.bezierCurveTo(86, 125, 22, 160, 0, 175);
    ctx.bezierCurveTo(-22, 160, -86, 125, -102, 50);
    ctx.bezierCurveTo(-118, -30, -105, -105, 0, -120); ctx.fill();
    ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
    /* Warm heart / calm emblem on shield */
    ctx.fillStyle = "#FBF3E4";
    ctx.beginPath(); ctx.arc(0, 16, 38 * breathe, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#E07A5F";
    ctx.beginPath(); ctx.arc(0, 16, 16, 0, Math.PI * 2); ctx.fill();
    /* Tiny brass clock beside shield */
    ctx.fillStyle = "#E5B44C"; ctx.beginPath(); ctx.arc(128, 96, 46, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#FFFBF0"; ctx.beginPath(); ctx.arc(128, 96, 36, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#5C4028"; ctx.lineWidth = 5; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(128, 96); ctx.lineTo(128, 72); ctx.moveTo(128, 96); ctx.lineTo(128 + Math.cos(p * 6.28) * 22, 96 + Math.sin(p * 6.28) * 22); ctx.stroke();
  } else if (motif === "tea-breath") {
    /* Warm clay ceramic teacup + rising translucent breath steam ribbons */
    ctx.strokeStyle = "rgba(10,107,96,.42)"; ctx.lineWidth = 14; ctx.lineCap = "round";
    for (let k = -1; k <= 1; k++) {
      ctx.beginPath();
      const sx = k * 48;
      ctx.moveTo(sx, -25);
      ctx.bezierCurveTo(sx - 28, -95 + bob, sx + 32, -165 - bob, sx + Math.sin(p * 6.28 + k) * 18, -235);
      ctx.stroke();
    }
    ctx.shadowColor = "rgba(40,30,20,.22)"; ctx.shadowBlur = 24; ctx.shadowOffsetY = 14;
    const cg = ctx.createLinearGradient(-110, 0, 110, 140);
    cg.addColorStop(0, "#4FA396"); cg.addColorStop(1, "#0A6B60");
    ctx.fillStyle = cg;
    roundRect(ctx, -110, -10, 220, 145, 58); ctx.fill();
    ctx.strokeStyle = "#0A6B60"; ctx.lineWidth = 22;
    ctx.beginPath(); ctx.arc(114, 56, 42, -1.2, 1.2); ctx.stroke();
    ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
    ctx.fillStyle = "#D97742"; ctx.beginPath(); ctx.ellipse(0, -6, 98, 22, 0, 0, Math.PI * 2); ctx.fill();
    /* Breathing halo ring */
    ctx.strokeStyle = "rgba(194,94,58,.32)"; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(0, 45, 165 * breathe, 0, Math.PI * 2); ctx.stroke();
  } else if (motif === "stone-wall") {
    /* Watercolor twilight stone wall dividing warm amber light from cool indigo */
    const leftG = ctx.createRadialGradient(-160, -20, 20, -160, -20, 220);
    leftG.addColorStop(0, "rgba(245,158,11,.42)"); leftG.addColorStop(1, "transparent");
    ctx.fillStyle = leftG; ctx.fillRect(-340, -260, 340, 460);
    const rightG = ctx.createRadialGradient(160, -20, 20, 160, -20, 220);
    rightG.addColorStop(0, "rgba(30,58,138,.30)"); rightG.addColorStop(1, "transparent");
    ctx.fillStyle = rightG; ctx.fillRect(0, -260, 340, 460);
    /* Stacked watercolor stones */
    for (let row = 0; row < 7; row++) {
      const y = -175 + row * 48;
      ctx.fillStyle = row % 2 === 0 ? "#475569" : "#64748B";
      roundRect(ctx, -38, y, 76, 40, 12); ctx.fill();
    }
  } else if (motif === "turquoise-gate") {
    /* Persian arched turquoise wooden garden gate opening with golden light */
    const sunG = ctx.createRadialGradient(0, -20, 10, 0, -20, 230 * breathe);
    sunG.addColorStop(0, "rgba(251,191,36,.65)"); sunG.addColorStop(0.5, "rgba(251,191,36,.18)"); sunG.addColorStop(1, "transparent");
    ctx.fillStyle = sunG; ctx.beginPath(); ctx.arc(0, -20, 230 * breathe, 0, Math.PI * 2); ctx.fill();
    /* Persian arch frame */
    ctx.strokeStyle = "#0F766E"; ctx.lineWidth = 18;
    ctx.beginPath();
    ctx.moveTo(-125, 165); ctx.lineTo(-125, -30);
    ctx.quadraticCurveTo(-125, -155, 0, -195);
    ctx.quadraticCurveTo(125, -155, 125, -30);
    ctx.lineTo(125, 165); ctx.stroke();
    /* Gently ajar wooden door panels */
    const swing = 18 + Math.sin(p * Math.PI) * 26;
    ctx.fillStyle = "#1E7A74";
    roundRect(ctx, -114, -20, 88 - swing * 0.5, 180, 10); ctx.fill();
    roundRect(ctx, 26 + swing * 0.5, -20, 88 - swing * 0.5, 180, 10); ctx.fill();
    /* Blooming jasmine dots */
    ctx.fillStyle = "#FFFBEB";
    for (const [jx, jy] of [[-132,-50],[-112,-120],[126,-80],[135,10],[0,-198]]) {
      ctx.beginPath(); ctx.arc(jx, jy, 10, 0, Math.PI * 2); ctx.fill();
    }
  } else if (motif === "two-teacups") {
    /* Two warm Persian tea cups on a woven courtyard rug */
    ctx.fillStyle = "rgba(180,83,9,.16)";
    roundRect(ctx, -210, 45, 420, 130, 22); ctx.fill();
    ctx.strokeStyle = "#1E7A74"; ctx.lineWidth = 4; ctx.setLineDash([10, 8]);
    roundRect(ctx, -194, 59, 388, 102, 16); ctx.stroke(); ctx.setLineDash([]);
    for (const cx of [-85, 85]) {
      ctx.fillStyle = "#E2E8F0"; ctx.beginPath(); ctx.ellipse(cx, 118, 56, 15, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#C25E3A"; roundRect(ctx, cx - 36, 30, 72, 82, 22); ctx.fill();
      ctx.fillStyle = "#FEF3C7"; ctx.beginPath(); ctx.ellipse(cx, 35, 32, 9, 0, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = "rgba(30,122,116,.38)"; ctx.lineWidth = 6; ctx.lineCap = "round";
      ctx.beginPath(); ctx.moveTo(cx, 10); ctx.quadraticCurveTo(cx + 18, -35 + bob, cx - 8, -82); ctx.stroke();
    }
  } else if (motif === "phone-sparkles") {
    /* Notebook doodle: glowing smartphone shooting yellow highlighter sparkles + coin jar */
    ctx.fillStyle = "rgba(250,204,21,.45)";
    ctx.beginPath(); ctx.arc(-40, -50, 145 * breathe, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#1E293B"; ctx.lineWidth = 6; ctx.fillStyle = "#FFFFFF";
    roundRect(ctx, -110, -145, 140, 240, 22); ctx.fill(); ctx.stroke();
    ctx.fillStyle = "#FEF08A"; roundRect(ctx, -96, -115, 112, 175, 10); ctx.fill();
    /* Hand-drawn green up-arrow doodle inside screen */
    ctx.strokeStyle = "#15803D"; ctx.lineWidth = 7; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(-80, 28); ctx.lineTo(-50, -12); ctx.lineTo(-32, 10); ctx.lineTo(-4, -78); ctx.stroke();
    /* Sparkles popping out */
    ctx.strokeStyle = "#EA580C"; ctx.lineWidth = 5;
    for (const [sx, sy] of [[68,-130],[112,-65],[86,20],[-145,-110]]) {
      ctx.beginPath(); ctx.moveTo(sx - 14, sy); ctx.lineTo(sx + 14, sy); ctx.moveTo(sx, sy - 14); ctx.lineTo(sx, sy + 14); ctx.stroke();
    }
    /* Small worried coin jar on right */
    ctx.strokeStyle = "#1E3A8A"; ctx.lineWidth = 5; ctx.fillStyle = "rgba(255,255,255,.9)";
    roundRect(ctx, 74, 25, 96, 118, 24); ctx.fill(); ctx.stroke();
    ctx.fillStyle = "#F59E0B"; ctx.beginPath(); ctx.ellipse(122, 116, 32, 11, 0, 0, Math.PI * 2); ctx.fill();
  } else if (motif === "rollercoaster") {
    /* Notebook doodle: rollercoaster candlestick wave + magnet */
    ctx.fillStyle = "rgba(251,113,133,.22)";
    ctx.beginPath(); ctx.ellipse(0, 0, 230, 120, -0.15, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#1E293B"; ctx.lineWidth = 6; ctx.lineCap = "round"; ctx.lineJoin = "round";
    ctx.beginPath();
    ctx.moveTo(-230, 90);
    ctx.bezierCurveTo(-150, -150, -50, -160, 0, 10);
    ctx.bezierCurveTo(45, 160, 120, -140, 220, -40);
    ctx.stroke();
    /* Animated rider dot racing along the dopamine wave */
    const rx = -200 + p * 400;
    const ry = Math.sin(p * Math.PI * 3.5) * -105;
    ctx.fillStyle = "#DC2626"; ctx.beginPath(); ctx.arc(rx, ry, 18, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#FFF"; ctx.lineWidth = 4; ctx.stroke();
    /* Green & red hand-sketched candles */
    const bars = [[-160,15,58,"#16A34A"],[-95,-65,78,"#16A34A"],[-25,-30,90,"#DC2626"],[55,15,65,"#DC2626"],[135,-75,86,"#16A34A"]];
    for (const [bx, by, bh, col] of bars) {
      ctx.fillStyle = col; roundRect(ctx, bx, by, 26, bh, 5); ctx.fill();
    }
  } else if (motif === "spotlight-boats") {
    /* Notebook doodle: 1 spotlighted golden crown vs 9 quiet shadow paper boats */
    ctx.fillStyle = "rgba(250,204,21,.34)";
    ctx.beginPath(); ctx.moveTo(0, -230); ctx.lineTo(-105, 40); ctx.lineTo(105, 40); ctx.closePath(); ctx.fill();
    /* Golden crown in beam */
    ctx.fillStyle = "#F59E0B"; ctx.strokeStyle = "#78350F"; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.moveTo(-54, 10); ctx.lineTo(-64, -54); ctx.lineTo(-22, -22); ctx.lineTo(0, -70); ctx.lineTo(22, -22); ctx.lineTo(64, -54); ctx.lineTo(54, 10); ctx.closePath(); ctx.fill(); ctx.stroke();
    /* 9 crumpled paper boats in soft shadow below */
    ctx.fillStyle = "rgba(100,116,139,.34)"; ctx.strokeStyle = "#475569"; ctx.lineWidth = 3;
    for (let i = 0; i < 9; i++) {
      const col = i % 3, row = Math.floor(i / 3);
      const bx = (col - 1) * 145 + (row % 2 ? 22 : -14), by = 78 + row * 48;
      ctx.beginPath(); ctx.moveTo(bx - 36, by); ctx.lineTo(bx + 36, by); ctx.lineTo(bx + 22, by + 20); ctx.lineTo(bx - 22, by + 20); ctx.closePath(); ctx.fill(); ctx.stroke();
    }
  } else if (motif === "shield-seedling") {
    /* Notebook doodle: teal highlighter shield + brass compass + growing seedling */
    ctx.fillStyle = "rgba(13,148,136,.24)";
    ctx.beginPath(); ctx.arc(-50, 0, 145 * breathe, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#0D9488"; ctx.strokeStyle = "#134E4A"; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(-55, -110); ctx.lineTo(35, -80); ctx.lineTo(22, 48); ctx.lineTo(-55, 112); ctx.lineTo(-132, 48); ctx.lineTo(-145, -80); ctx.closePath(); ctx.fill(); ctx.stroke();
    /* Big white checkmark */
    ctx.strokeStyle = "#FFFFFF"; ctx.lineWidth = 12; ctx.lineCap = "round"; ctx.lineJoin = "round";
    ctx.beginPath(); ctx.moveTo(-92, -4); ctx.lineTo(-62, 26); ctx.lineTo(-14, -36); ctx.stroke();
    /* Growing seedling in terracotta pot on right */
    ctx.fillStyle = "#C25E3A"; roundRect(ctx, 82, 48, 86, 74, 14); ctx.fill();
    ctx.strokeStyle = "#15803D"; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(125, 48); ctx.quadraticCurveTo(122, -20, 128, -74); ctx.stroke();
    ctx.fillStyle = "#22C55E";
    ctx.beginPath(); ctx.ellipse(98, -42, 32, 16, -0.5, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.ellipse(156, -54, 32, 16, 0.5, 0, Math.PI * 2); ctx.fill();
  } else {
    /* Graceful default animated emblem for future Claude episodes */
    ctx.fillStyle = ac + "26";
    ctx.beginPath(); ctx.arc(0, 0, 170 * breathe, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = ac; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(0, 0, 118, p * 6.28, p * 6.28 + 4.4); ctx.stroke();
    ctx.fillStyle = ac;
    ctx.beginPath(); ctx.arc(0, 0, 42, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

/* Same number of lines, but no lonely word on the last one */
function wrapEven(c, txt, maxW) {
  const n = wrapPersian(c, txt, maxW).length;
  let w = maxW;
  while (n > 1 && w > maxW * 0.55 && wrapPersian(c, txt, w - 12).length === n) w -= 12;
  return wrapPersian(c, txt, w);
}

const ART_DOWN = 230;
const artLayer = document.createElement("canvas"); artLayer.width = 720; artLayer.height = 1280;

function renderFrame(t) {
  if (!curEp) return;
  const W = 720, H = 1280;
  const st = STYLES[curEp.style] || STYLES["paper-collage"];
  const { idx, sc, p } = sceneAt(t);
  const im = loadedImgs[idx];

  ctx.save();
  ctx.fillStyle = st.bg;
  ctx.fillRect(0, 0, W, H);

  /* 1. Draw artwork with style-tuned Ken Burns / stop-motion feel */
  if (im && im.complete && im.naturalWidth) {
    let scale = 1.02 + p * 0.08;
    let dx = (idx % 2 === 0 ? -1 : 1) * (p - 0.5) * 26;
    let dy = (p - 0.5) * -18;
    if (st.motion === "clay" || st.motion === "collage") {
      /* Subtle tactile stop-motion step (8fps micro-breathe) */
      const step = Math.floor(t * 6) % 2;
      dy += step * 1.4;
    }
    const iw = im.naturalWidth, ih = im.naturalHeight;
    const base = Math.max(W / iw, H / ih) * scale;
    const dw = iw * base, dh = ih * base;
    /* The caption sits on top, so the art is moved down by ART_DOWN; the space above it is the art's own blurred reflection */
    ctx.save(); ctx.filter = "blur(26px)";
    ctx.translate(0, 2 * (ART_DOWN + 60)); ctx.scale(1, -1);
    ctx.drawImage(im, (W - dw) / 2 + dx, ART_DOWN + 60, dw, dh);
    ctx.restore();
    ctx.globalAlpha = 0.45; ctx.fillStyle = st.bg; ctx.fillRect(0, 0, W, ART_DOWN + 120); ctx.globalAlpha = 1;
    const lx = artLayer.getContext("2d");
    lx.globalCompositeOperation = "source-over"; lx.clearRect(0, 0, W, H);
    lx.drawImage(im, (W - dw) / 2 + dx, (H - dh) / 2 + dy + ART_DOWN, dw, dh);
    const fade = lx.createLinearGradient(0, ART_DOWN - 10, 0, ART_DOWN + 110);
    fade.addColorStop(0, "rgba(0,0,0,0)"); fade.addColorStop(1, "#000");
    lx.globalCompositeOperation = "destination-in"; lx.fillStyle = fade; lx.fillRect(0, 0, W, H);
    ctx.drawImage(artLayer, 0, 0);
  } else {
    drawProceduralBackdrop(st, idx, p, sc);
  }

  /* 2. Top progress segments (Instagram Reels / Shorts style) */
  const scs = curEp.scenes || [];
  const gap = 8, padX = 28, segW = (W - padX * 2 - gap * (scs.length - 1)) / Math.max(1, scs.length);
  for (let i = 0; i < scs.length; i++) {
    const sx = padX + i * (segW + gap);
    ctx.fillStyle = "rgba(255,255,255,.32)";
    roundRect(ctx, sx, 22, segW, 6, 3); ctx.fill();
    const fill = i < idx ? 1 : (i === idx ? p : 0);
    if (fill > 0) {
      ctx.fillStyle = "#ffffff";
      roundRect(ctx, sx, 22, segW * fill, 6, 3); ctx.fill();
    }
  }

  /* 3. Topic badge, below the Shorts back / search / menu icons */
  ctx.save();
  ctx.direction = "rtl";
  ctx.font = '700 28px "Vazirmatn", Tahoma, sans-serif';
  const topicPart = (curEp.layer || "").split("·").pop().trim();
  const badgeTxt = topicPart ? `دانش‌سرا · ${topicPart}` : "دانش‌سرا";
  const bw = ctx.measureText(badgeTxt).width + 44;
  const bx = (W - bw) / 2;
  ctx.fillStyle = "rgba(15,20,24,.66)";
  roundRect(ctx, bx, 74, bw, 48, 24); ctx.fill();
  ctx.fillStyle = "#ffffff";
  ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.fillText(badgeTxt, W / 2, 99);
  ctx.restore();

  /* 4. Caption card at the TOP. Measured on a real iPhone Shorts screen (720×1280 scale):
        everything below y≈910 is under the channel name, title and share bar;
        x>620 is under the like/comment/save buttons from y≈620 down; y<70 is under the top icons. */
  const alpha = Math.min(1, p * 7) * Math.min(1, (1 - p) * 9 + 0.15);
  const slideY = (1 - Math.min(1, p * 7)) * 14;
  ctx.save();
  ctx.globalAlpha = Math.max(0.15, alpha);
  ctx.direction = "rtl";

  const cardX = 28, cardW = W - 56, innerMaxW = cardW - 56;

  const isSource = sc.tag === "منبع" || (sc.sub && sc.sub.length > 90);
  const mainPx = isSource ? 32 : 38;
  const mainStep = isSource ? 47 : 55;
  const subPx = isSource ? 28 : 31;
  const subStep = isSource ? 41 : 45;

  ctx.font = `800 ${mainPx}px "Vazirmatn", Tahoma, sans-serif`;
  const mainLines = wrapEven(ctx, sc.line, innerMaxW);
  ctx.font = `700 ${subPx}px "Vazirmatn", Tahoma, sans-serif`;
  const subLines = sc.sub ? wrapEven(ctx, sc.sub, innerMaxW) : [];

  const cardH = 84 + mainLines.length * mainStep + (subLines.length ? subLines.length * subStep + 14 : 0);
  const cardY = 132 + slideY;

  ctx.shadowColor = "rgba(0,0,0,.26)";
  ctx.shadowBlur = 24; ctx.shadowOffsetY = 10;
  ctx.fillStyle = st.card;
  roundRect(ctx, cardX, cardY, cardW, cardH, st.frame === "bold" ? 12 : 22);
  ctx.fill();
  ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;

  /* Accent stripe on right edge (RTL) */
  ctx.fillStyle = curEp.accent || st.accent;
  roundRect(ctx, cardX + cardW - 10, cardY + 16, 6, cardH - 32, 3);
  ctx.fill();

  /* Scene pill tag */
  ctx.font = '700 28px "Vazirmatn", Tahoma, sans-serif';
  const tag = sc.tag || `پردهٔ ${fa(idx + 1)}`;
  const tw = ctx.measureText(tag).width + 24;
  ctx.fillStyle = curEp.accent || st.tagBg;
  roundRect(ctx, cardX + cardW - 24 - tw, cardY + 16, tw, 44, 22); ctx.fill();
  ctx.fillStyle = "#ffffff";
  ctx.textAlign = "right"; ctx.textBaseline = "middle";
  ctx.fillText(tag, cardX + cardW - 36, cardY + 39);

  /* Main poetic Persian line */
  ctx.font = `800 ${mainPx}px "Vazirmatn", Tahoma, sans-serif`;
  ctx.fillStyle = st.ink;
  let y = cardY + 94;
  for (const ln of mainLines) {
    ctx.fillText(ln, cardX + cardW - 26, y);
    y += mainStep;
  }

  /* Gentle subtitle line */
  if (subLines.length) {
    ctx.font = `700 ${subPx}px "Vazirmatn", Tahoma, sans-serif`;
    ctx.fillStyle = st.ink;            /* small text: as dark as the main line, so it reads on a phone */
    y += 6;
    for (const sl of subLines) {
      ctx.fillText(sl, cardX + cardW - 26, y);
      y += subStep;
    }
  }
  ctx.restore();
  ctx.restore();

  /* Sync time label & active scene pill */
  const fmt = s => `${fa(Math.floor(s/60))}:${fa(Math.floor(s%60)).padStart(2,"۰")}`;
  $("timeLbl").textContent = `${fmt(t)} / ${fmt(totalDur)}`;
  $("scenePills").querySelectorAll("[data-si]").forEach(b => b.classList.toggle("on", Number(b.dataset.si) === idx));
}

function tick(ts) {
  if (!playing) return;
  if (!lastTs) lastTs = ts;
  const dt = Math.min(0.1, (ts - lastTs) / 1000);
  lastTs = ts;
  elapsed += dt;
  if (elapsed >= totalDur) {
    elapsed = totalDur - 0.01;
    renderFrame(elapsed);
    pause();
    return;
  }
  renderFrame(elapsed);
  rafId = requestAnimationFrame(tick);
}

function play() {
  if (!curEp) return;
  if (elapsed >= totalDur - 0.1) elapsed = 0;
  playing = true; lastTs = 0;
  $("overlay").classList.add("gone");
  $("btnPlay").textContent = "⏸ مکث";
  startAudio(curEp.audio);
  rafId = requestAnimationFrame(tick);
}

function pause() {
  playing = false;
  cancelAnimationFrame(rafId);
  stopAudio();
  $("overlay").classList.remove("gone");
  $("btnPlay").textContent = `▶ پخش (${fa(totalDur)} ثانیه)`;
}

/* One-Click .webm 9:16 Video Recorder / Exporter for YouTube Shorts & Reels */
function recordAndDownload() {
  if (recording || !curEp) return;
  if (!cv.captureStream || typeof MediaRecorder === "undefined") {
    $("recMsg").textContent = "مرورگر این دستگاه از ضبط مستقیم Canvas پشتیبانی نمی‌کند؛ روی Chrome یا Edge دسکتاپ/اندروید امتحان کن.";
    $("recMsg").classList.add("on");
    return;
  }
  recording = true;
  $("btnExport").classList.add("on");
  $("btnExport").textContent = "⏺ در حال ضبطِ ویدیوی ۹:۱۶…";
  $("recMsg").textContent = `در حال ضبط کامل (${fa(totalDur)} ثانیه) همراه با موسیقی آرام… لطفاً این تب را نبند؛ در پایان فایل خودکار دانلود می‌شود.`;
  $("recMsg").classList.add("on");

  elapsed = 0;
  play();

  const vStream = cv.captureStream(30);
  const tracks = [...vStream.getVideoTracks()];
  if (audioDest && !muted) tracks.push(...audioDest.stream.getAudioTracks());
  const mixed = new MediaStream(tracks);
  const mime = ["video/webm;codecs=vp9,opus", "video/webm;codecs=vp8,opus", "video/webm"].find(m => MediaRecorder.isTypeSupported(m)) || "";
  const rec = new MediaRecorder(mixed, mime ? { mimeType: mime, videoBitsPerSecond: 3200000 } : undefined);
  const chunks = [];
  rec.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); };
  rec.onstop = () => {
    recording = false;
    $("btnExport").classList.remove("on");
    $("btnExport").textContent = "🎬 ضبط و دانلود ویدیو برای یوتیوب / ریلز";
    const blob = new Blob(chunks, { type: mime || "video/webm" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `daneshsara-${curEp.slug}-9x16.webm`;
    a.click();
    $("recMsg").textContent = "✓ ویدیوی عمودی ۹:۱۶ با موفقیت آماده و دانلود شد! مستقیم برای YouTube Shorts یا Reels قابل بارگذاری است.";
  };
  rec.start(250);
  setTimeout(() => { if (rec.state === "recording") { pause(); rec.stop(); } }, totalDur * 1000 + 350);
}

/* Load an Episode into the Player */
function selectEpisode(slug, pushUrl) {
  const ep = episodes.find(e => e.slug === slug) || episodes[0];
  if (!ep) return;
  pause();
  curEp = ep;
  elapsed = 0;
  totalDur = (ep.scenes || []).reduce((s, x) => s + (x.dur || 10), 0) || 40;

  if (pushUrl) {
    try { const u = new URL(location.href); u.searchParams.set("ep", ep.slug); history.replaceState(null, "", u); } catch (_) {}
  }

  document.title = `${ep.title} | سینمای دانش‌سرا`;
  $("epKicker").textContent = ep.layer || "سینمای دانش‌سرا";
  $("epTitle").textContent = ep.title;
  $("epSub").textContent = ep.subtitle || "";
  $("btnPlay").textContent = `▶ پخش (${fa(totalDur)} ثانیه)`;
  $("recMsg").classList.remove("on");

  /* CTA links */
  $("epCta").innerHTML = `
    <a class="cbtn pri" href="${esc(ep.targetPage || "../index.html")}">${esc(ep.targetLabel || "ورود به ابزارِ این صفحه ←")}</a>
    ${ep.secondaryPage ? `<a class="cbtn" href="${esc(ep.secondaryPage)}">${esc(ep.secondaryLabel || "مطالعهٔ بیشتر")}</a>` : ""}
    ${ep.slug === "guilt-collage" ? `<a class="cbtn" href="../psy/collage-guilt.html">نسخهٔ اختصاصی صفحهٔ گناه</a>` : ""}
  `;

  /* Scene Jumper Pills */
  $("scenePills").innerHTML = (ep.scenes || []).map((sc, i) =>
    `<button type="button" class="sp${i===0?" on":""}" data-si="${i}">${esc(sc.tag || `پردهٔ ${fa(i+1)}`)}</button>`
  ).join("");

  /* 30-second Empathy Mirror */
  const mir = ep.mirror;
  if (mir && mir.options) {
    $("mirrorBox").hidden = false;
    $("mirTitle").textContent = mir.title || "آینهٔ ۳۰ ثانیه‌ای";
    $("mirPrompt").textContent = mir.prompt || "";
    $("mirBtns").innerHTML = mir.options.map((o, i) => `<button type="button" class="mopt" data-mi="${i}">${esc(o.label)}</button>`).join("");
    $("mirOut").hidden = true;
    $("mirBtns").onclick = e => {
      const b = e.target.closest("[data-mi]"); if (!b) return;
      const idx = Number(b.dataset.mi);
      $("mirBtns").querySelectorAll(".mopt").forEach(x => x.classList.toggle("on", Number(x.dataset.mi) === idx));
      $("mirOut").textContent = mir.options[idx].reply;
      $("mirOut").hidden = false;
    };
  } else {
    $("mirrorBox").hidden = true;
  }

  /* Deep Story Reader of all scenes */
  $("storyRead").innerHTML = (ep.scenes || []).map((sc, i) =>
    `<div class="sc-card"><b>${esc(sc.tag || `پردهٔ ${fa(i+1)}`)}</b><p>${esc(sc.line)}</p>${sc.sub ? `<small>${esc(sc.sub)}</small>` : ""}</div>`
  ).join("");

  /* Preload scene images */
  loadedImgs = (ep.scenes || []).map(sc => {
    if (!sc.img) return null;
    const im = new Image();
    im.onload = () => { if (!playing) renderFrame(elapsed); };
    im.src = sc.img;
    return im;
  });

  renderGallery();
  renderFrame(0);
}

function renderGallery() {
  $("epGallery").innerHTML = episodes.map(ep => {
    const thumb = (ep.scenes && ep.scenes[0] && ep.scenes[0].img) ? ep.scenes[0].img : "";
    const on = curEp && curEp.slug === ep.slug;
    const dur = (ep.scenes || []).reduce((s, x) => s + (x.dur || 10), 0) || 40;
    const topicTag = (ep.layer || "").split("·").pop().trim() || "ویدیوی کوتاه";
    return `<button type="button" class="ep-tile${on ? " on" : ""}" data-ep="${esc(ep.slug)}" style="--ec:${ep.accent || "var(--primary)"}">
      <div class="ep-thumb">${thumb ? `<img src="${esc(thumb)}" alt="" loading="lazy">` : `<span>🎬</span>`}</div>
      <div class="ep-meta">
        <span class="ep-st">${esc(topicTag)} · ${fa(dur)} ثانیه</span>
        <b>${esc(ep.title)}</b>
      </div>
    </button>`;
  }).join("");
}

/* Events */
$("bigPlay").addEventListener("click", () => playing ? pause() : play());
$("cvWrap").addEventListener("click", e => { if (e.target.closest("button")) return; playing ? pause() : play(); });
$("btnPlay").addEventListener("click", () => playing ? pause() : play());
$("btnRestart").addEventListener("click", () => { elapsed = 0; play(); });
$("btnMute").addEventListener("click", () => {
  muted = !muted;
  if (masterGain) masterGain.gain.value = muted ? 0 : 0.85;
  $("btnMute").textContent = muted ? "🔇 بی‌صدا" : "🔊 صدا روشن";
});
$("btnExport").addEventListener("click", recordAndDownload);

$("scenePills").addEventListener("click", e => {
  const b = e.target.closest("[data-si]"); if (!b || !curEp) return;
  const idx = Number(b.dataset.si);
  let t = 0;
  for (let i = 0; i < idx; i++) t += (curEp.scenes[i].dur || 10);
  elapsed = t;
  renderFrame(elapsed);
  if (!playing) play();
});

$("epGallery").addEventListener("click", e => {
  const b = e.target.closest("[data-ep]"); if (!b) return;
  selectEpisode(b.dataset.ep, true);
  window.scrollTo({ top: 0, behavior: "smooth" });
});

/* Creator/Studio mode (?studio=1 or ?qa=1) + Embed mode (?embed=1) */
(() => {
  const qs = new URLSearchParams(location.search);
  if (qs.get("embed") === "1") document.body.classList.add("is-embed");
  const st = qs.get("studio") || qs.get("qa");
  try {
    if (st === "1") localStorage.setItem("ds_studio", "1");
    else if (st === "0") localStorage.removeItem("ds_studio");
    const isCreator = st === "1" || localStorage.getItem("ds_studio") === "1" || localStorage.getItem("ds_qa") === "1";
    const expBtn = $("btnExport");
    if (expBtn && isCreator && qs.get("embed") !== "1") expBtn.hidden = false;
  } catch (_) {}
})();

/* Boot */
fetch("cinema-episodes.json")
  .then(r => r.json())
  .then(async d => {
    episodes = Array.isArray(d.episodes) ? d.episodes : [];
    const qs = new URLSearchParams(location.search);
    const want = qs.get("ep") || qs.get("render_slug");
    selectEpisode(want || (episodes[0] && episodes[0].slug), false);
    if (qs.get("render_slug")) {
      /* Deterministic local MP4 batch renderer mode (only active on localhost render server) */
      const fps = Number(qs.get("fps") || 24);
      try { if (document.fonts && document.fonts.ready) await document.fonts.ready; } catch (_) {}
      await Promise.all((loadedImgs || []).map(im => !im || im.complete ? Promise.resolve() : new Promise(res => { im.onload = res; im.onerror = res; setTimeout(res, 4000); })));
      const totalFrames = Math.ceil(totalDur * fps);
      for (let i = 0; i < totalFrames; i++) {
        renderFrame(i / fps);
        const rgba = ctx.getImageData(0, 0, cv.width, cv.height).data;
        await fetch("/__render_frame?i=" + i, { method: "POST", body: rgba });
      }
      await fetch("/__render_done?frames=" + totalFrames + "&dur=" + totalDur, { method: "POST" });
      return;
    }
    if (qs.get("autoplay") === "1") setTimeout(() => { if (!playing) play(); }, 180);
  })
  .catch(() => {
    $("epTitle").textContent = "خطا در بارگذاری فهرست فیلم‌ها";
  });
})();
