# کتابچهٔ زندهٔ سبک‌شناسی، رنگ، تایپوگرافی و صدای سینمای دانش‌سرا (`STYLE_BIBLE`)

> **نسخه:** `1.4` · **آخرین به‌روزرسانی:** `2026-12-26`  
> **سندِ مکملِ اجباری:** پیش از ساخت هر ویدیوی جدید، [`LEARNINGS.md`](./LEARNINGS.md) (دانش‌نامهٔ زندهٔ بازخوردهای یوتیوب، مشترکِ Claude و Antigravity) را هم بخوان تا از آمار و کامنت‌های واقعیِ ویدیوهای قبلی یاد بگیری.  
> **قانون طلاییِ تنوع (Anti-Repetition Rule):** هیچ دو ویدیو یا صفحهٔ تعاملیِ پشت‌سرهمی در دانش‌سرا نباید **استایل تصویرسازی/UI، پالت رنگ، جفت‌فونت فارسی یا بافت صوتیِ** یکسان داشته باشند. این فایل یک **سند زنده** است و هر دو دستیار (**Claude** و **Antigravity**) موظف‌اند هنگام ساخت ویدیو و طراحی UI/UX از آن استفاده کنند و با هر ایدهٔ بصری/تعاملیِ تازه، آن را ارتقا دهند.

---

## ۱) قوانینِ کارگردانیِ هنری (برای Claude و Antigravity)

1. **چرخشِ اجباریِ ۴ بُعد:** پیش از ساخت هر قسمت یا فیلم جدید، آخرین قسمت‌های صف (`daneshsara/core/cinema/episodes/` و `master-youtube-queue.json`) را ببین و یک ترکیبِ تازه از **(استایل تصویر + پالت رنگ + جفت‌فونت فارسی + لایهٔ صوتی)** انتخاب کن.
2. **قانونِ حداکثر ۴ رنگ:** هر ویدیو فقط یک پالتِ ۴ رنگ دارد: `bg` (پس‌زمینه)، `primary` (رنگ غالب)، `accent` (نقطهٔ کانونی)، و `ink` (متن با کنتراست بالا برای خواناییِ موبایل؛ دست‌کم `4.5:1` روی `bg`).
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
| `bauhaus-poster` | پوستر هندسیِ باهاوس | `#F7F3E9 · #D62828 · #FCBF49 · #003049` | `Lalezar` + `Estedad` | پرکاشن ریتمیکِ کوتاه + کلیک | `Modernist Bauhaus geometric editorial poster art, bold clean circles arches and triangles in muted crimson navy and ochre on warm paper grain, 9:16 vertical, zero text` |
| `ceramic-tile` | کاشی و لعابِ ایرانی | `#F8F4EC · #17BEBB · #D49A3A · #0E7C7B` | `El Messiri` + `Vazirmatn` | سه‌تار یا قانونِ مینیمال | `Hand-painted Persian glazed ceramic tile illustration, subtle crackle glaze texture, turquoise lapis and saffron motifs, warm sunlit courtyard mood, 9:16 vertical, zero text` |
| `modern-ukiyoe` | چاپ چوبیِ مدرن (اوکی‌یوئه) | `#F3E9DC · #E76F51 · #E9C46A · #264653` | `Gulzar` + `Mikhak` | فلوت چوبی + صدای موج/باد | `Contemporary Japanese ukiyo-e woodblock print illustration, flowing stylized waves and serene figures, subtle washi paper fibers, calm indigo and persimmon palette, 9:16 vertical, zero text` |

### ج) پکیج‌های دومِ همین سبک‌ها (نسخهٔ `1.2`، با رنگ‌های واقعیِ سانزو وادا)

هر سبک می‌تواند چند پکیج داشته باشد. این چهار پکیج در ویدیوهای صفحهٔ «ترک عادت بد» ساخته و دیده شده‌اند. عددِ ستون دوم، شمارهٔ ترکیب در کتاب وادا است.

| کد سبک | وادا | پالت رنگ (`bg · primary · accent · ink`) | فونت (تیتر + متن) | موسیقی + صدای واقعی | حرکتِ ویژه | نمونه |
| --- | --- | --- | --- | --- | --- | --- |
| `clay-stopmotion` | 303 | `#FBE6A0 · #B6BFC1 · #F15A30 · #253122` | `Marhey` + `Estedad` | ماریمبا + تیک‌تاک ساعت، شیشه، مداد | ۱۰ حرکت در ثانیه؛ یک «نوار نیرو»ی خمیری که خالی می‌شود | `film/less-fa.mp4` |
| `felt-embroidery` | 325 | `#112F2C · #E2B540 · #DA525D · #FBE6A0` | `Gulzar` + `Mikhak` | جعبهٔ موسیقی + باران، پارچه، قیچی | دوربین راهِ دوخته‌شده را دنبال می‌کند؛ کوکِ متحرک زیر تیتر | `film/middle-fa.mp4` |
| `risograph-print` | 276 | `#FDD4BD · #F37F94 · #AFD472 · #111314` | `Lalezar` + `Vazirmatn` | پیانوی الکتریک + کاغذ و ورق زدن | پاره شدنِ کاغذ از پایین به بالا؛ سایهٔ صورتیِ جابه‌جا زیر تیتر | `film/fresh-fa.mp4` |
| `cyanotype-blueprint` | 151 | `#064F6E · #064F6E · #F99D1B · #F5ECC2` | `El Messiri` + `Estedad` | زنگِ شیشه‌ای + شب و جیرجیرک، مداد | ظاهر شدنِ چاپ در نور؛ راه‌ها با خط‌چین کشیده می‌شوند | `film/room-fa.mp4` |

**دستور ساخت:** دو تصویر از یک صحنه بساز (پیش و پس از تغییر) و دوربین را میانشان حرکت بده؛ تغییر خودش مفهوم را نشان می‌دهد. جزئیات و پرامپت‌های کامل در `daneshsara/build/films/craft/README.md` است.

**بررسی خودکار:** `python3 daneshsara/build/films/craft/check.py` اگر دو ویدیوی پشت‌سرهمِ آن پوشه سبک، پالت، فونت یا صدای یکسان داشته باشند، یا متن کم‌کنتراست باشد، خطا می‌دهد.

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

### پیوند صدا و تصویر (سینستزیا، نسخهٔ `1.3`)

موسیقی پس‌زمینه نیست؛ هر نُت در تصویر دیده می‌شود و هر حرکتِ مهمِ تصویر شنیده می‌شود. بیشتر آدم‌ها، حتی بدون سینستزیا، صدای زیر را با «بالا، کوچک و روشن» و صدای بم را با «پایین، بزرگ و تیره» جور می‌دانند (تناظر میان‌حسی؛ مرور Spence، ۲۰۱۱).

| صدا | تصویر |
| --- | --- |
| زیر یا بم بودن | بالا یا پایین، و کوچک یا بزرگ |
| بلندی | اندازه و پررنگی |
| خاموش شدن نُت | محو شدن شکل، با همان سرعت |
| چپ یا راست بودن صدا | همان سمت قاب |
| خارج از کوک و نامنظم | کج، لرزان، افتاده |

**قاعده‌ها:** (۱) شکلِ هر نُت از جنس همان سبک است: گلولهٔ خمیر، کوک نخ، لکهٔ هاف‌تُن، نور. (۲) پیوند باید خودِ مفهوم را بگوید، نه تزئین باشد. (۳) سکوت هم معنا دارد. (۴) شکل‌ها روی متن نمی‌آیند.

| ویدیو | پیوند |
| --- | --- |
| `less` | هر نُت یک تکه از نیرو است که سمت شیرینی می‌پرد؛ نوار خالی و ملودی بم می‌شود، بعد سکوت. پس از تغییر، نُت‌ها سبک روی نوار می‌پرند. |
| `middle` | ملودی از روی بلندی راه خوانده می‌شود و هر نُت یک کوک است. وسط راه نُت‌ها خارج از کوک‌اند و کوک‌ها کج؛ هر پرچم یک زنگ دارد. |
| `fresh` | آکوردها روی کاغذ چاپ می‌شوند: پیش از پاره شدن از بالا می‌ریزند، بعد از پایین باز می‌شوند. جوانه سه نُت بالارونده دارد. |
| `room` | گوشی و کتاب هر کدام صدا دارند؛ هر چه نزدیک‌تر، بلندتر و موجش بزرگ‌تر. چهار نُت، چهار شیشهٔ پنجره را روشن می‌کنند. |

### ۴.۵) معماری روایتِ ترکیبی: تمثیلِ حسی + وضوحِ مفهومی (تبادل مهارت Claude ↔ Antigravity، نسخهٔ `1.4`)

به‌پیشنهاد مریم (۲۰۲۶-۱۲-۲۶)، از این نسخه به بعد **هر دو دستیار (Claude و Antigravity)** دو نقطهٔ قوتِ یکدیگر را در هر ویدیوی جدید ترکیب می‌کنند تا بیننده هم مفهوم را **در بدن و چشمش حس کند** و هم در پایانِ ۳۰ ثانیه **دقیق بفهمد چرا مغز یا جامعه این کار را می‌کند**:

1. **چه چیزی را Antigravity از Claude می‌گیرد (تمثیلِ ملموس، ضرباهنگ کوتاه و تغییرِ قابل‌دیدن):**
   - **تمثیلِ روزمرهٔ قبل/بعد (Before → Swap → After):** به‌جای نمادهای کلی، یک صحنهٔ ملموس و آشنا انتخاب کن (شیرینی روی میز در برابر شیرینی در کابینت؛ گوشی کنار بالش در برابر گوشی کنار در؛ کوکِ شلِ وسطِ مسیر در برابر پرچم‌های کوتاه) تا **خودِ تغییرِ تصویر** نصفِ مفهوم را بدون سخنرانی بگوید.
   - **بیت‌های کوتاهِ ۲ تا ۷ کلمه‌ای (نه پاراگراف!):** متن روی صفحه مثل نفس و مکثِ سینما باشد (`شیرینی، کنار دستت است.` / `نگاهش نمی‌کنی.` / `همهٔ نیرویت رفت برای نگاه نکردن.`)، نه یک جملهٔ بلندِ ۲۲ کلمه‌ای.
   - **سینستزیا و صدای واقعی (Foley):** صدای واقعیِ همان صحنه (شیشه، قیچی، ورق‌زدن، مداد، کوبش قلب) را به حرکتِ تصویر وصل کن.

2. **چه چیزی را Claude از Antigravity می‌گیرد (وضوحِ مفهومی، چراییِ علمی و کاربردِ مستقیم):**
   - **پردهٔ روشنِ «چرا مغز این کار را می‌کند؟» (Explicit Mechanism Beat):** بعد از پیچشِ تمثیل، فقط به شعر یا کنایه بسنده نکن! حتماً در **یک بیتِ شفاف و بدون اصطلاحاتِ خشک** سازوکارِ واقعیِ پشتِ آن را بگو تا مخاطب فقط حسِ قشنگ نگیرد، بلکه **بفهمد** (مثلاً: *«اراده‌ات ضعیف نیست؛ هر بار چشمت به نشانه می‌افتد، مدارِ خواستن در مغز دوباره روشن می‌شود»* یا *«شرم سیستمِ تهدیدِ مغز را فعال می‌کند و یادگیری را قفل می‌کند»*).
   - **نام‌گذاریِ دقیق + پیوند به دردِ واقعیِ زندگی:** نام علمیِ مفهوم و منبع/پژوهشگر را شفاف بگو و آن را به موقعیت واقعیِ امروزِ مخاطب (کار، رابطه، خواب، استرس یا جامعه) گره بزن.
   - **یک قدمِ عملیِ همدلانه + مرزِ ایمنی:** پایانِ ویدیو یک تمرینِ ۱۰ ثانیه‌ایِ ملموس و قابل‌انجام همین امروز بدهد + لینکِ ابزار یا درس‌نامهٔ مرتبط در دانش‌سرا (و در موضوعات آسیب/کنترل/تروما، یادآوریِ مهربانِ کمک فوری).

#### الگوی طلاییِ ۴ پرده (۳۲ تا ۴۲ ثانیه) برای همهٔ ویدیوهای آینده
| پرده | زمان | نقش در روایت | مهارتِ غالب |
| --- | --- | --- | --- |
| **۱ · قلابِ حسی و تمثیلِ آشنا** | ۰ تا ۹ ثانیه | یک صحنهٔ ملموسِ روزمره با بیت‌های کوتاه (۲–۶ کلمه)؛ مخاطب فوراً خودش را می‌بیند. | تمثیل و قصه (Claude) |
| **۲ · چرخش / تغییرِ صحنه (`Swap`)** | ۹ تا ۱۸ ثانیه | یک تغییرِ کوچک در صحنه یا زاویهٔ دید که گره را آشکار می‌کند. | تغییرِ دیداری + سینستزیا (Claude) |
| **۳ · مکانیزمِ علمیِ شفاف («چرا؟»)** | ۱۸ تا ۲۸ ثانیه | توضیحِ یک‌جمله‌ایِ ساده و دقیقِ سازوکارِ مغز/روان/جامعه + نامِ مفهوم و پژوهشگر. | وضوحِ مفهومی (Antigravity) |
| **۴ · یک قدمِ همدلانه + پل به ابزار** | ۲۸ تا ۳۸ ثانیه | یک کارِ کوچکِ واقعی برای همین امروز + دعوت به درس‌نامه/ابزارِ دانش‌سرا. | مشترک (Claude + Antigravity) |

**آزمونِ «فهمِ یک‌باردیدن» (اجباری پیش از رندر):** اگر مخاطب بدون خواندنِ کپشن، فقط همین ۳۵ ثانیه را یک بار روی موبایل ببیند، آیا هم **حسش می‌کند** (با تمثیل)، هم **دقیق می‌فهمد چرا این اتفاق می‌افتد** (با مکانیزم شفاف) و هم می‌داند **امروز چه کار کوچکی بکند**؟ اگر حتی یکی کم بود، متن را پیش از رندر اصلاح کن.

---

## ۵) استایل‌های طراحی UI/UX و صفحات تعاملی (وب، ابزارها و درس‌نامه‌های فارسی)

برای اینکه صفحات و ابزارهای دانش‌سرا خشک، یکنواخت یا شبیه قالب‌های تکراریِ هوش مصنوعی نشوند، هر صفحه یا ابزار تعاملی باید یکی از این **۶ سیستمِ UI/UX** را (متناسب با حال‌وهوای موضوع) انتخاب کند:

| استایل UI/UX | حس و هویت بصری | پالت و سطوح (`bg · surface · accent · ink`) | چیدمان و تایپوگرافی RTL | ریزتعامل‌ها (Micro-interactions) | مناسبِ چه صفحه‌ای؟ |
| --- | --- | --- | --- | --- | --- |
| **مجلّه‌ایِ گرم (Editorial Warm Paper)** | کاغذِ گرم، تیترهای شاخص، خطوطِ موییِ ۱پیکسلی، فضای تنفس زیاد | `#FAF7F2 · #FFFFFF · #B84A39 · #1C1917` | ستونِ خوانش `65ch`، تیتر `Gulzar`/`El Messiri` + متن `Vazirmatn` | نشانگرِ پیشرفت مطالعه، نقل‌قولِ بازشونده، حاشیه‌نویسیِ کناری | درس‌نامه‌ها، مقاله‌های بلند، فلسفه |
| **آزمایشگاهِ بنتو (Bento Science Lab)** | کارت‌های ماژولارِ نامتقارن با سلسله‌مراتبِ عددی و ابزارهای زنده | `#F5F6F8 · #FFFFFF · #0F6E6E · #111827` | گرید بنتو (`12-col`)، `Estedad` (Bold) + اعدادِ فارسیِ تبلار | اسلایدرهای زنده، مقایسهٔ قبل/بعد، فیدبکِ فوریِ نمودار | ابزارهای تعاملی، شبیه‌سازها، اقتصاد و سواد دیجیتال |
| **پناهگاهِ آرامِ شبانه (Calm Dark Sanctuary)** | نورِ ملایم، کنتراستِ مهربان (نه سیاه مطلق)، بدون محرکِ تیز | `#0F1419 · #182028 · #E2A856 · #EAECEF` | کارت‌های مرکزیِ تک‌تمرکز، فاصلهٔ خط `1.9`، `Vazirmatn` | انیمیشن تنفس (`4-4-6`)، تغییرِ حالتِ آرام، دکمه‌های نرم بدون لرزش | بحران، اضطراب، خواب، خودشفقتی |
| **دفترچهٔ میدانیِ گیاه‌شناسی (Field Guide)** | کارت‌های فهرست‌دار، برچسب‌های رنگیِ دست‌ساز، کادرهای دوخطی | `#F4ECD8 · #FCF9F0 · #2D4A3E · #1E1E1E` | فهرستِ چسبان (Sticky TOC)، `Amiri` + `Mikhak` | چک‌لیستِ قابل‌تیک، کارت‌های برگرداندنی (Flip cards)، فیلترِ برچسبی | ویکی‌ها، راهنماهای مرحله‌به‌مرحله، تمرین‌های روزانه |
| **گالریِ موزهٔ سوئیسی (Swiss Museum Grid)** | تایپوگرافیِ بزرگ، گریدِ دقیق، تضادِ تمیز، بدون تزئیناتِ اضافی | `#F7F5F0 · #EFECE4 · #D62828 · #141414` | گرید سخت‌گیرانه، تیترِ بزرگ `Lalezar`/`Estedad` + زیرنویسِ ریز | هاورِ خطی، خطِ زمانِ افقی/عمودی، زومِ تمیز روی شواهد | تاریخ، جامعه‌شناسی، خط‌زمان‌ها، آرشیو |
| **قصه‌گوییِ اسکرولی (Scrollytelling)** | هر پاراگراف با اسکرول یک نمودار یا تصویرِ چسبان را تغییر می‌دهد | `#F8F5EE · #FFFFFF · #1D3557 · #1A1A1A` | دو ستونه در دسکتاپ (متنِ روان + بومِ چسبان) / تک‌ستونه در موبایل | تغییر نرمِ صحنه با `IntersectionObserver`، افشای تدریجی (Progressive Disclosure) | پرونده‌های ویژه، روایت‌های علمی، آزمون‌های تعاملی |

### اصولِ اجباریِ UX فارسی (RTL) در همهٔ صفحات
- **موبایل‌محور (`Mobile-First`):** حداقل اندازهٔ متن بدنه `16px`، `line-height: 1.85` برای فارسی، ناحیهٔ لمس دکمه‌ها حداقل `44×44px`.
- **افشای تدریجی (Progressive Disclosure):** صفحه را با دیوارِ متن شلوغ نکن؛ اول یک قلابِ ساده یا ابزارِ ۳۰ثانیه‌ای، سپس جزئیاتِ عمیق‌تر و منابع علمی در بخش‌های بازشونده.
- **دسترسی‌پذیری و احترام به حرکت:** کنتراست حداقل `WCAG AA` و پشتیبانی از `prefers-reduced-motion`.
- **منعِ شلوغیِ بصریِ کلیشه‌ای:** بدون گرادیان‌های بنفش/نئونیِ تکراری، بدون پاپ‌آپ‌های مزاحم، بدون برچسب‌های فنیِ اضافه در نسخهٔ عمومی.

### لینک‌های مرجعِ UI/UX و سیستم‌های طراحی
- [Laws of UX](https://lawsofux.com/) — اصولِ علمیِ روان‌شناسیِ تجربهٔ کاربری (هیک، فیتس، جاکوب، بار شناختی)
- [Nielsen Norman Group (NN/g)](https://www.nngroup.com/articles/) — پژوهش‌های کاربردپذیری و UX مستند
- [Godly Website](https://godly.website/) — الهام برای طراحی وبِ مدرن، تایپوگرافی و تعامل‌های خلاقانه
- [Mobbin](https://mobbin.com/) — الگوی رابط‌های موبایلِ واقعی برای طراحی جریان‌های ساده
- [Awwwards](https://www.awwwards.com/) — مرجعِ ریزتعامل‌ها و قصه‌گوییِ بصری در وب
- [Refactoring UI](https://www.refactoringui.com/) — اصولِ عملیِ سلسله‌مراتب، فاصله‌گذاری، رنگ و تایپوگرافی

---

## ۶) تاریخچهٔ ارتقا (`Upgrade Log`)

| نسخه | تاریخ | چه چیزی اضافه/ارتقا شد؟ |
| --- | --- | --- |
| `1.0` | `2026-12-26` | ایجاد نسخهٔ اولیه با ۱۶ سبکِ بصری (۸ پایه + ۸ نسل دوم)، پالت‌های ۴رنگی، جفت‌فونت‌های فارسی، لایهٔ صوتی دولایه (Music + Foley)، لینک‌های مرجع رایگان و قانونِ عدم‌تکرار. |
| `1.1` | `2026-12-26` | افزودن بخش جامعِ **استایل‌های طراحی UI/UX** (۶ سیستمِ طراحیِ متمایز برای صفحات و ابزارهای دانش‌سرا، اصولِ UX فارسیِ RTL و ۶ لینک مرجعِ UI/UX). |
| `1.2` | `2026-12-26` | چهار پکیجِ دوم با پالت‌های واقعیِ سانزو وادا، جفت‌فونت‌ها و صداهای ضبط‌شدهٔ تازه؛ روشِ «دو تصویر از یک صحنه»؛ بررسیِ خودکارِ عدم‌تکرار؛ و جابه‌جاییِ رنگِ متن در `bauhaus-poster`، `ceramic-tile` و `modern-ukiyoe` (همان چهار رنگ)، چون متنِ زرد روی زمینهٔ روشن خوانده نمی‌شد. |
| `1.3` | `2026-12-26` | **پیوند صدا و تصویر (سینستزیا)** به پیشنهاد مریم: جدول تناظر صدا و شکل، چهار قاعده و چهار نمونهٔ ساخته‌شده. |
| `1.4` | `2026-12-26` | **تبادل مهارتِ قصه‌گویی و وضوحِ مفهومی (Claude ↔ Antigravity)** به پیشنهاد مریم: ترکیبِ تمثیلِ حسیِ قبل/بعد و بیت‌های کوتاهِ کلاد با پردهٔ مکانیزمِ علمیِ شفاف، نام‌گذاری دقیق و آزمونِ «فهمِ یک‌باردیدن». |
