// Render Daneshsara Cinema episodes (core/cinema-episodes.json) to real 720x1280 H.264/AAC Persian MP4 files
// Output: daneshsara/film/<slug>-fa.mp4 + <slug>-fa.jpg (ready for YouTube Shorts!)
// Usage: node daneshsara/build/render_cinema_mp4.mjs [slug1 slug2 ...] (omit args to render all episodes)
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const FILM_DIR = path.join(ROOT, "film");
const EPS_PATH = path.join(ROOT, "core", "cinema-episodes.json");

const FFMPEG = [
  "C:\\Program Files\\BlueStacks_nxt\\ffmpeg.exe",
  "ffmpeg",
].find(p => p === "ffmpeg" || fs.existsSync(p));

const CHROME = [
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
].find(p => fs.existsSync(p));

const AUDIO_PRESETS = {
  "felt-piano":      { freqs:[220.0, 261.63, 329.63, 392.0, 293.66, 349.23, 440.0, 523.25], step:2.1, decay:2.5, gain:0.16 },
  "rain-breath":     { freqs:[174.61, 220.0, 261.63, 329.63, 196.0, 246.94, 293.66, 392.0], step:2.6, decay:3.0, gain:0.14, rain:true },
  "kalimba-warm":    { freqs:[261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 392.0, 329.63], step:1.4, decay:1.6, gain:0.15 },
  "tick-focus":      { freqs:[329.63, 392.0, 440.0, 392.0, 293.66, 349.23, 392.0, 523.25],  step:1.2, decay:1.1, gain:0.13 },
  "dramatic-pulse":  { freqs:[146.83, 174.61, 220.0, 261.63, 164.81, 196.0, 246.94, 329.63],step:2.4, decay:2.8, gain:0.17 },
  "hopeful-strings": { freqs:[220.0, 277.18, 329.63, 440.0, 246.94, 329.63, 392.0, 493.88], step:2.2, decay:2.9, gain:0.15 }
};

function buildWav(presetKey, durSec, outPath) {
  const SR = 44100;
  const p = AUDIO_PRESETS[presetKey] || AUDIO_PRESETS["felt-piano"];
  const N = Math.ceil(durSec * SR);
  const L = new Float32Array(N);
  const R = new Float32Array(N);

  // Soft warm ambient rain/air bed when preset has rain
  if (p.rain) {
    let last = 0, seed = 1337;
    for (let i = 0; i < N; i++) {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      const w = (seed / 0xffffffff) * 2 - 1;
      last = (last + 0.025 * w) / 1.025;
      L[i] += last * 0.055;
      R[i] += last * 0.055;
    }
  }

  // Warm stereo felt-piano notes + soft harmonic pad
  let noteIdx = 0;
  for (let t0 = 0; t0 < durSec; t0 += p.step) {
    const freq = p.freqs[noteIdx % p.freqs.length];
    const pan = ((noteIdx % 4) - 1.5) * 0.22;
    const gL = Math.cos(((pan + 1) * Math.PI) / 4) * p.gain;
    const gR = Math.sin(((pan + 1) * Math.PI) / 4) * p.gain;
    const start = Math.floor(t0 * SR);
    const len = Math.min(N - start, Math.floor((p.decay + 0.2) * SR));
    for (let k = 0; k < len; k++) {
      const dt = k / SR;
      const env = (dt < 0.06 ? dt / 0.06 : 1) * Math.exp(-dt * (2.6 / p.decay));
      const v =
        Math.sin(2 * Math.PI * freq * dt) * 0.72 +
        Math.sin(2 * Math.PI * freq * 2 * dt) * 0.18 * Math.exp(-dt * 2.2) +
        Math.sin(2 * Math.PI * (freq * 0.5) * dt) * 0.24;
      L[start + k] += v * env * gL;
      R[start + k] += v * env * gR;
    }
    noteIdx++;
  }

  // Smooth fade-in (0.4s) & fade-out (1.4s)
  const fi = Math.min(N, Math.floor(0.4 * SR));
  const fo = Math.min(N, Math.floor(1.4 * SR));
  for (let i = 0; i < fi; i++) { const a = i / fi; L[i] *= a; R[i] *= a; }
  for (let i = 0; i < fo; i++) { const a = i / fo; L[N - 1 - i] *= a; R[N - 1 - i] *= a; }

  // Write 16-bit stereo PCM WAV
  const dataBytes = N * 4;
  const buf = Buffer.alloc(44 + dataBytes);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + dataBytes, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34);
  buf.write("data", 36); buf.writeUInt32LE(dataBytes, 40);
  let off = 44;
  for (let i = 0; i < N; i++) {
    const sl = Math.max(-0.98, Math.min(0.98, Math.tanh(L[i])));
    const sr = Math.max(-0.98, Math.min(0.98, Math.tanh(R[i])));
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
  buildWav(ep.audio || "felt-piano", dur, wavPath);

  const ff = spawn(FFMPEG, [
    "-v", "error", "-y",
    "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "720x1280", "-r", String(fps), "-i", "-",
    "-i", wavPath,
    "-map", "0:v", "-map", "1:a",
    "-c:v", "libopenh264", "-b:v", "1400k", "-pix_fmt", "yuv420p",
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
    new Promise((_, rej) => setTimeout(() => rej(new Error(`Timeout rendering ${ep.slug} after ${frameCount} frames`)), 180000)),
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
