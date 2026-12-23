# -*- coding: utf-8 -*-
"""تبدیل هر ۷ ویکی علمِ لایهٔ ۱ به «روایتِ تعاملی با آزمایشگاه زنده وسط داستان»:
  psy/index.html, soc/index.html, phil/index.html, tarikh/index.html,
  tabar/index.html, zaban/index.html, miyan/index.html
اجرای تکراری کاملاً امن (idempotent) است و بین نشانگرهای DS_STORY_START / DS_STORY_END جایگزین می‌شود.
Run: python build/story_wikis.py
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')

START = '<!-- DS_STORY_START -->'
END = '<!-- DS_STORY_END -->'

STORIES = {
    'psy': {
        'disc': 'psy',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان روان‌شناسی">
  <a href="#ds-wstory"><i>۱</i>آزمایشِ زندهٔ ذهن</a>
  <a href="#narc-spot"><i>۲</i>پروندهٔ خودشیفتگی</a>
  <a href="#tools"><i>۳</i>ابزارهای تعاملی</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#0A6B60">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · روایتِ تعاملیِ ذهن و روابط</span>
    <h2>چرا ذهنِ ما گاهی وسطِ آرامش هشدار می‌دهد و در روابطِ آسیب‌زا گیر می‌افتد؟</h2>
    <p class="ds-act-lead">روان‌شناسیِ واقعی نصیحتِ انگیزشی نیست؛ نقشهٔ مدارهایی است که ترس، عادت، تروما و کنترل را در مغز می‌سازند. همین‌جا در ۳۰ ثانیه یک آزمایشِ واقعیِ «خطای لنگر و واکنشِ فشار» را روی ذهنِ خودت تجربه کن:</p>
  </div>
  <div class="ds-lab" id="psy-mini-lab">
    <div class="ds-lab-h"><h3>🧪 آزمایش زنده · وقتی استرس بالا می‌رود، مغز کدام میان‌بُر را می‌زند؟</h3><span class="ds-lab-badge">۳۰ ثانیه · آفلاین</span></div>
    <p class="ds-lab-sub">یک موقعیتِ واقعیِ این هفته را انتخاب کن تا سازوکارِ علمی‌اش در مغز و بهترین پرونده یا ابزار برایش باز شود:</p>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-pk="0" aria-pressed="true">مدام توی رابطه مقصر و گیج می‌شوم</button>
      <button type="button" class="ds-lab-btn" data-pk="1" aria-pressed="false">خوابم خراب شده و ذهنم بی‌توقف نشخوار می‌کند</button>
      <button type="button" class="ds-lab-btn" data-pk="2" aria-pressed="false">عادتِ بدی دارم که هر بار می‌شکند</button>
      <button type="button" class="ds-lab-btn" data-pk="3" aria-pressed="false">چطور آدمِ عادی ناگهان خشن یا بی‌تفاوت می‌شود؟</button>
    </div>
    <div class="ds-lab-out" id="psy-lab-out"></div>
  </div>
</section>
<script>
(()=>{
  const D = [
    "<b>سازوکارِ علمی:</b> چرخهٔ تقویتِ نامنظم («قمار محبت») و وارونه‌کردنِ تقصیر (DARVO) باعث می‌شود مغز به لحظه‌های کوتاه مهربانی شرطی شود و به حافظهٔ خودش شک کند.<br><b>مسیر داستانیِ کامل:</b> <a href='narcissism.html'><b>ورود به روایتِ ۶ فصلیِ خودشیفتگی و کنترل (با ۶ آزمایشگاه زنده) ←</b></a>",
    "<b>سازوکارِ علمی:</b> وقتی تهدیدِ مالی، اجتماعی یا خانوادگی طولانی می‌شود، سیستمِ هشدار مغز (آمیگدال) روی «آماده‌باش دائم» قفل می‌ماند و قشر پیش‌پیشانی خسته می‌شود.<br><b>ابزار و راهنما:</b> <a href='topics/crisis.html'><b>کمک فوری در بحران و آرام‌سازی بدن ←</b></a> · <a href='tools/toll.html'><b>نقشهٔ اثر استرس بر تن و روان ←</b></a>",
    "<b>سازوکارِ علمی:</b> عادت با «ارادهٔ صرف» عوض نمی‌شود؛ باید «نشانهٔ محیطی» و «پاداشِ فوریِ جایگزین» را طراحی کنی.<br><b>مدخل و درس‌نامه:</b> <a href='topics/habits.html'><b>عادت‌ها چطور ساخته و شکسته می‌شوند؟ ←</b></a> · <a href='tools/week.html'><b>برنامهٔ ۷ روز، ۷ کار کوچک ←</b></a>",
    "<b>سازوکارِ علمی:</b> خشونت معمولاً از «ذات بد» نیست؛ از «نقش»، «گسست اخلاقی» و «سکوتِ تماشاگران» می‌آید.<br><b>مسیر داستانیِ کامل:</b> <a href='violence.html'><b>ورود به پروندهٔ تعاملیِ خشونت (۹ نمودار + ۹ بازی) ←</b></a>"
  ];
  const h = document.getElementById("psy-mini-lab"), o = document.getElementById("psy-lab-out");
  if (!h || !o) return;
  const show = i => { h.querySelectorAll("[data-pk]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.pk) === i))); o.innerHTML = D[i] || D[0]; };
  h.addEventListener("click", e => { const b = e.target.closest("[data-pk]"); if (b) show(Number(b.dataset.pk)); });
  show(0);
})();
</script>'''
    },

    'soc': {
        'disc': 'soc',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان جامعه">
  <a href="#ds-wstory"><i>۱</i>شبیه‌سازِ تلهٔ سکوت</a>
  <a href="#subs"><i>۲</i>۹ شهرِ جامعه‌شناسی</a>
  <a href="#tools"><i>۳</i>آزمایشگاه‌ها</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#2A6F7A">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · شبیه‌سازِ زنده وسط روایت</span>
    <h2>چرا وقتی ۸۵٪ یک شهر ناراضی‌اند، باز هم همه ساکت می‌مانند؟</h2>
    <p class="ds-act-lead">در جامعه‌شناسی به این قفل می‌گویند <b>«ترجیح‌دروغ‌سازی» (Preference Falsification)</b>: هر کس فکر می‌کند «فقط من ناراضی‌ام و اگر حرف بزنم تنها می‌مانم». لغزندهٔ زیر را تکان بده و ببین در یک محلهٔ ۴۰ نفره (که ۳۴ نفرشان قلباً تغییر می‌خواهند!) با کم‌شدنِ ترس یا پیداکردنِ چند همراهِ اولیه، چطور کل شهر ناگهان از سکوت بیرون می‌آید:</p>
  </div>
  <div class="ds-lab" id="soc-mini-lab">
    <div class="ds-lab-h"><h3>🧪 شبیه‌سازِ زندهٔ آستانهٔ کنشِ جمعی (۴۰ شهروند)</h3><span class="ds-lab-badge">مدل گرانووتر و تیمور کوران</span></div>
    <label style="display:grid;gap:6px;font-size:.86rem;font-weight:700">
      <span>سطحِ ترس و هزینهٔ همبستگی: <b id="soc-fval" style="color:#9F1239">۷۰٪ (ترس بالا)</b></span>
      <input type="range" id="soc-fear" min="10" max="95" value="70" style="width:100%;accent-color:#2A6F7A">
    </label>
    <div class="ds-dots" id="soc-dots" style="width:100%;max-width:520px;margin-inline-start:0;margin-inline-end:auto;grid-template-columns:repeat(20,1fr);gap:5px" role="img" aria-label="شبیه‌سازی ۴۰ شهروند بین سکوت و همبستگی"></div>
    <div class="ds-lab-out" id="soc-out"></div>
    <div><a class="ds-fbtn pri" href="stories/preference-falsification.html">خواندن داستان کامل «تلهٔ سکوت» ←</a> <a class="ds-fbtn" href="tools/games.html">آزمایشگاه نظریهٔ بازی ←</a></div>
  </div>
</section>
<script>
(()=>{
  const sl = document.getElementById("soc-fear"), dots = document.getElementById("soc-dots"), out = document.getElementById("soc-out"), fv = document.getElementById("soc-fval");
  if (!sl || !dots || !out) return;
  const fa = n => String(n).replace(/\\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
  // آستانهٔ شجاعت ۳۴ شهروندِ ناراضی (۶ نفر موافق وضع موجودند)
  const TH = [12,18,22,25,28,31,34,36,38,40,42,44,46,48,50,52,53,55,56,58,60,61,63,65,67,69,71,73,75,78,80,83,86,90];
  const sim = () => {
    const fear = Number(sl.value);
    fv.textContent = fa(fear) + "٪ (" + (fear > 65 ? "ترس بالا" : fear > 42 ? "مرزِ شکننده" : "همبستگی و هزینهٔ پایین") + ")";
    // آبشار آستانه‌ای: کسی بیرون می‌آید که ترس - (همراهان_دیده_شده * ۲.۳) <= آستانه‌اش باشد
    let active = 0;
    for (let step = 0; step < 8; step++) {
      const eff = fear - active * 2.1;
      active = TH.filter(t => eff <= (100 - t)).length;
    }
    dots.innerHTML = Array.from({length: 40}, (_, i) => {
      if (i < active) return '<i class="on" style="--dc:#0A6B60" title="صدای آشکار و همراه"></i>';
      if (i < 34) return '<i class="hi" title="ناراضی اما در تلهٔ سکوت"></i>';
      return '<i title="طرفدار وضع موجود"></i>';
    }).join("");
    const pct = Math.round((active / 40) * 100);
    out.innerHTML = `<b>نتیجهٔ زنده:</b> از ۴۰ شهروند (۳۴ نفر قلباً ناراضی)، با این سطح از ترس، <b>${fa(active)} نفر (${fa(pct)}٪)</b> آشکارا همبستگی نشان می‌دهند و <b>${fa(34 - active)} نفرِ ناراضیِ دیگر</b> هنوز در سکوت مانده‌اند. ` +
      (active >= 26 ? "<b>نقطهٔ عطف (Tipping Point) رد شد!</b> به محض آنکه ترس از مرزِ بحرانی پایین‌تر می‌آید یا هسته‌های ۵ نفرهٔ امن شکل می‌گیرند، سکوت ناگهان می‌شکند."
       : "لغزنده را به سمتِ چپ (کم‌شدن ترس / افزایش امنیت همبستگی) بکش تا لحظهٔ شکستنِ ناگهانیِ تلهٔ سکوت را ببینی!");
  };
  sl.addEventListener("input", sim);
  sim();
})();
</script>'''
    },

    'phil': {
        'disc': 'phil',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان فلسفه">
  <a href="#ds-wstory"><i>۱</i>آزمایشِ حجابِ جهل</a>
  <a href="#subs"><i>۲</i>۷ قلمروِ فلسفه</a>
  <a href="#tools"><i>۳</i>آزمایشگاه اندیشه</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#5B4B8A">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · آزمایشِ فکریِ زنده وسط روایت</span>
    <h2>چطور بفهمیم یک قانون واقعاً «عادلانه» است یا فقط به نفعِ گروهِ خودمان؟</h2>
    <p class="ds-act-lead">فلسفه بازیِ با کلماتِ سخت نیست؛ ابزارِ مچ‌گیری از استدلال‌های فریبکارانه است. جان رالز یک آزمایشِ ساده ساخت به نام <b>«حجابِ جهل»</b>: فرض کن هنوز به دنیا نیامده‌ای و نمی‌دانی در ایران قرار است چه جنسیتی، چه دینی، چه ثروتی یا چه زبانی داشته باشی. حالا قانونِ کشورت را انتخاب کن و بعد «قرعهٔ تولد» را بزن!</p>
  </div>
  <div class="ds-lab" id="phil-mini-lab">
    <div class="ds-lab-h"><h3>⚖️ آزمایشِ زندهٔ حجابِ جهل (جان رالز)</h3><span class="ds-lab-badge">۱ دقیقه · تعاملی</span></div>
    <p class="ds-lab-sub">۱) یکی از این دو قانون را برای جامعه انتخاب کن:</p>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-rule="maj" aria-pressed="true">قانون الف: دین و سلیقهٔ اکثریت بر همه اجباری باشد</button>
      <button type="button" class="ds-lab-btn" data-rule="eq" aria-pressed="false">قانون ب: آزادی برابر وجدان و حقوقِ پایه برای همه تضمین شود</button>
    </div>
    <div><button type="button" class="ds-lab-btn on" id="phil-roll">🎲 قرعهٔ تولد را بکش (حجاب را بردار!)</button></div>
    <div class="ds-lab-out" id="phil-out">اول یکی از دو قانون را انتخاب کن و بعد دکمهٔ قرعهٔ تولد را بزن تا ببینی در زندگی واقعی چه سرنوشتی پیدا می‌کنی!</div>
    <div><a class="ds-fbtn pri" href="tools/thinking-lab.html">ورود به آزمایشگاه کامل اندیشه ←</a> <a class="ds-fbtn" href="../sakht/constitution.html">کارگاه قانون اساسی به زبان ساده ←</a></div>
  </div>
</section>
<script>
(()=>{
  const h = document.getElementById("phil-mini-lab"), o = document.getElementById("phil-out");
  if (!h || !o) return;
  let rule = "maj", idx = 0;
  const LIVES = [
    ["دخترِ ۲۰ ساله در یک شهر کوچک که می‌خواهد رشته و پوشش خودش را انتخاب کند", "در قانون الف آزادی‌های اولیه‌ات زیر فشار اکثریت و قانون اجباری خُرد می‌شود.", "در قانون ب حقِ انتخاب، آموزش و امنیت تو به‌طور مساوی با همه تضمین است."],
    ["شهروندِ عضو یک اقلیتِ دینی یا بی‌دین که دنبال شغل دولتی و امنیت است", "در قانون الف شهروندِ درجهٔ دو می‌شوی و برای بیان عقیده‌ات مجازات می‌شوی.", "در قانون ب دولت نسبت به عقیدهٔ شخصی بی‌طرف است و معیار فقط شایستگی است."],
    ["روزنامه‌نگارِ منتقد که فساد مالی یک مقام را افشا کرده است", "در قانون الف به نام «مصلحت اکثریت» سانسور و بازداشت می‌شوی.", "در قانون ب آزادی بیان و دادرسی مستقل از تو محافظت می‌کند."],
    ["مؤمنِ سنتی در یک خانوادهٔ مذهبی در محلهٔ قدیمی", "در قانون الف اگر فردا اکثریتِ دیگری قدرت بگیرد، این بار نوبت محدودشدنِ توست!", "در قانون ب آزادی عبادت و سبک زندگیِ تو هم درست مثل بقیه مصون از دخالت دولت است."]
  ];
  h.addEventListener("click", e => {
    const rb = e.target.closest("[data-rule]");
    if (rb) { rule = rb.dataset.rule; h.querySelectorAll("[data-rule]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.rule === rule))); }
    if (e.target.closest("#phil-roll")) {
      const life = LIVES[idx % LIVES.length]; idx++;
      o.innerHTML = `<b>سرنوشت تو پس از برداشتنِ حجابِ جهل:</b> ${life[0]}.<br><b>نتیجهٔ انتخابِ تو:</b> ${rule === "maj" ? life[1] : life[2]}<br><small style="color:var(--ink-3)">این دقیقاً همان منطقی است که پایهٔ «بی‌طرفی دولت» و «تفکیک قوا» در قانون اساسی مدرن است.</small>`;
    }
  });
})();
</script>'''
    },

    'tarikh': {
        'disc': 'tarikh',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان تاریخ ایران">
  <a href="#ds-wstory"><i>۱</i>خطِ زمانِ چرخش قدرت</a>
  <a href="#subs"><i>۲</i>۵ دورهٔ تاریخ</a>
  <a href="#tools"><i>۳</i>ابزارهای تاریخ</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#8A5A2B">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · خطِ زمانِ زنده وسط روایت</span>
    <h2>در ۱۲۰ سال گذشته، چرا چهره‌ها عوض شدند اما قفلِ قدرت باز نشد؟</h2>
    <p class="ds-act-lead">تاریخ فهرستِ سال و اسمِ شاهان نیست؛ نقشهٔ الگوهایی است که اگر نشناسیم، دوباره تکرارشان می‌کنیم. روی هر نقطهٔ عطفِ زیر بزن تا ببینی چه تغییری رخ داد و کدام گرهٔ ساختاری دست‌نخورده ماند:</p>
  </div>
  <div class="ds-lab" id="tar-mini-lab">
    <div class="ds-lab-h"><h3>⏳ خطِ زمانِ زندهٔ ۵ نقطهٔ عطفِ تاریخ معاصر ایران</h3><span class="ds-lab-badge">مشروطه تا امروز</span></div>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-tk="0" aria-pressed="true">۱۲۸۵ · مشروطه</button>
      <button type="button" class="ds-lab-btn" data-tk="1" aria-pressed="false">۱۳۳۲ · کودتا</button>
      <button type="button" class="ds-lab-btn" data-tk="2" aria-pressed="false">۱۳۵۷ · انقلاب</button>
      <button type="button" class="ds-lab-btn" data-tk="3" aria-pressed="false">۱۳۹۸ · آبان خونین</button>
      <button type="button" class="ds-lab-btn" data-tk="4" aria-pressed="false">۱۴۰۱ · زن زندگی آزادی</button>
    </div>
    <div class="ds-lab-out" id="tar-out"></div>
    <div><a class="ds-fbtn pri" href="../simorgh/par/evolution.html">اطلسِ تعاملیِ تحول میز مافیا و ۲۸ جنگ ←</a> <a class="ds-fbtn" href="entries.html#aban-1398-november-2019">پروندهٔ مستند آبان ۹۸ ←</a></div>
  </div>
</section>
<script>
(()=>{
  const E = [
    "<b>۱۲۸۵ — انقلاب مشروطه:</b> نخستین تلاشِ بزرگ ایرانیان برای مهارِ قدرت با «قانون» و مجلس. <b>گرهِ بازمانده:</b> شکاف میان مشروطه‌خواهان مدرن و شبکهٔ سنتی (شیخ فضل‌الله نوری) + مداخلهٔ قدرت‌های خارجی نگذاشت نهادهای مستقل ریشه بدوانند.",
    "<b>۱۳۳۲ — ملی‌شدن نفت و کودتای ۲۸ مرداد:</b> شکستِ ائتلافِ ملیِ شکننده میان جبهه ملی، روحانیتِ سنتی و چپ. <b>گرهِ بازمانده:</b> سرکوبِ احزابِ میانه و سکولار باعث شد تنها شبکهٔ مساجد و محافل زیرزمینی به‌عنوان کانالِ سازماندهی باقی بماند.",
    "<b>۱۳۵۷ — انقلاب و تصرف کامل دولت:</b> ائتلافِ گستردهٔ جامعه شاه را ساقط کرد، اما بدون نهادهای مهارکننده و قانون اساسیِ شفاف، شبکهٔ سازمان‌یافتهٔ مذهبی در دو سال کل میز قدرت را قبضه کرد.",
    "<b>۱۳۹۸ — آبانِ خونین (کشتار دست‌کم ۱٬۵۰۰ نفر):</b> اعتراضِ معیشتیِ سراسری در ده‌ها شهر با قطع کامل اینترنت و شلیک مستقیم سرکوب شد — لحظهٔ ریزشِ کاملِ پایگاهِ اجتماعیِ فرودست از حاکمیت.",
    "<b>۱۴۰۱ — خیزش «زن، زندگی، آزادی»:</b> عبورِ نسلی و فرهنگی از ترسِ فردی و گره‌خوردنِ آزادیِ تن، زنان و زندگی روزمره. <b>درسِ تاریخی:</b> اکثریت جامعه بیدار شده؛ حلقهٔ گمشده هنوز «نهادسازیِ افقی و نقشهٔ روزِ بعد» است."
  ];
  const h = document.getElementById("tar-mini-lab"), o = document.getElementById("tar-out");
  if (!h || !o) return;
  const show = i => { h.querySelectorAll("[data-tk]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.tk) === i))); o.innerHTML = E[i] || E[0]; };
  h.addEventListener("click", e => { const b = e.target.closest("[data-tk]"); if (b) show(Number(b.dataset.tk)); });
  show(0);
})();
</script>'''
    },

    'tabar': {
        'disc': 'tabar',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان تبار و ژنتیک">
  <a href="#ds-wstory"><i>۱</i>افسانه‌زداییِ ژنتیک</a>
  <a href="#subs"><i>۲</i>۸ حوزهٔ تبار</a>
  <a href="#tools"><i>۳</i>ابزارها</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#2E7D5B">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · آزمایشِ زنده وسط روایت</span>
    <h2>آیا «نژادِ خالص» وجود دارد؟ علمِ ژنتیک دربارهٔ مردم ایران چه می‌گوید؟</h2>
    <p class="ds-act-lead">در شبکه‌های اجتماعی هر روز به اسم «نژاد»، «تبار» و «ژن» آدم‌ها را به جان هم می‌اندازند. روی هر باورِ رایج بزن تا عدد و یافتهٔ واقعیِ ژنتیکِ جمعیت را ببینی:</p>
  </div>
  <div class="ds-lab" id="tab-mini-lab">
    <div class="ds-lab-h"><h3>🧬 افسانه‌زداییِ زندهٔ ژنتیک و تبار در ایران</h3><span class="ds-lab-badge">شواهد ژنتیک جمعیت</span></div>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-tb="0" aria-pressed="true">باور ۱: «قوم ما نژاد خالص و جدا دارد!»</button>
      <button type="button" class="ds-lab-btn" data-tb="1" aria-pressed="false">باور ۲: «ازدواج فامیلی مشکلی ندارد»</button>
      <button type="button" class="ds-lab-btn" data-tb="2" aria-pressed="false">باور ۳: «هوش و اخلاق کاملاً ژنتیکی است»</button>
    </div>
    <div class="ds-lab-out" id="tab-out"></div>
  </div>
</section>
<script>
(()=>{
  const T = [
    "<b>واقعیتِ ژنتیک (PLOS Genetics — مهرجویان و همکاران):</b> بیش از ۸۵٪ تنوع ژنتیکی انسان‌ها <i>درونِ</i> هر جمعیت است نه میان قوم‌ها. فلات ایران ده هزار سال چهارراهِ کوچ بوده و ژنومِ همهٔ ایرانیان از آذربایجان و کردستان تا فارس، خوزستان و بلوچستان پیوستگیِ عمیقِ مشترک دارد؛ «نژاد خالص» در زیست‌شناسی افسانه است.",
    "<b>واقعیتِ پزشکی در ایران:</b> پیمایش‌های ژنتیک نشان می‌دهند نرخ ازدواج خویشاوندی در ایران بالاست (حدود ۳۰ تا ۳۸٪) که خطرِ بروز بیماری‌های ژنتیکیِ مغلوب را در فرزندان ۲ تا ۳ برابر بالا می‌برد — اما با مشاوره و آزمایش ژنتیک پیش از ازدواج تقریباً کاملاً قابل پیشگیری است.",
    "<b>واقعیتِ وراثت‌پذیری:</b> حتی صفاتِ دارای سهم ژنتیکی بدون محیطِ مناسب (تغذیه، مدرسه، آرامشِ کودکی) شکوفا نمی‌شوند. ژن «امکان» می‌دهد، نه «سرنوشتِ قفل‌شده»."
  ];
  const h = document.getElementById("tab-mini-lab"), o = document.getElementById("tab-out");
  if (!h || !o) return;
  const show = i => { h.querySelectorAll("[data-tb]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.tb) === i))); o.innerHTML = T[i] || T[0]; };
  h.addEventListener("click", e => { const b = e.target.closest("[data-tb]"); if (b) show(Number(b.dataset.tb)); });
  show(0);
})();
</script>'''
    },

    'zaban': {
        'disc': 'zaban',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های داستان زبان و نشانه">
  <a href="#ds-wstory"><i>۱</i>رمزگشای قاب‌بندی</a>
  <a href="#wiki-library"><i>۲</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۳</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#4F776A">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · آزمایشِ زنده وسط روایت</span>
    <h2>چطور یک واژهٔ مبهم می‌تواند کل واقعیت را وارونه کند؟</h2>
    <p class="ds-act-lead">قدرت فقط با زور کار نمی‌کند؛ با <b>انتخابِ واژه‌ها</b> کار می‌کند. روی هر جملهٔ رسانه‌ایِ زیر بزن تا لایهٔ پنهانِ نشانه‌شناسی و ترجمهٔ بی‌طرفش را ببینی:</p>
  </div>
  <div class="ds-lab" id="zab-mini-lab">
    <div class="ds-lab-h"><h3>🗣️ رمزگشای زندهٔ قاب‌بندی، سانسور و واژه‌های کش‌دار</h3><span class="ds-lab-badge">۴ مثال واقعی</span></div>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-zb="0" aria-pressed="true">«تعدیلِ قیمتِ حامل‌های انرژی»</button>
      <button type="button" class="ds-lab-btn" data-zb="1" aria-pressed="false">«اقداماتِ پیشگیرانه و حفظ نظم»</button>
      <button type="button" class="ds-lab-btn" data-zb="2" aria-pressed="false">«مگر به تشخیصِ مصلحت یا امنیت»</button>
      <button type="button" class="ds-lab-btn" data-zb="3" aria-pressed="false">«دشمنانِ خارجیِ وحدت»</button>
    </div>
    <div class="ds-lab-out" id="zab-out"></div>
  </div>
</section>
<script>
(()=>{
  const Z = [
    "<b>ترفند زبانی:</b> «بهسازیِ نام (Euphemism)» — جایگزین‌کردنِ واژهٔ سردِ فنی به‌جای واقعیتِ ملموس.<br><b>ترجمهٔ بی‌طرف:</b> افزایشِ ناگهانی قیمت بنزین یا برق که مستقیماً قدرت خرید خانوار را پایین می‌آورد.",
    "<b>ترفند زبانی:</b> «حذفِ فاعل و پنهان‌کردن خشونت».<br><b>ترجمهٔ بی‌طرف:</b> بازداشتِ بدون حکم یا برخوردِ قهری با شهروندان — بدون ذکر اینکه چه کسی، با چه مجوزی و با چه هزینه‌ای.",
    "<b>ترفند زبانی:</b> «واژهٔ کش‌دارِ قانونی» — در کارگاه قانون اساسی ایران دقیقاً نشان داده‌ایم چطور یک تبصرهٔ سه-کلمه‌ای کلِ یک اصلِ آزادی را پوچ می‌کند!<br><b>پادزهر:</b> هر واژه در قانون باید مرز دقیق، قاضیِ مستقل و زمانِ محدود داشته باشد.",
    "<b>ترفند زبانی:</b> «دوگانه‌سازیِ ما / دشمن» — هر منتقدِ داخلی به ابزارِ دشمن بیرونی پیوند زده می‌شود تا شنیدنِ درد واقعیِ مردم متوقف شود."
  ];
  const h = document.getElementById("zab-mini-lab"), o = document.getElementById("zab-out");
  if (!h || !o) return;
  const show = i => { h.querySelectorAll("[data-zb]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.zb) === i))); o.innerHTML = Z[i] || Z[0]; };
  h.addEventListener("click", e => { const b = e.target.closest("[data-zb]"); if (b) show(Number(b.dataset.zb)); });
  show(0);
})();
</script>'''
    },

    'miyan': {
        'disc': 'soc',
        'html': '''
<nav class="ds-rail" aria-label="فصل‌های ارتباط رشته‌ها">
  <a href="#ds-wstory"><i>۱</i>کاوشگرِ زنجیرهٔ علم‌ها</a>
  <a href="#subs"><i>۲</i>۹ پلِ میان‌رشته‌ای</a>
  <a href="#tools"><i>۳</i>نقشهٔ جهان دانش</a>
  <a href="#wiki-library"><i>۴</i>کتابخانه و جاهای خالی</a>
  <a href="#ds-story-finale"><i>۵</i>گره‌های ایران و همکاری</a>
</nav>
<section class="ds-act" id="ds-wstory" style="--ac:#9F1239">
  <div class="ds-act-head">
    <span class="ds-act-kicker">فصل ۱ · آزمایشگاهِ زندهٔ پیوندِ علم‌ها</span>
    <h2>چرا هیچ مسئله‌ای در زندگی و ایران فقط مالِ یک رشتهٔ علمی نیست؟</h2>
    <p class="ds-act-lead">در دانشگاه‌ها علم‌ها را در اتاق‌های جدا حبس می‌کنند، اما در زندگی واقعی همه‌چیز به هم وصل است. روی یکی از این ۳ پدیده بزن تا ببینی ۴ علم چطور مثل حلقه‌های یک زنجیر به هم قفل می‌شوند:</p>
  </div>
  <div class="ds-lab" id="miy-mini-lab">
    <div class="ds-lab-h"><h3>🔗 کاوشگرِ زندهٔ پیوندِ ۴ علم در یک پدیده</h3><span class="ds-lab-badge">میان‌رشته‌ای</span></div>
    <div class="ds-lab-btns">
      <button type="button" class="ds-lab-btn" data-mk="0" aria-pressed="true">آسیبِ کودکی (ACEs)</button>
      <button type="button" class="ds-lab-btn" data-mk="1" aria-pressed="false">بی‌اعتمادیِ اجتماعی در ایران</button>
      <button type="button" class="ds-lab-btn" data-mk="2" aria-pressed="false">سانسور و فیلترینگ</button>
    </div>
    <div class="ds-lab-out" id="miy-out"></div>
    <div><a class="ds-fbtn pri" href="roots.html">نقشهٔ کامل ریشه‌یابی آسیب‌ها ←</a> <a class="ds-fbtn" href="../atlas/world.html">نقشهٔ زوم‌پذیر جهان دانش ←</a></div>
  </div>
</section>
<script>
(()=>{
  const M = [
    "<b>۱) اقتصاد:</b> فقر و ناامنی شغلی فشار والدین را بالا می‌برد ← <b>۲) روان‌شناسی:</b> استرس سمیِ کودکی سیستم هشدار مغز را حساس می‌کند ← <b>۳) سلامت و زیست:</b> خطر بیماری قلبی و افسردگی در بزرگسالی بالا می‌رود ← <b>۴) حقوق و سیاست:</b> حمایت از کودک و آموزش والدین یک مسئلهٔ امنیت ملی است.",
    "<b>۱) تاریخ:</b> شکستِ پیاپی اصلاحات و سرکوبِ نهادهای مدنی ← <b>۲) حقوق:</b> نبودِ دادگاهِ مستقل برای حلِ اختلاف ← <b>۳) جامعه‌شناسی:</b> سقوطِ اعتمادِ عمومی به ۱۵٪ و قفل‌شدن همکاری ← <b>۴) اقتصاد:</b> بالا رفتن هزینهٔ معامله و فرار سرمایه.",
    "<b>۱) زبان و نشانه:</b> انحصارِ روایت و دست‌کاری واژه‌ها ← <b>۲) فناوری:</b> فیلترینگ و قطعِ اینترنت ← <b>۳) روان‌شناسی:</b> بی‌حسیِ آموخته‌شده و اضطرابِ خبر ← <b>۴) فلسفه و قانون:</b> حقِ دسترسی آزاد به اطلاعات پایهٔ هر دموکراسی است."
  ];
  const h = document.getElementById("miy-mini-lab"), o = document.getElementById("miy-out");
  if (!h || !o) return;
  const show = i => { h.querySelectorAll("[data-mk]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.mk) === i))); o.innerHTML = M[i] || M[0]; };
  h.addEventListener("click", e => { const b = e.target.closest("[data-mk]"); if (b) show(Number(b.dataset.mk)); });
  show(0);
})();
</script>'''
    },
}

for w, cfg in STORIES.items():
    fp = os.path.join(R, w, 'index.html')
    if not os.path.exists(fp):
        print('MISSING:', fp)
        continue
    s = open(fp, encoding='utf-8').read()
    # Tag body with discipline for Story Finale
    if 'data-ds-disc=' not in s:
        s = re.sub(r'<body([^>]*)>', f'<body\\1 data-ds-disc="{cfg["disc"]}">', s, count=1)
    block = f'{START}{cfg["html"]}{END}'
    if START in s and END in s:
        s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, s, flags=re.S)
    else:
        # Insert cleanly right after hero section or after first </h1> + lead paragraph
        m = re.search(r'</section>', s)
        if m and ('class="hero"' in s[:m.start()] or 'hero' in s[:m.start()]):
            s = s[:m.end()] + '\n' + block + s[m.end():]
        else:
            m2 = re.search(r'<main[^>]*>', s)
            if m2:
                s = s[:m2.end()] + '\n' + block + s[m2.end():]
    open(fp, 'w', encoding='utf-8').write(s)
    print(f'Upgraded {w}/index.html with interactive story & live lab')
