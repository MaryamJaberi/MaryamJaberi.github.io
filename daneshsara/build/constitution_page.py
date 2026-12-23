# -*- coding: utf-8 -*-
"""Build sakht/constitution.html — کارگاه نوشتن قانون اساسی ایران به زبان ساده (نسخهٔ ۲ · تجربهٔ کاربری بازطراحی‌شده):
- ۴ تب کاری شفاف: ۱) اصل‌ها و رأی‌گیری (مرور گام‌به‌گام + نمای فهرستی)، ۲) کمیتهٔ بررسی علمی، ۳) ۱۲ علم قانون‌گذاری، ۴) پیشنهاد اصل و کارنامهٔ من
- نوار پیشرفت زنده، استپر ۱۲ اصل رنگی، روایت داستان‌محور، تب‌های داخلی برای تبصره/تله/شواهد
- ۴ وضعیت رأی شهروندی + چیپ‌های آمادهٔ پرسش علمی + کپی و خروجی کارنامه (بی‌ردیابی، بدون حساب کاربری)
- سازگار کامل با حالت روز و شب (tokens.css) و موبایل
Run: python build/constitution_page.py
"""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape

CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: blob:; font-src \'self\'; connect-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'">'

SCIENCES_12 = [
    {"id":"law",    "name":"حقوق اساسی و قانون‌گذاری تطبیقی", "status":"gap",    "link":"../iran/problems.html#d-law", "role":"طراحی تفکیک قوا، حقوق بنیادین، دادگاه قانون اساسی، تجربهٔ بیش از ۲۰۰ قانون اساسی جهان (پروژهٔ CCP)."},
    {"id":"gt",     "name":"نظریهٔ بازی و طراحی مکانیزم",      "status":"active", "link":"../soc/tools/games.html",     "role":"انگیزه‌سازگاری قواعد: طوری نوشتن قانون که حتی بازیگر خودخواه هم نتواند قوا را قبضه کند."},
    {"id":"pol",    "name":"علوم سیاسی و نظام‌های انتخاباتی",  "status":"active", "link":"../soc/",                     "role":"انتخاب نظام پارلمانی/ریاستی/مختلط، نوع انتخابات، تمرکززدایی و جلوگیری از استبداد اکثریت."},
    {"id":"econ",   "name":"اقتصاد سیاسی و مالیهٔ عمومی",      "status":"gap",    "link":"../iran/problems.html#d-econ","role":"استقلال بانک مرکزی، شفافیت بودجه و درآمد نفت، منع انحصار و رانت، حقوق مالکیت و تأمین اجتماعی."},
    {"id":"phil",   "name":"فلسفهٔ سیاسی و اخلاق",             "status":"active", "link":"../phil/",                    "role":"کرامت انسانی، اصل ضرر، آزادی وجدان و بیان، بی‌طرفی دولت در برابر دین و ایدئولوژی."},
    {"id":"hist",   "name":"تاریخ حقوقی و معاصر ایران",        "status":"active", "link":"../tarikh/",                  "role":"درس‌های مشروطهٔ ۱۲۸۵ و ۱۳۵۷: دقیقاً از کدام حفره‌های قانونی استبداد دوباره برگشت؟"},
    {"id":"soc",    "name":"جامعه‌شناسی و مردم‌شناسی ایران",   "status":"active", "link":"../soc/",                     "role":"تنوع زبانی، قومی و مذهبی، شکاف مرکز-پیرامون، برابری زنان و سرمایهٔ اجتماعی."},
    {"id":"psy",    "name":"روان‌شناسی سیاسی و اقتصاد رفتاری", "status":"active", "link":"../psy/",                     "role":"چرا در ترس و بحران مردم به «اختیارات اضطراری» تن می‌دهند و چطور قانون باید ترمز ترس باشد."},
    {"id":"env",    "name":"حقوق محیط‌زیست، آب و نسل‌های آینده","status":"gap",   "link":"../iran/problems.html#d-env", "role":"تضمین حق آب، هوای پاک و منابع طبیعی برای نسل‌های آینده — حیاتی در جغرافیای ایران."},
    {"id":"tech",   "name":"فناوری، حریم خصوصی و حقوق دیجیتال","status":"gap",    "link":"../iran/problems.html#d-tech",  "role":"ممنوعیت قطع اینترنت و شنود بی‌حکم دادگاه، شفافیت داده‌های دولتی و امنیت دیجیتال."},
    {"id":"lang",   "name":"زبان‌شناسی حقوقی و نگارش ساده",    "status":"partial","link":"../zaban/",                     "role":"پاک کردن واژه‌های کش‌دار مثل «مخل امنیت» یا «مغایر عفت» تا قاضی یا مأمور نتواند قانون را دور بزند."},
    {"id":"impact", "name":"سنجش علمی عواقب قانون",           "status":"gap",    "link":"../iran/problems.html#d-policy","role":"ارزیابی پیشینی عواقب اقتصادی، اجتماعی و روانی هر ماده و تبصره پیش از تصویب نهایی."},
]

LAYERS_DATA = [
    {
        "id": "L1",
        "short": "حقوق بنیادین",
        "title": "لایهٔ ۱ · حقوق بنیادین و خط قرمزهای غیرقابل‌نقض",
        "desc": "قواعدی که هیچ دولت، مجلس یا اکثریتی حق ندارد حتی با ۹۰ درصد رأی آن‌ها را از یک شهروند بگیرد.",
        "color": "var(--fam-psy)",
        "articles": [
            {
                "id": "A1",
                "num": "اصل ۱",
                "title": "برابری کامل همهٔ شهروندان بدون استثنا",
                "plain": "همهٔ انسان‌ها در ایران — فارغ از جنسیت، دین، بی‌دینی، زبان مادری، قومیت، گرایش یا محل تولد — دقیقاً حقوق و ارزش قانونی برابر دارند.",
                "clauses": [
                    "تبصرهٔ ۱: هیچ قانون عادی، آیین‌نامه یا عرف محلی نمی‌تواند حقِ تحصیل، کار، سفر، ارث، قضاوت، مالکیت یا نامزدیِ انتخاباتی را برای گروهی محدود کند.",
                    "تبصرهٔ ۲: دولت موظف است در استخدام، خدمات عمومی و دادگاه، هرگونه تبعیض را با ضمانت اجرایی و جبران خسارت منع کند."
                ],
                "story": "مریم مهندس سازه در شیراز است و برای سرپرستی یک پروژهٔ عمرانی در مناقصهٔ رسمی برنده می‌شود، اما یک دستورالعمل اداری می‌گوید «مسئول کارگاه باید مرد باشد». اگر اصل ۱ و تبصرهٔ ۱ وجود داشته باشد، آن دستورالعمل همان روز در دادگاه باطل می‌شود و کسی نمی‌تواند پشت «عرف» یا «مصلحت» پنهان شود.",
                "trap": "اگر بنویسیم «همه برابرند، مگر در مواردی که قانون تعیین کند»، همین پنج کلمهٔ آخر («مگر در مواردی که…») کل اصل را بی‌اثر می‌کند و مجلس بعدی می‌تواند هر تبعیضی را قانونی کند.",
                "sciences": ["حقوق اساسی", "جامعه‌شناسی", "فلسفهٔ اخلاق"],
                "consequences": "تجربهٔ تطبیقی نشان می‌دهد بند برابریِ بدون استثنا سرمایهٔ انسانی و مشارکت اقتصادی زنان و اقلیت‌ها را بالا می‌برد؛ اما بدون تبصرهٔ ۲ (ضمانت اجرا و جبران خسارت) روی کاغذ می‌ماند.",
                "openQ": "ضمانت اجرایی و جبران خسارت در برابر تبعیض اداری و استخدامی در سال‌های اول گذار چطور تعریف شود؟"
            },
            {
                "id": "A2",
                "num": "اصل ۲",
                "title": "آزادی بیان، مطبوعات و ممنوعیت سانسور پیشینی",
                "plain": "هر شهروند آزاد است بنویسد، منتشر کند، نقد کند و رسانه بسازد؛ هیچ نهادی حق ندارد پیش از انتشار مجوز بخواهد یا کتاب، خبر و شبکه‌ای را توقیف پیشینی کند.",
                "clauses": [
                    "تبصرهٔ ۱: تنها استثنای محدود، دعوت مستقیم و فوری به خشونت فیزیکی یا افشای حریم خصوصیِ غیرعمومی است؛ آن‌هم فقط با حکم دادگاه علنی و هیئت منصفهٔ مستقل، نه دستور اداری.",
                    "تبصرهٔ ۲: نقد تند حکومت، مقام‌ها، قوانین، ادیان و ایدئولوژی‌ها هرگز جرم نیست."
                ],
                "story": "یک روزنامه‌نگار محلی در اهواز دربارهٔ آلودگی آب شرب گزارش می‌نویسد. بدون اصل ۲، فرمانداری پیش از چاپ دستور توقیف می‌دهد و می‌گوید «تشویش اذهان عمومی است». با اصل ۲ و تبصرهٔ ۲، گزارش منتشر می‌شود، مدیر آب مجبور به پاسخگویی می‌شود و اگر گزارش دروغِ عمدی علیه فردی داشت، فقط دادگاه علنی می‌تواند پس از انتشار دربارهٔ خسارت نظر بدهد.",
                "trap": "عبارت‌های مبهمی مثل «مخل امنیت ملی»، «تشویش اذهان» یا «توهین به مقدسات» در تاریخ ایران همیشه ابزار بستن دهان منتقدان و افشاگران فساد بوده‌اند.",
                "sciences": ["زبان‌شناسی حقوقی", "فلسفهٔ سیاسی", "نظریهٔ بازی"],
                "consequences": "رسانهٔ آزاد هزینهٔ فساد را به‌شدت بالا می‌برد (آمارتیا سن نشان داد در دموکراسی‌های دارای مطبوعات آزاد قحطی بزرگ رخ نمی‌دهد). ریسک جانبی: انتشار نفرت‌پراکنی و دروغ سازمان‌یافته که باید با شفافیت مالی رسانه‌ها و حق پاسخگویی مهار شود، نه سانسور دولتی.",
                "videos": [
                    {"t": "پادکست فیوز ۶۱ (امیررضا پورسیفی): آدم‌ها محترمند، عقایدشون نه", "u": "https://www.youtube.com/watch?v=ivcDRLicDJE"},
                    {"t": "پادکست فیوز: پرونده‌سازی مجازی — چگونه به زندانبان کمک می‌کنید؟", "u": "https://www.youtube.com/watch?v=qkAa0L3QFt4"}
                ],
                "openQ": "مرز دقیق میان نقد آزاد و «نفرت‌پراکنیِ تحریک‌کننده به خشونت» بدون باز کردن درِ سانسور چیست؟"
            },
            {
                "id": "A3",
                "num": "اصل ۳",
                "title": "منع مطلق شکنجه، بازداشت بی‌حکم و حق دادرسی علنی",
                "plain": "هیچ‌کس را نمی‌توان بدون حکمِ کتبی و مستدلِ قاضی بازداشت کرد؛ شکنجهٔ جسمی و روانی، سلول انفرادیِ طولانی و اعتراف اجباری تحت هیچ شرایطی — حتی در جنگ — مجاز نیست.",
                "clauses": [
                    "تبصرهٔ ۱: بازداشت‌شده از لحظهٔ اول حق دسترسی فوری به وکیل انتخابی و اطلاع به خانواده را دارد و ظرف ۲۴ ساعت باید نزد قاضی مستقل حاضر شود.",
                    "تبصرهٔ ۲: هر اعترافی که بدون حضور وکیلِ انتخابی گرفته شود، در دادگاه کاملاً بی‌اعتبار است و مأمورِ شکنجه‌گر مستقیماً تحت پیگرد کیفری قرار می‌گیرد."
                ],
                "story": "سعید در یک تجمع صنفی بازداشت می‌شود. اگر تبصرهٔ ۱ و ۲ نباشد، ممکن است هفته‌ها در بی‌خبری بماند و زیر فشار برگه‌ای امضا کند. با این اصل، اگر در ۲۴ ساعت اول نزد قاضی مستقل و وکیل خودش نرود، پرونده خودبه‌خود باطل و بازداشت‌کننده مجرم شناخته می‌شود.",
                "trap": "تبصره‌هایی مثل «در جرائم امنیتی وکیل فقط از فهرست مورد تأیید قوهٔ قضاییه باشد» عملاً حق دفاع را نابود می‌کند.",
                "sciences": ["حقوق اساسی", "روان‌شناسی قضایی", "تاریخ معاصر ایران"],
                "consequences": "پژوهش‌های روان‌شناسی قضایی (Kassin و همکاران) ثابت کرده بازجویی تحت فشار درصد بالایی اعتراف دروغین تولید می‌کند و امنیت واقعی را هم پایین می‌آورد.",
                "videos": [
                    {"t": "پادکست فیوز: اعدام — عدالت یا جنایت قانونی؟", "u": "https://www.youtube.com/watch?v=No5yIHInhO4"},
                    {"t": "پادکست فیوز ۵۳ (دکتر محسن برهانی): ما اعدام‌درمانی می‌کنیم", "u": "https://www.youtube.com/watch?v=bFyjTGjv8x4"}
                ],
                "openQ": "سازوکار نظارت مستقل و بی‌خبر بر بازداشتگاه‌ها برای تضمین اجرای واقعی سقف ۲۴ ساعت چگونه باشد؟"
            }
        ]
    },
    {
        "id": "L2",
        "short": "تقسیم قدرت",
        "title": "لایهٔ ۲ · تقسیم قدرت، مهار استبداد و گردش مسالمت‌آمیز",
        "desc": "چطور ساختار قدرت را طوری بچینیم که هیچ فرد یا نهادی نتواند همه‌چیز را قبضه کند — حتی اگر اول کار محبوب باشد؟",
        "color": "var(--fam-soc)",
        "articles": [
            {
                "id": "A4",
                "num": "اصل ۴",
                "title": "سقف قطعیِ دورهٔ قدرت و منع تمرکز قوا",
                "plain": "هیچ مقامی در رأس قوهٔ مجریه یا هر جایگاه انتخابیِ ملی نمی‌تواند بیش از دو دورهٔ چهارساله (در کل ۸ سال) در قدرت بماند؛ و هیچ مقامی مادام‌العمر یا غیرپاسخگو وجود ندارد.",
                "clauses": [
                    "تبصرهٔ ۱: نیروهای مسلح و اطلاعاتی منحصراً زیر نظر قانون و پاسخگوی مجلس انتخابی‌اند و حق هیچ‌گونه فعالیت اقتصادی، رسانه‌ای یا سیاسی ندارند.",
                    "تبصرهٔ ۲: تغییر سقف دورهٔ قدرت برای مقامی که در حال حاضر در قدرت است ممنوع است (اثر هر اصلاح فقط برای دوره‌های بعدی است)."
                ],
                "story": "یک رهبر بسیار محبوب با ۷۰٪ رأی می‌آید و چهار سال خوب کار می‌کند. طرفدارانش می‌گویند «حیف است برود، بیایید یک تبصره بگذاریم دور سوم و چهارم هم بماند». تاریخِ ونزوئلا، روسیه و ترکیه نشان داد دقیقاً از همین نقطه دموکراسی می‌میرد. تبصرهٔ ۲ جلوی این تله را از روز اول می‌گیرد.",
                "trap": "اگر سقف دوره فقط در قانون عادی باشد یا مقامِ مستقر بتواند با یک همه‌پرسی فوری آن را بردارد، انگیزهٔ ماندنِ همیشگی بر قانون غلبه می‌کند.",
                "sciences": ["نظریهٔ بازی", "علوم سیاسی", "تاریخ حقوقی ایران"],
                "consequences": "محدودیت دوره خطر «رهبرِ همیشگی» را کم می‌کند. چالش احتمالی: کوتاه‌مدت شدن افقِ سیاست‌گذاری مدیران — که باید با نهادهای حرفه‌ای و مستقلِ غیرحزبی (مثل بانک مرکزی و سازمان برنامهٔ مستقل) جبران شود.",
                "videos": [
                    {"t": "فیوز: جمهوری پارلمانی زیر ذره‌بین — سدِ دیکتاتوری یا کارخانهٔ سقوط دولت‌ها؟", "u": "https://www.youtube.com/watch?v=SwAJ_O-UXN0"},
                    {"t": "فیوز: جمهوری نیمه‌ریاستی زیر ذره‌بین — تعادل هوشمندانه یا دیکتاتوری خزنده؟", "u": "https://www.youtube.com/watch?v=lj79Lj6eios"},
                    {"t": "فیوز: جمهوری ریاستی زیر ذره‌بین — سریع، باثبات؛ اما خطرناک؟", "u": "https://www.youtube.com/watch?v=JORFGCgpuns"},
                    {"t": "فیوز: پادشاهی مشروطه زیر ذره‌بین — مزایا، معایب و واقعیت تاریخی", "u": "https://www.youtube.com/watch?v=hBAqVXklYtA"},
                    {"t": "فیوز: تئوکراسی (دین‌سالاری) و نظام اقتدارگرا زیر ذره‌بین", "u": "https://www.youtube.com/watch?v=DfKHwoATdKo"}
                ],
                "openQ": "برای ایرانِ پس از گذار نظام پارلمانی بهتر جلوی تمرکز قدرت را می‌گیرد یا نظام ریاستی/مختلط؟"
            },
            {
                "id": "A5",
                "num": "اصل ۵",
                "title": "استقلال کامل قوهٔ قضاییه و دادگاه قانون اساسی",
                "plain": "قاضی فقط تابع قانون است و از دولت، مجلس یا نیروهای امنیتی دستور نمی‌گیرد؛ دادگاه قانون اساسی حق دارد هر قانون یا دستور دولتیِ مغایر با قانون اساسی را باطل کند.",
                "clauses": [
                    "تبصرهٔ ۱: اعضای دادگاه قانون اساسی با دورهٔ ثابت و غیرقابل‌تمدید (مثلاً ۹ سال) و به‌صورت پلکانی (هر ۳ سال یک‌سوم) از مسیر ترکیبیِ مجلس، کانون وکلا و هیئت‌های علمی حقوق انتخاب می‌شوند تا یک دولت نتواند دادگاه را یک‌دست کند.",
                    "تبصرهٔ ۲: بودجهٔ قوهٔ قضاییه ثابت و شفاف است و دولت نمی‌تواند با قطع بودجه یا تبعید قاضی بر رأی او فشار بیاورد."
                ],
                "story": "دولت لایحه‌ای تصویب می‌کند که مالیات سنگینی فقط بر استان خاصی می‌بندد. شهروندان آن استان به دادگاه قانون اساسی شکایت می‌کنند. اگر قاضی‌ها را همان رئیس‌جمهور منصوب کرده باشد، شکایت رد می‌شود؛ اما با انتخاب پلکانی و غیرقابل‌تمدید در تبصرهٔ ۱، دادگاه استقلال واقعی دارد.",
                "trap": "انتصاب کل دادگاه توسط یک فرد یا یک حزب، یا قابل‌تمدید بودن دورهٔ قاضی (که قاضی را برای تمدید دوره به قدرت وابسته می‌کند).",
                "sciences": ["حقوق اساسی", "نظریهٔ بازی", "علوم سیاسی"],
                "consequences": "استقلال قضایی هم حقوق شهروندان را حفظ می‌کند و هم سرمایه‌گذاری اقتصادی را (چون قراردادها امن می‌شوند). نیاز به بررسی علمی: سازوکار دقیقِ پاسخگویی قضات فاسد بدون آسیب به استقلال قضات سالم.",
                "openQ": "چطور قضات فاسد را پاسخگو کنیم بدون آنکه دولت بتواند قضات مستقل را تهدید یا برکنار کند؟"
            }
        ]
    },
    {
        "id": "L3",
        "short": "بی‌طرفی و تنوع",
        "title": "لایهٔ ۳ · بی‌طرفی دولت، تنوع فرهنگی و تمرکززدایی",
        "desc": "چطور ۸۷ میلیون نفر با زبان‌ها، باورها و استان‌های گوناگون در یک کشور واحد احساس «خانهٔ مشترک» کنند؟",
        "color": "var(--fam-hum)",
        "articles": [
            {
                "id": "A6",
                "num": "اصل ۶",
                "title": "بی‌طرفی کامل دولت در برابر دین، مذهب و بی‌دینی (سکولاریسم مدنی)",
                "plain": "دولت هیچ دین یا ایدئولوژی رسمی ندارد؛ نه کسی را مجبور به دینداری می‌کند و نه مانع عبادت و باور آزادانهٔ هیچ دین و مذهبی می‌شود.",
                "clauses": [
                    "تبصرهٔ ۱: قوانین کشور منحصراً بر پایهٔ رأی نمایندگان مردم، حقوق بشر و شواهد علمی وضع می‌شوند و هیچ نهاد دینی حق وتو بر قانون‌گذاری ندارد.",
                    "تبصرهٔ ۲: تأمین مالی نهادهای دینی از بودجهٔ عمومی و مالیات شهروندان ممنوع است؛ هر جامعهٔ دینی آزاد است با کمک داوطلبانهٔ پیروان خود اداره شود."
                ],
                "story": "در یک محلهٔ اصفهان، یک خانوادهٔ مذهبی، یک خانوادهٔ بهایی و یک خانوادهٔ بی‌دین کنار هم زندگی می‌کنند. با اصل ۶، هیچ‌کس از مالیاتش پول تبلیغ باور دیگری را نمی‌دهد، هیچ‌کس بابت عقیده‌اش از دانشگاه اخراج نمی‌شود و دولت فقط داور بی‌طرفِ حقوق شهروندیِ همه است.",
                "trap": "اگر دولت به نام «سکولاریسم» در پوشش یا عبادت شخصی مردم دخالت کند، همان خطای اقتدارگرایی را به شکل وارونه تکرار کرده است؛ بی‌طرفی یعنی نه اجبار به دین، نه اجبار به بی‌دینی.",
                "sciences": ["فلسفهٔ سیاسی", "جامعه‌شناسی دین", "تاریخ معاصر ایران"],
                "consequences": "همزیستی مسالمت‌آمیز و کاهش شکاف دینی–حکومتی. نکتهٔ نیازمند بررسی علمی: تکلیفِ عادلانه و شفافِ موقوفات تاریخی و مدارس سنتی در دورهٔ گذار.",
                "openQ": "تکلیف عادلانه و شفافِ موقوفات تاریخی و اموال نهادهای مذهبی در دورهٔ گذار چگونه حل شود؟"
            },
            {
                "id": "A7",
                "num": "اصل ۷",
                "title": "زبان مشترک ملی، آموزش زبان مادری و تمرکززدایی اداری–مالی",
                "plain": "زبان فارسی زبان رسمی و مشترکِ ارتباطی و اداری سراسر ایران است؛ هم‌زمان آموزش زبان‌های مادری در مدارس استان‌ها آزاد و مورد حمایت است و بخش بزرگی از بودجه و تصمیم‌های محلی در دست شوراهای انتخابی استان‌ها و شهرهاست.",
                "clauses": [
                    "تبصرهٔ ۱: سهم مشخصی از درآمدهای محلی و مالیات‌ها در همان استان برای مدرسه، درمان، آب و جاده خرج می‌شود، همراه با صندوق توازن ملی برای استان‌های کم‌برخوردار.",
                    "تبصرهٔ ۲: تمامیت ارضی، سیاست خارجی، دفاع ملی، پول واحد و حقوق بنیادین شهروندی در سراسر ایران واحد و تجزیه‌ناپذیر است."
                ],
                "story": "در یک شهر سیستان‌وبلوچستان یا کردستان، مدرسهٔ محلی کمبود معلم دارد و برای تعمیر یک سقف باید ماه‌ها منتظر امضای وزارتخانه در تهران بمانند. با تمرکززدایی مالی در تبصرهٔ ۱، شورای منتخب همان شهر اختیار و بودجهٔ شفاف دارد و صندوق توازن ملی هم نمی‌گذارد استان‌های فقیرتر عقب بمانند.",
                "trap": "هم «تمرکزگرایی شدید تهران» باعث تبعیض و خشم محلی می‌شود و هم «فدرالیسم قومیِ بدون توازن مالی» می‌تواند به شکاف و نزاع استانی بینجامد — باید مدل دقیقِ تمرکززدایی اداری–مالی علمی سنجیده شود.",
                "sciences": ["جامعه‌شناسی ایران", "اقتصاد سیاسی", "علوم سیاسی"],
                "consequences": "موضوعِ بسیار حساس در ایران؛ یکی از بهترین نامزدها برای «ارجاع به کمیتهٔ علمی» جهت مقایسهٔ مدل‌های تمرکززدایی (مثل اسپانیا، آلمان، فرانسه، ژاپن) با جغرافیا و اقتصاد ایران.",
                "openQ": "کدام فرمول توازن مالیِ استانی هم تبعیض مرکز-پیرامون را حل می‌کند و هم همبستگی ملی را تقویت می‌کند؟"
            }
        ]
    },
    {
        "id": "L4",
        "short": "اقتصاد و آب",
        "title": "لایهٔ ۴ · اقتصاد شفاف، ثروت ملی و حق نسل‌های آینده",
        "desc": "چطور رانت نفتی، چاپ پولِ بی‌ضابطه و نابودی آب و خاک را در سطح قانون اساسی قفل کنیم؟",
        "color": "var(--warn)",
        "articles": [
            {
                "id": "A8",
                "num": "اصل ۸",
                "title": "شفافیت کامل بودجه، استقلال بانک مرکزی و صندوق ثروت نسل‌های آینده",
                "plain": "همهٔ درآمدها و هزینه‌های دولت و شرکت‌های دولتی باید به‌صورت آنلاین، قابل خواندن و دقیق در دسترس عموم باشد؛ بانک مرکزی مستقل است و دولت حق ندارد برای جبران کسری بودجه دستور چاپ پول بدهد.",
                "clauses": [
                    "تبصرهٔ ۱: درآمد فروش نفت، گاز و معادن متعلق به همهٔ نسل‌هاست؛ بخش عمدهٔ آن در صندوق ثروت ملیِ مستقل (با حسابرسی علنی) سرمایه‌گذاری می‌شود و فقط سود سالانهٔ آن با سقف قانونی وارد بودجه می‌شود.",
                    "تبصرهٔ ۲: هر نهاد، بنیاد یا شرکتی که از منابع عمومی یا امتیاز انحصاری استفاده می‌کند، مشمول مالیات و حسابرسی علنیِ یکسان است."
                ],
                "story": "سال‌هاست کارمند و کارگر ایرانی حقوق ثابت می‌گیرد اما تورم ۴۰ تا ۵۰ درصدی قدرت خریدش را هر سال آب می‌کند، چون دولت برای پر کردن کسری بودجه از بانک مرکزی پول قرض می‌گیرد و درآمد نفت بی‌حساب خرج می‌شود. اصل ۸ دقیقاً شیرِ تورم و رانت را در قانون اساسی می‌بندد.",
                "trap": "اگر «بودجهٔ نهادهای خاص» یا «قراردادهای محرمانه» از شفافیت مستثنی شوند، رانت از همان درِ پشتی دوباره کل اقتصاد را می‌بلعد.",
                "sciences": ["اقتصاد سیاسی", "مالیهٔ عمومی", "سنجش عواقب قانون"],
                "consequences": "الگوی صندوق ثروت نروژ و استقلال بانک مرکزی تورم را مهار و رانت را کم می‌کند. نیاز به سنجش علمی: در ۳ سال اول پس از گذار (که زیرساخت‌ها نیاز به بازسازی فوری دارند) چه سقفِ موقتی برای برداشت از درآمد نفت منطقی است؟",
                "openQ": "در ۳ سال اول بازسازی پس از گذار، چه سقف موقتی برای برداشت از درآمد نفت هم تورم نسازد و هم زیرساخت را سرپا کند؟"
            },
            {
                "id": "A9",
                "num": "اصل ۹",
                "title": "حق آب، هوای پاک و حفاظت از محیط‌زیست برای نسل‌های آینده",
                "plain": "آب، خاک، جنگل، تالاب و هوای پاک امانتِ نسل‌های آینده است؛ هیچ پروژهٔ دولتی یا خصوصی بدون ارزیابی مستقلِ اثر محیط‌زیستی و انتشار علنی آن حق اجرا ندارد.",
                "clauses": [
                    "تبصرهٔ ۱: حقابهٔ زیست‌محیطی تالاب‌ها، رودخانه‌ها و سفره‌های زیرزمینی بر طرح‌های توسعه‌ایِ پرمصرف اولویت قانونی دارد.",
                    "تبصرهٔ ۲: هر شهروند یا انجمن محلی حق دارد علیه تخریب محیط‌زیست یا آلودگیِ صنعتی در دادگاه شکایت کند (دعوای نفع عمومی)."
                ],
                "story": "شرکتی می‌خواهد کارخانهٔ آب‌برِ فولاد در دل یک دشتِ خشکِ مرکزی بسازد. با اصل ۹، قبل از کلنگ‌زنی باید گزارش مستقل آب و فرونشست علنی منتشر شود و کشاورزان و ساکنان همان دشت با تبصرهٔ ۲ می‌توانند در دادگاه جلوی پروژه را بگیرند.",
                "trap": "اگر حق محیط‌زیست فقط یک جملهٔ تشریفاتی بدون «حق شکایت شهروندی» باشد، در برابر فشار پروژه‌های بزرگ هیچ کارایی ندارد.",
                "sciences": ["حقوق محیط‌زیست", "اقتصاد منابع آب", "سنجش عواقب قانون"],
                "consequences": "نجات بلندمدت زیست‌پذیری ایران. چالش نیازمند بررسی علمی: توازن میان حفظ سفره‌های آب و حمایت معیشتی از کشاورزانی که شغلشان به آبِ فعلی وابسته است.",
                "openQ": "چطور میان احیای سفره‌های آب و حمایت معیشتی از کشاورزان محلی توازن عادلانه برقرار کنیم؟"
            }
        ]
    },
    {
        "id": "L5",
        "short": "دیجیتال و بحران",
        "title": "لایهٔ ۵ · حقوق دیجیتال، حریم خصوصی و مهار وضعیت اضطراری",
        "desc": "قانون اساسیِ قرن بیست‌ویکم: ممنوعیت قطع اینترنت، شنود بی‌حکم و جلوگیری از سوءاستفاده از شرایط بحران.",
        "color": "var(--fam-bio)",
        "articles": [
            {
                "id": "A10",
                "num": "اصل ۱۰",
                "title": "حق دسترسی آزاد به اینترنت و حریم خصوصی دیجیتال",
                "plain": "دسترسی آزاد، پایدار و بدون فیلتر به اینترنت حق بنیادین شهروندی است؛ شنود، ردیابی، خواندن پیام‌ها یا جمع‌آوری انبوهِ داده‌های شهروندان بدون حکم مشخص و موردیِ قاضی ممنوع است.",
                "clauses": [
                    "تبصرهٔ ۱: قطع سراسری یا منطقه‌ایِ اینترنت توسط دولت یا نهادهای امنیتی به‌طور مطلق ممنوع است.",
                    "تبصرهٔ ۲: هر شهروند حق دارد بداند دولت چه داده‌هایی دربارهٔ او نگه می‌دارد و داده‌های نادرست را اصلاح کند."
                ],
                "story": "در جریان یک اعتراض یا حتی یک بحران طبیعی (زلزله)، قطع اینترنت هم کسب‌وکارهای میلیون‌ها نفر را فلج می‌کند و هم جلوی کمک‌رسانی و اطلاع‌رسانی را می‌گیرد. اصل ۱۰ این ابزار را یک‌بار برای همیشه از دست دولت خارج می‌کند.",
                "trap": "استثناهای کلی مثل «پالایش هوشمند برای صیانت فرهنگی» دقیقاً همان دری است که فیلترینگ سراسری از آن برمی‌گردد.",
                "sciences": ["حقوق دیجیتال", "فناوری اطلاعات", "روان‌شناسی سیاسی"],
                "consequences": "رشد اقتصاد دیجیتال، شفافیت و ایمنی در بحران. نکتهٔ نیازمند بررسی کمیتهٔ علمی: سازوکار دقیق و قضاییِ مقابله با جرائم سایبری و سوءاستفاده از کودکان بدون ایجاد زیرساخت سانسور عمومی.",
                "videos": [
                    {"t": "پادکست فیوز (رفلکس ۱۷): اینترنت طبقاتی — مرگ باقی‌ماندهٔ اینترنت", "u": "https://www.youtube.com/watch?v=g7wmof00XOQ"}
                ],
                "openQ": "چطور با جرائم سایبری مقابله کنیم بدون آنکه هیچ زیرساخت فیلترینگ سراسری ساخته شود؟"
            },
            {
                "id": "A11",
                "num": "اصل ۱۱",
                "title": "سقف سخت برای «وضعیت اضطراری» (قفلِ ضدکودتا)",
                "plain": "دولت تنها در جنگ واقعی یا فاجعهٔ طبیعیِ شدید می‌تواند با رأی دوسوم مجلس وضعیت اضطراریِ محدود اعلام کند؛ آن‌هم حداکثر برای ۳۰ روز و بدون تعلیق حقوق بنیادین (منع شکنجه، حق وکیل، آزادی مطبوعات).",
                "clauses": [
                    "تبصرهٔ ۱: مجلس در وضعیت اضطراری قابل انحلال نیست و تمدید هر ۳۰ روز دوباره به رأی دوسوم مجلس نیاز دارد.",
                    "تبصرهٔ ۲: پس از پایان وضعیت اضطراری، همهٔ تصمیم‌های گرفته‌شده به‌صورت خودکار لغو و توسط دادگاه قانون اساسی حسابرسی می‌شوند."
                ],
                "story": "در تاریخ جهان (از جمهوری وایمار تا ده‌ها کشور دیگر)، بیشتر دموکراسی‌ها نه با تانک، بلکه با یک «وضعیت اضطراریِ موقت» که سال‌ها تمدید شد سقوط کردند. اصل ۱۱ اجازه نمی‌دهد ترسِ یک بحران به پایانِ آزادی تبدیل شود.",
                "trap": "دادن اختیار اعلام وضعیت اضطراری به تنهایی به رئیس‌جمهور یا امکان تعلیق مجلس و دادگاه در بحران.",
                "sciences": ["تاریخ حقوقی", "روان‌شناسی سیاسی", "نظریهٔ بازی"],
                "consequences": "سد محکم در برابر کودتای قانونی؛ نیاز به بررسی علمی دربارهٔ سرعت واکنش در بحران‌های فوری (مثل زلزلهٔ بزرگ) ظرف ۲۴ ساعت اول پیش از تشکیل جلسهٔ مجلس.",
                "openQ": "در ۲۴ ساعت اول یک فاجعهٔ طبیعی (مثل زلزلهٔ بزرگ) پیش از تشکیل مجلس، سقف دقیق واکنش فوری چیست؟"
            }
        ]
    },
    {
        "id": "L6",
        "short": "اصلاح قانون",
        "title": "لایهٔ ۶ · قفلِ اصلاح قانون اساسی (تغییرپذیر ولی غیرقابل‌مصادره)",
        "desc": "قانون اساسی نه باید سنگی و تغییرناپذیر باشد و نه آن‌قدر سست که هر مجلسِ موقتی آن را به نفع خودش عوض کند.",
        "color": "var(--ok)",
        "articles": [
            {
                "id": "A12",
                "num": "اصل ۱۲",
                "title": "فرایند دومرحله‌ایِ اصلاح قانون اساسی و اصل‌های تغییرناپذیر",
                "plain": "اصلاح قانون اساسی فقط با رأی دوسوم مجلس، انتشار علنی و ارزیابی علمیِ عواقب آن به مدت حداقل ۹۰ روز، و سپس تصویب مستقیم در همه‌پرسی آزاد مردم ممکن است.",
                "clauses": [
                    "تبصرهٔ ۱: اصولِ حقوق بنیادین (برابری شهروندان، منع شکنجه، آزادی بیان و انتخابات آزاد) قابل حذف یا محدودسازی نیستند.",
                    "تبصرهٔ ۲: پیش از همه‌پرسی، کمیتهٔ علمی مستقل موظف است خلاصهٔ بی‌طرفانهٔ مزایا، معایب و عواقب احتمالیِ اصلاحیه را به زبان ساده برای همهٔ شهروندان منتشر کند."
                ],
                "story": "ده سال بعد، نسل جدید می‌خواهد ماده‌ای دربارهٔ هوش مصنوعی یا ساختار شوراها را اصلاح کند. چون فرایند ۹۰ روزهٔ بررسی علمی و همه‌پرسی شفاف وجود دارد، هم قانون با زمانه رشد می‌کند و هم هیچ گروهی نمی‌تواند شبانه و بی‌سروصدا قانون اساسی را عوض کند.",
                "trap": "همه‌پرسی‌های شتاب‌زدهٔ «آری یا نه» روی یک بستهٔ پیچیده بدون توضیح ساده و بدون زمان بررسی علمی.",
                "sciences": ["حقوق اساسی تطبیقی", "سنجش عواقب قانون", "زبان‌شناسی حقوقی"],
                "consequences": "ایجاد توازن میان ثبات قانون و حق نسل‌های آینده برای اصلاح آن.",
                "videos": [
                    {"t": "پادکست فیوز: دموکراسی مستقیم — آیا مردم واقعاً می‌دانند چه می‌خواهند؟", "u": "https://www.youtube.com/watch?v=wUnAQ5uDHP4"}
                ],
                "openQ": "نصاب مشارکت و قواعد تبلیغ برابر در همه‌پرسی اصلاح قانون اساسی چگونه طراحی شود؟"
            }
        ]
    }
]

PAGE = r'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
__CSP__
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>کارگاه نوشتن قانون اساسی ایران به زبان ساده | ساخت فردا | دانش‌سرا</title>
<meta name="description" content="کارگاه تعاملی و داستان‌محور نوشتن قانون اساسی ایران: خواندن گام‌به‌گام اصل‌ها به زبان ساده، رأی ۴گانه، ارجاع به کمیتهٔ بررسی علمی، ۱۲ علم قانون‌گذاری و پیش‌نویس شخصی.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink)}
main.wrap{padding-block:var(--s5) var(--s16);max-width:1040px}

/* Hero + Progress Strip */
.cw-hero{display:grid;gap:12px;margin:0 0 18px}
.cw-hero-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}
.cw-hero h1{font-size:clamp(1.5rem,3.8vw,2.15rem);margin:0;line-height:1.3}
.cw-theme{font:inherit;font-size:.8rem;min-height:36px;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.cw-theme:hover{border-color:var(--primary);color:var(--primary)}
.cw-lead{margin:0;color:var(--ink-2);font-size:.95rem;line-height:1.85;max-width:74ch}

.prog-card{padding:12px 16px;border-radius:14px;border:1px solid var(--line);background:var(--surface);display:grid;gap:8px}
.prog-head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;font-size:.83rem}
.prog-title{font-weight:700;color:var(--ink)}
.prog-counts{display:flex;flex-wrap:wrap;gap:6px}
.p-chip{font-size:.75rem;font-weight:700;padding:2px 9px;border-radius:999px;border:1px solid var(--line);background:var(--paper);color:var(--ink-2)}
.p-chip.yes{color:var(--ok);border-color:color-mix(in srgb,var(--ok) 45%,var(--line));background:color-mix(in srgb,var(--ok) 9%,var(--surface))}
.p-chip.no{color:var(--danger,#b42318);border-color:color-mix(in srgb,var(--danger,#b42318) 40%,var(--line));background:color-mix(in srgb,var(--danger,#b42318) 8%,var(--surface))}
.p-chip.sci{color:var(--warn);border-color:color-mix(in srgb,var(--warn) 45%,var(--line));background:color-mix(in srgb,var(--warn) 10%,var(--surface))}
.prog-track{height:8px;border-radius:999px;background:var(--surface-subtle);overflow:hidden;display:flex;gap:2px}
.prog-seg{height:100%;transition:width .25s ease}
.prog-seg.yes{background:var(--ok)}
.prog-seg.no{background:var(--danger,#b42318)}
.prog-seg.abs{background:var(--ink-3)}
.prog-seg.sci{background:var(--warn)}

/* Main 4 Workspace Tabs */
.ws-tabs{display:flex;flex-wrap:wrap;gap:6px;padding:6px;border-radius:14px;background:var(--surface-subtle);border:1px solid var(--line);margin:0 0 18px}
.ws-tab{flex:1 1 150px;font:inherit;font-size:.86rem;font-weight:700;min-height:42px;padding:8px 12px;border-radius:10px;border:1px solid transparent;background:transparent;color:var(--ink-2);cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;transition:.15s}
.ws-tab:hover{color:var(--ink);background:color-mix(in srgb,var(--surface) 60%,transparent)}
.ws-tab[aria-selected=true]{background:var(--surface);color:var(--ink);border-color:var(--line-strong);box-shadow:0 2px 8px rgba(0,0,0,.05)}
.ws-badge{font-size:.72rem;padding:1px 7px;border-radius:999px;background:color-mix(in srgb,var(--primary) 13%,var(--paper));color:var(--primary)}
.ws-tab[data-tab="committee"] .ws-badge{background:color-mix(in srgb,var(--warn) 16%,var(--paper));color:var(--warn)}

.ws-panel{display:none}
.ws-panel.on{display:block}

/* Mode Switcher & Filters inside Articles Tab */
.ctrl-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;margin:0 0 14px}
.mode-seg{display:inline-flex;padding:3px;border-radius:999px;background:var(--surface-subtle);border:1px solid var(--line)}
.mode-seg button{font:inherit;font-size:.8rem;font-weight:700;min-height:34px;padding:4px 14px;border-radius:999px;border:0;background:transparent;color:var(--ink-2);cursor:pointer}
.mode-seg button[aria-pressed=true]{background:var(--primary);color:var(--paper)}
.filter-row{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.fpill{font:inherit;font-size:.77rem;min-height:32px;padding:3px 11px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.fpill:hover{border-color:var(--primary);color:var(--primary)}
.fpill[aria-pressed=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}

/* 12-Article Stepper Roadmap (Focus Mode) */
.roadmap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:5px;margin:0 0 14px}
.rm-dot{font:inherit;font-size:.78rem;font-weight:800;min-height:38px;border-radius:10px;border:1.5px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer;display:grid;place-items:center;position:relative;transition:.15s}
.rm-dot:hover{border-color:var(--lc);color:var(--ink);transform:translateY(-1px)}
.rm-dot.cur{border-color:var(--lc);background:color-mix(in srgb,var(--lc) 14%,var(--surface));color:var(--ink);box-shadow:0 0 0 2px color-mix(in srgb,var(--lc) 25%,transparent)}
.rm-dot.v-yes{border-color:var(--ok);background:color-mix(in srgb,var(--ok) 15%,var(--surface));color:var(--ok)}
.rm-dot.v-no{border-color:var(--danger,#b42318);background:color-mix(in srgb,var(--danger,#b42318) 14%,var(--surface));color:var(--danger,#b42318)}
.rm-dot.v-abs{border-color:var(--ink-3);background:var(--surface-subtle);color:var(--ink-2)}
.rm-dot.v-sci{border-color:var(--warn);background:color-mix(in srgb,var(--warn) 16%,var(--surface));color:var(--warn)}
.rm-dot.cur.v-yes,.rm-dot.cur.v-no,.rm-dot.cur.v-abs,.rm-dot.cur.v-sci{box-shadow:0 0 0 2.5px var(--ink)}

/* Layer Banner (List Mode & Focus Context) */
.layer-block{margin:0 0 22px;scroll-margin-top:80px}
.layer-h{padding:12px 16px;border-radius:13px;border-inline-start:5px solid var(--lc);background:color-mix(in srgb,var(--lc) 8%,var(--surface));border-top:1px solid var(--line);border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line);margin-bottom:12px}
.layer-h h2{margin:0 0 3px;font-size:1.1rem;color:var(--ink)}
.layer-h p{margin:0;font-size:.84rem;color:var(--ink-2);line-height:1.75}

/* Article Card (Story-First + Progressive Inner Tabs) */
.art-list{display:grid;gap:14px}
.art-card{padding:20px 22px;border-radius:16px;border:1px solid var(--line);border-top:4px solid var(--lc);background:var(--surface);display:grid;gap:14px;box-shadow:0 4px 18px rgba(0,0,0,.04)}
.art-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.art-kicker{display:flex;flex-wrap:wrap;align-items:center;gap:7px}
.art-num{font-size:.76rem;font-weight:800;padding:3px 10px;border-radius:999px;background:var(--lc);color:var(--paper)}
.art-layer-pill{font-size:.74rem;font-weight:600;padding:2px 9px;border-radius:999px;background:color-mix(in srgb,var(--lc) 10%,var(--paper));color:var(--lc)}
.art-status{font-size:.74rem;font-weight:700;padding:3px 10px;border-radius:999px;border:1px solid var(--line);background:var(--paper);color:var(--ink-3)}
.art-status.yes{color:var(--ok);border-color:color-mix(in srgb,var(--ok) 45%,transparent);background:color-mix(in srgb,var(--ok) 10%,var(--surface))}
.art-status.no{color:var(--danger,#b42318);border-color:color-mix(in srgb,var(--danger,#b42318) 40%,transparent);background:color-mix(in srgb,var(--danger,#b42318) 9%,var(--surface))}
.art-status.abs{color:var(--ink-2);background:var(--surface-subtle)}
.art-status.sci{color:var(--warn);border-color:color-mix(in srgb,var(--warn) 45%,transparent);background:color-mix(in srgb,var(--warn) 11%,var(--surface))}

.art-title{margin:0;font-size:clamp(1.12rem,2.5vw,1.35rem);line-height:1.4;color:var(--ink)}

/* Plain Rule + Story Highlight */
.plain-box{padding:14px 16px;border-radius:12px;background:var(--paper);border-inline-start:4px solid var(--lc);display:grid;gap:4px}
.plain-lbl{font-size:.74rem;font-weight:800;color:var(--lc)}
.plain-box p{margin:0;font-size:1.02rem;line-height:1.9;color:var(--ink);font-weight:500}

.story-box{padding:13px 16px;border-radius:12px;background:color-mix(in srgb,var(--fam-psy) 6%,var(--paper));border:1px solid color-mix(in srgb,var(--fam-psy) 24%,var(--line));display:grid;gap:4px}
.story-lbl{font-size:.77rem;font-weight:800;color:var(--fam-psy)}
.story-box p{margin:0;font-size:.9rem;line-height:1.9;color:var(--ink-2)}

/* Inner Progressive Disclosure Tabs */
.in-tabs{display:flex;flex-wrap:wrap;gap:6px;align-items:center;border-bottom:1px solid var(--line);padding-bottom:8px}
.in-tab{font:inherit;font-size:.79rem;font-weight:700;min-height:34px;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink-2);cursor:pointer}
.in-tab:hover{border-color:var(--primary);color:var(--primary)}
.in-tab[aria-selected=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.in-pane{padding:12px 14px;border-radius:11px;background:var(--paper);border:1px solid var(--line);font-size:.87rem;line-height:1.9;color:var(--ink-2)}
.in-pane ul{margin:0;padding-inline-start:1.25em;display:grid;gap:6px}
.in-pane.trap{border-inline-start:3px solid var(--danger,#b42318);background:color-mix(in srgb,var(--danger,#b42318) 4%,var(--paper))}
.in-pane.cons{border-inline-start:3px solid var(--warn);background:color-mix(in srgb,var(--warn) 5%,var(--paper))}
.in-meta{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;align-items:center;font-size:.74rem;color:var(--ink-3)}
.in-meta button{font:inherit;font-size:.73rem;padding:2px 9px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.in-meta button:hover{border-color:var(--primary);color:var(--primary)}

/* 4-Way Tactile Citizen Vote Grid */
.vote-box{display:grid;gap:8px;padding-top:12px;border-top:1px dashed var(--line)}
.vote-prompt{font-size:.82rem;font-weight:700;color:var(--ink-2)}
.vote-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.vbtn{font:inherit;font-size:.83rem;font-weight:700;min-height:46px;padding:8px 10px;border-radius:12px;border:1.5px solid var(--line-strong);background:var(--paper);color:var(--ink);cursor:pointer;display:flex;align-items:center;justify-content:center;gap:6px;text-align:center;transition:.14s}
.vbtn:hover{transform:translateY(-1px);border-color:var(--ink)}
.vbtn:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.vbtn[aria-pressed=true].v-yes{background:var(--ok);border-color:var(--ok);color:var(--paper)}
.vbtn[aria-pressed=true].v-no{background:var(--danger,#b42318);border-color:var(--danger,#b42318);color:#fff}
.vbtn[aria-pressed=true].v-abs{background:var(--ink-2);border-color:var(--ink-2);color:var(--paper)}
.vbtn[aria-pressed=true].v-sci{background:var(--warn);border-color:var(--warn);color:var(--paper)}

/* Scientific Committee Drawer inside Card */
.sci-drawer{display:none;padding:12px 14px;border-radius:12px;border:1.5px dashed color-mix(in srgb,var(--warn) 55%,var(--line));background:color-mix(in srgb,var(--warn) 7%,var(--paper));gap:8px}
.sci-drawer.on{display:grid}
.sci-drawer label{font-size:.83rem;font-weight:700;color:var(--warn)}
.q-chips{display:flex;flex-wrap:wrap;gap:6px}
.q-chip{font:inherit;font-size:.75rem;padding:4px 10px;border-radius:999px;border:1px solid color-mix(in srgb,var(--warn) 45%,var(--line));background:var(--surface);color:var(--ink-2);cursor:pointer}
.q-chip:hover{border-color:var(--warn);color:var(--ink)}
.sci-drawer textarea{font:inherit;font-size:.86rem;padding:8px 11px;border-radius:9px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);min-height:68px;resize:vertical}

/* Focus Mode Stepper Footer */
.step-nav{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;margin-top:14px}
.step-btn{font:inherit;font-size:.86rem;font-weight:700;min-height:42px;padding:6px 16px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);cursor:pointer}
.step-btn.pri{background:var(--primary);border-color:var(--primary);color:var(--paper)}
.step-btn:disabled{opacity:.4;cursor:default}
.step-pos{font-size:.82rem;color:var(--ink-3);font-weight:600}

/* Secondary Panels (Committee, 12 Sciences, Propose & Blueprint) */
.sec-card{padding:18px 20px;border-radius:16px;border:1px solid var(--line);background:var(--surface);display:grid;gap:12px;margin-bottom:16px}
.sec-card h2{margin:0;font-size:1.2rem}
.sec-sub{margin:0;font-size:.88rem;color:var(--ink-2);line-height:1.85;max-width:74ch}

.sci-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:10px}
.sci-card{display:grid;gap:6px;align-content:start;padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--paper);text-decoration:none;color:var(--ink);transition:.15s}
.sci-card.gap{border-style:dashed;border-color:color-mix(in srgb,var(--warn) 45%,var(--line));background:color-mix(in srgb,var(--warn) 4%,var(--paper))}
.sci-card:hover{border-color:var(--primary);transform:translateY(-1px);text-decoration:none}
.sci-card:hover *{text-decoration:none}
.sci-top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:6px}
.sci-top b{font-size:.9rem}
.st-tag{font-size:.7rem;font-weight:700;padding:1px 8px;border-radius:999px;white-space:nowrap}
.st-active{background:color-mix(in srgb,var(--ok) 14%,var(--surface));color:var(--ok)}
.st-partial{background:color-mix(in srgb,var(--fam-soc) 14%,var(--surface));color:var(--fam-soc)}
.st-gap{background:color-mix(in srgb,var(--warn) 15%,var(--surface));color:var(--warn)}
.sci-card p{margin:0;font-size:.8rem;line-height:1.75;color:var(--ink-2)}

.q-list{display:grid;gap:10px}
.q-item{padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--paper);display:grid;gap:6px}
.q-item-top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:6px}
.q-item b{font-size:.92rem;color:var(--ink)}
.q-item p{margin:0;font-size:.84rem;line-height:1.8;color:var(--ink-2)}
.q-mini-btn{font:inherit;font-size:.76rem;padding:3px 10px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.q-mini-btn:hover{border-color:var(--primary);color:var(--primary)}

.form-grid{display:grid;gap:11px;max-width:740px}
.form-grid label{display:grid;gap:4px;font-size:.84rem;font-weight:700;color:var(--ink)}
.form-grid input,.form-grid select,.form-grid textarea{font:inherit;font-size:.88rem;padding:9px 12px;border-radius:10px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink)}
.form-grid textarea{min-height:80px;resize:vertical}
.btn-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}

.bp-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:10px}
.bp-col{padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--paper);display:grid;gap:6px;align-content:start}
.bp-col h3{margin:0;font-size:.88rem}
.bp-col ul{margin:0;padding-inline-start:1.15em;font-size:.82rem;line-height:1.8;color:var(--ink-2);display:grid;gap:4px}

.lib-links{display:flex;flex-wrap:wrap;gap:7px}
.lib-links a{font-size:.82rem;padding:5px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink);text-decoration:none}
.lib-links a:hover{border-color:var(--primary);color:var(--primary)}

/* Toast Feedback */
.toast{position:fixed;bottom:20px;inset-inline:0;margin:auto;width:fit-content;max-width:90vw;padding:10px 18px;border-radius:999px;background:var(--ink);color:var(--paper);font-size:.84rem;font-weight:700;box-shadow:0 8px 24px rgba(0,0,0,.22);opacity:0;transform:translateY(12px);pointer-events:none;transition:.2s;z-index:80}
.toast.on{opacity:1;transform:translateY(0)}

@media (max-width:740px){
  main.wrap{padding-block:14px 48px}
  .roadmap{grid-template-columns:repeat(6,minmax(0,1fr))}
  .vote-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .art-card{padding:15px}
  .ws-tab{flex:1 1 45%;font-size:.81rem;min-height:40px;padding:6px 8px}
}
</style>
</head><body>
<main class="wrap">
  <header class="cw-hero">
    <div class="cw-hero-top">
      <h1>کارگاه نوشتن قانون اساسی ایران به زبان ساده</h1>
      <button type="button" class="cw-theme" id="btnTheme" title="تغییر تم روشن/تاریک">◐ تم</button>
    </div>
    <p class="cw-lead">به‌جای متن خشک حقوقی، هر اصل را با <b>زبان ساده</b> و <b>داستان زندگی واقعی</b> بخوان؛ رأی بده (موافق، مخالف، ممتنع) یا برای <b>سنجش علمی عواقب</b> نشانه‌گذاری کن. رأی و یادداشت‌هایت فقط روی دستگاه خودت ذخیره می‌شود و به جایی فرستاده نمی‌شود.</p>
    <div class="prog-card" aria-label="پیشرفت بررسی قانون اساسی">
      <div class="prog-head">
        <span class="prog-title" id="progLabel">۰ از ۱۲ اصل بررسی شده</span>
        <div class="prog-counts" id="progCounts"></div>
      </div>
      <div class="prog-track" id="progTrack" aria-hidden="true"></div>
    </div>
  </header>

  <nav class="ws-tabs" role="tablist" aria-label="بخش‌های کارگاه قانون اساسی">
    <button type="button" class="ws-tab" role="tab" data-tab="articles" aria-selected="true">⚖️ اصل‌ها و رأی‌گیری <span class="ws-badge" id="bArt">۱۲</span></button>
    <button type="button" class="ws-tab" role="tab" data-tab="committee" aria-selected="false">🔬 کمیتهٔ علمی <span class="ws-badge" id="bSci">۰</span></button>
    <button type="button" class="ws-tab" role="tab" data-tab="sciences" aria-selected="false">🧭 ۱۲ علم قانون‌گذاری</button>
    <button type="button" class="ws-tab" role="tab" data-tab="blueprint" aria-selected="false">✍️ پیشنهاد و کارنامهٔ من <span class="ws-badge" id="bProp">۰</span></button>
  </nav>

  <!-- TAB 1: ARTICLES & VOTING -->
  <section class="ws-panel on" id="panel-articles" role="tabpanel">
    <div class="ctrl-bar">
      <div class="mode-seg" role="group" aria-label="حالت نمایش">
        <button type="button" id="mFocus" aria-pressed="true">مرور گام‌به‌گام (تک‌اصل)</button>
        <button type="button" id="mList" aria-pressed="false">نمای همهٔ اصل‌ها</button>
      </div>
      <div class="filter-row" id="listFilters" style="display:none"></div>
    </div>

    <div id="focusWrap">
      <nav class="roadmap" id="roadmap" aria-label="نقشهٔ ۱۲ اصل"></nav>
      <div id="focusStage"></div>
      <div class="step-nav">
        <button type="button" class="step-btn" id="btnPrev">→ اصل قبلی</button>
        <span class="step-pos" id="stepPos">اصل ۱ از ۱۲</span>
        <button type="button" class="step-btn pri" id="btnNext">اصل بعدی ←</button>
      </div>
    </div>

    <div id="listWrap" style="display:none"></div>
  </section>

  <!-- TAB 2: SCIENTIFIC COMMITTEE -->
  <section class="ws-panel" id="panel-committee" role="tabpanel">
    <div class="sec-card" id="committee">
      <h2>🔬 کمیتهٔ بررسی علمی و سنجش عواقب قانون</h2>
      <p class="sec-sub">هر اصلی را که با دکمهٔ «ارجاع به کمیتهٔ علمی» نشانه می‌زنی اینجا جمع می‌شود تا پیش از تصویب، عواقب اقتصادی، اجتماعی و روانی‌اش با شواهد تطبیقی سنجیده شود.</p>
      <div class="q-list" id="committeeList"></div>
    </div>
    <div class="sec-card">
      <h2>پرسش‌های علمیِ بازِ پیش‌فرض برای ایران</h2>
      <p class="sec-sub">این پرسش‌ها از همین حالا به بررسی میان‌رشته‌ای نیاز دارند؛ می‌توانی هرکدام را با یک کلیک به پروندهٔ کمیتهٔ علمی اضافه کنی:</p>
      <div class="q-list" id="openSciList"></div>
    </div>
  </section>

  <!-- TAB 3: 12 SCIENCES -->
  <section class="ws-panel" id="panel-sciences" role="tabpanel">
    <div class="sec-card" id="sciences">
      <h2>🧭 ۱۲ علمِ لازم برای نوشتن قانون اساسی</h2>
      <p class="sec-sub">قانون اساسی فقط کار حقوقدان نیست؛ برای آنکه روی کاغذ نماند و استبداد برنگردد، این ۱۲ علم باید کنار هم بنشینند. رشته‌های خط‌چین، جاهای خالیِ اولویت‌دار در لایهٔ ۱ دانش‌سرا هستند.</p>
      <div class="sci-grid" id="sciGrid"></div>
    </div>
    <div class="sec-card" id="library">
      <h2>📚 کتابخانهٔ قانون اساسی و طراحی نهادها</h2>
      <p class="sec-sub">همان قفسهٔ کتابخانهٔ علم دانش‌سرا، فیلترشده روی کتاب‌ها و سخنرانی‌های حقوق اساسی، تفکیک قوا، نظریهٔ بازی، اقتصاد سیاسی و گذار:</p>
      <div data-ds-shelf data-scope="constitution" data-title="قفسهٔ منابع قانون اساسی و نهادسازی"></div>
      <div class="lib-links" style="margin-top:8px">
        <a href="fields.html#d-law">صندلی‌های حقوق و عدالت انتقالی در لایهٔ ۴ ←</a>
        <a href="../phil/entries.html#montesquieu-law-liberty-separation-of-powers">تفکیک قوا (منتسکیو) ←</a>
      </div>
    </div>
  </section>

  <!-- TAB 4: PROPOSE & MY BLUEPRINT -->
  <section class="ws-panel" id="panel-blueprint" role="tabpanel">
    <div class="sec-card">
      <h2>📋 پیش‌نویس قانون اساسیِ من (کارنامهٔ رأی‌ها)</h2>
      <p class="sec-sub">خلاصهٔ انتخاب‌های تو تا این لحظه. می‌توانی این کارنامه را کپی کنی و برای بحث جمعی یا تکمیل پژوهش به اشتراک بگذاری.</p>
      <div class="bp-grid" id="bpGrid"></div>
      <div class="btn-row">
        <button type="button" class="step-btn pri" id="btnCopyReport">کپی کامل کارنامهٔ من</button>
        <button type="button" class="step-btn" id="btnResetVotes">پاک کردن رأی‌های این مرورگر</button>
      </div>
    </div>

    <div class="sec-card" id="propose">
      <h2>✍️ پیشنهاد اصل، تبصره یا داستان جدید</h2>
      <p class="sec-sub">خیلی ساده هر ایده، اصل، داستان واقعی یا لینکی که به ذهنت می‌رسد همین‌جا بنویس یا بگو (بی‌ردیابی روی دستگاه خودت ذخیره می‌شود):</p>
      <div class="form-grid">
        <textarea id="pBody" placeholder="اصل، تبصره، داستان روزمره یا لینک پیشنهادی‌ات را خیلی ساده اینجا بنویس یا با میکروفون بگو…"></textarea>
        <div class="btn-row">
          <button type="button" class="step-btn pri" id="btnAddProp">ثبت در کارنامهٔ من</button>
          <button type="button" class="step-btn" id="btnMicProp" hidden>🎙️ بگو (صوتی)</button>
        </div>
      </div>
      <div class="q-list" id="propList"></div>
    </div>
  </section>
</main>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
const SCIENCES = __SCIENCES__;
const LAYERS = __LAYERS__;
const KEY = "ds-const-votes-v1";
const PKEY = "ds-const-props-v1";
const fa = n => String(n).replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const load = (k, def) => { try { return JSON.parse(localStorage.getItem(k) || "null") || def; } catch(_) { return def; } };
const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch(_) {} };

// Theme sync
(() => {
  const root = document.documentElement;
  const saved = (() => { try { return localStorage.getItem("ds-theme"); } catch(_) { return null; } })();
  if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved);
  document.getElementById("btnTheme").addEventListener("click", () => {
    const dark = root.getAttribute("data-theme") === "dark" || (!root.getAttribute("data-theme") && matchMedia("(prefers-color-scheme:dark)").matches);
    const next = dark ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("ds-theme", next); } catch(_) {}
  });
})();

let toastT;
function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg; el.classList.add("on");
  clearTimeout(toastT);
  toastT = setTimeout(() => el.classList.remove("on"), 2400);
}

const allArticles = LAYERS.flatMap(l => l.articles.map(a => ({ ...a, layerId: l.id, layerShort: l.short, layerTitle: l.title, color: l.color })));
let votes = load(KEY, {});
let props = load(PKEY, []);
let curTab = "articles";
let viewMode = "focus"; // "focus" | "list"
let curIdx = 0;
let layerFilter = "ALL";
let statusFilter = "ALL";
const cardInnerTab = {}; // { A1: 'clauses'|'trap'|'cons' }

const V_LBL = { yes: "✓ موافق", no: "✕ مخالف", abs: "⏸ ممتنع", sci: "🔬 کمیتهٔ علمی" };
const QUICK_CHIPS = [
  "اثر اقتصادی بر دهک‌های پایین سنجیده شود",
  "تجربهٔ کشورهای مشابه مقایسه شود",
  "ریسک سوءاستفاده در شرایط بحران بررسی شود"
];

function switchTab(tab) {
  curTab = tab;
  document.querySelectorAll(".ws-tab").forEach(b => b.setAttribute("aria-selected", String(b.dataset.tab === tab)));
  document.querySelectorAll(".ws-panel").forEach(p => p.classList.toggle("on", p.id === "panel-" + tab));
  if (tab === "committee") renderCommittee();
  if (tab === "blueprint") renderBlueprint();
}
document.querySelectorAll(".ws-tab").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));

function renderCardHTML(a) {
  const v = votes[a.id] || {};
  const ch = v.choice || "";
  const itab = cardInnerTab[a.id] || "clauses";
  const stTxt = ch ? V_LBL[ch] : "در انتظار رأی";
  let paneHtml = "";
  if (itab === "clauses") {
    paneHtml = `<div class="in-pane"><ul>${a.clauses.map(c => `<li>${esc(c)}</li>`).join("")}</ul></div>`;
  } else if (itab === "trap") {
    paneHtml = `<div class="in-pane trap"><b>چرا این تبصره حیاتی است؟</b><br>${esc(a.trap)}</div>`;
  } else {
    const vidsHtml = (a.videos && a.videos.length)
      ? `<div style="margin-top:10px;padding-top:9px;border-top:1px dashed var(--line)"><b style="font-size:.8rem;display:block;margin-bottom:6px">🎬 گفت‌وگوها و ویدیوهای مرتبط برای سنجش این اصل (دیتابیس ترنسکریپت):</b><div style="display:flex;flex-wrap:wrap;gap:6px">${a.videos.map(vd => `<a href="${esc(vd.u)}" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--primary);font-size:.76rem;font-weight:700;text-decoration:none">▶ ${esc(vd.t)} ↗</a>`).join("")}</div></div>`
      : "";
    paneHtml = `<div class="in-pane cons"><b>شواهد علمی و عواقبِ احتمالی:</b><br>${esc(a.consequences)}${vidsHtml}<div class="in-meta">علم‌های پشت اصل: ${a.sciences.map(s => `<button type="button" data-go-sci="1">${esc(s)}</button>`).join("")}</div></div>`;
  }
  return `
  <article class="art-card" id="art-${a.id}" style="--lc:${a.color}" data-aid="${a.id}">
    <div class="art-top">
      <div class="art-kicker">
        <span class="art-num">${esc(a.num)}</span>
        <span class="art-layer-pill">${esc(a.layerShort)}</span>
      </div>
      <span class="art-status ${ch}">${stTxt}</span>
    </div>
    <h3 class="art-title">${esc(a.title)}</h3>
    <div class="plain-box">
      <span class="plain-lbl">به زبان ساده</span>
      <p>${esc(a.plain)}</p>
    </div>
    <div class="story-box">
      <span class="story-lbl">📖 به زبان داستان یعنی چی؟</span>
      <p>${esc(a.story)}</p>
    </div>
    <div>
      <div class="in-tabs" role="tablist">
        <button type="button" class="in-tab" data-it="clauses" aria-selected="${itab==="clauses"}">تبصره‌ها (${fa(a.clauses.length)})</button>
        <button type="button" class="in-tab" data-it="trap" aria-selected="${itab==="trap"}">⚠️ تلهٔ واژه‌های مبهم</button>
        <button type="button" class="in-tab" data-it="cons" aria-selected="${itab==="cons"}">🔬 شواهد و عواقب</button>
      </div>
      ${paneHtml}
    </div>
    <div class="vote-box">
      <span class="vote-prompt">نظر تو دربارهٔ این اصل چیست؟</span>
      <div class="vote-grid" data-aid="${a.id}">
        <button type="button" class="vbtn v-yes" data-ch="yes" aria-pressed="${ch==="yes"}">✓ موافقم</button>
        <button type="button" class="vbtn v-no"  data-ch="no"  aria-pressed="${ch==="no"}">✕ مخالفم</button>
        <button type="button" class="vbtn v-abs" data-ch="abs" aria-pressed="${ch==="abs"}">⏸ ممتنع</button>
        <button type="button" class="vbtn v-sci" data-ch="sci" aria-pressed="${ch==="sci"}">🔬 کمیتهٔ علمی</button>
      </div>
      <div class="sci-drawer ${ch==="sci" ? "on" : ""}" id="sn-${a.id}">
        <label for="ta-${a.id}">چه نکته‌ای باید توسط کمیتهٔ علمی بررسی شود؟ (روی یک گزینه بزن یا خودت بنویس)</label>
        <div class="q-chips">${QUICK_CHIPS.map(q => `<button type="button" class="q-chip" data-chip-for="${a.id}" data-q="${esc(q)}">+ ${esc(q)}</button>`).join("")}</div>
        <textarea id="ta-${a.id}" data-note-for="${a.id}" placeholder="${esc(a.openQ)}">${esc(v.note || "")}</textarea>
      </div>
    </div>
  </article>`;
}

function renderProgress() {
  let y=0, n=0, ab=0, sc=0;
  allArticles.forEach(a => {
    const ch = (votes[a.id] || {}).choice;
    if (ch === "yes") y++; else if (ch === "no") n++; else if (ch === "abs") ab++; else if (ch === "sci") sc++;
  });
  const done = y + n + ab + sc, tot = allArticles.length;
  document.getElementById("progLabel").textContent = done === tot
    ? `آفرین! هر ${fa(tot)} اصل را بررسی کردی`
    : `${fa(done)} از ${fa(tot)} اصل بررسی شده`;
  document.getElementById("progCounts").innerHTML =
    `<span class="p-chip yes">✓ موافق: ${fa(y)}</span>` +
    `<span class="p-chip no">✕ مخالف: ${fa(n)}</span>` +
    `<span class="p-chip">⏸ ممتنع: ${fa(ab)}</span>` +
    `<span class="p-chip sci">🔬 کمیتهٔ علمی: ${fa(sc)}</span>`;
  document.getElementById("progTrack").innerHTML =
    `<div class="prog-seg yes" style="width:${(y/tot)*100}%"></div>` +
    `<div class="prog-seg no"  style="width:${(n/tot)*100}%"></div>` +
    `<div class="prog-seg abs" style="width:${(ab/tot)*100}%"></div>` +
    `<div class="prog-seg sci" style="width:${(sc/tot)*100}%"></div>`;
  document.getElementById("bSci").textContent = fa(sc);
  document.getElementById("bProp").textContent = fa(props.length);
}

function renderRoadmap() {
  document.getElementById("roadmap").innerHTML = allArticles.map((a, i) => {
    const ch = (votes[a.id] || {}).choice || "";
    const cls = ["rm-dot", i === curIdx ? "cur" : "", ch ? "v-" + ch : ""].filter(Boolean).join(" ");
    return `<button type="button" class="${cls}" style="--lc:${a.color}" data-idx="${i}" title="${esc(a.num + ': ' + a.title)}">${fa(i + 1)}</button>`;
  }).join("");
}

function renderFocus() {
  renderRoadmap();
  const a = allArticles[curIdx];
  document.getElementById("focusStage").innerHTML = renderCardHTML(a);
  document.getElementById("stepPos").textContent = `اصل ${fa(curIdx + 1)} از ${fa(allArticles.length)} · ${a.layerShort}`;
  document.getElementById("btnPrev").disabled = curIdx === 0;
  document.getElementById("btnNext").textContent = curIdx === allArticles.length - 1 ? "مشاهدهٔ کارنامهٔ من ←" : "اصل بعدی ←";
}

function renderListFilters() {
  const f = document.getElementById("listFilters");
  const lBtns = [{ id: "ALL", lbl: "همهٔ ۶ لایه" }, ...LAYERS.map((l, i) => ({ id: l.id, lbl: `${fa(i+1)}. ${l.short}` }))];
  const sBtns = [
    { id: "ALL", lbl: "همه وضعیت‌ها" },
    { id: "NONE", lbl: "بی‌رأی" },
    { id: "yes", lbl: "موافق" },
    { id: "no", lbl: "مخالف" },
    { id: "sci", lbl: "کمیتهٔ علمی" }
  ];
  f.innerHTML =
    lBtns.map(b => `<button type="button" class="fpill" data-lf="${b.id}" aria-pressed="${layerFilter===b.id}">${b.lbl}</button>`).join("") +
    `<span style="color:var(--line-strong)">|</span>` +
    sBtns.map(b => `<button type="button" class="fpill" data-sf="${b.id}" aria-pressed="${statusFilter===b.id}">${b.lbl}</button>`).join("");
}

function renderList() {
  renderListFilters();
  const htmlBlocks = LAYERS.filter(l => layerFilter === "ALL" || l.id === layerFilter).map(l => {
    const arts = l.articles.map(a => ({ ...a, layerId: l.id, layerShort: l.short, layerTitle: l.title, color: l.color }))
      .filter(a => {
        const ch = (votes[a.id] || {}).choice || "";
        if (statusFilter === "ALL") return true;
        if (statusFilter === "NONE") return !ch;
        return ch === statusFilter;
      });
    if (!arts.length) return "";
    return `<section class="layer-block" id="${l.id}" style="--lc:${l.color}">
      <div class="layer-h"><h2>${esc(l.title)}</h2><p>${esc(l.desc)}</p></div>
      <div class="art-list">${arts.map(renderCardHTML).join("")}</div>
    </section>`;
  }).join("");
  document.getElementById("listWrap").innerHTML = htmlBlocks || '<div class="sec-card"><p class="sec-sub">هیچ اصلی با این فیلتر پیدا نشد.</p></div>';
}

function setMode(m) {
  viewMode = m;
  document.getElementById("mFocus").setAttribute("aria-pressed", String(m === "focus"));
  document.getElementById("mList").setAttribute("aria-pressed", String(m === "list"));
  document.getElementById("focusWrap").style.display = m === "focus" ? "block" : "none";
  document.getElementById("listWrap").style.display = m === "list" ? "block" : "none";
  document.getElementById("listFilters").style.display = m === "list" ? "flex" : "none";
  if (m === "focus") renderFocus(); else renderList();
}

function renderCommittee() {
  const scItems = allArticles.filter(a => (votes[a.id] || {}).choice === "sci");
  document.getElementById("committeeList").innerHTML = scItems.length
    ? scItems.map(a => {
        const note = (votes[a.id] || {}).note || "";
        return `<div class="q-item">
          <div class="q-item-top">
            <b>${esc(a.num)} — ${esc(a.title)}</b>
            <button type="button" class="q-mini-btn" data-jump-aid="${a.id}">بازگشت به اصل ←</button>
          </div>
          <p>${note ? esc(note) : esc(a.openQ)}</p>
        </div>`;
      }).join("")
    : '<p class="sec-sub">هنوز اصلی را به کمیتهٔ علمی ارجاع نداده‌ای. روی هر اصل دکمهٔ «🔬 کمیتهٔ علمی» را بزن یا از پرسش‌های بازِ زیر یکی را انتخاب کن.</p>';

  document.getElementById("openSciList").innerHTML = allArticles.filter(a => (votes[a.id] || {}).choice !== "sci").slice(0, 6).map(a =>
    `<div class="q-item">
      <div class="q-item-top">
        <b>${esc(a.num)}: ${esc(a.title)}</b>
        <button type="button" class="q-mini-btn" data-refer-aid="${a.id}">+ ارجاع به کمیتهٔ علمی</button>
      </div>
      <p>${esc(a.openQ)}</p>
    </div>`
  ).join("");
}

function renderBlueprint() {
  const groups = { yes: [], no: [], sci: [], abs: [] };
  allArticles.forEach(a => {
    const ch = (votes[a.id] || {}).choice;
    if (ch && groups[ch]) groups[ch].push(a);
  });
  const col = (t, arr, color) => `<div class="bp-col" style="border-top:3px solid ${color}">
    <h3>${t} (${fa(arr.length)})</h3>
    ${arr.length ? `<ul>${arr.map(a => `<li><b>${esc(a.num)}:</b> ${esc(a.title)}</li>`).join("")}</ul>` : '<p class="sec-sub" style="font-size:.8rem">موردی ثبت نشده.</p>'}
  </div>`;
  document.getElementById("bpGrid").innerHTML =
    col("✓ اصل‌های مورد تأیید تو", groups.yes, "var(--ok)") +
    col("🔬 ارجاع‌شده به کمیتهٔ علمی", groups.sci, "var(--warn)") +
    col("✕ اصل‌های مورد مخالفت", groups.no, "var(--danger,#b42318)");
  document.getElementById("propList").innerHTML = props.length
    ? props.map((p, i) => `<div class="q-item"><div class="q-item-top"><b>${fa(i+1)}. ${esc(p.title)}</b><span style="font-size:.76rem;color:var(--ink-3)">${esc(p.layer)}</span></div><p>${esc(p.body)}</p></div>`).join("")
    : '<p class="sec-sub">هنوز اصل یا تبصرهٔ جدیدی ثبت نکرده‌ای.</p>';
}

// Render 12 Sciences once
(() => {
  const ST = { active: ["فعال در لایهٔ ۱", "st-active"], partial: ["بخشی موجود", "st-partial"], gap: ["جای خالی · اولویت", "st-gap"] };
  document.getElementById("sciGrid").innerHTML = SCIENCES.map((s, i) => {
    const [lbl, cls] = ST[s.status];
    return `<a class="sci-card ${s.status==="gap"?"gap":""}" href="${esc(s.link)}"><div class="sci-top"><b>${fa(i+1)}. ${esc(s.name)}</b><span class="st-tag ${cls}">${lbl}</span></div><p>${esc(s.role)}</p></a>`;
  }).join("");
})();

// Delegated interactions for articles
function handleArticleClick(ev) {
  const sciJump = ev.target.closest("[data-go-sci]");
  if (sciJump) { switchTab("sciences"); return; }

  const it = ev.target.closest(".in-tab");
  if (it) {
    const card = it.closest(".art-card");
    cardInnerTab[card.dataset.aid] = it.dataset.it;
    if (viewMode === "focus") renderFocus(); else renderList();
    return;
  }

  const chip = ev.target.closest(".q-chip");
  if (chip) {
    const aid = chip.dataset.chipFor, q = chip.dataset.q;
    const ta = document.getElementById("ta-" + aid);
    if (ta) {
      ta.value = ta.value ? ta.value.trim() + " — " + q : q;
      votes[aid] = { ...(votes[aid] || { choice: "sci" }), choice: "sci", note: ta.value };
      save(KEY, votes);
      toast("پرسش به پروندهٔ کمیتهٔ علمی اضافه شد");
    }
    return;
  }

  const vb = ev.target.closest(".vbtn");
  if (vb) {
    const aid = vb.parentNode.dataset.aid, ch = vb.dataset.ch;
    const cur = votes[aid] || {};
    const nextCh = cur.choice === ch ? "" : ch;
    votes[aid] = { choice: nextCh, note: cur.note || "" };
    save(KEY, votes);
    renderProgress();
    if (viewMode === "focus") renderFocus(); else renderList();
    toast(nextCh ? `ثبت شد: ${V_LBL[nextCh]}` : "رأی این اصل برداشته شد");
  }
}

document.getElementById("panel-articles").addEventListener("click", ev => {
  const rm = ev.target.closest(".rm-dot");
  if (rm) { curIdx = Number(rm.dataset.idx); renderFocus(); return; }
  const lf = ev.target.closest("[data-lf]");
  if (lf) { layerFilter = lf.dataset.lf; renderList(); return; }
  const sf = ev.target.closest("[data-sf]");
  if (sf) { statusFilter = sf.dataset.sf; renderList(); return; }
  handleArticleClick(ev);
});

document.getElementById("panel-articles").addEventListener("input", ev => {
  const ta = ev.target.closest("[data-note-for]"); if (!ta) return;
  const aid = ta.dataset.noteFor;
  votes[aid] = { ...(votes[aid] || { choice: "sci" }), choice: "sci", note: ta.value };
  save(KEY, votes);
});

document.getElementById("panel-committee").addEventListener("click", ev => {
  const jb = ev.target.closest("[data-jump-aid]");
  if (jb) {
    const idx = allArticles.findIndex(a => a.id === jb.dataset.jumpAid);
    if (idx >= 0) { curIdx = idx; switchTab("articles"); setMode("focus"); }
    return;
  }
  const rb = ev.target.closest("[data-refer-aid]");
  if (rb) {
    const a = allArticles.find(x => x.id === rb.dataset.referAid);
    if (a) {
      votes[a.id] = { choice: "sci", note: a.openQ };
      save(KEY, votes);
      renderProgress(); renderCommittee();
      toast(`${a.num} به کمیتهٔ علمی ارجاع شد`);
    }
  }
});

document.getElementById("mFocus").addEventListener("click", () => setMode("focus"));
document.getElementById("mList").addEventListener("click", () => setMode("list"));
document.getElementById("btnPrev").addEventListener("click", () => { if (curIdx > 0) { curIdx--; renderFocus(); scrollTo({ top: 0, behavior: "smooth" }); } });
document.getElementById("btnNext").addEventListener("click", () => {
  if (curIdx < allArticles.length - 1) { curIdx++; renderFocus(); scrollTo({ top: 0, behavior: "smooth" }); }
  else { switchTab("blueprint"); scrollTo({ top: 0, behavior: "smooth" }); }
});

// Keyboard navigation in Focus Mode
addEventListener("keydown", ev => {
  if (curTab !== "articles" || viewMode !== "focus") return;
  if (/INPUT|TEXTAREA|SELECT/.test((document.activeElement || {}).tagName || "")) return;
  if (ev.key === "ArrowLeft" && curIdx < allArticles.length - 1) { curIdx++; renderFocus(); }
  if (ev.key === "ArrowRight" && curIdx > 0) { curIdx--; renderFocus(); }
});

const _SR = window.SpeechRecognition || window.webkitSpeechRecognition;
const _mp = document.getElementById("btnMicProp");
if (_SR && _mp) {
  _mp.hidden = false;
  _mp.addEventListener("click", () => {
    if (_mp._r) { _mp._r.stop(); return; }
    const r = new _SR(); r.lang = "fa-IR"; r.interimResults = false; _mp._r = r;
    _mp.textContent = "⏹ گوش می‌دهم…";
    r.onresult = e => { const t = Array.from(e.results).map(x => x[0].transcript).join(" ").trim(); const ta = document.getElementById("pBody"); if (t && ta) ta.value = (ta.value ? ta.value + " " : "") + t; };
    const done = () => { _mp._r = null; _mp.textContent = "🎙️ بگو (صوتی)"; };
    r.onend = done; r.onerror = done; try { r.start(); } catch (_) { done(); }
  });
}

document.getElementById("btnAddProp").addEventListener("click", () => {
  const body = document.getElementById("pBody").value.trim();
  if (!body) { toast("اول یک جمله بنویس یا با میکروفون بگو"); return; }
  const title = body.split("\n")[0].slice(0, 80);
  props.unshift({ layer: "پیشنهاد شهروندی", title, body });
  save(PKEY, props);
  document.getElementById("pBody").value = "";
  renderProgress(); renderBlueprint();
  toast("پیشنهاد تو در کارنامه ثبت شد ✓");
});

document.getElementById("btnCopyReport").addEventListener("click", async () => {
  const lines = ["=== کارنامهٔ رأی و بررسی علمیِ قانون اساسی (دانش‌سرا) ==="];
  allArticles.forEach(a => {
    const v = votes[a.id];
    if (v && v.choice) lines.push(`- ${a.num} (${a.title}): ${V_LBL[v.choice]}${v.note ? " | یادداشت علمی: " + v.note : ""}`);
  });
  if (props.length) {
    lines.push("\n=== پیشنهادهای تازه ===");
    props.forEach((p, i) => lines.push(`${i+1}. [${p.layer}] ${p.title}\n   ${p.body}`));
  }
  try { await navigator.clipboard.writeText(lines.join("\n")); toast("کارنامه کپی شد؛ آمادهٔ اشتراک‌گذاری است"); }
  catch(_) { toast("کپی خودکار در این مرورگر ممکن نبود"); }
});

document.getElementById("btnResetVotes").addEventListener("click", () => {
  if (!confirm("همهٔ رأی‌های ذخیره‌شده در این مرورگر پاک شود؟")) return;
  votes = {}; save(KEY, votes);
  renderProgress(); renderBlueprint();
  if (viewMode === "focus") renderFocus(); else renderList();
  toast("رأی‌های این مرورگر پاک شد");
});

// Initial render + smart hash routing (#L1..#L6, #committee, #sciences, #propose)
renderProgress();
const h = location.hash.slice(1);
if (h === "committee") { switchTab("committee"); }
else if (h === "sciences" || h === "library") { switchTab("sciences"); }
else if (h === "propose") { switchTab("blueprint"); setTimeout(() => { const el = document.getElementById("propose"); if (el) el.scrollIntoView({ behavior: "smooth" }); }, 40); }
else if (/^L[1-6]$/.test(h)) {
  setMode("list");
  setTimeout(() => { const el = document.getElementById(h); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }, 40);
} else {
  setMode("focus");
}
</script>
</body></html>'''

out = (PAGE
    .replace('__CSP__', CSP)
    .replace('__SCIENCES__', json.dumps(SCIENCES_12, ensure_ascii=False))
    .replace('__LAYERS__', json.dumps(LAYERS_DATA, ensure_ascii=False)))
open(f'{R}/sakht/constitution.html', 'w', encoding='utf-8').write(out)
print('Built sakht/constitution.html:', len(out) // 1024, 'KB;', len(SCIENCES_12), 'sciences;', sum(len(l['articles']) for l in LAYERS_DATA), 'articles across', len(LAYERS_DATA), 'layers')
