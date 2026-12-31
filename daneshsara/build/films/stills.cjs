// node stills.cjs slug [out_dir]  — تصویرهای stills/<slug>.js را به core/media/cinema/<slug>/cNN.jpg (۷۲۰×۱۲۸۰) می‌برد
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
(async () => {
  const slug = process.argv[2], out = process.argv[3] || path.join(__dirname, "../../core/media/cinema", slug); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ["--allow-file-access-from-files"] }), p = await b.newPage(); p.on("pageerror", e => { console.error("ERR", e.message); process.exitCode = 1; });
  await p.goto("file://" + path.join(__dirname, "film.html") + "?still=1&l=fa"); await p.evaluate(() => window.ready); await p.addScriptTag({ path: path.join(__dirname, "stills/_people.js") }); await p.addScriptTag({ path: path.join(__dirname, "stills", slug + ".js") });
  const n = await p.evaluate(() => ART.length);
  for (let i = 0; i < n; i++) { const d = await p.evaluate(i => { g.save(); ART[i](); g.restore(); const c = document.createElement("canvas"); c.width = 720; c.height = 1280; const q = c.getContext("2d"); q.imageSmoothingQuality = "high"; const u = window.UP || 0, k = 720 / cv.width; q.drawImage(cv, 0, cv.height - 2, cv.width, 1, 0, 0, 720, 1280); q.drawImage(cv, 0, u, cv.width, cv.height - u, 0, 0, 720, (cv.height - u) * k); return c.toDataURL("image/jpeg", .9); }, i); fs.writeFileSync(path.join(out, `c${String(i + 1).padStart(2, "0")}.jpg`), Buffer.from(d.slice(23), "base64")); }
  await b.close(); console.log("ok", slug, n);
})();
