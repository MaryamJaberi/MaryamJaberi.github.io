/* ==========================================================================
   موتور یادگیری تعاملی، مسیرهای آموزشی و تصویرسازی اختصاصی (Lessons & Art Engine)
   تبدیل اطلس از «بایگانیِ صرف» به یک تجربهٔ یادگیری زنده، تصویری و به‌یادماندنی
   ========================================================================== */
(() => {
"use strict";

const S = () => window.AtlasShell;
const fa = n => S().fa(n);
const esc = s => S().esc(s);

/* ── ۱. آزمایش ۱ دقیقه‌ای صفحهٔ خانه: «آیا می‌دانی این قصه از کجا آمده؟» ── */
const HOME_QUIZ = [
  {
    q: "چرا در بین‌النهرین و تورات فاجعهٔ بزرگ «سیل و کشتی» است، اما در ایران باستان (وَرجمکردِ جمشید) «یخبندان و پناهگاه زیرزمینی»؟",
    opts: [
      "چون اقلیم و جغرافیا شکل قصه را عوض می‌کند: دجله و فرات طغیان می‌کردند، اما فلات ایران زمستان‌های یخبندان داشت",
      "چون ایرانیان باستان اصلاً داستان طوفان را نشنیده بودند",
      "چون هر دو کاملاً تصادفی و بی‌ربط به هم بودند"
    ],
    correct: 0,
    teach: "آفرین! این یکی از طلایی‌ترین قانون‌های اسطوره‌شناسی است: وقتی یک الگوی کهن («هشدار الهی برای ساخت پناهگاه و نجات جفتی از جانداران») وارد اقلیم جدید می‌شود، لباسِ محیط جدید را می‌پوشد. در دشتِ سیل‌خیز سومر شد «کشتی»، در کوهستان سرد ایران شد «پناهگاه سه‌طبقهٔ زیرزمینیِ وَرجمکرد»!",
    storyId: "MYTH-0002",
    storyLabel: "باز کردن پروندهٔ طوفان نوح و ورجمکرد"
  },
  {
    q: "کهن‌ترین نسخهٔ مکتوبِ داستان «جوان پاکدامن و اتهام ناروای زنِ خانه» (مشابه یوسف و زلیخا و سیاوش و سودابه) در کدام سرزمین نوشته شده است؟",
    opts: [
      "یونان باستان (تراژدی هیپولیتوس، ۴۲۸ پ.م.)",
      "مصر باستان (پاپیروس دوربینی، حدود ۱۲۰۰ پ.م.)",
      "ایران دورهٔ ساسانی (سدهٔ پنجم میلادی)"
    ],
    correct: 1,
    teach: "دقیقاً! «داستان دو برادر» (آنوبیس و باتا) در مصر باستان دست‌کم ۶۰۰ سال پیش از تدوین تورات و ۸۰۰ سال پیش از اوریپید در یونان روی پاپیروس نوشته شده است. در ایران همین الگو با آیین کهنِ «آزمون آتش» (وَرِ گرم) پیوند خورد و داستان سیاوش را ساخت.",
    storyId: "MYTH-0012",
    storyLabel: "باز کردن پروندهٔ سیاوش، یوسف و هیپولیتوس"
  },
  {
    q: "اگر کل ۱۳٫۸ میلیارد سال عمر کیهان را در یک شبانه‌روز (۲۴ ساعت) خلاصه کنیم، همهٔ تاریخ تمدن و اسطوره‌های بشر چه زمانی اتفاق می‌افتد؟",
    opts: [
      "حدود ساعت ۸ شب",
      "حدود ساعت ۱۱:۳۰ شب",
      "در ۰٫۲ ثانیهٔ آخر پیش از نیمه‌شب!"
    ],
    correct: 2,
    teach: "شگفت‌انگیز است، نه؟ در این ساعتِ کیهانی، زمین تازه ساعت ۴ بعدازظهر شکل می‌گیرد، دایناسورها ساعت ۱۱:۵۳ شب منقرض می‌شوند، و کلِ تاریخ مکتوبِ انسان از سومر و اهرام مصر تا امروز در دو دهم ثانیهٔ پایانیِ نیمه‌شب رخ می‌دهد!",
    hash: "#cosmos",
    storyLabel: "دیدن ساعت کیهانی در فصل ۱"
  },
  {
    q: "داستان جهانیِ «سیندرلا» در فرهنگ عامیانهٔ ایران با چه نامی روایت شده و چه چیزی به ما یاد می‌دهد؟",
    opts: [
      "«ماه‌پیشانی» — که نشان می‌دهد قصه‌های کودکی ما میراث مشترک هزاران‌سالهٔ اوراسیا هستند",
      "در ایران هیچ نسخهٔ قدیمی از آن وجود ندارد",
      "تازه در سدهٔ بیستم از فیلم‌های دیزنی ترجمه شده است"
    ],
    correct: 0,
    teach: "درست است! «ماه‌پیشانی» نسخهٔ ایرانیِ تیپ جهانی ATU 510A است که در مصر باستان (رودوپیس)، چین (یه-شیان) و اروپا (سیندرلا) هم ریشه دارد. قصه‌هایی که مادربزرگ‌ها تعریف می‌کردند، در حقیقت پل‌های نامرئی میان تمدن‌های جهان‌اند.",
    hash: "#stories",
    storyLabel: "جست‌وجوی ماه‌پیشانی و قصه‌های جهان"
  }
];

function mountHomeQuiz(host) {
  if (!host) return;
  let idx = 0;
  let picked = null;

  const draw = () => {
    const item = HOME_QUIZ[idx];
    host.innerHTML = `
      <div class="quiz-box">
        <div class="quiz-top">
          <span class="badge gold">آزمایش ۱ دقیقه‌ای · پرسش ${fa(idx + 1)} از ${fa(HOME_QUIZ.length)}</span>
          <span class="muted" style="font-size:.86rem;">حدس بزن تا نکتهٔ علمی‌اش را ببینی</span>
        </div>
        <h3 style="font-size:1.45rem;margin:10px 0 14px;line-height:1.45;">${esc(item.q)}</h3>
        <div class="quiz-opts">
          ${item.opts.map((o, i) => {
            let cls = "quiz-opt";
            if (picked !== null) {
              if (i === item.correct) cls += " is-right";
              else if (i === picked) cls += " is-wrong";
            }
            return `<button type="button" class="${cls}" data-qi="${i}" ${picked !== null ? "disabled" : ""}>${esc(o)}</button>`;
          }).join("")}
        </div>
        ${picked !== null ? `
          <div class="quiz-reveal" aria-live="polite">
            <p style="margin:0 0 12px;"><strong>${picked === item.correct ? "درست حدس زدی!" : "جالب بود، نه؟ پاسخ درست این است:"}</strong> ${esc(item.teach)}</p>
            <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
              <a class="ma-btn pri" href="${item.storyId ? `#story/${item.storyId}` : item.hash}">${esc(item.storyLabel)} ←</a>
              ${idx < HOME_QUIZ.length - 1
                ? `<button type="button" class="ma-btn" id="quiz-next">پرسش بعدی ←</button>`
                : `<button type="button" class="ma-btn" id="quiz-restart">از اول امتحان کن</button>`}
            </div>
          </div>` : ""}
      </div>`;

    host.querySelectorAll("[data-qi]").forEach(b => {
      b.addEventListener("click", () => { picked = Number(b.dataset.qi); draw(); });
    });
    document.getElementById("quiz-next")?.addEventListener("click", () => { idx++; picked = null; draw(); });
    document.getElementById("quiz-restart")?.addEventListener("click", () => { idx = 0; picked = null; draw(); });
  };
  draw();
}

/* ── ۲. ساعت کیهانی ۲۴ ساعته (فصل ۱: کیهان و حیات) ── */
const COSMIC_HOURS = [
  { t: "۰۰:۰۰:۰۰", pct: 0,    label: "بیگ‌بنگ",         title: "آغاز فضا و زمان (۱۳٫۸ میلیارد سال پیش)", lesson: "همهٔ ماده، انرژی و قوانینی که امروز می‌شناسیم در همین لحظهٔ صفر آغاز شدند." },
  { t: "۰۰:۲۵:۰۰", pct: 1.8,  label: "جیمز وب",         title: "نخستین کهکشان‌ها (۱۳٫۵ میلیارد سال پیش)", lesson: "نوری که تلسکوپ جیمز وب امروز می‌بیند، ۱۳٫۵ میلیارد سال در راه بوده؛ یعنی ما عملاً به کودکیِ کیهان نگاه می‌کنیم." },
  { t: "۱۶:۰۰:۰۰", pct: 66.7, label: "تولد زمین",       title: "منظومهٔ شمسی و زمین (۴٫۶ میلیارد سال پیش)", lesson: "دو سوم عمر کیهان گذشته بود که خورشید و زمین تازه از خاکسترِ ستارگانِ مردهٔ نسل‌های قبل زاده شدند؛ آهنِ خونِ ما در دل آن ستارگان ساخته شده!" },
  { t: "۱۷:۲۵:۰۰", pct: 72.5, label: "نخستین حیات",     title: "لوکا (LUCA) — نیای مشترک همهٔ جانداران", lesson: "همهٔ درخت‌ها، پرندگان، باکتری‌ها و انسان‌ها کد ژنتیکی مشترکی دارند چون همه از یک نیای تک‌سلولی در اقیانوس‌های نخستین برآمده‌ایم." },
  { t: "۲۳:۰۴:۰۰", pct: 96.1, label: "انفجار کامبرین",  title: "پیدایش چشم، صدف و مهره‌داران (۵۳۸ میلیون سال پیش)", lesson: "تا ساعت ۱۱ شبِ کیهانی، زمین تقریباً فقط دنیای میکروب‌ها بود! سپس در انفجار کامبرین ناگهان شاخه‌های اصلی جانوران پدید آمدند." },
  { t: "۲۳:۵۳:۰۰", pct: 99.5, label: "پایان دایناسورها",title: "برخورد شهاب‌سنگ چیکسولوب (۶۶ میلیون سال پیش)", lesson: "اگر آن شهاب‌سنگ ۱۰ کیلومتری برخورد نمی‌کرد، پستانداران کوچک هرگز فرصت رشد پیدا نمی‌کردند و انسان به وجود نمی‌آمد." },
  { t: "۲۳:۵۹:۵۹", pct: 100,  label: "انسان و قصه‌ها",  title: "۰٫۲ ثانیهٔ آخر: زاگرس، خط و ۱۳۰ قصهٔ جهان", lesson: "همهٔ تاریخ بشر — از غارهای زاگرس و گیلگمش تا شاهنامه و امروز — در دو دهم ثانیهٔ پایانیِ شبانه‌روزِ کیهان جای می‌گیرد!" }
];

function renderCosmicCalendar(host) {
  if (!host) return;
  let active = 0;
  const draw = () => {
    const c = COSMIC_HOURS[active];
    host.innerHTML = `
      <div class="panel-box" style="border-inline-start:4px solid var(--ac);">
        <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
          <h2>ساعت کیهانی ۲۴ ساعته: ما کجای تاریخ جهان ایستاده‌ایم؟</h2>
          <span class="badge gold">ساعت ${c.t}</span>
        </div>
        <p style="margin:0 0 14px;color:var(--ink-2);">فرض کن کل ۱۳٫۸ میلیارد سال عمر جهان فقط <strong>یک شبانه‌روز</strong> باشد. روی هر ایستگاه بزن تا ببینی چه ساعتی رخ داده:</p>
        <div class="clock-track" role="tablist" aria-label="ساعت کیهانی">
          ${COSMIC_HOURS.map((h, i) => `
            <button type="button" class="clock-stop${i === active ? " on" : ""}" role="tab" aria-selected="${i === active}" data-ci="${i}">
              <b>${h.t}</b>
              <span>${h.label}</span>
            </button>`).join("")}
        </div>
        <div class="subcard" style="margin-top:14px;">
          <h3 style="margin-bottom:6px;color:var(--ac);">${esc(c.title)}</h3>
          <p style="margin:0;color:var(--ink);line-height:1.9;"><strong>چه چیزی به ما یاد می‌دهد؟</strong> ${esc(c.lesson)}</p>
        </div>
      </div>`;
    host.querySelectorAll("[data-ci]").forEach(b => {
      b.addEventListener("click", () => { active = Number(b.dataset.ci); draw(); });
    });
  };
  draw();
}

/* ── ۳. آزمایشگاه ۵ انقراض بزرگ (کدام جانداران زنده ماندند و چرا؟) ── */
const EXTINCTIONS = [
  { name: "۱. اردویسین–سیلورین", ago: "۴۴۴ میلیون سال پیش", loss: 85, cause: "یخبندان ناگهانی و افت شدید تراز اقیانوس‌ها", died: "بخش بزرگ تریلوبیت‌ها، مرجان‌های اولیه و بازوپایان", survived: "ماهی‌های اولیه و نخستین گیاهانِ راهیِ خشکی", lesson: "نشان داد تغییر سریع اقلیم حتی اقیانوس‌های پررونق را در چند صد هزار سال خالی می‌کند." },
  { name: "۲. دونین پسین", ago: "۳۷۴ میلیون سال پیش", loss: 75, cause: "کم‌اکسیژن شدن دریاها (احتمالاً با گسترش ریشهٔ درختان در خشکی و شسته‌شدن مواد مغذی)", died: "ماهی‌های زره‌دار غول‌پیکر و ریف‌های مرجانی کهن", survived: "چهارپایان نخستین که به خشکی پا گذاشتند (نیاکان همهٔ مهره‌داران خشکی)", lesson: "دوزیستان و چهارپایان از همین تنگنا جان به در بردند و خشکی‌ها را تسخیر کردند." },
  { name: "۳. مرگ بزرگ (پرمین–تریاس)", ago: "۲۵۲ میلیون سال پیش", loss: 96, cause: "فوران‌های عظیم آتشفشانی در سیبری، گرمایش شدید و اسیدی‌شدن اقیانوس‌ها", died: "۹۶٪ گونه‌های دریایی و ۷۰٪ مهره‌داران خشکی (پایان همیشگی تریلوبیت‌ها)", survived: "خزندگان اولیه و نیاکان کوچکِ پستانداران که زیر زمین پناه گرفتند", lesson: "مرگبارترین فاجعهٔ تاریخ حیات؛ حیات تا مرز نابودی کامل رفت اما در ۱۰ میلیون سال دوباره شکوفا شد." },
  { name: "۴. تریاس–ژوراسیک", ago: "۲۰۱ میلیون سال پیش", loss: 80, cause: "شکافته شدن ابرقارهٔ پانگه‌آ و فوران‌های بازالتی گسترده", died: "رقیبان بزرگِ تمساح‌مانندِ دایناسورها", survived: "دایناسورها که جای خالی رقیبان را پر کردند و ۱۳۵ میلیون سال فرمانروایی کردند", lesson: "انقراض‌ها فقط پایان نیستند؛ هر بار صندلی‌های خالیِ طبیعت را به گونه‌های تازه‌ای می‌دهند." },
  { name: "۵. کرتاسه–پالئوژن (چیکسولوب)", ago: "۶۶ میلیون سال پیش", loss: 76, cause: "برخورد شهاب‌سنگ ۱۰ کیلومتری در یوکاتان + زمستانِ گردوغبار جهانی", died: "همهٔ دایناسورهای غیرپرنده، خزندگان دریایی و آمونیت‌ها", survived: "پرندگان (بازماندهٔ دایناسورها) و پستانداران کوچکِ شب‌زی", lesson: "بدون این یک روزِ فاجعه‌بار، پستانداران در سایهٔ دایناسورها می‌ماندند و هیچ انسانی برای قصه‌گفتن پدید نمی‌آمد." }
];

function renderExtinctionLab(host) {
  if (!host) return;
  let active = 2; // Start on Permian Great Dying
  const draw = () => {
    const e = EXTINCTIONS[active];
    host.innerHTML = `
      <div class="panel-box">
        <h2>آزمایشگاه ۵ انقراض بزرگ: چه کسی زنده ماند و چرا؟</h2>
        <p style="margin:0 0 12px;color:var(--ink-2);">هر انقراض مسیر حیات را عوض کرد. یکی را انتخاب کن تا درصد نابودی، علت و درسِ تکاملی‌اش را ببینی:</p>
        <div class="ma-tabs" role="tablist">
          ${EXTINCTIONS.map((x, i) => `<button type="button" class="ma-tab" role="tab" aria-selected="${i === active}" data-ei="${i}">${esc(x.name)}</button>`).join("")}
        </div>
        <div class="subcard">
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
            <h3>${esc(e.name)}</h3>
            <span class="badge" style="color:var(--err);">${esc(e.ago)} · نابودی ${fa(e.loss)}٪ گونه‌ها</span>
          </div>
          <div class="bars" style="margin:6px 0 14px;">
            <div><span>منقرض شدند</span><i style="--w:${e.loss}%;--k:var(--err)"></i><b>${fa(e.loss)}٪</b></div>
            <div><span>زنده ماندند</span><i style="--w:${100 - e.loss}%;--k:var(--ok)"></i><b>${fa(100 - e.loss)}٪</b></div>
          </div>
          <p style="margin:0 0 8px;"><strong>علت علمی:</strong> ${esc(e.cause)}</p>
          <div class="grid-2" style="margin:10px 0;">
            <div style="padding:10px 12px;border-radius:10px;background:var(--surface);border:1px solid var(--line);">
              <strong style="color:var(--err);display:block;margin-bottom:4px;">از میان رفتند:</strong>
              <span style="font-size:.92rem;color:var(--ink-2);">${esc(e.died)}</span>
            </div>
            <div style="padding:10px 12px;border-radius:10px;background:var(--surface);border:1px solid var(--line);">
              <strong style="color:var(--ok);display:block;margin-bottom:4px;">جان به در بردند:</strong>
              <span style="font-size:.92rem;color:var(--ink-2);">${esc(e.survived)}</span>
            </div>
          </div>
          <p style="margin:8px 0 0;color:var(--ink);"><strong>چرا برای ما مهم است؟</strong> ${esc(e.lesson)}</p>
        </div>
      </div>`;
    host.querySelectorAll("[data-ei]").forEach(b => {
      b.addEventListener("click", () => { active = Number(b.dataset.ei); draw(); });
    });
  };
  draw();
}

/* ── ۴. نکتهٔ یادگیری اختصاصی برای هر یک از ۱۸ مقطع کیهانی/زیستی ── */
const COSMOS_TAKEAWAYS = {
  "CB-01": "بیگ‌بنگ انفجاری در یک نقطهٔ خالی نبود؛ خودِ فضا و زمان از همین لحظه شروع به کش آمدن کردند.",
  "CB-02": "تابش زمینه کیهانی همان «برفکِ» قدیمی تلویزیون‌های آنالوگ است — بخشی از آن واقعاً پژواک نورِ ۳۸۰ هزار سال پس از بیگ‌بنگ است!",
  "CB-03": "چون سرعت نور محدود است، تلسکوپ جیمز وب مثل یک ماشین زمان واقعی است و کهکشان‌هایی را نشان می‌دهد که ۱۳٫۵ میلیارد سال پیش می‌درخشیدند.",
  "CB-04": "هر اتم کربن در بدنت و هر اتم آهن در خونت در قلب یک ستارهٔ کهن پخته شده و با انفجار ابرنواختر به فضا پاشیده شده است.",
  "CB-05": "برخورد جرم تیا با زمین نه‌تنها ماه را ساخت، بلکه محور زمین را کج کرد و همین کجیِ محور باعث پیدایش چهار فصل (بهار تا زمستان) و جشن‌های فصلی بشر مثل نوروز و یلدا شد!",
  "CB-06": "تکتونیک صفحه‌ای همان موتوری است که قاره‌ها را جابه‌جا کرد، کوه‌ها را ساخت و اقیانوس‌ها را گشود.",
  "CB-07": "وجود لوکا یعنی همهٔ جانداران زمین از یک ریشهٔ مشترک‌اند؛ هیچ گونه‌ای جدا از درخت حیات نیست.",
  "CB-08": "اکسیژنی که الان نفس می‌کشی، زمانی برای جانداران بی‌هوازیِ اولیه مثل سم بود و نخستین بحران زیست‌محیطی زمین را رقم زد.",
  "CB-09": "پیدایش «چشم» در دورهٔ کامبرین، مسابقهٔ تکاملی شکارچی و شکار را آغاز کرد و تنوع جانوران را منفجر ساخت.",
  "CB-10": "نخستین انقراض بزرگ نشان داد که حیاتِ دریایی به دمای اقیانوس و سطح آب به‌شدت حساس است.",
  "CB-11": "در دل همین بحران دریایی، مهره‌داران نخستین پا به خشکی گذاشتند و راه برای جنگل‌ها و جانوران خشکی باز شد.",
  "CB-12": "انقراض پرمین بزرگ‌ترین هشدار زمین‌شناسی دربارهٔ اثر گازهای گلخانه‌ای و گرمایش ناگهانی اقیانوس‌هاست.",
  "CB-13": "شکستن ابرقارهٔ پانگه‌آ باعث شد جانوران قاره‌های مختلف مسیر تکاملی جداگانه‌ای بروند.",
  "CB-14": "سقوط دایناسورها عصر پستانداران را آغاز کرد؛ از همین شاخه میلیون‌ها سال بعد نخستی‌ها و انسان‌ها پدید آمدند.",
  "CB-15": "اگر در کوه‌های زاگرس و البرز فسیل صدف و ماهی پیدا می‌شود، دلیلش همین است: آن کوه‌ها روزگاری کفِ اقیانوس تتیس بوده‌اند!",
  "CB-16": "DNA باستانی نشان می‌دهد فلات ایران نه‌فقط گذرگاه، بلکه یکی از کانون‌های اصلی تلاقی و پیوند گروه‌های انسانی اوراسیا بوده است.",
  "CB-17": "قصه‌ها از خط خیلی قدیمی‌ترند؛ انسان‌ها ده‌ها هزار سال پیش از اختراع خط، ستارگان پروین و شکار کیهانی را دور آتش روایت می‌کردند.",
  "CB-18": "با اختراع خط در سومر، ایلام و مصر، قصه‌های شفاهی برای نخستین بار روی گل و پاپیروس ماندگار شدند و به دست ما رسیدند."
};

/* ── ۵. پنج مسیر یادگیری هدایت‌شده برای فصل ۲ (#stories) ── */
const LEARNING_PATHS = [
  {
    id: "abrahamic",
    tier: "intro",
    tierLabel: "سطح مقدماتی",
    title: "مسیر ۱: قصه‌های ادیان ابراهیمی قبلاً چه بودند؟",
    desc: "از طوفان نوح و سبد موسی تا یوسف و زلیخا؛ ببین این روایت‌های آشنا در سومر، مصر و ایران باستان چه صورتی داشتند.",
    goal: "هدف یادگیری: تشخیص تفاوت «قدیمی‌ترین گواه بازمانده» با «خاستگاه قطعی» و نقش اقلیم در دگرگونی روایت‌ها.",
    transferQ: "پس از این مسیر از خودت بپرس: اگر داستانی در دو تمدن شبیه باشد، چه مدرکی برای اثبات انتقال مستقیم لازم است؟",
    ids: ["MYTH-0002", "MYTH-0014", "MYTH-0012", "MYTH-0003"]
  },
  {
    id: "shahnameh",
    tier: "mid",
    tierLabel: "سطح متوسط",
    title: "مسیر ۲: شاهنامه در آینهٔ اسطوره‌های جهان",
    desc: "چرا فریدون همتای ایندرا، اسفندیار همتای آشیل و سیاوش همتای هیپولیتوس است؟",
    goal: "هدف یادگیری: تفکیک «ریشهٔ مشترک هندوایرانی» از «انتقال فرهنگی» و «پیدایش مستقل».",
    transferQ: "پس از این مسیر از خودت بپرس: شباهت فریدون و تریتا (هند) از جنس ریشهٔ مشترک زبانی است یا وام‌گیری متأخر؟",
    ids: ["MYTH-0001", "MYTH-0005", "MYTH-0012", "MYTH-0007"]
  },
  {
    id: "folktales",
    tier: "deep",
    tierLabel: "سطح تحلیلی",
    title: "مسیر ۳: راز قصه‌های کودکی و سنت‌های شفاهی",
    desc: "ماه‌پیشانی (سیندرلا)، سیمرغ و پرندهٔ کیهانی و قصه‌هایی که پیش از اختراع خط در پنج قاره سفر کردند.",
    goal: "هدف یادگیری: شناخت کدهای جهانی (ATU/برزکین) و علت کم‌نمایی سنت‌های شفاهی در تاریخ مکتوب.",
    transferQ: "پس از این مسیر از خودت بپرس: چرا نبودن یک قصه در متون کهن به معنای نبودنش در سنت شفاهی مردم نیست؟",
    ids: ["MYTH-0044", "MYTH-0004", "MYTH-0015", "MYTH-0020"]
  }
];

/* ── ۶. موتور تحلیل آموزشی و معرفت‌شناختی برای هر قصه (تفکیک ۳ مفهوم: گواه / خاستگاه / انتقال) ── */
function buildStoryLessonHtml(st, vars, conns) {
  if (!vars || !vars.length) return "";
  const origin = vars[0];
  const latest = vars[vars.length - 1];
  const iranV = vars.find(v => v.is_iran);
  const relTypes = new Set(conns.map(c => c.relationship_type));
  let mechanism = "شباهت تطبیقی بدون اثبات انتقال قطعی: دربارهٔ خاستگاه نهایی هنوز اجماع قطعی وجود ندارد (نمی‌دانیم کدام یک دقیقاً اول بوده؛ سنت‌های شفاهی اغلب پیش از خط وجود داشته‌اند).";
  let badgeType = "thematic";
  let badgeLabel = "○ شباهت تطبیقی / خاستگاه نامعلوم";
  if (relTypes.has("common_origin")) {
    mechanism = "پیوند مستندِ «ریشهٔ مشترک زبانی و فرهنگی» (مثلاً میراث مشترک هندوایرانی یا خاورنزدیک)؛ با این حال، کهن‌ترین نسخهٔ مکتوب الزاماً نخستین نسخهٔ شفاهی تاریخ نیست.";
    badgeType = "historical";
    badgeLabel = "◆ ریشهٔ مشترک / پیوند مستند";
  } else if (relTypes.has("diffusion")) {
    mechanism = "پیوند محتملِ «انتقال فرهنگی» از راه تجارت، همسایگی یا مهاجرت؛ هر سرزمین این الگو را با اقلیم و ارزش‌های بومیِ خود بازآفرینی کرده است.";
    badgeType = "cultural";
    badgeLabel = "◇ انتقال فرهنگی محتمل";
  }

  const iranNote = iranV
    ? (iranV.variant_id === origin.variant_id
        ? `ایران‌زمین خود قدیمی‌ترین گواه مکتوبِ بازماندهٔ این روایت را دارد («${iranV.variant_title}»).`
        : `در ایران‌زمین این الگو با چهرهٔ بومیِ «${iranV.variant_title}» و متناسب با اقلیم و فرهنگ ایرانی بازآفرینی شده است.`)
    : `این روایت از گنجینهٔ جهانیِ ${origin.culture_name} و تمدن‌های همسایه است و شناختنش الگوی مشترک ذهن بشر را روشن می‌کند.`;

  const stops = [origin];
  if (iranV && iranV.variant_id !== origin.variant_id) stops.push(iranV);
  if (latest && !stops.some(x => x.variant_id === latest.variant_id)) stops.push(latest);

  return `
    <div class="lesson-card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
        <span style="font-size:.88rem;font-weight:700;color:var(--teal);">این قصه چه چیزی به ما یاد می‌دهد؟ (تفکیک گواه، خاستگاه و انتقال)</span>
        <span class="obs-bridge-tag" data-btype="${badgeType}">${badgeLabel}</span>
      </div>
      <div class="grid-3" style="margin-bottom:14px;">
        <div>
          <strong style="display:block;margin-bottom:4px;color:var(--ink);">۱. قدیمی‌ترین گواه شناخته‌شده</strong>
          <p style="margin:0;font-size:.9rem;color:var(--ink-2);">کهن‌ترین سندِ بازمانده در <strong>${esc(origin.culture_name)}</strong> (${esc(origin.historical_period || "")}) ثبت شده — <em>اما کهن‌ترین سند الزاماً خاستگاه قطعی نیست.</em></p>
        </div>
        <div>
          <strong style="display:block;margin-bottom:4px;color:var(--ink);">۲. وضعیت خاستگاه و انتقال</strong>
          <p style="margin:0;font-size:.9rem;color:var(--ink-2);">${esc(mechanism)}</p>
        </div>
        <div>
          <strong style="display:block;margin-bottom:4px;color:var(--ink);">۳. دگرگونی بومی در ایران‌زمین</strong>
          <p style="margin:0;font-size:.9rem;color:var(--ink-2);">${esc(iranNote)}</p>
        </div>
      </div>
      ${stops.length >= 2 ? `
        <div class="transform-strip" aria-label="ترتیب تاریخی گواه‌های بازمانده">
          ${stops.map((v, i) => `
            <div class="t-stop${v.is_iran ? " is-iran" : ""}">
              <small>${i === 0 ? "کهن‌ترین گواه: " : ""}${esc(v.culture_name || "")}</small>
              <b>${esc(String(v.variant_title || v.translated_title || v.original_title || "").split(":")[0])}</b>
            </div>
            ${i < stops.length - 1 ? `<span class="t-arrow" aria-hidden="true">←</span>` : ""}
          `).join("")}
        </div>` : ""}
    </div>`;
}

/* ── ۷. موتور تصویرسازی اختصاصی برای همهٔ ۱۳۰ قصه و ۱۸ مقطع (صفر کارتِ بی‌عکس!) ── */
const REAL_STORY_IMAGES = {
  "MYTH-0001": "img/dragon_journey.jpg",
  "MYTH-0002": "img/flood_varjamkard.jpg",
  "MYTH-0004": "img/siavash_underworld.jpg",
  "MYTH-0005": "img/invulnerable_hero.jpg",
  "MYTH-0012": "img/siavash_underworld.jpg",
  "MYTH-0011": "img/dragon_journey.jpg",
  "MYTH-0020": "img/flood_varjamkard.jpg",
  "MYTH-0044": "img/simorgh_zal_alborz.svg",
  "MYTH-0066": "img/simorgh_zal_alborz.svg",
  "MYTH-0031": "img/cinderella_mahpishani.jpg"
};

function hashStr(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return Math.abs(h);
}

/* Generates a unique, rich editorial SVG data URI tailored to the story's motif & palette */
function getStoryArtSrc(st, vars) {
  if (REAL_STORY_IMAGES[st.story_id]) return REAL_STORY_IMAGES[st.story_id];
  const txt = S().normFa(`${st.canonical_title} ${st.core_summary} ${(vars || []).map(v => v.variant_title).join(" ")}`);

  // Pick bespoke motif scene & editorial color palette
  let theme = "scroll";
  if (/طوفان|سیل|کشتی|دریا|اقیانوس|نهنگ|ماهی/.test(txt)) theme = "flood";
  else if (/اژدها|مار|دیو|هیولا|نبرد|جنگ/.test(txt)) theme = "dragon";
  else if (/اتش|سیاوش|نمرود|قربانی|خورشید|نور/.test(txt)) theme = "fire";
  else if (/پرنده|سیمرغ|ققنوس|عقاب|پرواز|اسمان/.test(txt)) theme = "bird";
  else if (/سبد|رود|نیل|کودک|مادر|نوزاد/.test(txt)) theme = "river";
  else if (/جهان زیرین|مرگ|بازگشت|رستاخیز|ارواح|هایدس/.test(txt)) theme = "underworld";
  else if (/افرینش|کیهان|ستاره|پروین|ماه|درخت/.test(txt)) theme = "cosmos";
  else if (/پادشاه|تاج|پیشگویی|خواب|ادیپ|سرنوشت/.test(txt)) theme = "crown";
  else if (/کفش|سیندرلا|عشق|ازدواج|جادو|حلقه/.test(txt)) theme = "folktale";

  const seed = hashStr(st.story_id || st.canonical_title || "x");
  const palettes = {
    flood:      ["#0c2438", "#0a6b60", "#5eead4", "#fbbf24"],
    dragon:     ["#27111a", "#9f1239", "#fb923c", "#fde047"],
    fire:       ["#2a150c", "#b45309", "#f97316", "#fef08a"],
    bird:       ["#131c36", "#1d4ed8", "#38bdf8", "#f59e0b"],
    river:      ["#0e2726", "#0f766e", "#2dd4bf", "#fcd34d"],
    underworld: ["#1a132c", "#5b4b8a", "#a78bfa", "#f59e0b"],
    cosmos:     ["#0b1026", "#312e81", "#818cf8", "#fde68a"],
    crown:      ["#241a10", "#92400e", "#d97706", "#fef3c7"],
    folktale:   ["#231426", "#7e22ce", "#c084fc", "#fbbf24"],
    scroll:     ["#1c1917", "#57534e", "#b07a22", "#fde68a"]
  };
  const [c0, c1, c2, c3] = palettes[theme];
  const shift = (seed % 70) - 35;

  let motifSvg = "";
  if (theme === "flood") {
    motifSvg = `
      <circle cx="${320 + shift}" cy="78" r="34" fill="${c3}" opacity="0.88"/>
      <path d="M0,175 Q120,135 240,175 T480,175 L480,270 L0,270 Z" fill="${c1}" opacity="0.82"/>
      <path d="M0,205 Q110,170 220,205 T480,205 L480,270 L0,270 Z" fill="${c2}" opacity="0.35"/>
      <path d="M165,162 L315,162 L292,196 L188,196 Z" fill="${c3}" opacity="0.92"/>
      <path d="M210,136 L270,136 L276,162 L204,162 Z" fill="#fffbeb" opacity="0.8"/>`;
  } else if (theme === "dragon") {
    motifSvg = `
      <circle cx="240" cy="135" r="78" fill="${c2}" opacity="0.18"/>
      <path d="M70,210 C130,90 210,190 270,105 C325,35 385,125 425,75" fill="none" stroke="${c3}" stroke-width="10" stroke-linecap="round"/>
      <path d="M70,210 C130,90 210,190 270,105 C325,35 385,125 425,75" fill="none" stroke="${c2}" stroke-width="4" stroke-dasharray="10 8"/>
      <polygon points="425,75 402,65 410,92" fill="${c3}"/>
      <path d="M150,245 L240,145 L330,245 Z" fill="${c0}" opacity="0.7" stroke="${c3}" stroke-width="1.5"/>`;
  } else if (theme === "fire") {
    motifSvg = `
      <circle cx="240" cy="155" r="95" fill="${c2}" opacity="0.22"/>
      <path d="M240,48 C288,108 308,162 240,215 C172,162 192,108 240,48 Z" fill="${c2}" opacity="0.9"/>
      <path d="M240,86 C268,125 278,162 240,196 C202,162 212,125 240,86 Z" fill="${c3}"/>
      <path d="M40,240 L155,155 L240,235 L325,155 L440,240 L440,270 L40,270 Z" fill="${c0}" opacity="0.78"/>`;
  } else if (theme === "bird") {
    motifSvg = `
      <circle cx="240" cy="120" r="68" fill="${c3}" opacity="0.22"/>
      <path d="M80,150 Q165,60 240,132 Q315,60 400,150 Q315,122 240,175 Q165,122 80,150 Z" fill="${c3}" opacity="0.92"/>
      <path d="M125,148 Q185,95 240,142 Q295,95 355,148" fill="none" stroke="${c2}" stroke-width="4"/>
      <path d="M0,235 L130,180 L240,222 L360,175 L480,235 L480,270 L0,270 Z" fill="${c0}" opacity="0.8"/>`;
  } else if (theme === "river") {
    motifSvg = `
      <path d="M0,185 C120,145 240,225 480,165 L480,270 L0,270 Z" fill="${c1}" opacity="0.85"/>
      <ellipse cx="240" cy="175" rx="56" ry="22" fill="${c3}"/>
      <ellipse cx="240" cy="168" rx="44" ry="13" fill="${c0}" opacity="0.55"/>
      <circle cx="240" cy="162" r="10" fill="#fffbeb"/>
      <circle cx="${130 + shift}" cy="68" r="24" fill="${c3}" opacity="0.75"/>`;
  } else if (theme === "underworld") {
    motifSvg = `
      <path d="M150,270 L150,120 A90,90 0 0,1 330,120 L330,270 Z" fill="${c1}" opacity="0.55" stroke="${c3}" stroke-width="2"/>
      <path d="M190,270 L190,140 A50,50 0 0,1 290,140 L290,270 Z" fill="${c0}"/>
      <circle cx="240" cy="128" r="18" fill="${c3}" opacity="0.9"/>
      <line x1="240" y1="154" x2="240" y2="255" stroke="${c2}" stroke-width="2" stroke-dasharray="5 5"/>`;
  } else if (theme === "cosmos") {
    motifSvg = `
      <ellipse cx="240" cy="135" rx="145" ry="44" fill="none" stroke="${c2}" stroke-width="1.8" opacity="0.6" transform="rotate(-14 240 135)"/>
      <ellipse cx="240" cy="135" rx="95" ry="30" fill="none" stroke="${c3}" stroke-width="1.6" opacity="0.7" transform="rotate(18 240 135)"/>
      <circle cx="240" cy="135" r="28" fill="${c3}" opacity="0.92"/>
      <circle cx="120" cy="75" r="4" fill="#fffbeb"/><circle cx="355" cy="85" r="3.5" fill="#fffbeb"/>
      <circle cx="385" cy="195" r="4" fill="${c2}"/><circle cx="115" cy="205" r="3" fill="${c3}"/>`;
  } else if (theme === "crown") {
    motifSvg = `
      <circle cx="240" cy="130" r="80" fill="${c2}" opacity="0.22"/>
      <polygon points="150,185 168,105 208,145 240,82 272,145 312,105 330,185" fill="${c3}" opacity="0.92"/>
      <rect x="150" y="188" width="180" height="16" rx="6" fill="${c2}"/>`;
  } else if (theme === "folktale") {
    motifSvg = `
      <circle cx="240" cy="115" r="56" fill="${c3}" opacity="0.2"/>
      <path d="M258,72 A44,44 0 1,0 258,158 A34,34 0 1,1 258,72 Z" fill="${c3}"/>
      <path d="M120,225 Q240,175 360,225" fill="none" stroke="${c2}" stroke-width="3" stroke-dasharray="6 5"/>
      <circle cx="170" cy="95" r="3.5" fill="#fffbeb"/><circle cx="320" cy="115" r="4" fill="#fffbeb"/>`;
  } else {
    motifSvg = `
      <rect x="135" y="62" width="210" height="146" rx="14" fill="${c1}" opacity="0.55" stroke="${c3}" stroke-width="2"/>
      <line x1="168" y1="102" x2="312" y2="102" stroke="${c3}" stroke-width="3" opacity="0.8"/>
      <line x1="168" y1="132" x2="296" y2="132" stroke="${c2}" stroke-width="2.5" opacity="0.75"/>
      <line x1="168" y1="162" x2="275" y2="162" stroke="${c2}" stroke-width="2.5" opacity="0.6"/>`;
  }

  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 270"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="${c0}"/><stop offset="100%" stop-color="${c1}"/></linearGradient></defs><rect width="480" height="270" fill="url(#g)"/>${motifSvg}</svg>`;
  return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
}

/* Unique visual per cosmic milestone (combines real generated images + distinct milestone SVGs) */
const REAL_MILESTONE_IMAGES = {
  "CB-01": "img/cosmos_bigbang_jwst.jpg",
  "CB-03": "img/cosmos_bigbang_jwst.jpg",
  "CB-05": "img/solar_tethys_zagros.jpg",
  "CB-06": "img/solar_tethys_zagros.jpg",
  "CB-09": "img/cambrian_extinction.jpg",
  "CB-14": "img/cambrian_extinction.jpg",
  "CB-15": "img/solar_tethys_zagros.jpg",
  "CB-16": "img/zagros_campfire_myths.jpg",
  "CB-17": "img/zagros_campfire_myths.jpg"
};

function getMilestoneArtSrc(m, useRealSet) {
  if (useRealSet && useRealSet.has(m.milestone_id) && REAL_MILESTONE_IMAGES[m.milestone_id]) {
    return REAL_MILESTONE_IMAGES[m.milestone_id];
  }
  return m.image_path || "img/cosmos_jwst_bigbang.svg";
}

window.AtlasLessons = {
  HOME_QUIZ,
  COSMIC_HOURS,
  EXTINCTIONS,
  COSMOS_TAKEAWAYS,
  LEARNING_PATHS,
  mountHomeQuiz,
  renderCosmicCalendar,
  renderExtinctionLab,
  buildStoryLessonHtml,
  getStoryArtSrc,
  getMilestoneArtSrc
};
})();
