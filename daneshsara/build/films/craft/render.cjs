// node render.cjs out_dir id [t1,t2,... برای عکس]   — بدون زمان‌ها کل فیلم با صدای out_dir/id.wav ساخته می‌شود
const { chromium } = require("playwright"), { spawn } = require("child_process"), fs = require("fs"), path = require("path"), http = require("http");
(async () => {
  const [out, id, ts] = process.argv.slice(2), root = path.join(__dirname, "../../..");
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { "Content-Type": { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".jpg": "image/jpeg" }[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); });
  await new Promise(r => srv.listen(0, "127.0.0.1", r));
  const b = await chromium.launch(), p = await b.newPage(); p.on("pageerror", e => { console.error("ERR", id, e.message); process.exitCode = 1; });
  await p.goto(`http://127.0.0.1:${srv.address().port}/build/films/craft/craft.html`); await p.evaluate(() => window.ready);
  const T = await p.evaluate(i => F[i].T, id), grab = async t => Buffer.from((await p.evaluate(([i, t]) => { R(i, t); return cv.toDataURL("image/jpeg", .93); }, [id, t])).slice(23), "base64");
  if (ts) for (const t of ts.split(",")) fs.writeFileSync(`${out}/${id}-${t}.jpg`, await grab(+t));
  else {
    const f = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-i", `${out}/${id}.wav`, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", `${out}/${id}-fa.mp4`], { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = 0; i < T * 30; i++) if (!f.stdin.write(await grab(i / 30))) await new Promise(r => f.stdin.once("drain", r));
    f.stdin.end(); await new Promise(r => f.on("close", r)); console.log("ok", id);
  }
  await b.close(); srv.close();
})();
