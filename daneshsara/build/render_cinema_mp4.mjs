// Render Daneshsara Cinema episodes (core/cinema-episodes.json) to real 720x1280 H.264/AAC Persian MP4 files
// Output: daneshsara/film/<slug>-fa.mp4 + <slug>-fa.jpg (ready for YouTube Shorts!)
// Usage: node daneshsara/build/render_cinema_mp4.mjs [slug1 slug2 ...] (omit args to render all episodes)
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn, spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const FILM_DIR = path.join(ROOT, "film");
const EPS_PATH = path.join(ROOT, "core", "cinema-episodes.json");

const FFMPEG = [
  "C:\\Program Files\\BlueStacks_nxt\\ffmpeg.exe",
  "ffmpeg",
].find(p => p === "ffmpeg" || fs.existsSync(p));

/* libx264 where this ffmpeg has it, otherwise the libopenh264 build on Maryam's computer */
const VCODEC = /libx264\b/.test(String(spawnSync(FFMPEG, ["-v", "error", "-encoders"]).stdout)) ? ["-c:v", "libx264", "-preset", "medium", "-crf", "19"] : ["-c:v", "libopenh264", "-b:v", "1400k"];

const CHROME = [
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "/opt/pw-browsers/chromium",
].find(p => fs.existsSync(p));

/* Multi-layered procedural musical score engine (100% original, YPP-safe, distinct per mood/preset) */
function addVoice(L, R, SR, N, t0, dur, freq, gain, pan, voice) {
  const start = Math.floor(t0 * SR);
  if (start >= N) return;
  const len = Math.min(N - start, Math.floor(dur * SR));
  const gL = Math.cos(((pan + 1) * Math.PI) / 4) * gain;
  const gR = Math.sin(((pan + 1) * Math.PI) / 4) * gain;
  for (let k = 0; k < len; k++) {
    const dt = k / SR;
    let v = 0;
    if (voice === "piano") {
      // Soft felted upright piano: quick muted hammer + warm fundamental + decaying 2nd/3rd harmonics
      const env = (dt < 0.018 ? dt / 0.018 : 1) * Math.exp(-dt * (2.2 / dur)) * (1 - 0.15 * Math.exp(-dt * 12));
      v = Math.sin(2 * Math.PI * freq * dt) * 0.74
        + Math.sin(2 * Math.PI * freq * 2 * dt) * 0.22 * Math.exp(-dt * 3.2)
        + Math.sin(2 * Math.PI * freq * 3 * dt) * 0.07 * Math.exp(-dt * 6.0)
        + Math.sin(2 * Math.PI * freq * 0.5 * dt) * 0.10;
      v *= env;
    } else if (voice === "marimba") {
      // Woody resonant marimba/kalimba bar: percussive transient + pure woody tone + 4th harmonic overtone
      const env = (dt < 0.005 ? dt / 0.005 : 1) * Math.exp(-dt * (5.2 / dur));
      v = Math.sin(2 * Math.PI * freq * dt) * 0.80
        + Math.sin(2 * Math.PI * freq * 3.98 * dt) * 0.24 * Math.exp(-dt * 18)
        + Math.sin(2 * Math.PI * freq * 2 * dt) * 0.08 * Math.exp(-dt * 10);
      v *= env;
    } else if (voice === "pizz") {
      // Plucked cello/contrabass pizzicato: warm round thump + short woody body
      const env = (dt < 0.008 ? dt / 0.008 : 1) * Math.exp(-dt * (4.4 / dur));
      v = Math.sin(2 * Math.PI * freq * dt) * 0.78
        + Math.sin(2 * Math.PI * freq * 2 * dt) * 0.30 * Math.exp(-dt * 7)
        + Math.sin(2 * Math.PI * freq * 3 * dt) * 0.12 * Math.exp(-dt * 12);
      v *= env;
    } else if (voice === "strings") {
      // Bowed chamber string swell with gentle slow vibrato
      const atk = Math.min(1, dt / Math.min(0.65, dur * 0.35));
      const rel = Math.min(1, (dur - dt) / Math.min(0.75, dur * 0.35));
      const env = atk * Math.max(0, rel);
      const vib = 1 + Math.sin(2 * Math.PI * 5.1 * dt) * 0.0035;
      const f = freq * vib;
      v = (Math.sin(2 * Math.PI * f * dt) * 0.58
        + Math.sin(2 * Math.PI * f * 2 * dt) * 0.26
        + Math.sin(2 * Math.PI * f * 3 * dt) * 0.11
        + Math.sin(2 * Math.PI * f * 4 * dt) * 0.05) * env;
    } else if (voice === "santur") {
      // Shimmering metallic hammered-dulcimer / santur double-string chorus
      const env = (dt < 0.004 ? dt / 0.004 : 1) * Math.exp(-dt * (3.1 / dur));
      v = (Math.sin(2 * Math.PI * freq * dt) * 0.50
        + Math.sin(2 * Math.PI * (freq * 1.003) * dt) * 0.42
        + Math.sin(2 * Math.PI * freq * 2 * dt) * 0.28 * Math.exp(-dt * 2.5)
        + Math.sin(2 * Math.PI * freq * 3 * dt) * 0.14 * Math.exp(-dt * 5.0)) * env;
    } else if (voice === "rhodes") {
      // Warm Rhodes electric piano with gentle bell tine & slow stereo tremolo
      const env = (dt < 0.012 ? dt / 0.012 : 1) * Math.exp(-dt * (1.8 / dur));
      const trem = 0.88 + 0.12 * Math.sin(2 * Math.PI * 3.4 * dt);
      v = (Math.sin(2 * Math.PI * freq * dt) * 0.78
        + Math.sin(2 * Math.PI * freq * 2 * dt) * 0.16 * Math.exp(-dt * 4)
        + Math.sin(2 * Math.PI * freq * 7 * dt) * 0.06 * Math.exp(-dt * 24)) * env * trem;
    }
    L[start + k] += v * gL;
    R[start + k] += v * gR;
  }
}

function addPerc(L, R, SR, N, t0, kind, gain, pan = 0) {
  const start = Math.floor(t0 * SR);
  if (start >= N) return;
  const gL = Math.cos(((pan + 1) * Math.PI) / 4) * gain;
  const gR = Math.sin(((pan + 1) * Math.PI) / 4) * gain;
  let seed = (start * 1103515245 + 12345) >>> 0;
  const dur = kind === "kick" ? 0.16 : kind === "wood" ? 0.07 : 0.055;
  const len = Math.min(N - start, Math.floor(dur * SR));
  for (let k = 0; k < len; k++) {
    const dt = k / SR;
    let v = 0;
    if (kind === "kick") {
      const f = 54 + 80 * Math.exp(-dt * 38);
      v = Math.sin(2 * Math.PI * f * dt) * Math.exp(-dt * 18);
    } else if (kind === "wood") {
      v = Math.sin(2 * Math.PI * 760 * dt) * Math.exp(-dt * 55) + Math.sin(2 * Math.PI * 1140 * dt) * 0.3 * Math.exp(-dt * 70);
    } else {
      // soft brushed shaker
      seed = (seed * 1664525 + 1013904223) >>> 0;
      const n = (seed / 0xffffffff) * 2 - 1;
      v = n * Math.exp(-dt * 48) * 0.6;
    }
    L[start + k] += v * gL;
    R[start + k] += v * gR;
  }
}

function buildWav(presetKey, durSec, outPath) {
  const SR = 44100;
  const N = Math.ceil(durSec * SR);
  const L = new Float32Array(N);
  const R = new Float32Array(N);

  if (presetKey === "dramatic-pulse") {
    // Cinematic theatre pulse: cello pizzicato bass + woody marimba ostinato + story-arc string swells
    // Progresses D minor -> Bb -> F -> C with dynamic swell in middle (applause) & sparse drop at ~60% (empty seat)
    const beat = 60 / 104; // 104 BPM
    const chords = [
      { bass: 73.42,  pad: [146.83, 220.00, 261.63], arp: [293.66, 349.23, 440.00, 349.23] }, // Dm7
      { bass: 58.27,  pad: [116.54, 174.61, 220.00], arp: [233.08, 293.66, 349.23, 440.00] }, // Bbmaj7
      { bass: 87.31,  pad: [174.61, 220.00, 261.63], arp: [349.23, 440.00, 523.25, 440.00] }, // F
      { bass: 65.41,  pad: [130.81, 196.00, 246.94], arp: [261.63, 329.63, 392.00, 329.63] }, // Cmaj7
    ];
    let step = 0;
    for (let t = 0; t < durSec; t += beat / 2) {
      const bar = Math.floor(step / 8);
      const pos = step % 8;
      const frac = t / Math.max(1, durSec);
      const sparse = frac > 0.54 && frac < 0.76; // dramatic quiet turn
      const swell = frac > 0.24 && frac <= 0.54;
      const ch = chords[bar % chords.length];
      if (pos === 0) {
        addVoice(L, R, SR, N, t, beat * 2.2, ch.bass, 0.24, -0.08, "pizz");
        addPerc(L, R, SR, N, t, "kick", sparse ? 0.08 : 0.14, 0);
        if (!sparse) {
          for (let j = 0; j < ch.pad.length; j++) {
            addVoice(L, R, SR, N, t, beat * 4.2, ch.pad[j], swell ? 0.085 : 0.055, (j - 1) * 0.35, "strings");
          }
        }
      }
      if (pos === 4 && !sparse) {
        addVoice(L, R, SR, N, t, beat * 1.4, ch.bass * 1.5, 0.16, 0.1, "pizz");
      }
      // Syncopated marimba pulse
      if ((!sparse && (pos === 0 || pos === 3 || pos === 6)) || (sparse && pos === 0)) {
        const note = ch.arp[(step + bar) % ch.arp.length];
        addVoice(L, R, SR, N, t, beat * 0.95, note, swell ? 0.16 : 0.12, (pos % 2 ? 0.28 : -0.24), "marimba");
      }
      if (swell && (pos === 2 || pos === 6)) {
        addPerc(L, R, SR, N, t, "shaker", 0.05, 0.25);
      }
      step++;
    }
  } else if (presetKey === "felt-piano") {
    // Intimate felted upright piano: dark twilight minor (0..54%) -> warm glowing major (54%..100%)
    const beat = 60 / 76; // 76 BPM gentle reflective waltz/ballad
    const darkChords = [
      [146.83, 220.00, 261.63, 329.63], // Dm9
      [116.54, 174.61, 220.00, 293.66], // Bbmaj7
      [98.00,  146.83, 196.00, 233.08], // Gm7
      [110.00, 164.81, 220.00, 293.66], // Asus4
    ];
    const warmChords = [
      [174.61, 220.00, 261.63, 329.63], // Fmaj7
      [130.81, 196.00, 246.94, 293.66], // Cmaj9
      [146.83, 220.00, 261.63, 349.23], // Dm7
      [174.61, 261.63, 329.63, 392.00], // Fmaj9
    ];
    let bar = 0;
    for (let t = 0; t < durSec; t += beat * 4) {
      const bright = t / Math.max(1, durSec) >= 0.52;
      const chord = (bright ? warmChords : darkChords)[bar % 4];
      // Broken warm piano chord + delicate melody note on beat 2.5 & 3.5
      chord.forEach((f, idx) => {
        addVoice(L, R, SR, N, t + idx * 0.11, beat * 3.8, f, idx === 0 ? 0.19 : 0.13, (idx - 1.5) * 0.22, "piano");
      });
      const mel1 = chord[3] * (bright ? 2 : 1);
      const mel2 = chord[2] * 2;
      addVoice(L, R, SR, N, t + beat * 1.5, beat * 2.2, mel1, 0.11, 0.18, "piano");
      addVoice(L, R, SR, N, t + beat * 2.75, beat * 1.9, mel2, 0.10, -0.15, "piano");
      if (bright) {
        addVoice(L, R, SR, N, t, beat * 4.2, chord[0], 0.06, 0, "strings");
      }
      bar++;
    }
  } else if (presetKey === "kalimba-warm") {
    // Sunny acoustic kalimba + light wood/shaker groove + warm bass in G major (neighbourly warmth)
    const beat = 60 / 98; // 98 BPM
    const chords = [
      { bass: 98.00,  notes: [392.00, 493.88, 587.33, 493.88, 392.00, 587.33] }, // G
      { bass: 82.41,  notes: [329.63, 392.00, 493.88, 587.33, 493.88, 392.00] }, // Em7
      { bass: 130.81, notes: [329.63, 392.00, 523.25, 493.88, 392.00, 329.63] }, // Cmaj7
      { bass: 73.42,  notes: [293.66, 369.99, 440.00, 493.88, 440.00, 369.99] }, // D6
    ];
    let step = 0;
    for (let t = 0; t < durSec; t += beat / 2) {
      const bar = Math.floor(step / 8);
      const pos = step % 8;
      const ch = chords[bar % chords.length];
      if (pos === 0 || pos === 5) {
        addVoice(L, R, SR, N, t, beat * 1.8, ch.bass, 0.19, -0.1, "pizz");
      }
      if (pos === 0 || pos === 2 || pos === 3 || pos === 5 || pos === 6) {
        const note = ch.notes[pos % ch.notes.length];
        addVoice(L, R, SR, N, t, beat * 1.1, note, 0.14, ((pos % 3) - 1) * 0.30, "marimba");
      }
      if (pos === 2 || pos === 6) addPerc(L, R, SR, N, t, "shaker", 0.055, 0.25);
      if (pos === 4) addPerc(L, R, SR, N, t, "wood", 0.05, -0.2);
      step++;
    }
  } else if (presetKey === "rain-breath") {
    // Lo-fi Rhodes electric piano + soft ambient rain bed
    let last = 0, seed = 1337;
    for (let i = 0; i < N; i++) {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      const w = (seed / 0xffffffff) * 2 - 1;
      last = (last + 0.024 * w) / 1.024;
      L[i] += last * 0.055;
      R[i] += last * 0.055;
    }
    const beat = 60 / 72;
    const chords = [
      [174.61, 220.00, 261.63, 329.63], // Fmaj7
      [146.83, 220.00, 261.63, 329.63], // Dm9
      [116.54, 174.61, 220.00, 261.63], // Bbmaj7
      [130.81, 196.00, 246.94, 329.63], // Cmaj7
    ];
    let bar = 0;
    for (let t = 0; t < durSec; t += beat * 4) {
      const ch = chords[bar % chords.length];
      ch.forEach((f, idx) => addVoice(L, R, SR, N, t + idx * 0.08, beat * 4.0, f, 0.11, (idx - 1.5) * 0.25, "rhodes"));
      bar++;
    }
  } else if (presetKey === "tick-focus") {
    // Crisp clockwork focus groove: woodblock + pizzicato + bright marimba
    const beat = 60 / 112;
    const notes = [329.63, 392.00, 440.00, 392.00, 293.66, 349.23, 392.00, 523.25];
    let step = 0;
    for (let t = 0; t < durSec; t += beat / 2) {
      const pos = step % 8;
      if (pos % 2 === 0) addPerc(L, R, SR, N, t, "wood", pos === 0 ? 0.09 : 0.055, (pos === 0 ? -0.15 : 0.15));
      if (pos === 0 || pos === 4) addVoice(L, R, SR, N, t, beat * 1.1, notes[step % notes.length] * 0.5, 0.16, 0, "pizz");
      if (pos === 0 || pos === 3 || pos === 6) addVoice(L, R, SR, N, t, beat * 0.75, notes[step % notes.length], 0.13, ((pos % 3) - 1) * 0.28, "marimba");
      step++;
    }
  } else if (presetKey === "persian-santur") {
    // Persian Esfahan-inspired hammered santur shimmer + soft low pulse
    const beat = 60 / 88;
    const scale = [220.00, 246.94, 261.63, 293.66, 329.63, 349.23, 415.30, 440.00];
    let step = 0;
    for (let t = 0; t < durSec; t += beat / 2) {
      const pos = step % 8;
      if (pos === 0) addVoice(L, R, SR, N, t, beat * 3.0, 110.0, 0.16, 0, "pizz");
      if (pos === 0 || pos === 2 || pos === 3 || pos === 5 || pos === 7) {
        const idx = (step * 3 + Math.floor(step / 8)) % scale.length;
        addVoice(L, R, SR, N, t, beat * 1.4, scale[idx], 0.13, ((pos % 2) ? 0.25 : -0.25), "santur");
      }
      step++;
    }
  } else {
    // hopeful-strings & fallback: lush bowed strings + warm piano arpeggio
    const beat = 60 / 80;
    const chords = [
      [110.00, 220.00, 277.18, 329.63], // A
      [146.83, 220.00, 293.66, 369.99], // D
      [123.47, 246.94, 293.66, 369.99], // Bm
      [164.81, 246.94, 329.63, 415.30], // E
    ];
    let bar = 0;
    for (let t = 0; t < durSec; t += beat * 4) {
      const ch = chords[bar % chords.length];
      ch.forEach((f, idx) => {
        addVoice(L, R, SR, N, t, beat * 4.3, f, idx === 0 ? 0.11 : 0.075, (idx - 1.5) * 0.3, "strings");
        addVoice(L, R, SR, N, t + idx * beat, beat * 1.8, f * 2, 0.08, (idx - 1.5) * 0.25, "piano");
      });
      bar++;
    }
  }

  // Smooth fade-in (0.35s) & fade-out (1.4s)
  const fi = Math.min(N, Math.floor(0.35 * SR));
  const fo = Math.min(N, Math.floor(1.4 * SR));
  for (let i = 0; i < fi; i++) { const a = i / fi; L[i] *= a; R[i] *= a; }
  for (let i = 0; i < fo; i++) { const a = i / fo; L[N - 1 - i] *= a; R[N - 1 - i] *= a; }

  // Write 16-bit stereo PCM WAV with warm soft limiter
  const dataBytes = N * 4;
  const buf = Buffer.alloc(44 + dataBytes);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + dataBytes, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34);
  buf.write("data", 36); buf.writeUInt32LE(dataBytes, 40);
  let off = 44;
  for (let i = 0; i < N; i++) {
    const sl = Math.max(-0.96, Math.min(0.96, Math.tanh(L[i] * 1.15)));
    const sr = Math.max(-0.96, Math.min(0.96, Math.tanh(R[i] * 1.15)));
    buf.writeInt16LE(Math.round(sl * 32767), off); off += 2;
    buf.writeInt16LE(Math.round(sr * 32767), off); off += 2;
  }
  fs.writeFileSync(outPath, buf);
}

const MIME = {
  ".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
  ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
  ".woff2": "font/woff2", ".svg": "image/svg+xml",
};

async function renderEpisode(ep, fps = 24) {
  const dur = (ep.scenes || []).reduce((s, x) => s + (x.dur || 10), 0) || 40;
  const outMp4 = path.join(FILM_DIR, `${ep.slug}-fa.mp4`);
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), `ds-ren-${ep.slug}-`));
  const wavPath = path.join(tmpDir, "audio.wav");
  const chromeProfile = path.join(tmpDir, "chrome-prof");
  fs.mkdirSync(chromeProfile, { recursive: true });
  /* An episode with its own piece plays that file (made by build/films/tracks.py); the shared presets repeat between videos */
  const own = ep.music && path.resolve(ROOT, "core", ep.music);
  if (own && !fs.existsSync(own)) throw new Error(`${ep.slug}: music file missing: ${own}`);
  if (!own) buildWav(ep.audio || "felt-piano", dur, wavPath);

  const ff = spawn(FFMPEG, [
    "-v", "error", "-y",
    "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "720x1280", "-r", String(fps), "-i", "-",
    "-i", own || wavPath,
    "-map", "0:v", "-map", "1:a",
    ...VCODEC, "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k",
    "-movflags", "+faststart", "-t", String(dur),
    outMp4,
  ], { stdio: ["pipe", "inherit", "inherit"] });

  let resolveDone;
  const donePromise = new Promise(res => { resolveDone = res; });
  let frameCount = 0;

  const srv = http.createServer((req, res) => {
    const u = new URL(req.url, "http://127.0.0.1");
    if (req.method === "POST" && u.pathname === "/__render_frame") {
      const chunks = [];
      req.on("data", c => chunks.push(c));
      req.on("end", () => {
        const buf = Buffer.concat(chunks);
        frameCount++;
        const ok = ff.stdin.write(buf);
        const reply = () => { res.writeHead(200); res.end("ok"); };
        if (ok) reply(); else ff.stdin.once("drain", reply);
      });
      return;
    }
    if (req.method === "POST" && u.pathname === "/__render_done") {
      res.writeHead(200); res.end("done");
      resolveDone();
      return;
    }
    const rel = decodeURIComponent(u.pathname).replace(/^\/+/, "");
    const fp = path.normalize(path.join(ROOT, rel));
    if (!fp.startsWith(ROOT) || !fs.existsSync(fp) || fs.statSync(fp).isDirectory()) {
      res.writeHead(404); res.end("not found"); return;
    }
    res.writeHead(200, { "Content-Type": MIME[path.extname(fp).toLowerCase()] || "application/octet-stream" });
    fs.createReadStream(fp).pipe(res);
  });

  await new Promise(res => srv.listen(0, "127.0.0.1", res));
  const port = srv.address().port;
  const url = `http://127.0.0.1:${port}/core/cinema.html?render_slug=${encodeURIComponent(ep.slug)}&fps=${fps}`;

  const ch = spawn(CHROME, [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage",
    "--mute-audio", "--hide-scrollbars", "--window-size=900,1400",
    `--user-data-dir=${chromeProfile}`,
    url,
  ], { stdio: "ignore" });

  await Promise.race([
    donePromise,
    new Promise((_, rej) => setTimeout(() => rej(new Error(`Timeout rendering ${ep.slug} after ${frameCount} frames`)), 900000)),
  ]);

  ff.stdin.end();
  await new Promise((res, rej) => ff.on("close", code => code === 0 ? res() : rej(new Error(`ffmpeg exited ${code}`))));
  try { ch.kill(); } catch (_) {}
  try { srv.closeAllConnections(); } catch (_) {}
  srv.close();
  try { fs.rmSync(tmpDir, { recursive: true, force: true }); } catch (_) {}

  // Copy/create matching poster JPG in film/<slug>-fa.jpg if scene 1 has image
  const img0 = ep.scenes && ep.scenes[0] && ep.scenes[0].img;
  if (img0) {
    const srcImg = path.resolve(ROOT, "core", img0);
    if (fs.existsSync(srcImg)) fs.copyFileSync(srcImg, path.join(FILM_DIR, `${ep.slug}-fa.jpg`));
  }
  const kb = Math.round(fs.statSync(outMp4).size / 1024);
  console.log(`RENDERED: film/${ep.slug}-fa.mp4 (${dur}s, ${frameCount} frames, ${kb} KB)`);
}

async function main() {
  if (!FFMPEG) throw new Error("ffmpeg not found");
  if (!CHROME) throw new Error("Chrome/Edge not found");
  fs.mkdirSync(FILM_DIR, { recursive: true });
  const data = JSON.parse(fs.readFileSync(EPS_PATH, "utf8"));
  const want = process.argv.slice(2);
  const list = want.length ? data.episodes.filter(e => want.includes(e.slug)) : data.episodes;
  console.log(`Rendering ${list.length} Persian episode(s) using ${path.basename(CHROME)} + ${path.basename(FFMPEG)}...`);
  for (const ep of list) {
    await renderEpisode(ep, 24);
  }
  process.exit(0);
}

main().catch(err => { console.error(err); process.exit(1); });
