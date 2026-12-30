/* دانش‌سرا — مؤلفهٔ یکپارچهٔ کتابخانه، جاهای خالی و یادداشت منابع + متخصصان و منابع انسانی.
   در هر صفحه با <div data-ds-shelf data-scope="phil|soc|psy|tarikh|tabar|zaban|miyan|iran|problems|sakht|constitution|law|econ|env|tech|policy|intl|health|edu|myth|all">
   خودکار اجرا می‌شود. کاملاً آفلاین، بدون ردیابی، سازگار با حالت شب/روز و موبایل. */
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
  const KIND = { book: "کتاب", set: "مجموعهٔ چندجلدی / سخنرانی", lecture: "درس‌گفتار", booklet: "جزوه", paper: "مقاله / گزارش" };
  const TIER_N = { 1: "ردهٔ ۱ · مرجع علمی", 2: "ردهٔ ۲ · پژوهش تخصصی", 3: "ردهٔ ۳ · عمومی / تحلیلی", 4: "ردهٔ ۴ · دیدگاه / جدلی" };
  const TIER_C = { 1: "#2F6B4F", 2: "#0A6B60", 3: "#B45309", 4: "#9F1239" };
  const DEF_BEST = {
    1: "خوب برای: استناد علمی، چارچوب نظری پایه و طراحی نهادها.",
    2: "خوب برای: شناخت تخصصی موضوع و مرجع دوم؛ برای عدد و آمار به منبع اصلی رجوع شود.",
    3: "خوب برای: آشنایی عمومی، دیدگاه و زمینهٔ تاریخی؛ نه به‌عنوان اثبات علمی قطعی.",
    4: "خوب برای: شناخت یک دیدگاه یا سند جدلی؛ نامناسب به‌عنوان منبع علمی بی‌طرف."
  };

  const UP_KEY = "ds-uploads-v1";
  const NOM_KEY = "ds-nominees-v1";
  const jLoad = (k, def) => { try { return JSON.parse(localStorage.getItem(k) || "null") || def; } catch (_) { return def; } };
  const jSave = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (_) {} };
  const ensureIntake = () => window.DSIntake ? Promise.resolve(window.DSIntake) : new Promise(res => {
    const sc = document.createElement("script");
    sc.src = ROOT + "core/intake.js";
    sc.onload = () => res(window.DSIntake || null);
    sc.onerror = () => res(null);
    document.head.appendChild(sc);
  });
  ensureIntake();
  const dlJson = (name, obj) => {
    const b = new Blob([JSON.stringify(obj, null, 2)], { type: "application/json;charset=utf-8" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1500);
  };

  const css = document.createElement("style");
  css.textContent = `
  .dsl{--wood:#6b4a2f;--wood-2:#7d5838;--wood-in:#e9dfcf;--plank:#5a3d26;display:grid;gap:12px}
  @media (prefers-color-scheme:dark){:root:not([data-theme=light]) .dsl{--wood:#3b2a1c;--wood-2:#4a3424;--wood-in:#26201a;--plank:#2c1f15}}
  :root[data-theme=dark] .dsl{--wood:#3b2a1c;--wood-2:#4a3424;--wood-in:#26201a;--plank:#2c1f15}
  .dsl-tabs{display:flex;flex-wrap:wrap;gap:6px;padding:5px;border-radius:13px;background:var(--surface-subtle,#f1ede6);border:1px solid var(--line,#e8e4dc)}
  .dsl-tab{flex:1 1 160px;font:inherit;font-size:.83rem;font-weight:700;min-height:38px;padding:6px 12px;border-radius:9px;border:1px solid transparent;background:transparent;color:var(--ink-2,#5c574f);cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px}
  .dsl-tab[aria-selected=true]{background:var(--surface,#fff);color:var(--ink,#1c1915);border-color:var(--line-strong,#d4cfc5);box-shadow:0 2px 6px rgba(0,0,0,.05)}
  .dsl-tab .dsl-b{font-size:.7rem;padding:1px 7px;border-radius:999px;background:color-mix(in srgb,var(--primary,#0a6b60) 13%,var(--paper,#f7f4ef));color:var(--primary,#0a6b60)}
  .dsl-tab[data-t="needs"] .dsl-b{background:color-mix(in srgb,var(--warn,#b45309) 16%,var(--paper,#f7f4ef));color:var(--warn,#b45309)}
  .dsl-tab[data-t="talent"] .dsl-b{background:color-mix(in srgb,var(--fam-hum,#5b4b8a) 15%,var(--paper,#f7f4ef));color:var(--fam-hum,#5b4b8a)}
  .dsl-pane{display:none}.dsl-pane.on{display:grid;gap:12px}
  .dsl-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
  .dsl-bar input,.dsl-bar select{font:inherit;font-size:.85rem;min-height:38px;padding:5px 12px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink,#1c1915)}
  .dsl-bar input{flex:1 1 200px;min-width:0}
  .dsl-chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
  .dsl-chip{font:inherit;font-size:.75rem;min-height:34px;padding:3px 11px;border-radius:999px;border:1px solid var(--line-strong,#cfc9bc);background:var(--surface,#fff);color:var(--ink-2,#5c574f);cursor:pointer;white-space:nowrap}
  .dsl-chip[aria-pressed=true]{background:var(--ink,#1c1915);color:var(--paper,#f7f4ef);border-color:var(--ink,#1c1915)}
  .dsl-lay{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:14px;align-items:start}
  .dsl-case{background:var(--wood);border-radius:14px;padding:10px 10px 14px;box-shadow:inset 0 0 0 3px var(--wood-2);min-width:0}
  .dsl-case-h{margin:2px 6px 8px;color:#fff;font-size:.93rem;font-weight:700;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
  .dsl-case-h small{font-weight:500;color:#fff;opacity:.95;font-size:.77rem}
  .dsl-shelf{background:var(--wood-in);border-radius:6px;padding:10px 10px 0;box-shadow:inset 0 -10px 0 var(--plank)}
  .dsl-row{display:flex;flex-wrap:wrap;gap:4px;align-items:flex-end;padding-bottom:10px;min-height:134px}
  .dsl-sp{font:inherit;position:relative;border:0;cursor:pointer;padding:7px 0;border-radius:3px 3px 1px 1px;writing-mode:vertical-rl;text-orientation:mixed;font-size:.72rem;line-height:1.2;color:#fff;background:var(--c,#0A6B60);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;width:30px;box-shadow:inset -3px 0 0 rgba(0,0,0,.18),inset 0 6px 0 rgba(255,255,255,.12);transition:transform .12s}
  .dsl-sp:hover,.dsl-sp:focus-visible{transform:translateY(-6px);outline:none}
  .dsl-sp.on{outline:2.5px solid var(--ink,#1c1915);outline-offset:1px;transform:translateY(-6px)}
  .dsl-sp.k-set{width:34px;box-shadow:inset -4px 0 0 rgba(0,0,0,.22),inset 0 6px 0 rgba(255,255,255,.18)}
  .dsl-sp.k-lecture{background:repeating-linear-gradient(0deg,var(--c,#0A6B60) 0 7px,rgba(0,0,0,.22) 7px 9px);width:29px}
  .dsl-sp.k-gap{background:color-mix(in srgb,var(--warn,#b45309) 14%,var(--surface,#fff));color:var(--warn,#b45309);border:1.5px dashed var(--warn,#b45309);width:32px;box-shadow:none;font-weight:700}
  .dsl-sp.k-up{background:var(--ok,#2f6b4f);border:1.5px solid #fff;width:32px}
  .dsl-side{position:sticky;top:58px;background:var(--surface,#fff);border:1px solid var(--line,#e8e4dc);border-radius:14px;padding:14px 16px;display:grid;gap:8px;font-size:.86rem;line-height:1.8;max-height:calc(100vh - 76px);overflow:auto}
  .dsl-side h4{margin:0;font-size:1rem;line-height:1.5;color:var(--ink,#1c1915)}
  .dsl-tags{display:flex;flex-wrap:wrap;gap:5px}
  .dsl-tag{font-size:.72rem;font-weight:600;padding:2px 9px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--paper,#f7f4ef);color:var(--ink-2,#5c574f)}
  .dsl-tag.tier{border-color:var(--c);color:#fff;background:var(--c)}
  .dsl-tag.gap{border-color:var(--warn,#b45309);color:var(--warn,#b45309);background:color-mix(in srgb,var(--warn,#b45309) 12%,var(--surface,#fff));border-style:dashed}
  .dsl-tag.ok{border-color:var(--ok,#2f6b4f);color:var(--ok,#2f6b4f);background:color-mix(in srgb,var(--ok,#2f6b4f) 12%,var(--surface,#fff))}
  .dsl-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin-top:8px}
  .dsl-more,.dsl-btn{font:inherit;font-size:.8rem;font-weight:700;min-height:36px;padding:5px 14px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer;display:inline-flex;align-items:center;gap:6px}
  .dsl-btn.pri{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:var(--paper,#fff)}
  .dsl-btn:hover{border-color:var(--primary,#0a6b60)}
  .dsl-more{border-color:rgba(255,255,255,.45);background:rgba(0,0,0,.22);color:#fff}
  .dsl-more:hover{background:rgba(0,0,0,.38)}
  .dsl-full{font-size:.82rem;font-weight:700;color:var(--primary,#0a6b60);text-decoration:none}
  .dsl-full:hover{text-decoration:underline}
  .dsl-vols{margin:0;padding-inline-start:1.2em;font-size:.8rem;color:var(--ink-2,#5c574f);display:grid;gap:3px}
  /* Needs & Talent Grids */
  .dsl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:10px}
  .dsl-card{padding:13px 15px;border-radius:12px;border:1px solid var(--line,#e8e4dc);background:var(--surface,#fff);display:grid;gap:7px;align-content:start}
  .dsl-card.is-gap{border-style:dashed;border-color:color-mix(in srgb,var(--warn,#b45309) 48%,var(--line,#e8e4dc));background:color-mix(in srgb,var(--warn,#b45309) 4%,var(--surface,#fff))}
  .dsl-card.is-done{border-style:solid;border-color:color-mix(in srgb,var(--ok,#2f6b4f) 55%,var(--line,#e8e4dc));background:color-mix(in srgb,var(--ok,#2f6b4f) 6%,var(--surface,#fff))}
  .dsl-card.is-exp{border-inline-start:4px solid var(--fam-hum,#5b4b8a)}
  .dsl-card h4{margin:0;font-size:.94rem;line-height:1.5;color:var(--ink,#1c1915)}
  .dsl-card p{margin:0;font-size:.82rem;line-height:1.8;color:var(--ink-2,#5c574f)}
  .dsl-upbox{display:grid;gap:6px;padding-top:6px;border-top:1px dashed var(--line,#e8e4dc)}
  .dsl-upbox input[type=text],.dsl-upbox input[type=url],.dsl-form input,.dsl-form select,.dsl-form textarea{font:inherit;font-size:.84rem;padding:7px 11px;border-radius:9px;border:1px solid var(--line-strong,#d4cfc5);background:var(--paper,#f7f4ef);color:var(--ink,#1c1915);width:100%}
  .dsl-form{padding:14px 16px;border-radius:14px;border:1px solid var(--line,#e8e4dc);background:var(--surface,#fff);display:grid;gap:10px}
  .dsl-form h4{margin:0;font-size:.98rem;color:var(--ink,#1c1915)}
  .dsl-form .row2{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:8px}
  .dsl-form label{display:grid;gap:4px;font-size:.8rem;font-weight:700;color:var(--ink-2,#5c574f)}
  .dsl-note{padding:10px 13px;border-radius:10px;border:1px dashed color-mix(in srgb,var(--ok,#2f6b4f) 45%,var(--line,#e8e4dc));background:color-mix(in srgb,var(--ok,#2f6b4f) 6%,var(--paper,#f7f4ef));font-size:.8rem;line-height:1.8;color:var(--ink-2,#5c574f)}
  .dsl-subh{margin:6px 0 0;font-size:.96rem;color:var(--ink,#1c1915);display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
  .dsl-msg{font-size:.8rem;font-weight:700;color:var(--ok,#2f6b4f)}
  .dsl-mic{font:inherit;font-size:.8rem;font-weight:700;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--paper,#f7f4ef);color:var(--ink,#1c1915);cursor:pointer;display:inline-flex;align-items:center;gap:5px}
  .dsl-mic.on{background:#9F1239;border-color:#9F1239;color:#fff}
  .dsl-quick{width:100%;min-height:74px;font:inherit;font-size:.9rem;line-height:1.8;padding:10px 13px;border-radius:12px;border:1.5px solid var(--line-strong,#d4cfc5);background:var(--paper,#f7f4ef);color:var(--ink,#1c1915);resize:vertical}
  .dsl-quick:focus{outline:none;border-color:var(--primary,#0a6b60)}
  @media (max-width:900px){
    .dsl-lay{grid-template-columns:minmax(0,1fr)}
    .dsl-side{position:static;max-height:none}
    .dsl-row{flex-wrap:nowrap;overflow-x:auto;padding-bottom:12px;-webkit-overflow-scrolling:touch}
  }`;
  document.head.appendChild(css);

  let dataPromise = null;
  const loadAll = () => dataPromise || (dataPromise = Promise.all([
    fetch(ROOT + "data/library/shelf-data.json").then(r => r.json()),
    fetch(ROOT + "data/library/needs-and-talent.json").then(r => r.ok ? r.json() : { disciplines: {}, scope_groups: {}, disc_fa: {} }).catch(() => ({ disciplines: {}, scope_groups: {}, disc_fa: {} }))
  ]));

  function mount(host, shelfData, ntData) {
    const urlDisc = new URLSearchParams(location.search).get("disc");
    const initScope = (host.dataset.scope === "all" && urlDisc && ntData.disciplines[urlDisc]) ? urlDisc : (host.dataset.scope || "all");
    let scope = initScope;
    const baseTitle = host.dataset.title || "قفسهٔ کتابخانه و منابع";
    const allItems = shelfData.items || [];
    const totalCount = shelfData.total || allItems.length;
    const discMap = ntData.disciplines || {};
    const scopeGroups = ntData.scope_groups || {};
    const discFa = ntData.disc_fa || {};

    let tab = "shelf"; // shelf | needs | talent
    if (location.hash === "#needs") tab = "needs";
    if (location.hash === "#talent") tab = "talent";

    let q = "", tier = 0, limit = 36, sel = null;

    const getDiscIds = sc => discMap[sc] ? [sc] : (scopeGroups[sc] || Object.keys(discMap));
    const getScopedBooks = sc => sc === "all" ? allItems : allItems.filter(it => it.sp.includes(sc) || it.d === sc);
    const getMissing = sc => getDiscIds(sc).flatMap(did => (discMap[did]?.missing_sources || []).map(m => ({ ...m, disc: did, discName: discFa[did] || did })));
    const getRoles = sc => getDiscIds(sc).flatMap(did => (discMap[did]?.needed_roles || []).map(r => ({ ...r, disc: did, discName: discFa[did] || did })));
    const getExperts = sc => getDiscIds(sc).flatMap(did => (discMap[did]?.suggested_experts || []).map(e => ({ ...e, disc: did, discName: discFa[did] || did })));

    host.classList.add("dsl");

    function renderAll() {
      const uploads = jLoad(UP_KEY, []);
      const nominees = jLoad(NOM_KEY, []);
      const scopedBooks = getScopedBooks(scope);
      const missing = getMissing(scope);
      const roles = getRoles(scope);
      const experts = getExperts(scope);
      const discIds = getDiscIds(scope);
      const scopedUps = uploads.filter(u => scope === "all" || discIds.includes(u.disc) || u.scope === scope);
      const scopedNoms = nominees.filter(n => scope === "all" || discIds.includes(n.disc) || n.scope === scope);
      const title = scope !== initScope && discFa[scope] ? `قفسهٔ ${discFa[scope]}` : baseTitle;
      const allowDiscPick = host.dataset.scope === "all" || (scopeGroups[host.dataset.scope] && scopeGroups[host.dataset.scope].length > 1);

      host.innerHTML = `
        <div class="dsl-tabs" role="tablist">
          <button type="button" class="dsl-tab" data-t="shelf" role="tab" aria-selected="${tab === "shelf"}">📚 قفسهٔ کتابخانه <span class="dsl-b">${fa(scopedBooks.length + scopedUps.length)}</span></button>
          <button type="button" class="dsl-tab" data-t="needs" role="tab" aria-selected="${tab === "needs"}">📚 جاهای خالی و یادداشت منبع <span class="dsl-b">${fa(missing.length)}</span></button>
          <button type="button" class="dsl-tab" data-t="talent" role="tab" aria-selected="${tab === "talent"}">👥 متخصصان و منابع انسانی <span class="dsl-b">${fa(roles.length + experts.length + scopedNoms.length)}</span></button>
        </div>
        ${allowDiscPick ? `<div class="dsl-bar"><label style="font-size:.8rem;color:var(--ink-3);font-weight:700">فیلتر رشته:</label><select class="dsl-disc-sel" aria-label="فیلتر بر اساس رشتهٔ علمی"><option value="${esc(host.dataset.scope || "all")}"${scope === (host.dataset.scope || "all") ? " selected" : ""}>همهٔ رشته‌های این بخش</option>${Object.keys(discMap).map(did => `<option value="${did}"${scope === did ? " selected" : ""}>${esc(discFa[did] || did)}</option>`).join("")}</select>${scope !== (host.dataset.scope || "all") && discFa[scope] ? `<span class="dsl-tag ok">فیلتر فعال: ${esc(discFa[scope])}</span><button type="button" class="dsl-btn" style="min-height:30px;padding:2px 10px;font-size:.75rem" data-reset-disc="1">نمایش همهٔ رشته‌ها</button>` : ""}</div>` : ""}

        <!-- TAB 1: BOOKSHELF (existing + open-access + uploaded + dashed empty slots right on the wood shelf!) -->
        <div class="dsl-pane${tab === "shelf" ? " on" : ""}" data-p="shelf">
          <div class="dsl-bar">
            <input type="search" class="dsl-q" value="${esc(q)}" placeholder="جست‌وجو در ${fa(scopedBooks.length)} کتاب و سخنرانیِ این بخش…" aria-label="جست‌وجو در کتابخانه">
            <div class="dsl-chips">
              <button type="button" class="dsl-chip" data-tr="0" aria-pressed="${tier === 0}">همه (${fa(scopedBooks.length)})</button>
              ${[1, 2, 3, 4].map(t => {
                const c = scopedBooks.filter(x => x.tr === t).length;
                return c ? `<button type="button" class="dsl-chip" data-tr="${t}" aria-pressed="${tier === t}">ردهٔ ${fa(t)} (${fa(c)})</button>` : "";
              }).join("")}
            </div>
          </div>
          <div class="dsl-lay">
            <div class="dsl-case">
              <div class="dsl-case-h"><span>${esc(title)}</span><small class="dsl-cnt"></small></div>
              <div class="dsl-shelf"><div class="dsl-row"></div></div>
              <div class="dsl-foot">
                <a class="dsl-full" style="color:#f6efe4" href="${ROOT}atlas/library-plan.html">ورود به تالار کامل کتابخانه (${fa(totalCount)} اثر) ←</a>
              </div>
            </div>
            <aside class="dsl-side" aria-label="جزئیات کتاب یا جای خالی انتخاب‌شده"></aside>
          </div>
        </div>

        <!-- TAB 2: MISSING SOURCES (submitted anonymously to EU Command Room inbox + saved locally) -->
        <div class="dsl-pane${tab === "needs" ? " on" : ""}" data-p="needs">
          <div class="dsl-note"><b>چطور کار می‌کند؟</b> کتاب‌ها و سخنرانی‌هایی که پایین با کادر خط‌چین آمده‌اند هنوز در دانش‌سرا نیستند. اگر لینک یا نشانی یکی را می‌دانی، اینجا ثبت کن تا <b>بی‌نام به صندوق بررسی اتاق فرمان</b> (سرور اتحادیهٔ اروپا، بدون ایمیل یا حساب کاربری) فرستاده شود و یک نسخه هم در همین مرورگر بماند.</div>
          <div class="dsl-grid">
            ${missing.map(m => {
              const up = uploads.find(u => u.slotId === m.id);
              return `<div class="dsl-card ${up ? "is-done" : "is-gap"}">
                <div class="dsl-tags">
                  <span class="dsl-tag ${up ? "ok" : "gap"}">${up ? "✓ یادداشت شد (فقط در این مرورگر)" : `جای خالی · اولویت ${m.p}`}</span>
                  <span class="dsl-tag">${esc(m.kind)}</span>
                  <span class="dsl-tag">${esc(m.discName)}</span>
                </div>
                <h4>${esc(m.t)}</h4>
                <p><b>نویسنده / سخنران:</b> ${esc(m.a)}</p>
                <p>${esc(m.why)}</p>
                ${up ? `<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap"><span style="color:var(--ok);font-weight:700;font-size:.82rem">📝 یادداشت تو: ${esc(up.url || up.note || up.fileName || up.t)}${up.sizeKB ? ` (${fa(up.sizeKB)} کیلوبایت)` : ""}</span><button type="button" class="dsl-btn" style="min-height:30px;padding:2px 10px;font-size:.74rem" data-del-up="${esc(up.id)}">✕ حذف یادداشت</button></div>` : ""}
                <div class="dsl-upbox" data-slot="${esc(m.id)}" data-disc="${esc(m.disc)}" data-title="${esc(m.t)}" data-author="${esc(m.a)}">
                  <div style="display:flex;gap:6px">
                    <input type="text" placeholder="لینک، اسم یا هر توضیحی دربارهٔ این منبع…">
                    <button type="button" class="dsl-btn pri" data-save-link="1">یادداشت</button>
                  </div>
                </div>
              </div>`;
            }).join("")}
          </div>

          <div class="dsl-form">
            <h4>+ معرفی کتاب، سخنرانی یا لینک جدید</h4>
            <div class="dsl-note">پیشنهاد تو <b>بی‌نام به صندوق بررسی اتاق فرمان</b> (سرور اتحادیهٔ اروپا، بدون ذخیرهٔ ایمیل یا اطلاعات شخصی؛ هیچ کاربر دیگری آن را نمی‌بیند) ارسال می‌شود و یک نسخه هم در همین مرورگر می‌ماند. دکمهٔ «بگو» در بعضی مرورگرها، مثل کروم، صدایت را برای تبدیل به نوشته به سرور شرکت سازندهٔ مرورگر می‌فرستد.</div>
            <textarea class="dsl-quick dsl-nt" rows="2" placeholder="اسم کتاب، سخنرانی، لینک یوتیوب یا هرچی دوست داری ساده اینجا بنویس یا با میکروفون بگو…"></textarea>
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
              <button type="button" class="dsl-btn pri" data-add-custom="1">ارسال بی‌نام و یادداشت</button>
              <button type="button" class="dsl-mic" data-mic=".dsl-nt" ${("SpeechRecognition" in window || "webkitSpeechRecognition" in window) ? "" : "hidden"}>🎙️ بگو (صوتی)</button>
              ${uploads.length ? `<button type="button" class="dsl-btn" data-copy-ups="1">کپی فهرست (${fa(uploads.length)})</button><button type="button" class="dsl-btn" data-dl-ups="1">دانلود JSON</button>` : ""}
              <span class="dsl-msg dsl-up-msg"></span>
            </div>
          </div>
        </div>

        <!-- TAB 3: SPECIALISTS & HUMAN RESOURCES -->
        <div class="dsl-pane${tab === "talent" ? " on" : ""}" data-p="talent">
          <h4 class="dsl-subh"><span>۱ · صندلی‌های تخصصیِ مورد نیاز و رزومهٔ لازم (${fa(roles.length)} نقش)</span></h4>
          <div class="dsl-grid">
            ${roles.map(r => `<div class="dsl-card is-gap">
              <div class="dsl-tags"><span class="dsl-tag gap">صندلی خالی · اولویت ${r.p}</span><span class="dsl-tag">${esc(r.discName)}</span></div>
              <h4>${esc(r.role)}</h4>
              <p><b>رزومه و تجربهٔ لازم:</b> ${esc(r.cv)}</p>
              <p><b>کار مشخص در دانش‌سرا:</b> ${esc(r.deliv)}</p>
            </div>`).join("")}
          </div>

          <h4 class="dsl-subh"><span>۲ · متخصصان و پژوهشگرانِ پیشنهادیِ شناخته‌شده (${fa(experts.length)} پیشنهاد)</span></h4>
          <div class="dsl-grid">
            ${experts.map(e => `<div class="dsl-card is-exp">
              <div class="dsl-tags"><span class="dsl-tag">پیشنهاد پژوهشی · چهرهٔ عمومی</span><span class="dsl-tag">${esc(e.discName)}</span></div>
              <h4>${esc(e.name)}</h4>
              <p><b>جایگاه علمی:</b> ${esc(e.aff)}</p>
              <p><b>چرا برای این بخش کلیدی است:</b> ${esc(e.why)}</p>
            </div>`).join("")}
            ${scopedNoms.map(n => `<div class="dsl-card is-done">
              <div class="dsl-tags" style="justify-content:space-between"><span style="display:flex;gap:5px;flex-wrap:wrap"><span class="dsl-tag ok">✓ یادداشت تو (فقط در این مرورگر)</span><span class="dsl-tag">${esc(discFa[n.disc] || n.disc)}</span></span><button type="button" class="dsl-btn" style="min-height:28px;padding:1px 9px;font-size:.72rem" data-del-nom="${esc(n.id)}">✕ حذف</button></div>
              <h4>${esc(n.name)}</h4>
              <p><b>تخصص و رزومه:</b> ${esc(n.cv)}</p>
              ${n.works ? `<p><b>آثار / لینک‌ها:</b> ${esc(n.works)}</p>` : ""}
            </div>`).join("")}
          </div>

          <div class="dsl-form">
            <h4>+ معرفی متخصص جدید</h4>
            <div class="dsl-note"><b>نکتهٔ امنیتی:</b> نام واقعی یا اطلاعات تماس افرادِ داخل ایران را هرگز ننویسید؛ فقط چهره‌های عمومیِ شناخته‌شده، متخصصانِ خارج از ایران یا عنوانِ تخصصی را بنویسید. این پیشنهاد <b>بی‌نام به صندوق بررسی اتاق فرمان</b> (سرور اتحادیهٔ اروپا؛ فقط قابل خواندن برای مدیر پروژه) ارسال می‌شود و یک نسخه در همین مرورگر می‌ماند. دکمهٔ «بگو» در بعضی مرورگرها، مثل کروم، صدایت را برای تبدیل به نوشته به سرور شرکت سازندهٔ مرورگر می‌فرستد.</div>
            <textarea class="dsl-quick dsl-en" rows="2" placeholder="اسم، لینک پروفایل، کانال یوتیوب یا هرچی دربارهٔ این متخصص به ذهنت می‌رسد ساده همین‌جا بنویس یا با میکروفون بگو…"></textarea>
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
              <button type="button" class="dsl-btn pri" data-add-nom="1">ارسال بی‌نام و یادداشت</button>
              <button type="button" class="dsl-mic" data-mic=".dsl-en" ${("SpeechRecognition" in window || "webkitSpeechRecognition" in window) ? "" : "hidden"}>🎙️ بگو (صوتی)</button>
              ${nominees.length ? `<button type="button" class="dsl-btn" data-copy-noms="1">کپی فهرست (${fa(nominees.length)})</button><button type="button" class="dsl-btn" data-dl-noms="1">دانلود JSON</button>` : ""}
              <span class="dsl-msg dsl-nom-msg"></span>
            </div>
          </div>
        </div>`;

      // Wire Shelf Tab rendering
      const row = host.querySelector(".dsl-row");
      const side = host.querySelector(".dsl-side");
      const cntEl = host.querySelector(".dsl-cnt");
      const moreBtn = host.querySelector(".dsl-more");

      function drawSideItem(item) {
        if (!item) {
          side.innerHTML = `<h4>روی هر عطف کتاب یا جای خالی بزنید</h4><p style="margin:0;color:var(--ink-2)">نمرهٔ اعتبار، رده، برچسب رشته، کاربرد و احتیاط‌های هر کتاب یا توضیح جاهای خالی اینجا باز می‌شود.</p>`;
          return;
        }
        if (item._isGap) {
          side.innerHTML = `
            <div class="dsl-tags"><span class="dsl-tag gap">جای خالی · این منبع را نداریم (${esc(item.p)})</span><span class="dsl-tag">${esc(item.discName)}</span></div>
            <h4>${esc(item.t)}</h4>
            <div style="font-size:.8rem;color:var(--ink-3)">${esc(item.a)} · ${esc(item.kind)}</div>
            <p style="margin:0"><b>چرا لازم است:</b> ${esc(item.why)}</p>
            <div class="dsl-upbox" data-slot="${esc(item.id)}" data-disc="${esc(item.disc)}" data-title="${esc(item.t)}" data-author="${esc(item.a)}">
              <div style="display:flex;gap:6px">
                <input type="text" placeholder="لینک، اسم یا هر یادداشتی…">
                <button type="button" class="dsl-btn pri" data-save-link="1">یادداشت</button>
              </div>
            </div>`;
          return;
        }
        if (item._isUp) {
          side.innerHTML = `
            <div class="dsl-tags"><span class="dsl-tag ok">✓ یادداشت تو (فقط در این مرورگر)</span><span class="dsl-tag">${esc(discFa[item.disc] || item.disc)}</span></div>
            <h4>${esc(item.t)}</h4>
            ${item.a ? `<div style="font-size:.8rem;color:var(--ink-3)">${esc(item.a)}</div>` : ""}
            ${item.fileName ? `<p style="margin:0"><b>نام فایلی که قبلاً انتخاب کردی (خود فایل ذخیره نشده):</b> ${esc(item.fileName)} (${fa(item.sizeKB || 0)} کیلوبایت)</p>` : ""}
            ${item.url ? `<p style="margin:0"><b>لینک:</b> <a href="${esc(item.url)}" target="_blank" rel="noopener">${esc(item.url)}</a></p>` : ""}
            <p style="margin:0;font-size:.8rem;color:var(--ink-3)">این یادداشت به جایی فرستاده نشده است. از تب «جاهای خالی و یادداشت منبع» می‌توانی فهرستت را کپی کنی.</p>
            <div><button type="button" class="dsl-btn" style="min-height:32px;padding:3px 12px;font-size:.76rem" data-del-up="${esc(item.id)}">✕ حذف این یادداشت</button></div>`;
          return;
        }
        const c = TIER_C[item.tr] || "#0A6B60";
        side.innerHTML = `
          <h4>${esc(item.t)}</h4>
          <div style="font-size:.8rem;color:var(--ink-3)">${item.a ? esc(item.a) : "نویسنده در صف تکمیل"} · ${esc(item.h)}</div>
          <div class="dsl-tags">
            <span class="dsl-tag tier" style="--c:${c}">${TIER_N[item.tr]} · امتیاز ${fa(item.sc)} از ۱۰۰</span>
            <span class="dsl-tag">${KIND[item.k] || "کتاب"}</span>
            ${(item.tg || []).slice(0, 3).map(tg => `<span class="dsl-tag">${esc(tg)}</span>`).join("")}
          </div>
          ${item.lb ? `<p style="margin:0"><b>سنجش:</b> ${esc(item.lb)}</p>` : ""}
          <p style="margin:0"><b>بهترین کاربرد:</b> ${esc(item.bs || DEF_BEST[item.tr] || "")}</p>
          ${item.ca && item.ca.length ? `<p style="margin:0;font-size:.79rem;color:var(--ink-3)"><b>احتیاط:</b> ${esc(item.ca[0])}</p>` : `<p style="margin:0;font-size:.79rem;color:var(--ink-3)"><b>یادداشت:</b> رده‌بندی اعتبار بر پایهٔ فراداده و نویسنده ثبت شده و در صف مطالعهٔ عمیق است.</p>`}
          ${item.vs && item.vs.length ? `<div><b style="font-size:.8rem">${item.ep ? fa(item.ep) + " جلسه سخنرانی (نمونه):" : "جلدها / جلسه‌ها:"}</b><ol class="dsl-vols">${item.vs.map(v => `<li>${esc(v)}</li>`).join("")}</ol></div>` : ""}
          ${item.en && item.en.length ? `<div class="dsl-tags">${item.en.map(e => `<a class="dsl-tag" style="text-decoration:none;color:var(--primary)" href="${ROOT}${esc(e[1])}">${esc(e[0])} ←</a>`).join("")}</div>` : ""}
          <div><a class="dsl-full" href="${ROOT}atlas/library-plan.html#b-${esc(item.id)}">مشاهده در تالار کامل کتابخانه ←</a></div>`;
      }

      function drawShelf() {
        const ql = q.trim().toLowerCase();
        const filt = scopedBooks.filter(it => (!tier || it.tr === tier) && (!ql || (it.t + " " + it.a + " " + (it.tg || []).join(" ")).toLowerCase().includes(ql)));
        const shown = filt.slice(0, limit);
        const upSpines = !ql && !tier ? scopedUps.map(u => ({ ...u, _isUp: true })) : [];
        const gapSpines = !ql && !tier ? missing.filter(m => !uploads.some(u => u.slotId === m.id)).slice(0, 6).map(m => ({ ...m, _isGap: true })) : [];
        const combined = [...gapSpines, ...upSpines, ...shown];

        cntEl.textContent = `${fa(shown.length)} از ${fa(filt.length)} اثر موجود` + (gapSpines.length ? ` · ${fa(gapSpines.length)} جای خالی` : "");
        if (!combined.length) {
          row.innerHTML = `<span style="color:var(--ink-3);font-size:.84rem;padding:24px 8px">کتابی با این فیلتر پیدا نشد.</span>`;
          drawSideItem(null); return;
        }
        if (!combined.some(x => x.id === sel)) sel = (shown[0] || combined[0]).id;
        row.innerHTML = combined.map(it => {
          if (it._isGap) {
            return `<button type="button" class="dsl-sp k-gap${it.id === sel ? " on" : ""}" data-id="${esc(it.id)}" style="height:124px" title="جای خالی: ${esc(it.t)}">+ ${esc(it.t.slice(0, 20))}</button>`;
          }
          if (it._isUp) {
            return `<button type="button" class="dsl-sp k-up${it.id === sel ? " on" : ""}" data-id="${esc(it.id)}" style="height:126px" title="یادداشت تو: ${esc(it.t)}">✓ ${esc(it.t.slice(0, 20))}</button>`;
          }
          const h = it.k === "set" ? 132 : it.k === "paper" ? 108 : it.tr === 1 ? 138 : it.tr === 2 ? 126 : 114;
          const c = TIER_C[it.tr] || "#0A6B60";
          return `<button type="button" class="dsl-sp k-${esc(it.k)}${it.id === sel ? " on" : ""}" data-id="${esc(it.id)}" style="--c:${c};height:${h}px" title="${esc(it.t)} (${TIER_N[it.tr]} · ${fa(it.sc)}/۱۰۰)">${esc(it.t.slice(0, 24))}</button>`;
        }).join("");
        drawSideItem(combined.find(x => x.id === sel) || combined[0]);
      }

      drawShelf();
    }

    async function recordUpload(entry) {
      const ups = jLoad(UP_KEY, []).filter(u => !entry.slotId || u.slotId !== entry.slotId);
      const item = { id: "up-" + Date.now(), date: new Date().toISOString().slice(0, 10), scope, ...entry };
      ups.unshift(item);
      jSave(UP_KEY, ups);
      renderAll();
      const setMsg = txt => { const m = host.querySelector(".dsl-up-msg"); if (m) m.textContent = txt; };
      setMsg("⏳ در حال ارسال بی‌نام به اتاق فرمان…");
      const api = await ensureIntake();
      const res = api ? await api.send("resource", {
        slotId: item.slotId || "",
        disc: item.disc || scope,
        title: item.t || "",
        author: item.a || "",
        url: item.url || "",
        note: item.note || ""
      }) : { ok: false };
      setMsg(res.ok
        ? "✓ بی‌نام به صندوق اتاق فرمان ارسال شد و یک نسخه در همین مرورگر ماند."
        : "✓ در همین مرورگر یادداشت شد (اتصال به سرور ممکن نبود؛ می‌توانی فهرست را کپی/دانلود کنی).");
    }

    host.addEventListener("input", ev => {
      const qi = ev.target.closest(".dsl-q");
      if (!qi) return;
      q = qi.value; limit = 36;
      const curRow = host.querySelector(".dsl-row");
      if (curRow) renderAll();
      const nq = host.querySelector(".dsl-q");
      if (nq) { nq.focus(); nq.setSelectionRange(nq.value.length, nq.value.length); }
    });

    host.addEventListener("change", ev => {
      const dsel = ev.target.closest(".dsl-disc-sel");
      if (dsel) { scope = dsel.value; limit = 36; sel = null; renderAll(); return; }
    });

    host.addEventListener("click", async ev => {
      const tb = ev.target.closest(".dsl-tab[data-t]");
      if (tb) { tab = tb.dataset.t; renderAll(); return; }
      if (ev.target.closest("[data-reset-disc]")) { scope = host.dataset.scope || "all"; limit = 36; sel = null; renderAll(); return; }
      const ch = ev.target.closest(".dsl-chip[data-tr]");
      if (ch) { tier = Number(ch.dataset.tr); limit = 36; renderAll(); return; }
      const sp = ev.target.closest(".dsl-sp");
      if (sp) { sel = sp.dataset.id; renderAll(); return; }
      if (ev.target.closest(".dsl-more")) { limit += 36; renderAll(); return; }

      const micBtn = ev.target.closest(".dsl-mic[data-mic]");
      if (micBtn) {
        const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SR) return;
        const target = host.querySelector(micBtn.dataset.mic);
        if (!target) return;
        if (micBtn._rec) { micBtn._rec.stop(); return; }
        const rec = new SR();
        rec.lang = "fa-IR"; rec.interimResults = false; rec.continuous = false;
        micBtn._rec = rec; micBtn.classList.add("on"); micBtn.textContent = "⏹ گوش می‌دهم…";
        rec.onresult = e => {
          const spoken = Array.from(e.results).map(r => r[0].transcript).join(" ").trim();
          if (spoken) target.value = (target.value ? target.value + " " : "") + spoken;
        };
        const stopUi = () => { micBtn._rec = null; micBtn.classList.remove("on"); micBtn.textContent = "🎙️ بگو (صوتی)"; };
        rec.onend = stopUi; rec.onerror = stopUi;
        try { rec.start(); } catch (_) { stopUi(); }
        return;
      }

      const slBtn = ev.target.closest("[data-save-link]");
      if (slBtn) {
        const box = slBtn.closest(".dsl-upbox");
        const val = (box.querySelector('input[type="text"], input[type="url"]')?.value || "").trim();
        if (!val) return;
        const urlM = val.match(/https?:\/\/\S+/i);
        recordUpload({
          slotId: box.dataset.slot || "",
          disc: box.dataset.disc || getDiscIds(scope)[0] || "soc",
          t: box.dataset.title || val.slice(0, 90),
          a: box.dataset.author || "",
          url: urlM ? urlM[0] : "",
          note: val
        });
        return;
      }
      if (ev.target.closest("[data-add-custom]")) {
        const raw = (host.querySelector(".dsl-nt")?.value || "").trim();
        if (!raw) { const m = host.querySelector(".dsl-up-msg"); if (m) m.textContent = "یک خط بنویس یا لینک بگذار."; return; }
        const urlM = raw.match(/https?:\/\/\S+/i);
        const firstLine = raw.split(/\n/)[0].replace(/https?:\/\/\S+/gi, "").trim();
        recordUpload({
          slotId: "", disc: getDiscIds(scope)[0] || "soc",
          t: (firstLine || (urlM ? urlM[0] : "") || "منبع پیشنهادی").slice(0, 120),
          a: "", url: urlM ? urlM[0] : "", note: raw
        });
        return;
      }
      if (ev.target.closest("[data-copy-ups]")) {
        const ups = jLoad(UP_KEY, []);
        const txt = "=== یادداشت منابع پیشنهادی برای دانش‌سرا ===\n" + (ups.length ? ups.map((u, i) => `${i + 1}. [${u.disc}] ${u.note || u.t}${u.fileName ? " | فایل: " + u.fileName : ""}${u.url && !(u.note || "").includes(u.url) ? " | لینک: " + u.url : ""}`).join("\n") : "هنوز موردی ثبت نشده.");
        let copied = true;
        try { await navigator.clipboard.writeText(txt); } catch (_) { copied = false; }
        const m = host.querySelector(".dsl-up-msg"); if (m) m.textContent = copied ? "✓ فهرست کپی شد. به جایی فرستاده نشد." : "کپی خودکار ممکن نبود. فهرست هنوز در همین مرورگر هست.";
        return;
      }
      if (ev.target.closest("[data-dl-ups]")) {
        dlJson("daneshsara-uploads.json", jLoad(UP_KEY, []));
        return;
      }
      if (ev.target.closest("[data-add-nom]")) {
        const raw = (host.querySelector(".dsl-en")?.value || "").trim();
        if (!raw) { const m = host.querySelector(".dsl-nom-msg"); if (m) m.textContent = "اسم، لینک یا هر توضیحی دربارهٔ متخصص بنویس یا بگو."; return; }
        const urlM = raw.match(/https?:\/\/\S+/i);
        const cleanFirst = raw.split(/\n/)[0].replace(/https?:\/\/\S+/gi, "").trim();
        const name = (cleanFirst || (urlM ? "پیشنهاد از روی لینک" : raw)).slice(0, 75);
        const noms = jLoad(NOM_KEY, []);
        const item = { id: "nom-" + Date.now(), date: new Date().toISOString().slice(0, 10), scope, name, disc: getDiscIds(scope)[0] || "soc", cv: raw, works: urlM ? urlM[0] : "" };
        noms.unshift(item);
        jSave(NOM_KEY, noms);
        renderAll();
        const setNm = txt => { const m = host.querySelector(".dsl-nom-msg"); if (m) m.textContent = txt; };
        setNm("⏳ در حال ارسال بی‌نام به اتاق فرمان…");
        const api = await ensureIntake();
        const res = api ? await api.send("expert", {
          disc: item.disc,
          name: item.name,
          cv: item.cv,
          works: item.works
        }) : { ok: false };
        setNm(res.ok
          ? "✓ بی‌نام به صندوق اتاق فرمان ارسال شد و یک نسخه در همین مرورگر ماند."
          : "✓ در همین مرورگر یادداشت شد (اتصال به سرور ممکن نبود؛ می‌توانی فهرست را کپی/دانلود کنی).");
        return;
      }
      if (ev.target.closest("[data-copy-noms]")) {
        const noms = jLoad(NOM_KEY, []);
        const txt = "=== یادداشت متخصصان پیشنهادی برای دانش‌سرا ===\n" + (noms.length ? noms.map((n, i) => `${i + 1}. [${n.disc}] ${n.name}\n   رزومه/نقش: ${n.cv}${n.works ? "\n   آثار/لینک: " + n.works : ""}`).join("\n") : "هنوز متخصصی معرفی نشده.");
        let copied = true;
        try { await navigator.clipboard.writeText(txt); } catch (_) { copied = false; }
        const m = host.querySelector(".dsl-nom-msg"); if (m) m.textContent = copied ? "✓ فهرست متخصصان کپی شد. به جایی فرستاده نشد." : "کپی خودکار ممکن نبود. فهرست هنوز در همین مرورگر هست.";
        return;
      }
      const du = ev.target.closest("[data-del-up]");
      if (du) {
        const id = du.dataset.delUp;
        jSave(UP_KEY, jLoad(UP_KEY, []).filter(u => u.id !== id));
        sel = null; renderAll();
        return;
      }
      const dn = ev.target.closest("[data-del-nom]");
      if (dn) {
        const id = dn.dataset.delNom;
        jSave(NOM_KEY, jLoad(NOM_KEY, []).filter(n => n.id !== id));
        renderAll();
        return;
      }
      if (ev.target.closest("[data-dl-noms]")) {
        dlJson("daneshsara-experts.json", jLoad(NOM_KEY, []));
      }
    });

    renderAll();
  }

  /* بارگذاری تنبل (Lazy Load) برای صرفه‌جویی در اینترنت کند موبایل:
     shelf-data.json فقط وقتی کاربر به نزدیک قفسه می‌رسد یا مستقیم به #needs / #talent آمده بارگیری می‌شود. */
  const bootHost = h => {
    if (h.dataset.dslBooted) return;
    h.dataset.dslBooted = "1";
    h.innerHTML = `<div class="dsl-note">📚 در حال بارگذاری قفسهٔ کتابخانه، جاهای خالی و متخصصان…</div>`;
    loadAll().then(([shelfData, ntData]) => {
      mount(h, shelfData, ntData);
    }).catch(() => {
      h.innerHTML = `<p style="color:var(--ink-3)">بارگذاری قفسهٔ کتابخانه ناموفق بود. <a href="${ROOT}atlas/library-plan.html">باز کردن مستقیم کتابخانه ←</a></p>`;
    });
  };

  const immediate = location.hash === "#needs" || location.hash === "#talent" || location.hash === "#d-library" || new URLSearchParams(location.search).has("disc") || typeof IntersectionObserver === "undefined";
  if (immediate) {
    hosts.forEach(bootHost);
  } else {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          io.unobserve(e.target);
          bootHost(e.target);
        }
      });
    }, { rootMargin: "380px 0px" });
    hosts.forEach(h => {
      h.innerHTML = `<div class="dsl-note" style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap"><span>📚 قفسهٔ کتابخانه، جاهای خالی و متخصصان این بخش (با اسکرول خودکار بار می‌شود)</span><button type="button" class="dsl-btn" data-dsl-now="1">باز کردن همین الان</button></div>`;
      h.addEventListener("click", ev => { if (ev.target.closest("[data-dsl-now]")) { io.unobserve(h); bootHost(h); } }, { once: false });
      io.observe(h);
    });
  }
})();
