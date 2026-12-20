/* دانش‌سرا — مؤلفهٔ یکپارچهٔ کتابخانه (قفسهٔ چوبی + عطف‌های رنگی بر پایهٔ ردهٔ اعتبار + کارت سنجش).
   در هر صفحه با <div data-ds-shelf data-scope="phil|soc|psy|iran|problems|sakht|constitution|all"> خودکار اجرا می‌شود. */
(() => {
  "use strict";
  if (window.__DS_SHELF) return; window.__DS_SHELF = 1;
  const hosts = [...document.querySelectorAll("[data-ds-shelf]")];
  if (!hosts.length) return;

  const SELF = document.currentScript || document.querySelector('script[src*="lib-shelf.js"]');
  const ROOT = ((SELF && SELF.src) || "").replace(/core\/lib-shelf\.js.*$/, "");
  if (!ROOT) return;

  const fa = n => Number(n).toLocaleString("fa-IR");
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const KIND = { book: "کتاب", set: "مجموعهٔ چندجلدی / سخنرانی", lecture: "درس‌گفتار", booklet: "جزوه", paper: "مقاله" };
  const TIER_N = { 1: "ردهٔ ۱ · مرجع علمی", 2: "ردهٔ ۲ · پژوهش تخصصی", 3: "ردهٔ ۳ · عمومی / تحلیلی", 4: "ردهٔ ۴ · دیدگاه / جدلی" };
  const TIER_C = { 1: "#2F6B4F", 2: "#0A6B60", 3: "#B45309", 4: "#9F1239" };
  const DEF_BEST = {
    1: "خوب برای: استناد علمی، چارچوب نظری پایه و طراحی نهادها.",
    2: "خوب برای: شناخت تخصصی موضوع و مرجع دوم؛ برای عدد و آمار به منبع اصلی رجوع شود.",
    3: "خوب برای: آشنایی عمومی، دیدگاه و زمینهٔ تاریخی؛ نه به‌عنوان اثبات علمی قطعی.",
    4: "خوب برای: شناخت یک دیدگاه یا سند جدلی؛ نامناسب به‌عنوان منبع علمی بی‌طرف."
  };

  const css = document.createElement("style");
  css.textContent = `
  .dsl{--wood:#6b4a2f;--wood-2:#7d5838;--wood-in:#e9dfcf;--plank:#5a3d26;display:grid;gap:12px}
  @media (prefers-color-scheme:dark){:root:not([data-theme=light]) .dsl{--wood:#3b2a1c;--wood-2:#4a3424;--wood-in:#26201a;--plank:#2c1f15}}
  :root[data-theme=dark] .dsl{--wood:#3b2a1c;--wood-2:#4a3424;--wood-in:#26201a;--plank:#2c1f15}
  .dsl-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
  .dsl-bar input{font:inherit;font-size:.86rem;min-height:38px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#1c1915);flex:1 1 210px;min-width:0}
  .dsl-chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
  .dsl-chip{font:inherit;font-size:.76rem;min-height:34px;padding:3px 11px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink-2,#5c574f);cursor:pointer;white-space:nowrap}
  .dsl-chip[aria-pressed=true]{background:var(--ink,#1c1915);color:var(--paper,#f7f4ef);border-color:var(--ink,#1c1915)}
  .dsl-lay{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:14px;align-items:start}
  .dsl-case{background:var(--wood);border-radius:14px;padding:10px 10px 14px;box-shadow:inset 0 0 0 3px var(--wood-2);min-width:0}
  .dsl-case-h{margin:2px 6px 8px;color:#f6efe4;font-size:.94rem;font-weight:700;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
  .dsl-case-h small{font-weight:400;opacity:.85;font-size:.78rem}
  .dsl-shelf{background:var(--wood-in);border-radius:6px;padding:10px 10px 0;box-shadow:inset 0 -10px 0 var(--plank)}
  .dsl-row{display:flex;flex-wrap:wrap;gap:4px;align-items:flex-end;padding-bottom:10px;min-height:132px}
  .dsl-sp{font:inherit;position:relative;border:0;cursor:pointer;padding:7px 0;border-radius:3px 3px 1px 1px;writing-mode:vertical-rl;text-orientation:mixed;font-size:.72rem;line-height:1.2;color:#fff;background:var(--c,#0A6B60);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;width:30px;box-shadow:inset -3px 0 0 rgba(0,0,0,.18),inset 0 6px 0 rgba(255,255,255,.12);transition:transform .12s}
  .dsl-sp:hover,.dsl-sp:focus-visible{transform:translateY(-6px);outline:none}
  .dsl-sp.on{outline:2.5px solid var(--ink,#1c1915);outline-offset:1px;transform:translateY(-6px)}
  .dsl-sp.k-set{width:34px;box-shadow:inset -4px 0 0 rgba(0,0,0,.22),inset 0 6px 0 rgba(255,255,255,.18)}
  .dsl-sp.k-lecture{background:repeating-linear-gradient(0deg,var(--c,#0A6B60) 0 7px,rgba(0,0,0,.22) 7px 9px);width:29px}
  .dsl-side{position:sticky;top:58px;background:var(--surface,#fff);border:1px solid var(--line,#e8e4dc);border-radius:14px;padding:14px 16px;display:grid;gap:8px;font-size:.86rem;line-height:1.8;max-height:calc(100vh - 76px);overflow:auto}
  .dsl-side h4{margin:0;font-size:1rem;line-height:1.5;color:var(--ink,#1c1915)}
  .dsl-tags{display:flex;flex-wrap:wrap;gap:5px}
  .dsl-tag{font-size:.72rem;font-weight:600;padding:2px 9px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--paper,#f7f4ef);color:var(--ink-2,#5c574f)}
  .dsl-tag.tier{border-color:var(--c);color:#fff;background:var(--c)}
  .dsl-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin-top:8px}
  .dsl-more{font:inherit;font-size:.8rem;font-weight:700;min-height:36px;padding:4px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.45);background:rgba(0,0,0,.22);color:#fff;cursor:pointer}
  .dsl-more:hover{background:rgba(0,0,0,.38)}
  .dsl-full{font-size:.82rem;font-weight:700;color:var(--primary,#0a6b60);text-decoration:none}
  .dsl-full:hover{text-decoration:underline}
  .dsl-vols{margin:0;padding-inline-start:1.2em;font-size:.8rem;color:var(--ink-2,#5c574f);display:grid;gap:3px}
  @media (max-width:900px){
    .dsl-lay{grid-template-columns:minmax(0,1fr)}
    .dsl-side{position:static;max-height:none}
    .dsl-row{flex-wrap:nowrap;overflow-x:auto;padding-bottom:12px;-webkit-overflow-scrolling:touch}
  }`;
  document.head.appendChild(css);

  let dataPromise = null;
  const loadData = () => dataPromise || (dataPromise = fetch(ROOT + "data/library/shelf-data.json").then(r => r.json()));

  function mount(host, allItems, totalCount) {
    const scope = host.dataset.scope || "all";
    const title = host.dataset.title || "قفسهٔ کتاب‌ها و سخنرانی‌ها";
    const scoped = scope === "all" ? allItems : allItems.filter(it => it.sp.includes(scope));
    let q = "", tier = 0, limit = 36, sel = scoped[0] ? scoped[0].id : null;

    host.classList.add("dsl");
    host.innerHTML = `
      <div class="dsl-bar">
        <input type="search" placeholder="جست‌وجو در ${fa(scoped.length)} کتاب و سخنرانیِ این بخش…" aria-label="جست‌وجو در کتابخانه">
        <div class="dsl-chips">
          <button type="button" class="dsl-chip" data-tr="0" aria-pressed="true">همه (${fa(scoped.length)})</button>
          ${[1,2,3,4].map(t => {
            const c = scoped.filter(x => x.tr === t).length;
            return c ? `<button type="button" class="dsl-chip" data-tr="${t}" aria-pressed="false">ردهٔ ${fa(t)} (${fa(c)})</button>` : "";
          }).join("")}
        </div>
      </div>
      <div class="dsl-lay">
        <div class="dsl-case">
          <div class="dsl-case-h"><span>${esc(title)}</span><small class="dsl-cnt"></small></div>
          <div class="dsl-shelf"><div class="dsl-row"></div></div>
          <div class="dsl-foot">
            <button type="button" class="dsl-more" hidden></button>
            <a class="dsl-full" style="color:#f6efe4" href="${ROOT}atlas/library-plan.html">ورود به تالار کامل کتابخانه (${fa(totalCount)} اثر) ←</a>
          </div>
        </div>
        <aside class="dsl-side" aria-label="جزئیات کتاب انتخاب‌شده"></aside>
      </div>`;

    const inp = host.querySelector("input");
    const row = host.querySelector(".dsl-row");
    const side = host.querySelector(".dsl-side");
    const cntEl = host.querySelector(".dsl-cnt");
    const moreBtn = host.querySelector(".dsl-more");

    function drawSide(it) {
      if (!it) {
        side.innerHTML = `<h4>روی هر عطف کتاب بزنید</h4><p style="margin:0;color:var(--ink-2)">نمرهٔ اعتبار، رده، برچسب رشته، کاربرد و احتیاط‌های هر کتاب یا مجموعهٔ سخنرانی اینجا نشان داده می‌شود.</p>`;
        return;
      }
      const c = TIER_C[it.tr] || "#0A6B60";
      side.innerHTML = `
        <h4>${esc(it.t)}</h4>
        <div style="font-size:.8rem;color:var(--ink-3)">${it.a ? esc(it.a) : "نویسنده در صف تکمیل"} · ${esc(it.h)}</div>
        <div class="dsl-tags">
          <span class="dsl-tag tier" style="--c:${c}">${TIER_N[it.tr]} · امتیاز ${fa(it.sc)} از ۱۰۰</span>
          <span class="dsl-tag">${KIND[it.k] || "کتاب"}</span>
          ${(it.tg || []).slice(0, 3).map(tg => `<span class="dsl-tag">${esc(tg)}</span>`).join("")}
        </div>
        ${it.lb ? `<p style="margin:0"><b>سنجش:</b> ${esc(it.lb)}</p>` : ""}
        <p style="margin:0"><b>بهترین کاربرد:</b> ${esc(it.bs || DEF_BEST[it.tr] || "")}</p>
        ${it.ca && it.ca.length ? `<p style="margin:0;font-size:.79rem;color:var(--ink-3)"><b>احتیاط:</b> ${esc(it.ca[0])}</p>` : `<p style="margin:0;font-size:.79rem;color:var(--ink-3)"><b>یادداشت:</b> رده‌بندی اعتبار بر پایهٔ فراداده و نویسنده ثبت شده و در صف مطالعهٔ عمیق است.</p>`}
        ${it.vs && it.vs.length ? `<div><b style="font-size:.8rem">${it.ep ? fa(it.ep) + " جلسه سخنرانی (نمونه):" : "جلدها / جلسه‌ها:"}</b><ol class="dsl-vols">${it.vs.map(v => `<li>${esc(v)}</li>`).join("")}</ol></div>` : ""}
        ${it.en && it.en.length ? `<div class="dsl-tags">${it.en.map(e => `<a class="dsl-tag" style="text-decoration:none;color:var(--primary)" href="${ROOT}${esc(e[1])}">${esc(e[0])} ←</a>`).join("")}</div>` : ""}
        <div><a class="dsl-full" href="${ROOT}atlas/library-plan.html#b-${esc(it.id)}">مشاهده در تالار کامل کتابخانه ←</a></div>`;
    }

    function draw() {
      const ql = q.trim().toLowerCase();
      const filt = scoped.filter(it => (!tier || it.tr === tier) && (!ql || (it.t + " " + it.a + " " + (it.tg || []).join(" ")).toLowerCase().includes(ql)));
      const shown = filt.slice(0, limit);
      cntEl.textContent = `${fa(shown.length)} از ${fa(filt.length)} اثر`;
      if (!shown.length) {
        row.innerHTML = `<span style="color:var(--ink-3);font-size:.84rem;padding:24px 8px">کتابی با این فیلتر پیدا نشد.</span>`;
        moreBtn.hidden = true;
        drawSide(null);
        return;
      }
      if (!shown.some(x => x.id === sel)) sel = shown[0].id;
      row.innerHTML = shown.map(it => {
        const h = it.k === "set" ? 132 : it.k === "paper" ? 104 : it.tr === 1 ? 138 : it.tr === 2 ? 126 : 114;
        const c = TIER_C[it.tr] || "#0A6B60";
        return `<button type="button" class="dsl-sp k-${esc(it.k)}${it.id === sel ? " on" : ""}" data-id="${esc(it.id)}" style="--c:${c};height:${h}px" title="${esc(it.t)} (${TIER_N[it.tr]} · ${fa(it.sc)}/۱۰۰)">${esc(it.t.slice(0, 24))}</button>`;
      }).join("");
      const rem = filt.length - shown.length;
      if (rem > 0) { moreBtn.hidden = false; moreBtn.textContent = `نمایش ${fa(Math.min(36, rem))} اثر بیشتر (${fa(rem)} باقی‌مانده)`; }
      else moreBtn.hidden = true;
      drawSide(shown.find(x => x.id === sel) || shown[0]);
    }

    inp.addEventListener("input", () => { q = inp.value; limit = 36; draw(); });
    host.querySelector(".dsl-chips").addEventListener("click", ev => {
      const b = ev.target.closest("[data-tr]"); if (!b) return;
      tier = Number(b.dataset.tr); limit = 36;
      host.querySelectorAll("[data-tr]").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
      draw();
    });
    row.addEventListener("click", ev => {
      const b = ev.target.closest(".dsl-sp"); if (!b) return;
      sel = b.dataset.id;
      row.querySelectorAll(".dsl-sp").forEach(x => x.classList.toggle("on", x === b));
      drawSide(scoped.find(x => x.id === sel));
    });
    moreBtn.addEventListener("click", () => { limit += 36; draw(); });
    draw();
  }

  loadData().then(d => {
    hosts.forEach(h => mount(h, d.items || [], d.total || (d.items || []).length));
  }).catch(() => {
    hosts.forEach(h => { h.innerHTML = `<p style="color:var(--ink-3)">بارگذاری قفسهٔ کتابخانه ناموفق بود. <a href="${ROOT}atlas/library-plan.html">باز کردن مستقیم کتابخانه ←</a></p>`; });
  });
})();
