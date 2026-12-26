# کتابچهٔ زندهٔ سبک‌شناسی، رنگ، تایپوگرافی و صدای سینمای دانش‌سرا (`STYLE_BIBLE`)

> **نسخه:** `1.0` · **آخرین به‌روزرسانی:** `2026-12-26`  
> **قانون طلاییِ تنوع (Anti-Repetition Rule):** هیچ دو ویدیوی پشت‌سرهمی در دانش‌سرا نباید **استایل تصویرسازی، پالت رنگ، جفت‌فونت فارسی یا بافت صوتیِ** یکسان داشته باشند. این فایل یک **سند زنده** است و هر دو دستیار (**Claude** و **Antigravity**) موظف‌اند هنگام ساخت ویدیو از آن استفاده کنند و با هر ایدهٔ بصری/صوتیِ تازه، آن را ارتقا دهند.

---

## ۱) قوانینِ کارگردانیِ هنری (برای Claude و Antigravity)

1. **چرخشِ اجباریِ ۴ بُعد:** پیش از ساخت هر قسمت یا فیلم جدید، آخرین قسمت‌های صف (`daneshsara/core/cinema/episodes/` و `master-youtube-queue.json`) را ببین و یک ترکیبِ تازه از **(استایل تصویر + پالت رنگ + جفت‌فونت فارسی + لایهٔ صوتی)** انتخاب کن.
2. **قانونِ حداکثر ۴ رنگ:** هر ویدیو فقط یک پالتِ ۴ رنگ دارد: `bg` (پس‌زمینه)، `primary` (رنگ غالب)، `accent` (نقطهٔ کانونی)، و `ink` (متن با کنتراست بالا برای خواناییِ موبایل).
3. **قانونِ صفر نوشته روی تصویر:** در همهٔ پرامپت‌های انگلیسیِ تصویرسازی، حتماً `9:16 vertical, zero text, no letters, no watermark` قید شود تا تایپوگرافیِ فارسیِ تمیز در لایهٔ ویدیو/پلیر قرار بگیرد.
4. **قانونِ صدای دولایه (Music + Foley):** برای اینکه ویدیو زنده و ملموس شود، موسیقی مینیمال را با یک **صدای محیطیِ واقعی (Foley)** هم‌جنسِ تصویر ترکیب کن (مثلاً صدای پاره/ورق‌زدن کاغذ برای کلاژ، خش‌خش ماژیک برای دفترچه، صدای باران یا فنجان چای برای آبرنگ).
5. **قاعدهٔ آپگریدِ مداوم:** بعد از هر ۴ تا ۶ ویدیوی جدید یا پس از جلسهٔ نقدِ هفتگی، دست‌کم یک سبک، پالتِ رنگ، حرکتِ دوربین یا ترفندِ تایپوگرافیِ تازه به این فایل اضافه و در بخش «تاریخچهٔ ارتقا» ثبت شود.

---

## ۲) کتابخانهٔ ۱۶ استایلِ بصری (۸ پایه + ۸ سبکِ پیشرفته)

### الف) ۸ استایلِ پایه (متصل به موتور `core/cinema-player.js`)

| کد سبک | نام فارسی | پالت رنگ (`bg · primary · accent · ink`) | فونت فارسی (تیتر + متن) | صدا و افکت | فرمول پرامپت (`9:16`, zero text) |
| --- | --- | --- | --- | --- | --- |
| `paper-collage` | کلاژ کاغذی دست‌ساز | `#F4EFE6 · #C85A32 · #2A5C6B · #1E1B18` | `Lalezar` + `Vazirmatn` | `felt-piano` + صدای کاغذ | `Handmade analog editorial paper collage, torn textured kraft and cream paper cutouts, soft drop shadows, tactile craft, 9:16 vertical, zero text` |
| `clay-stopmotion` | خمیریِ مهربان (استاپ‌موشن) | `#FAF2E8 · #E07A5F · #3D405B · #232323` | `Marhey` + `Estedad` | `rain-breath` + بافت نرم | `Cozy handmade pastel polymer clay stop-motion diorama, gentle sculpted miniature figure, soft warm studio lighting, subtle fingerprints texture, 9:16 vertical, zero text` |
| `watercolor-tale` | آبرنگیِ گرمِ ایرانی | `#FCF8F0 · #1F6F78 · #E88D67 · #1C252C` | `El Messiri` + `Vazirmatn` | `kalimba-warm` + آب/نسیم | `Warm hand-painted watercolor and gouache storybook illustration on textured cream cotton paper, blooming turquoise apricot and indigo washes, 9:16 vertical, zero text` |
| `notebook-doodle` | دفترچهٔ شطرنجی و ماژیک | `#FBF8EE · #F2C14E · #D95D39 · #1E242B` | `Baloo Bhaijaan 2` + `Estedad` | `tick-focus` + خش‌خش ماژیک | `Cozy editorial illustration on warm cream graph-paper notebook page, expressive ink doodles with yellow and coral highlighter strokes, sticky notes, 9:16 vertical, zero text` |
| `linocut-woodblock` | چاپ لینولئومِ قصه‌گو | `#F6F1E3 · #1B4965 · #B84A39 · #151515` | `Lalezar` + `Mikhak` | `dramatic-pulse` + بافت چاپ | `Bold two-tone artisanal linocut woodblock print on warm ivory paper, deep teal and terracotta carved lines, poetic editorial printmaking, 9:16 vertical, zero text` |
| `modern-miniature` | مینیاتور مدرنِ تخت | `#F7F1E1 · #0F6E6E · #D4A03E · #1E2B2B` | `Gulzar` + `Vazirmatn` | `hopeful-strings` + سه‌تار آرام | `Contemporary flat Persian miniature art style, delicate geometric turquoise garden and golden birds, warm minimalist storytelling, 9:16 vertical, zero text` |
| `kinetic-data-craft` | اینفوگرافیک کاغذیِ جان‌دار | `#F5F2EB · #A8481A · #264653 · #1B1B1B` | `Estedad` (ExtraBold) + `Vazirmatn` | `felt-piano` + کلیکِ کاغذ | `Tactile layered papercut diorama of everyday economy and life objects, crisp studio shadows, clean warm editorial craft, 9:16 vertical, zero text` |
| `shadow-lantern` | سایه‌بازی و فانوسِ خیال | `#0F172A · #1E293B · #F59E0B · #F8FAFC` | `Gulzar` + `Estedad` | `dramatic-pulse` + شعله/شب | `Poetic shadow-puppet theater lit by a warm amber lantern casting dramatic gentle silhouettes on indigo night wall, cinematic warmth, 9:16 vertical, zero text` |

### ب) ۸ استایلِ پیشرفته و متمایز (نسل ۲ — برای تنوعِ چشمگیرتر در ویدیوهای جدید)

| کد سبک | نام فارسی | پالت رنگ (`bg · primary · accent · ink`) | فونت فارسی (تیتر + متن) | صدا و افکت | فرمول پرامپت (`9:16`, zero text) |
| --- | --- | --- | --- | --- | --- |
| `risograph-print` | چاپ ریسوگرافِ مجله‌ای | `#F5EFE6 · #E84A5F · #1D3557 · #1A1A1A` | `Lalezar` + `Vazirmatn` | لو-فای مینیمال + صدای ورق‌زدن | `Editorial risograph print illustration, subtle halftone grain, slightly misaligned fluorescent coral and Prussian blue ink layers on cream uncoated paper, 9:16 vertical, zero text` |
| `felt-embroidery` | نمد و گلدوزیِ دست‌دوز | `#FAF3E0 · #D97757 · #4A7C59 · #2F3E46` | `Marhey` + `Estedad` | گیتار آکوستیک گرم / کالیمبا | `Handmade wool felt and embroidery hoop art scene, visible stitched threads and soft textile fibers, warm studio light, comforting craft aesthetic, 9:16 vertical, zero text` |
| `cyanotype-blueprint` | سیانوتایپ و نقشهٔ آبیِ علمی | `#0B2545 · #134074 · #8DA9C4 · #EEF4ED` | `Estedad` (Bold) + `Vazirmatn` | سینثِ آرام + صدای مداد/خط‌کش | `Artisanal Prussian blue cyanotype botanical and scientific blueprint print, delicate white sun-exposed silhouettes and fine technical lines on textured paper, 9:16 vertical, zero text` |
| `charcoal-gold` | زغال و ورقِ طلا (تأمل و فلسفه) | `#141414 · #2B2B2B · #D4AF37 · #F2EDE4` | `Gulzar` + `Vazirmatn` | ویولن‌سل تک‌نوازی / پیانوی عمیق | `Expressive charcoal drawing on dark textured paper with a single delicate kintsugi gold-leaf accent, dramatic chiaroscuro lighting, poetic minimalism, 9:16 vertical, zero text` |
| `botanical-ink` | دایرةالمعارفِ گیاه‌شناسیِ کلاسیک | `#F4ECD8 · #2D4A3E · #8C4A32 · #1E1E1E` | `Amiri` + `Mikhak` | صدای طبیعت ملایم + پیانو | `Vintage 19th-century botanical encyclopedia ink engraving with delicate muted watercolor washes on aged parchment paper, scientific calm elegance, 9:16 vertical, zero text` |
| `bauhaus-poster` | پوستر هندسیِ باهاوس | `#F7F3E9 · #D62828 · #003049 · #FCBF49` | `Lalezar` + `Estedad` | پرکاشن ریتمیکِ کوتاه + کلیک | `Modernist Bauhaus geometric editorial poster art, bold clean circles arches and triangles in muted crimson navy and ochre on warm paper grain, 9:16 vertical, zero text` |
| `ceramic-tile` | کاشی و لعابِ ایرانی | `#F8F4EC · #0E7C7B · #17BEBB · #D49A3A` | `El Messiri` + `Vazirmatn` | سه‌تار یا قانونِ مینیمال | `Hand-painted Persian glazed ceramic tile illustration, subtle crackle glaze texture, turquoise lapis and saffron motifs, warm sunlit courtyard mood, 9:16 vertical, zero text` |
| `modern-ukiyoe` | چاپ چوبیِ مدرن (اوکی‌یوئه) | `#F3E9DC · #264653 · #E76F51 · #E9C46A` | `Gulzar` + `Mikhak` | فلوت چوبی + صدای موج/باد | `Contemporary Japanese ukiyo-e woodblock print illustration, flowing stylized waves and serene figures, subtle washi paper fibers, calm indigo and persimmon palette, 9:16 vertical, zero text` |

---

## ۳) بانکِ لینک‌های مرجعِ رایگان (برای الهام و ارتقای مداوم)

### تصویرسازی، انیمیشن و قاب‌بندی
- [TED-Ed Animations](https://ed.ted.com/) — تنوعِ بی‌نظیرِ استایل‌های انیمیشنِ آموزشیِ کوتاه
- [It's Nice That](https://www.itsnicethat.com/) — تصویرسازی و انیمیشن معاصر
- [FilmGrab](https://film-grab.com/) — قاب‌بندی و نورپردازیِ سینمایی
- [The Public Domain Review](https://publicdomainreview.org/) — حکاکی‌ها و تصاویر علمیِ تاریخیِ آزاد

### ترکیب رنگ
- [Sanzo Wada — Dictionary of Color Combinations](https://sanzo-wada.dmbk.io/) — ترکیب‌های رنگ تاریخی و هنری
- [Color Hunt](https://colorhunt.co/) — پالت‌های آماده بر اساس حال‌وهوا
- [Coolors Trending](https://coolors.co/palettes/trending) — ساخت سریع پالت‌های متعادل

### فونت‌های فارسیِ آزاد (برای زیرنویس و تیتر)
- [Google Fonts — Arabic/Persian](https://fonts.google.com/?subset=arabic) (`Vazirmatn`, `Lalezar`, `Gulzar`, `Marhey`, `Baloo Bhaijaan 2`, `Amiri`, `El Messiri`)
- [Vazirmatn (GitHub)](https://github.com/rastikerdar/vazirmatn)
- [Estedad (GitHub)](https://github.com/aminabedi68/Estedad)
- [Mikhak (GitHub)](https://github.com/aminabedi68/Mikhak)

### موسیقی و افکتِ صوتیِ بی‌کپی‌رایت (YouTube-Safe)
- [Pixabay Music](https://pixabay.com/music/)
- [Freesound](https://freesound.org/)
- [Incompetech (Royalty-Free by Feel)](https://incompetech.com/music/royalty-free/music.html)

### قصه‌گوییِ بصری و داده
- [The Pudding](https://pudding.cool/) — الگوی روایتِ بصری و حرکتِ معنادار

---

## ۴) دستورالعملِ ریتم و تنوعِ حرکتی (Motion & Pacing)

برای اینکه ویدیوها فقط «اسلایدِ ثابت» نباشند، در هر ویدیو یکی از این ریتم‌های حرکتی را متناسب با سبک انتخاب کن:
- **Ken Burns آرام (`zoom-in` / `pan`):** مناسبِ `watercolor-tale`، `charcoal-gold`، `modern-ukiyoe`
- **استاپ‌موشنِ پله‌ای (`stepped 8–12fps feel`):** مناسبِ `clay-stopmotion`، `paper-collage`، `felt-embroidery`
- **تایپوگرافیِ کوبنده (`kinetic punch`):** مناسبِ `bauhaus-poster`، `risograph-print`، `notebook-doodle`
- **آشکارسازیِ نوری (`lantern / spotlight reveal`):** مناسبِ `shadow-lantern`، `cyanotype-blueprint`، `ceramic-tile`

---

## ۵) تاریخچهٔ ارتقا (`Upgrade Log`)

| نسخه | تاریخ | چه چیزی اضافه/ارتقا شد؟ |
| --- | --- | --- |
| `1.0` | `2026-12-26` | ایجاد نسخهٔ اولیه با ۱۶ سبکِ بصری (۸ پایه + ۸ نسل دوم)، پالت‌های ۴رنگی، جفت‌فونت‌های فارسی، لایهٔ صوتی دولایه (Music + Foley)، لینک‌های مرجع رایگان و قانونِ عدم‌تکرار. |
