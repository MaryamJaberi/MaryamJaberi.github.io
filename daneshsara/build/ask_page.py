# -*- coding: utf-8 -*-
"""Build core/ask.html — «بپرس از دانش‌سرا»: a search that runs entirely in the browser over
core/preview.json (title + one-line summary of every entry and page). No server, nothing sent anywhere."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
TPL = r'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>بپرس از دانش‌سرا | دانش‌سرا</title>
<meta name="description" content="پرسشت را بنویس؛ مدخل‌ها، یادداشت‌های ایران و ابزارهای مرتبط را از میان همهٔ دانش‌سرا پیدا می‌کند. همه‌چیز در مرورگر خودت انجام می‌شود.">
<link rel="stylesheet" href="design/tokens.css">
<style>
main{padding-block:var(--s5) var(--s10);max-width:860px}
h1{font-size:var(--h1);margin:var(--s4) 0 var(--s2);line-height:var(--lh-tight)}
.lead{color:var(--ink-2);max-width:60ch;line-height:1.9;margin:0 0 var(--s4)}
.box{display:flex;gap:8px}
#q{flex:1;min-width:0;font:inherit;font-size:1.1rem;padding:14px 18px;border-radius:999px;border:2px solid var(--primary);background:var(--surface);color:var(--ink)}
.ex{display:flex;flex-wrap:wrap;gap:6px;margin:var(--s3) 0 var(--s4)}
.ex button,.flt button{font:inherit;font-size:.85rem;min-height:38px;padding:5px 12px;border-radius:99px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.flt{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 var(--s3)}
.flt button[aria-pressed=true]{background:var(--primary);border-color:var(--primary);color:var(--paper);font-weight:650}
.r{display:grid;gap:4px;padding:14px 16px;border-radius:14px;border:1px solid var(--line);background:var(--surface);text-decoration:none;color:inherit;line-height:1.8;border-inline-start:4px solid var(--k,var(--line-strong));margin-bottom:8px}
.r:hover{border-color:var(--k,var(--primary))}
.r b{font-size:1.02rem}.r span{color:var(--ink-2);font-size:.9rem}
.r small{color:var(--k,var(--ink-3));font-size:.76rem;font-weight:600}
mark{background:color-mix(in srgb,var(--warn) 30%,transparent);color:inherit;border-radius:3px;padding:0 2px}
.n{color:var(--ink-3);font-size:.88rem;margin:0 0 var(--s3)}
.note{font-size:.82rem;color:var(--ink-3);line-height:1.9;margin-top:var(--s5)}
</style>
</head>
<body>
<main class="wrap" id="main">
<h1>بپرس از دانش‌سرا</h1>
<p class="lead">پرسش یا چند واژه بنویس. از میان همهٔ مدخل‌های علمی، یادداشت‌های ایران و ابزارها، مرتبط‌ترین‌ها را می‌آورد.</p>
<div class="box"><input id="q" type="search" placeholder="مثلاً: چرا مردم با اینکه ناراضی‌اند سکوت می‌کنند؟" aria-label="پرسش" autocomplete="off"></div>
<div class="ex" id="ex"></div>
<div class="flt" id="flt" hidden></div>
<p class="n" id="n" aria-live="polite"></p>
<div id="res"></div>
<p class="note">این یک جستجوست، نه هوش مصنوعی: پاسخ را خود مدخل‌ها می‌دهند و هر مدخل منبع و ردهٔ اعتبارش را دارد. همه‌چیز در مرورگر خودت انجام می‌شود؛ پرسشت به هیچ‌جا فرستاده یا ذخیره نمی‌شود.</p>
</main>
<script>
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
const fa = n => String(n).replace(/\d/g, c => "۰۱۲۳۴۵۶۷۸۹"[c]);
const norm = s => String(s).toLowerCase().replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/[ۀة]/g, "ه").replace(/[ً-ٰٟٔ]/g, "").replace(/‌/g, " ").replace(/[«»"'،؛؟?!.,:()\[\]\/\\–—-]/g, " ");
const STOP = new Set("و در به از که را با این آن برای است هست بود شد می کند کنند چه چرا چطور چگونه آیا یا هم تا بر هر یک ها های ای اند ما من تو او شما آنها اینکه چیست کدام کجا کی چقدر چند باید شود دارد دارند نیست the a of and to in is are what why how".split(" "));
const stem = w => w.length > 4 ? w.replace(/(هایی|های|ها|ترین|تر|ان|ات|ی)$/, "") || w : w;
const toks = s => norm(s).split(/\s+/).filter(w => w.length > 1 && !STOP.has(w)).map(stem);
const K = {psy: "--fam-psy", soc: "--fam-soc", phil: "--fam-hum", tabar: "--fam-bio", tarikh: "--fam-hist", zaban: "--fam-hum", miyan: "--accent", atlas: "--accent", iran: "--primary", simorgh: "--fam-hum", sakht: "--ok", page: "--ink-3"};
const url = id => { const [w, s] = id.split(":"); if (w === "psy") return "../psy/entries.html#" + s; if (w === "atlas") return "../atlas/#" + s; return "../" + w + "/#" + s; };
let DOCS = null, wiki = "all", last = [], DF = {}, NDOC = 1;
// everyday words -> the terms the entries use for the same thing (half weight)
const SYN = {"سکوت": ["تحریف", "ترجیح", "پنهان"], "ناراض": ["تحریف", "ترجیح", "اعتراض"], "ناراضی": ["تحریف", "ترجیح", "اعتراض"], "اعتراض": ["جنبش", "کنش", "آستانه"], "انقلاب": ["غافلگیری", "آستانه", "جنبش"],
 "ترس": ["آستانه", "درماندگی"], "امید": ["خوش‌بینی", "درماندگی"], "سپاه": ["امنیتی", "ریزش"], "ارتش": ["امنیتی", "ریزش"], "نیروها": ["امنیتی", "ریزش"], "جدا": ["ریزش", "تعهد"],
 "هماهنگ": ["کانونی", "هماهنگی"], "اتحاد": ["کانونی", "هماهنگی", "کنش"], "همکاری": ["تکراری", "اعتماد"], "انتقام": ["دادخواهی", "تروما"], "بخشش": ["دادخواهی"], "فقر": ["نابرابری", "جینی"],
 "مهاجرت": ["نخبگان", "خروج"], "دین": ["سکولار", "دین‌داری"], "زن": ["جنسیت", "خشونت"], "زنان": ["جنسیت", "خشونت"], "دیکتاتور": ["رضایت", "اطاعت", "مشروعیت"], "استبداد": ["رضایت", "اطاعت", "مشروعیت"],
 "شایعه": ["توطئه", "راستی"], "دروغ": ["توطئه", "تحریف"], "غم": ["سوگ", "افسردگی"], "استرس": ["فشار", "تنظیم"]};
const EX = ["چرا مردم ناراضی سکوت می‌کنند؟", "اعتماد اجتماعی در ایران", "ازدواج کودک", "چه چیزی نیروهای امنیتی را جدا می‌کند؟", "تروما و سوگ", "عدالت و انتقام", "خرافه", "مهاجرت نخبگان", "اعتیاد", "نابرابری"];
$("ex").innerHTML = EX.map(e => `<button type="button">${esc(e)}</button>`).join("");
$("ex").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { $("q").value = b.textContent; go(); } });
async function load(){
  if (DOCS) return DOCS;
  const j = await (await fetch("preview.json")).json();
  DOCS = [];
  for (const [id, v] of Object.entries(j.c)) DOCS.push({w: id.split(":")[0], u: url(id), t: v[0], s: v[1] || "", tag: v[2] || "", T: new Set(toks(v[0])), S: toks(v[1] || "")});
  for (const [p, v] of Object.entries(j.p)) DOCS.push({w: "page", u: "../" + p, t: v[0], s: v[1] || "", tag: "صفحه یا ابزار", T: new Set(toks(v[0])), S: toks(v[1] || "")});
  NDOC = DOCS.length; for (const d of DOCS) for (const t of new Set([...d.T, ...d.S])) DF[t] = (DF[t] || 0) + 1;
  return DOCS;
}
function hl(text, qs){ let h = esc(text); qs.forEach(q => { if (q.length > 2) h = h.replace(new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "g"), m => `<mark>${m}</mark>`); }); return h; }
async function go(){
  const raw = $("q").value.trim(); try { history.replaceState(null, "", raw ? "#" + encodeURIComponent(raw) : location.pathname); } catch (_) {}
  if (!raw) { $("res").innerHTML = ""; $("n").textContent = ""; $("flt").hidden = true; return; }
  const D = await load(), base = [...new Set(toks(raw))];
  const rawW = norm(raw).split(/\s+/), ext = new Set();
  for (const w of [...rawW, ...base]) (SYN[w] || []).forEach(x => toks(x).forEach(t => { if (!base.includes(t)) ext.add(t); }));
  const qs = [...base, ...ext], WT = q => (ext.has(q) ? .5 : 1) * Math.max(.3, Math.log(NDOC / (1 + (DF[q] || 0))) / 4);
  if (!qs.length) { $("n").textContent = "واژهٔ مشخص‌تری بنویس."; $("res").innerHTML = ""; return; }
  const out = [];
  for (const d of D) {
    let sc = 0, hit = 0;
    for (const q of qs) {
      let m = 0;
      for (const t of d.T) if (t === q) m = Math.max(m, 6); else if (t.startsWith(q) || q.startsWith(t)) m = Math.max(m, 3);
      let c = 0; for (const t of d.S) if (t === q) c += 1; else if (t.startsWith(q) || q.startsWith(t)) c += .5;
      m += Math.min(c, 3);
      if (m) { hit += ext.has(q) ? .5 : 1; sc += m * WT(q); }
    }
    if (hit) out.push([sc * Math.min(1, .4 + hit / base.length) * (d.w === "iran" ? 1.3 : 1), d]);
  }
  out.sort((a, b) => b[0] - a[0]); last = out.slice(0, 60); draw(qs);
}
function draw(qs){
  const L = last.filter(x => wiki === "all" || x[1].w === wiki);
  const ws = [...new Set(last.map(x => x[1].w))];
  const NAME = {all: "همه", psy: "روان", soc: "جامعه", phil: "فلسفه", tabar: "تبار", tarikh: "تاریخ", zaban: "زبان و نشانه", miyan: "ارتباط رشته‌ها", atlas: "اطلس", iran: "ایران", simorgh: "سیمرغ", sakht: "ساخت ایران", page: "صفحه‌ها و ابزارها"};
  $("flt").hidden = ws.length < 2;
  $("flt").innerHTML = ["all", ...ws].map(w => `<button type="button" data-w="${w}" aria-pressed="${w === wiki}">${esc(NAME[w] || w)}</button>`).join("");
  $("n").textContent = L.length ? fa(L.length) + " نتیجهٔ مرتبط" + (last.length >= 60 ? " (شصت‌تای اول)" : "") : "چیزی پیدا نشد. واژهٔ دیگری امتحان کن.";
  const raw = norm($("q").value).split(/\s+/).filter(w => w.length > 2 && !STOP.has(w));
  $("res").innerHTML = L.slice(0, 30).map(([sc, d]) => `<a class="r" href="${d.u}" style="--k:var(${K[d.w]})"><small>${esc(d.tag)}</small><b>${hl(d.t, raw)}</b><span>${hl(d.s, raw)}</span></a>`).join("");
  $("flt").onclick = e => { const b = e.target.closest("button"); if (b) { wiki = b.dataset.w; draw(qs); } };
}
let tm; $("q").addEventListener("input", () => { clearTimeout(tm); tm = setTimeout(go, 220); });
try { const h = decodeURIComponent(location.hash.slice(1)); if (h) { $("q").value = h; go(); } } catch (_) {}
</script>
</body>
</html>
'''
open(f'{R}/core/ask.html', 'w', encoding='utf-8').write(TPL)
print('core/ask.html')
