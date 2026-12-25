/* دانش‌سرا — موتورِ مشترکِ روایتِ تعاملی، نمودارهای داستانی و پایانِ روایت (گره‌های موجود + دعوت به همکاری).
   از core/nav.js روی همهٔ صفحه‌های داخلی بار می‌شود. کاملاً آفلاین، بدون ردیابی، سازگار با حالت شب/روز و موبایل. */
(() => {
  "use strict";
  if (window.__DS_STORY_KIT) return;
  window.__DS_STORY_KIT = 1;

  const SELF = document.currentScript || document.querySelector('script[src*="story-kit.js"]');
  const ROOT = ((SELF && SELF.src) || "").replace(/core\/story-kit\.js.*$/, "");
  if (!ROOT) return;
  const PATH = (() => {
    try { return decodeURIComponent(location.pathname.slice(new URL(ROOT).pathname.length)) || "index.html"; }
    catch (_) { return ""; }
  })();
  const IS_HOME = !PATH || PATH === "index.html";

  const fa = n => Number(n).toLocaleString("fa-IR");
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  /* ── ۱. سبکِ یکپارچهٔ روایتِ تعاملی (نوار فصل‌ها، صحنهٔ داستان، آزمایشگاه وسط روایت، نمودارها، پایان روایت) ── */
  const css = document.createElement("style");
  css.id = "ds-story-kit-css";
  css.textContent = `
  /* نوارِ فصل‌های داستان */
  .ds-rail{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:8px 12px;border-radius:14px;border:1px solid var(--line,#e5e1d8);background:color-mix(in srgb,var(--surface,#fff) 94%,var(--paper,#f7f4ef));margin:0 0 22px;position:sticky;top:52px;z-index:35;backdrop-filter:blur(8px)}
  .ds-rail a{font:600 .79rem/1.4 inherit;min-height:34px;padding:4px 11px;border-radius:999px;border:1px solid transparent;background:transparent;color:var(--ink-2,#5c574f);text-decoration:none;display:inline-flex;align-items:center;gap:5px;white-space:nowrap;flex:none;transition:background .15s,color .15s,border-color .15s}
  .ds-rail a i{font-style:normal;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:.71rem;font-weight:800;background:var(--surface-subtle,#f1ede6);color:var(--ink-2,#5c574f);flex:none}
  .ds-rail a:hover{color:var(--primary,#0a6b60);background:color-mix(in srgb,var(--primary,#0a6b60) 8%,var(--surface,#fff));text-decoration:none}
  .ds-rail a.on,.ds-rail a.on:hover,.ds-rail a.on:focus-visible{background:#0A6B60!important;color:#fff!important;border-color:#0A6B60!important;text-decoration:none}
  .ds-rail a.on i{background:rgba(255,255,255,.24)!important;color:#fff!important}
  html[data-theme="dark"] .ds-rail a.on,html[data-theme="dark"] .ds-rail a.on:hover{background:#4FB3A6!important;color:#141210!important;border-color:#4FB3A6!important}
  html[data-theme="dark"] .ds-rail a.on i{background:rgba(20,18,16,.22)!important;color:#141210!important}
  @media (max-width:760px){
    .ds-rail{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:6px 8px;top:48px}
    .ds-rail::-webkit-scrollbar{display:none}
  }

  /* فصلِ داستانی */
  .ds-act{margin:0 0 28px;padding:22px 24px;border-radius:18px;border:1px solid var(--line,#e5e1d8);border-top:4px solid var(--ac,var(--primary,#0a6b60));background:var(--surface,#fff);scroll-margin-top:110px;display:grid;gap:14px}
  .ds-act-head{display:grid;gap:6px}
  .ds-act-kicker{display:inline-flex;align-items:center;gap:7px;font-size:.76rem;font-weight:700;color:var(--ac,var(--primary,#0a6b60));width:fit-content;padding:2px 11px;border-radius:999px;background:color-mix(in srgb,var(--ac,var(--primary,#0a6b60)) 11%,var(--paper,#f7f4ef))}
  .ds-act h2{margin:0;font-size:clamp(1.22rem,2.6vw,1.52rem);line-height:1.45;color:var(--ink,#1c1915)}
  .ds-act-lead{margin:0;color:var(--ink-2,#5c574f);font-size:.98rem;line-height:1.95;max-width:68ch}
  @media (max-width:720px){.ds-act{padding:16px 14px;border-radius:14px}}

  /* صحنهٔ انسانی / داستان کوتاه */
  .ds-scene{padding:14px 16px;border-radius:13px;border:1px solid color-mix(in srgb,#B4532A 28%,var(--line,#e5e1d8));border-inline-start:4px solid #B4532A;background:color-mix(in srgb,#B4532A 6%,var(--paper,#f7f4ef));display:grid;gap:6px;line-height:1.95;font-size:.93rem;color:var(--ink-2,#5c574f)}
  .ds-scene .ds-sc-tag{font-size:.77rem;font-weight:800;color:#9A3F1A}
  :root[data-theme=dark] .ds-scene .ds-sc-tag{color:#F0A684}
  @media (prefers-color-scheme:dark){:root:not([data-theme=light]) .ds-scene .ds-sc-tag{color:#F0A684}}

  /* آزمایشگاهِ زنده وسطِ روایت */
  .ds-lab{padding:16px 18px;border-radius:15px;border:1.5px solid color-mix(in srgb,var(--ac,var(--primary,#0a6b60)) 36%,var(--line,#e5e1d8));background:color-mix(in srgb,var(--ac,var(--primary,#0a6b60)) 5%,var(--paper,#f7f4ef));display:grid;gap:12px}
  .ds-lab-h{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
  .ds-lab-h h3{margin:0;font-size:1.02rem;color:var(--ink,#1c1915);display:flex;align-items:center;gap:7px}
  .ds-lab-badge{font-size:.72rem;font-weight:700;padding:2px 10px;border-radius:999px;background:var(--surface,#fff);border:1px solid var(--line-strong,#d4cfc5);color:var(--ac,var(--primary,#0a6b60))}
  .ds-lab-sub{margin:0;font-size:.86rem;color:var(--ink-2,#5c574f);line-height:1.8}
  .ds-lab-btns{display:flex;flex-wrap:wrap;gap:7px}
  .ds-lab-btn{font:inherit;font-size:.82rem;font-weight:600;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--surface,#fff);color:var(--ink,#1c1915);cursor:pointer;transition:all .14s}
  .ds-lab-btn:hover{border-color:var(--ac,var(--primary,#0a6b60));color:var(--ac,var(--primary,#0a6b60))}
  .ds-lab-btn[aria-pressed=true],.ds-lab-btn.on{background:var(--ac,var(--primary,#0a6b60));border-color:var(--ac,var(--primary,#0a6b60));color:#fff}
  .ds-lab-out{padding:12px 14px;border-radius:12px;border:1px solid var(--line,#e5e1d8);background:var(--surface,#fff);display:grid;gap:8px;font-size:.88rem;line-height:1.85;color:var(--ink-2,#5c574f)}
  .ds-lab-out b{color:var(--ink,#1c1915)}

  /* نمودارهای میله‌ای و نقطه‌ای به سبکِ The Pudding */
  .ds-viz{display:grid;gap:10px;padding:14px 16px;border-radius:14px;border:1px solid var(--line,#e5e1d8);background:var(--surface,#fff)}
  .ds-viz h4{margin:0;font-size:.94rem;color:var(--ink,#1c1915)}
  .ds-bars{display:grid;gap:8px}
  .ds-brow{display:grid;grid-template-columns:minmax(100px,170px) minmax(0,1fr) auto;gap:8px;align-items:center;font-size:.82rem}
  .ds-btrack{height:12px;border-radius:999px;background:var(--surface-subtle,#eeeae2);overflow:hidden}
  .ds-bfill{display:block;height:100%;border-radius:999px;background:var(--bc,var(--primary,#0a6b60));transition:width .35s ease}
  .ds-bval{font-weight:700;font-variant-numeric:tabular-nums;color:var(--ink,#1c1915);white-space:nowrap}
  @media (max-width:560px){.ds-brow{grid-template-columns:minmax(0,1fr) auto}.ds-brow .ds-btrack{grid-column:1 / -1}}
  .ds-dots{display:grid;grid-template-columns:repeat(20,1fr);gap:3px;max-width:320px}
  .ds-dots i{aspect-ratio:1;border-radius:50%;background:var(--surface-subtle,#e5e1d8);display:block}
  .ds-dots i.on{background:var(--dc,var(--primary,#0a6b60))}
  .ds-dots i.hi{background:#B45309}
  .ds-dots i.err{background:#9F1239}

  /* پایانِ یکپارچهٔ روایت: گره‌های موجود در ایران + جاهای خالی + دعوت به همکاری */
  .ds-finale{margin:34px 0 18px;padding:22px 22px 20px;border-radius:18px;border:1.5px solid color-mix(in srgb,var(--primary,#0a6b60) 35%,var(--line,#e5e1d8));border-top:5px solid var(--primary,#0a6b60);background:linear-gradient(180deg,color-mix(in srgb,var(--primary,#0a6b60) 6%,var(--surface,#fff)),var(--surface,#fff));display:grid;gap:14px}
  .ds-finale-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
  .ds-finale-kick{font-size:.76rem;font-weight:800;padding:3px 11px;border-radius:999px;background:color-mix(in srgb,var(--primary,#0a6b60) 13%,var(--paper,#f7f4ef));color:var(--primary,#0a6b60)}
  .ds-finale h2{margin:0;font-size:clamp(1.15rem,2.4vw,1.42rem);line-height:1.45;color:var(--ink,#1c1915)}
  .ds-finale-lead{margin:0;font-size:.91rem;line-height:1.9;color:var(--ink-2,#5c574f);max-width:68ch}
  .ds-finale-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}
  .ds-fcard{padding:13px 15px;border-radius:13px;border:1px solid var(--line,#e5e1d8);background:var(--paper,#f7f4ef);display:grid;gap:6px;align-content:start}
  .ds-fcard.is-gap{border-style:dashed;border-color:color-mix(in srgb,var(--warn,#b45309) 48%,var(--line,#e5e1d8))}
  .ds-fcard h3{margin:0;font-size:.92rem;color:var(--ink,#1c1915)}
  .ds-fcard ul{margin:0;padding-inline-start:1.1em;font-size:.82rem;line-height:1.8;color:var(--ink-2,#5c574f);display:grid;gap:4px}
  .ds-fcard p{margin:0;font-size:.82rem;line-height:1.8;color:var(--ink-2,#5c574f)}
  .ds-finale-cta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding-top:4px}
  .ds-fbtn{display:inline-flex;align-items:center;gap:6px;min-height:38px;padding:6px 15px;border-radius:999px;border:1px solid var(--line-strong,#d4cfc5);background:var(--surface,#fff);color:var(--ink,#1c1915);text-decoration:none;font-size:.83rem;font-weight:700}
  .ds-fbtn.pri{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:#fff}
  .ds-fbtn:hover{border-color:var(--primary,#0a6b60);color:var(--primary,#0a6b60);text-decoration:none}
  .ds-fbtn.pri:hover{opacity:.92;color:#fff}
  .ds-finale-safe{font-size:.76rem;color:var(--ink-3,#6b655b);margin:0}
  @media (max-width:720px){.ds-finale{padding:16px 14px}}
  @media print{.ds-rail,.ds-finale{display:none!important}}
  `;
  document.head.appendChild(css);

  /* ── ۲. ScrollSpy خودکار برای هر نوار فصل (.ds-rail و .ch-rail) ── */
  function initRails() {
    const rails = [...document.querySelectorAll(".ds-rail, .ch-rail")];
    rails.forEach(rail => {
      const links = [...rail.querySelectorAll('a[href^="#"]')];
      const targets = links.map(a => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
      if (!targets.length || typeof IntersectionObserver === "undefined") return;
      const setOn = id => {
        links.forEach(a => a.classList.toggle("on", a.getAttribute("href") === "#" + id));
      };
      setOn(targets[0].id);
      const io = new IntersectionObserver(entries => {
        const vis = entries.filter(e => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (vis.length) setOn(vis[0].target.id);
      }, { rootMargin: "-18% 0px -65% 0px", threshold: 0.01 });
      targets.forEach(t => io.observe(t));
    });
  }

  /* ── ۳. تشخیص رشتهٔ علمیِ صفحه و گره‌های ایرانِ متناظر ── */
  const DISC_PROBLEMS = {
    psy: ["فرسودگی روانی، اضطراب مزمن و آسیب‌های کودکی بدون دسترسی عادلانه به درمان رایگان", "خشونت خانگی و کنترل‌گریِ پنهان بدون آمار رسمی و پروتکل‌های حمایتی روشن", "نبود داده‌های بومیِ مستقل برای سلامت روان در استان‌های ایران"],
    soc: ["سقوط سرمایهٔ اجتماعی و بی‌اعتمادیِ متقابل میان مردم و نهادها", "تلهٔ سکوت و ترجیح‌دروغ‌سازی که اکثریتِ خواهان تغییر را پراکنده نگه می‌دارد", "نابرابری شدید فرصتی و مهاجرت گستردهٔ نسل جوان"],
    phil: ["استفادهٔ ابزاری از اخلاق، دین و «مصلحت» برای بستن دهان نقد", "نبود قرارداد اجتماعیِ شفاف که مرز آزادی فردی و وظیفهٔ دولت را روشن کند", "غلبهٔ دوگانه‌سازی و دشمن‌تراشی به جای گفت‌وگوی عقلانی"],
    tarikh: ["تکرار چرخهٔ استبداد و مصادرهٔ خیزش‌ها در صد سال گذشته بدون نهادسازی پایدار", "تحریف و سانسور حافظهٔ تاریخی از مشروطه تا آبان ۹۸ و جنگ‌ها", "نبود تاریخ شفاهی و آرشیو مستندِ دسترسی‌پذیر برای نسل جدید"],
    tabar: ["افسانه‌های نژادی و قوم‌گراییِ بی‌بنیاد که همبستگی ملی را زخمی می‌کنند", "آسیب‌های ژنتیکی ناشی از ازدواج‌های خویشاوندی بدون مشاورهٔ ژنتیکِ همگانی", "کمبود داده‌های بازِ ژنتیک جمعیت و تاریخِ کوچ‌های فلات ایران"],
    zaban: ["سانسور، خبررسانیِ انحصاری و دست‌کاری واژه‌ها برای وارونه‌کردن واقعیت", "فقدان سواد رسانه‌ای و ابزارهای راستی‌آزمایی سریع در بحران‌ها", "تضعیف زبان‌های مادری و فرهنگِ گفت‌وگوی بی‌توهین"],
    myth: ["تلهٔ منجی‌گرایی و انتظار قهرمانِ فردی به‌جای کنشِ جمعیِ افقی", "بازتولید ترس‌های کهن و دوگانهٔ «خودی / دشمن مطلق» در سیاست ایران", "خوانشِ سطحی از شاهنامه و اسطوره‌ها به جای تحلیل ساختاریِ آن‌ها"],
    law: ["قانون‌گذاریِ پُر از واژه‌های کش‌دار، نبود استقلال قوهٔ قضاییه و دادرسی ناعادلانه", "تبعیض‌های قانونی علیه زنان و اقلیت‌ها و نبود نقشهٔ عدالت انتقالی", "کمبود متن‌های حقوق اساسی تطبیقی به زبان ساده برای مشارکت همهٔ شهروندان"],
    econ: ["تورم مزمن، فرسایش دستمزد، بحران مسکن و وابستگی بودجه به رانت نفتی", "نبود شفافیت مالی در نهادهای شبه‌دولتی و فساد ساختاری", "نیاز فوری به نقشهٔ تثبیت اقتصادیِ روزِ بعد بدون شوکِ فقرزا"],
    env: ["بحران شدید آب، فرونشست دشت‌ها، آلودگی هوا و ناترازی برق و گاز", "قربانی‌شدن حقِ نسل‌های آینده برای پروژه‌های کوتاه‌مدت و بی‌ارزیابی", "نیاز به نقشهٔ احیای آب و انرژی با داده‌های شفاف و علمی"],
    iran: ["نبود آمارهای مستقل و معتبر در بسیاری از حوزه‌های حیاتی (از آسیب اجتماعی تا اقتصاد)", "دوگانه‌سازیِ رسانه‌ای بین «سیاه‌نماییِ بی‌عدد» و «انکارِ واقعیت»", "۸ رشتهٔ علمیِ حیاتی (حقوق، اقتصاد، محیط‌زیست، فناوری…) هنوز جای خالیِ داده دارند"],
    sakht: ["خطر خلأ قدرت، فروپاشی زیرساخت (آب، برق، دارو) یا بازگشت اقتدارگرایی در روزِ گذار", "کمبود صندلی‌های تخصصیِ آماده برای ۹۰ روزِ اول و تدوین قانون اساسی به زبان ساده", "نیاز به هم‌افزایی متخصصانِ داخل و بیرون ایران حول یک نقشهٔ شفاف و بی‌فردمحوری"],
    simorgh: ["تلهٔ سکوت و پراکندگی اکثریت جامعه در برابر شبکهٔ متمرکزِ قدرت", "نیاز به گذار از کنشِ هیجانی به هسته‌های کوچک، امن و افقیِ همیاری", "تبدیل شناخت تاریخیِ میز مافیا به تصمیم‌های عملی برای جلوگیری از «بهار دروغین»"]
  };

  function detectDisc() {
    const attr = document.body.dataset.dsDisc || (document.querySelector("[data-ds-disc]") && document.querySelector("[data-ds-disc]").dataset.dsDisc);
    if (attr) return attr;
    if (/^iran\/economy-banks/.test(PATH)) return "econ";
    if (/^iran\/energy-grid|^iran\/climate/.test(PATH)) return "env";
    if (/^sakht\/transitional-justice|^sakht\/constitution/.test(PATH)) return "law";
    if (/^core\/literacy/.test(PATH)) return "tech";
    if (/^psy\/body-sleep/.test(PATH)) return "health";
    if (/^sakht\/constitution/.test(PATH)) return "law";
    if (/^sakht\//.test(PATH)) return "sakht";
    if (/^simorgh\//.test(PATH)) return "simorgh";
    if (/^iran\//.test(PATH)) return "iran";
    if (/^psy\//.test(PATH)) return "psy";
    if (/^soc\//.test(PATH)) return "soc";
    if (/^phil\//.test(PATH)) return "phil";
    if (/^tarikh\//.test(PATH)) return "tarikh";
    if (/^tabar\//.test(PATH)) return "tabar";
    if (/^zaban\//.test(PATH)) return "zaban";
    if (/^miyan\/|^atlas\//.test(PATH)) return "soc";
    return "iran";
  }

  /* ── ۴. ساختِ خودکارِ پایانِ روایت («مشکلات موجود + جاهای خالی + دعوت به همکاری») ── */
  function mountUniversalFinale() {
    if (IS_HOME) return;
    if (document.getElementById("ds-story-finale")) return;
    // روی صفحه‌های خیلی کوچکِ ریدایرکت یا کتابخانهٔ اصلی (که خودش ۳ تب کامل دارد) تکراری نگذار
    if (/^core\/library\.html$|^atlas\/library-plan\.html$|^core\/hamyari\.html$/.test(PATH)) return;
    if (document.querySelector('meta[http-equiv="refresh"]')) return;
    const host = document.querySelector("main") || document.body;
    if (!host || (document.body.innerText || "").trim().length < 240) return;

    const disc = detectDisc();
    const probs = DISC_PROBLEMS[disc] || DISC_PROBLEMS.iran;
    const libDiscMap = { sakht: "policy", simorgh: "soc", iran: "econ" };
    const libDisc = libDiscMap[disc] || disc;
    const probAnchor = ["sakht", "simorgh", "iran"].includes(disc) ? "" : ("#d-" + disc);

    fetch(ROOT + "data/library/needs-and-talent.json")
      .then(r => r.ok ? r.json() : null)
      .catch(() => null)
      .then(nt => {
        if (document.getElementById("ds-story-finale")) return;
        const dObj = nt && nt.disciplines && (nt.disciplines[libDisc] || nt.disciplines.soc);
        const dName = (nt && nt.disc_fa && nt.disc_fa[libDisc]) || "این حوزه";
        const gaps = (dObj && dObj.missing_sources || []).slice(0, 2);
        const roles = (dObj && dObj.needed_roles || []).slice(0, 2);

        const sec = document.createElement("section");
        sec.id = "ds-story-finale";
        sec.className = "ds-finale";
        sec.setAttribute("aria-label", "گره‌های موجود و دعوت به همکاری");
        sec.innerHTML = `
          <div class="ds-finale-top">
            <span class="ds-finale-kick">پایانِ این فصل · گره‌های باز و دعوت به همکاری</span>
            <a class="ds-fbtn" style="min-height:32px;padding:3px 11px;font-size:.76rem" href="${ROOT}iran/problems.html${probAnchor}">نقشهٔ همهٔ مشکل‌های این حوزه در ایران ←</a>
          </div>
          <h2>اما این داستان هنوز تمام نشده؛ در ایرانِ امروز کدام گره‌ها در این حوزه باز مانده‌اند؟</h2>
          <p class="ds-finale-lead">دانش‌سرا یک دایرةالمعارفِ تمام‌شده نیست؛ یک کارگاهِ زنده برای شناختن و حل‌کردنِ دردهای واقعیِ ایران است. این‌ها گره‌ها، کتاب‌های خالی و صندلی‌های تخصصیِ همین بخش‌اند — هرجا می‌توانی بخشی از این پازل را کامل کنی، دستت را بده:</p>
          <div class="ds-finale-grid">
            <div class="ds-fcard">
              <h3>۱ · مشکل‌ها و گره‌های موجود در ایران</h3>
              <ul>${probs.map(p => `<li>${esc(p)}</li>`).join("")}</ul>
            </div>
            <div class="ds-fcard is-gap">
              <h3>۲ · منبع‌های خالی در کتابخانهٔ ${esc(dName)}</h3>
              ${gaps.length ? `<ul>${gaps.map(g => `<li><b>${esc(g.t)}</b> — <small>${esc(g.a)}</small></li>`).join("")}</ul>` : `<p>منابع معتبر، پژوهش‌های بومی و سخنرانی‌های این حوزه هنوز جای خالی دارند. فهرستشان را در کتابخانه ببین.</p>`}
            </div>
            <div class="ds-fcard is-gap">
              <h3>۳ · متخصصانِ مورد نیاز در این بخش</h3>
              ${roles.length ? `<ul>${roles.map(r => `<li><b>${esc(r.role)}</b> — <small>${esc((r.cv || "").slice(0, 88))}</small></li>`).join("")}</ul>` : `<p>پژوهشگران، پزشکان، حقوقدانان، معلمان و متخصصان این رشته می‌توانند برای بازبینی علمی و ساخت راه‌حل همراه شوند.</p>`}
            </div>
          </div>
          <div class="ds-finale-cta">
            <a class="ds-fbtn pri" href="${ROOT}core/library.html?disc=${encodeURIComponent(libDisc)}#needs">📚 کتاب و سخنرانی‌هایی که این بخش کم دارد</a>
            <a class="ds-fbtn" href="${ROOT}core/library.html?disc=${encodeURIComponent(libDisc)}#talent">👥 معرفی متخصص یا اعلام همکاری</a>
            <a class="ds-fbtn" href="${ROOT}core/hamyari.html#intake">✍️ یادداشت مشکل یا تجربهٔ واقعی (فقط روی دستگاه خودت)</a>
            <button type="button" class="ds-fbtn" data-ds-share-card="1">📤 ساخت کارت تصویری (تلگرام/استوری)</button>
          </div>
          <p class="ds-finale-safe">🔒 نوشته‌هایت به جایی فرستاده نمی‌شود و فقط در همین مرورگر می‌ماند؛ هر کس این دستگاه را باز کند می‌تواند آن را بخواند. لطفاً برای امنیت افراد داخل ایران، هرگز نام واقعی یا مشخصات شناسایی‌شان را ثبت نکنید.</p>
        `;

        // اگر نوار سادهٔ ux-endnav هست، پایان روایت را قبل از آن بگذار یا جایگزین تمیز کن
        const endnav = host.querySelector(".ux-endnav");
        if (endnav) endnav.replaceWith(sec);
        else host.appendChild(sec);
      });
  }

  /* دکمهٔ عمومی ساخت کارت تصویری (بارگذاری تنبل share-card.js فقط هنگام کلیک) */
  document.addEventListener("click", ev => {
    const sb = ev.target.closest("[data-ds-share-card]");
    if (!sb) return;
    const open = () => window.DS_SHARE_CARD && window.DS_SHARE_CARD.openModal();
    if (window.DS_SHARE_CARD) { open(); return; }
    const s = document.createElement("script");
    s.src = ROOT + "core/share-card.js";
    s.onload = open;
    document.head.appendChild(s);
  });

  /* ── اجرای اولیه ── */
  const boot = () => { initRails(); mountUniversalFinale(); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
