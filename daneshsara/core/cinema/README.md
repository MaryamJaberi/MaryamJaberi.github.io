# کارخانهٔ کم‌توکنِ ویدیوهای «سینمای دانش‌سرا» (راهنمای مشترک Antigravity + Claude)

این پوشه موتورِ مشترکِ تولید ویدیوهای کوتاهِ عمودی (`۹:۱۶` برای یوتیوب شورتس، اینستاگرام ریلز و تماشای مستقیم داخل دانش‌سرا) است.

## چرا این ساختار مصرف توکن را ۹۰٪ کم می‌کند؟
- هیچ‌وقت دیگر لازم نیست برای هر ویدیو یک صفحهٔ HTML پانصدخطی بنویسیم.
- **یک موتور واحد** ([`core/cinema.html`](../cinema.html) + [`core/cinema-player.js`](../cinema-player.js)) همهٔ قسمت‌ها را با آدرس `core/cinema.html?ep=<slug>` پخش می‌کند و همان قابلیت‌های کامل را دارد:
  - ۸ استایل بصری متفاوت (کلاژ کاغذی، خمیری، آبرنگی، دفترچه و ماژیک، چاپ لینولئوم، مینیاتور مدرن، اینفوگرافیک کاغذی، سایه‌بازی)
  - ۵ حالت موسیقیِ ساخته‌شده در مرورگر (بدون نیاز به فایل MP3)
  - زیرنویس فارسیِ سینمایی + آینهٔ ۳۰ ثانیه‌ایِ همدلانه
  - دکمهٔ یک‌کلیک **«🎬 ضبط و دانلود ویدیو (۹:۱۶ .webm)»** برای انتشار مستقیم در یوتیوب و ریلز
- هر قسمتِ جدید **فقط یک فایل JSON کوتاه (~۴۰ خط)** در `daneshsara/core/cinema/episodes/<slug>.json` + **۴ فریم تصویر `۹:۱۶`** در `daneshsara/core/media/cinema/<slug>/s1.jpg..s4.jpg` است!

---

## تقسیم کارِ سریع میان Claude و Antigravity (بدون تداخل و دوباره کاری!)

### نقش Claude (نویسندگی، استوری‌تلینگ و JSON — خیلی سریع و کم‌توکن):
1. پیش از انتخاب سبک، رنگ، صدا و روایت، حتماً [`STYLE_BIBLE.md`](./STYLE_BIBLE.md) (به‌ویژه **بخش ۴.۵: الگوی ۴ پرده‌ایِ تمثیلِ حسی + وضوحِ مفهومی**) و [`LEARNINGS.md`](./LEARNINGS.md) (دانش‌نامهٔ زندهٔ بازخوردهای یوتیوب) را بخوان تا هم دو ویدیوی پشت‌سرهم استایل/پالت/فونت/صدای تکراری نداشته باشند، هم از آمار و کامنت‌های واقعیِ ویدیوهای قبلی یاد بگیری، و هم هر ویدیو **تمثیلِ ملموسِ قبل/بعد و بیت‌های کوتاه** را با **توضیحِ شفافِ مکانیزمِ علمی و یک قدمِ عملی** ترکیب کند.
2. اول `toMake` در [`lenses.json`](./lenses.json) را ببین: ویدیوهای اجتماعی که جفت فردی‌شان آماده است (قانون ۷ در `YOUTUBE_OS.md`). اگر خالی بود، از جدول «صف ۱۲ قسمت» پایین یکی را بردار. نگاه ویدیو را مشخص کن و نام ویدیوی اجتماعی را در `social` همان فایل بنویس.
3. یک فایل جدید در `daneshsara/core/cinema/episodes/<slug>.json` مطابق قالب زیر بساز.
4. در هر صحنه (`scenes`) حتماً فیلد `imagePrompt` را دقیق (به انگلیسی، بدون متن روی تصویر، نسبت `9:16`، منطبق با یکی از سبک‌های `STYLE_BIBLE.md`) بنویس و `artStatus` را روی `"needs-art"` بگذار.
5. `python daneshsara/build/cinema_build.py` را اجرا کن.
   - **نکتهٔ مهم:** حتی *پیش* از ساخته‌شدن تصاویر، قسمتِ جدید همین الان در `core/cinema.html?ep=<slug>` با پوسترهای تایپوگرافیِ متحرکِ اختصاصیِ همان استایل پخش می‌شود!

> **نوشته‌ها هرگز پایین قاب نباشند.** اندازهٔ جای امن در [`STYLE_BIBLE.md`](./STYLE_BIBLE.md) است و `cinema-player.js` آن را خودش رعایت می‌کند؛ `imagePrompt` را طوری بنویس که سوژه در نیمهٔ پایینیِ تصویر باشد و بالای آن خلوت بماند.

### نقش Antigravity (تولید ۴ تصویر هنری موازی + بهینه‌سازی + انتشار):
1. فایل‌های `episodes/*.json` را که `"artStatus": "needs-art"` دارند می‌خواند.
2. با ابزار `image-generator` هر ۴ فریم را **در یک نوبت به‌صورت موازی** تولید می‌کند.
3. تصاویر را در `daneshsara/core/media/cinema/<slug>/s1.jpg..s4.jpg` می‌گذارد و `artStatus` را به `"ready"` تغییر می‌دهد.
4. `node daneshsara/build/render_cinema_mp4.mjs <slug>` و سپس `python daneshsara/build/cinema_build.py` را اجرا می‌کند:
   - فایل `.mp4` فارسی (`film/<slug>-fa.mp4`) را می‌سازد،
   - خودکار `film/index.html` (گالری یکپارچهٔ همهٔ ویدیوها)، `core/cinema-episodes.json` (پخش خودکار کنار صفحهٔ مرتبط از طریق `core/cinema-embed.js`) و `master-youtube-queue.json` (صف یوتیوب و پلی‌لیست‌ها) را همگام می‌کند.
   - **قانون مشترک برای هر دو مسیر (ویدیوهای `build/films/` کلاد و ویدیوهای `core/cinema/episodes/`):** همهٔ ویدیوها باید صددرصد فارسی باشند، نام استایل در رابط کاربری عمومی نمایش داده نشود، دکمهٔ ضبط یوتیوب فقط در حالت `?studio=1` باشد، و هر ویدیو هم در `film/index.html` و هم کنار صفحهٔ محتواییِ مرتبطش نمایش داده شود.

---

## ۸ استایل رسمی (`style` در JSON) و حال‌وهوای صدا (`audio`)

| `style` | نام فارسی | `audio` پیشنهادی | فرمولِ پرامپتِ تصویر (`9:16`, NO text on image) |
|---|---|---|---|
| `paper-collage` | کلاژ کاغذی دست‌ساز | `felt-piano` | `Handmade analog editorial paper collage, torn textured kraft & cream paper cutouts, soft drop shadows, tactile craft, 9:16 vertical, zero text` |
| `clay-stopmotion` | خمیریِ مهربان (استاپ‌موشن) | `rain-breath` | `Cozy handmade pastel polymer clay stop-motion diorama, gentle sculpted miniature figure, soft warm studio lighting, fingerprints texture, 9:16 vertical, zero text` |
| `watercolor-tale` | آبرنگیِ گرمِ ایرانی | `kalimba-warm` | `Warm hand-painted watercolor and gouache storybook illustration on textured cream cotton paper, blooming turquoise apricot and indigo washes, 9:16 vertical, zero text` |
| `notebook-doodle` | دفترچهٔ شطرنجی و ماژیک | `tick-focus` | `Cozy editorial illustration on warm cream graph-paper notebook page, expressive ink doodles with yellow and coral highlighter strokes, sticky notes, 9:16 vertical, zero text` |
| `linocut-woodblock` | چاپ لینولئومِ قصه‌گو | `dramatic-pulse` | `Bold two-tone artisanal linocut woodblock print on warm ivory paper, deep teal and terracotta carved lines, poetic editorial printmaking, 9:16 vertical, zero text` |
| `modern-miniature` | مینیاتور مدرنِ تخت | `hopeful-strings` | `Contemporary flat Persian miniature art style, delicate geometric turquoise garden and golden birds, warm minimalist storytelling, 9:16 vertical, zero text` |
| `kinetic-data-craft` | اینفوگرافیک کاغذیِ جان‌دار | `felt-piano` | `Tactile layered papercut diorama of everyday economy objects, soft studio shadows, clean warm editorial craft, 9:16 vertical, zero text` |
| `shadow-lantern` | سایه‌بازی و فانوسِ خیال | `dramatic-pulse` | `Poetic shadow-puppet theater lit by a warm amber lantern casting dramatic gentle silhouettes on indigo night wall, cinematic warmth, 9:16 vertical, zero text` |

---

## قالب دقیقِ فایل JSON یک قسمت (`episodes/<slug>.json`)

```json
{
  "slug": "example-slug",
  "order": 5,
  "artStatus": "needs-art",
  "layer": "لایهٔ ۲ · اقتصاد ایران",
  "style": "kinetic-data-craft",
  "styleLabel": "اینفوگرافیک کاغذیِ جان‌دار",
  "audio": "felt-piano",
  "accent": "#A8481A",
  "title": "تیتر کوتاه و انسانیِ قسمت",
  "subtitle": "زیرتیترِ یک‌جمله‌ایِ صمیمی که حسِ مخاطب را لمس کند",
  "targetPage": "../iran/economy-banks.html",
  "targetLabel": "ورود به کارگاه تورم و بانک‌ها ←",
  "secondaryPage": "../iran/index.html",
  "secondaryLabel": "ویکی ایران",
  "mirror": {
    "title": "آینهٔ ۳۰ ثانیه‌ای: این حس الان برای تو چطور است؟",
    "prompt": "یک جملهٔ کوتاه که به کاربر کمک کند وضعیت خودش را نام‌گذاری کند.",
    "options": [
      { "label": "گزینهٔ ۱", "reply": "پاسخ همدلانه، کوتاه و کاربردی با یک قدم ساده." },
      { "label": "گزینهٔ ۲", "reply": "پاسخ همدلانهٔ دوم." },
      { "label": "گزینهٔ ۳", "reply": "پاسخ همدلانهٔ سوم." }
    ]
  },
  "scenes": [
    {
      "dur": 10,
      "img": "s1.jpg",
      "tag": "پردهٔ ۱ · شروع حس",
      "line": "حداکثر ۱۲ تا ۱۸ کلمه؛ صمیمی، روشن و قابل‌خواندن در ۴ ثانیه روی موبایل.",
      "sub": "یک خطِ مکملِ کوتاه‌تر زیر جملهٔ اصلی.",
      "imagePrompt": "Detailed English visual prompt in 9:16 vertical ratio, zero text, zero letters."
    }
  ]
}
```

---

## صف ۱۲ قسمت (وضعیت همکاری)

| # | `slug` | موضوع | استایل | وضعیت | مسئول پیشنهادی |
|---|---|---|---|---|---|
| ۱ | `guilt-collage` | حسِ گناهِ کاشته‌شده | `paper-collage` | ✅ آماده (`ready`) | Antigravity |
| ۲ | `body-alarm` | مغز در حالت هشدار (بدن و اضطراب) | `clay-stopmotion` | ✅ آماده (`ready`) | Antigravity |
| ۳ | `healthy-boundaries` | مرز گذاشتن یعنی طرد کردن نیست | `watercolor-tale` | ✅ آماده (`ready`) | Antigravity |
| ۴ | `trade-dopamine` | تلهٔ رویافروشی، ترید و دوپامین قمار | `notebook-doodle` | ✅ آماده (`ready`) | Antigravity |
| ۵ | `inflation-pocket` | چرا جیبت هر ماه سبک‌تر می‌شود؟ | `kinetic-data-craft` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۶ | `sinking-land` | زمینی که زیر پایمان پایین می‌رود (آب و فرونشست) | `linocut-woodblock` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۷ | `blackout-winter` | چرا تابستان برق می‌رود و زمستان گاز؟ | `shadow-lantern` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۸ | `silence-trap` | تلهٔ سکوت: وقتی اکثریت فکر می‌کند تنهاست | `shadow-lantern` | لازم نیست؛ `crowd` همین موضوع است | — |
| ۹ | `century-table` | داستان ۱۰۰ سالهٔ یک میز (تحول مافیا) | `linocut-woodblock` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۱۰ | `five-birds` | هستهٔ ۵ نفره: سی‌مرغ قهرمان تک‌نفره نمی‌خواهد | `modern-miniature` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۱۱ | `plain-constitution` | قانون اساسی یعنی قراردادِ نان‌وآبِ تو | `notebook-doodle` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |
| ۱۲ | `mahalleh-hands` | سفرهٔ محله + دیده‌بان محله: دستِ هم را بگیریم | `watercolor-tale` | ⏳ نوبت بعدی | Claude (JSON) → Antigravity (Art) |

**ویدیوهای آماده در `film/`:** ده مفهوم زیر جداگانه به شکل MP4 فارسی و انگلیسی ساخته شده‌اند (`build/films/`)، پس قسمت تازه‌ای با همین موضوع‌ها لازم نیست: گازلایتینگ، خوگیری، حافظهٔ کاذب، خودشیفتگی و کنترل، تقویت نامنظم، نشخوار فکری، درماندگی و کنترل، تحریف ترجیحات (نزدیک به ردیف ۸)، مدل شلینگ، غار افلاطون.
