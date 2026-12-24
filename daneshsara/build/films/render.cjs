// node render.cjs out_dir id lang [t1,t2,... برای عکس]  — بدون زمان‌ها کل فیلم را به ffmpeg می‌دهد
const { chromium } = require("playwright"), { spawn } = require("child_process"), fs = require("fs"), path = require("path");
(async () => {
  const [out, id, l, ts] = process.argv.slice(2), b = await chromium.launch({ args: ["--allow-file-access-from-files"] }), p = await b.newPage();
  p.on("pageerror", e => { console.error("ERR", id, e.message); process.exitCode = 1; });
  await p.goto("file://" + path.join(__dirname, "film.html") + "?still=1&l=" + l); await p.evaluate(() => window.ready);
  if (id === "meta") { console.log(await p.evaluate(() => JSON.stringify({ films: Object.fromEntries(Object.entries(FILMS).map(([k, f]) => [k, { T: f.T, music: f.music, cues: f.cues, name: f.name, def: f.def, src: f.src, topic: f.topic, cap: f.cap.map(c => c.slice(0, 4)) }])), sim: { start: SG.start, end: SG.end, moves: SG.moves, left: SG.left } }))); return b.close(); }
  const T = await p.evaluate(i => FILMS[i].T, id), grab = async t => Buffer.from((await p.evaluate(([i, t]) => { R(i, t); return cv.toDataURL("image/jpeg", .93); }, [id, t])).slice(23), "base64");
  if (ts) for (const t of ts.split(",")) fs.writeFileSync(`${out}/${id}-${l}-${t}.jpg`, await grab(+t));
  else {
    const f = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-i", `${out}/${id}.wav`, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-threads", "1", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", String(T), `${out}/${id}-${l}.mp4`], { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = 0; i < T * 30; i++) if (!f.stdin.write(await grab(i / 30))) await new Promise(r => f.stdin.once("drain", r));
    f.stdin.end(); await new Promise(r => f.on("close", r)); console.log("ok", id, l);
  }
  await b.close();
})();
