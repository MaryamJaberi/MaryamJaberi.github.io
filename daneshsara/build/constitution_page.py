# -*- coding: utf-8 -*-
"""Build sakht/constitution.html — کارگاه نوشتن قانون اساسی ایران به زبان ساده:
- نقشهٔ ۱۲ علمِ لازم برای قانون‌گذاری اساسی (با وضعیت پوشش در لایهٔ ۱ دانش‌سرا)
- لایه‌ها، اصل‌ها و تبصره‌ها به زبان ساده + داستان ملموسِ هر اصل + تلهٔ واژه‌های مبهم + شواهد و عواقب
- ۴ وضعیت رأی شهروندی: موافق / مخالف / ممتنع / ارجاع به کمیتهٔ بررسی علمی و سنجش عواقب
- پیشنهاد اصل یا تبصرهٔ تازه + کپی کارنامهٔ رأی‌ها (بی‌ردیابی، بدون حساب کاربری)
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
    {"id":"impact", "name":"ارزیابی علمی اثر قانون (RIA)",     "status":"gap",    "link":"../iran/problems.html#d-policy","role":"سنجش پیشینی عواقب اقتصادی، اجتماعی و روانی هر ماده و تبصره پیش از تصویب نهایی."},
]

LAYERS_DATA = [
    {
        "id": "L1",
        "title": "لایهٔ ۱ · حقوق بنیادین و خط قرمزهای غیرقابل‌نقض",
        "desc": "قواعدی که هیچ دولت، مجلس یا اکثریتی حق ندارد حتی با ۹۰ درصد رأی آن‌ها را از یک شهروند بگیرد.",
        "color": "#0A6B60",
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
                "consequences": "تجربهٔ تطبیقی نشان می‌دهد بند برابریِ بدون استثنا سرمایهٔ انسانی و مشارکت اقتصادی زنان و اقلیت‌ها را بالا می‌برد؛ اما بدون تبصرهٔ ۲ (ضمانت اجرا و جبران خسارت) روی کاغذ می‌ماند."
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
                "consequences": "رسانهٔ آزاد هزینهٔ فساد را به‌شدت بالا می‌برد (آمارتیا سن نشان داد در دموکراسی‌های دارای مطبوعات آزاد قحطی بزرگ رخ نمی‌دهد). ریسک جانبی: انتشار نفرت‌پراکنی و دروغ سازمان‌یافته که باید با شفافیت مالی رسانه‌ها و حق پاسخگویی مهار شود، نه سانسور دولتی."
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
                "consequences": "پژوهش‌های روان‌شناسی قضایی (Kassin و همکاران) ثابت کرده بازجویی تحت فشار درصد بالایی اعتراف دروغین تولید می‌کند و امنیت واقعی را هم پایین می‌آورد."
            }
        ]
    },
    {
        "id": "L2",
        "title": "لایهٔ ۲ · تقسیم قدرت، مهار استبداد و گردش مسالمت‌آمیز",
        "desc": "چطور ساختار قدرت را طوری بچینیم که هیچ فرد یا نهادی نتواند همه‌چیز را قبضه کند — حتی اگر اول کار محبوب باشد؟",
        "color": "#1F5E78",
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
                "consequences": "محدودیت دوره خطر «رهبرِ همیشگی» را کم می‌کند. چالش احتمالی: کوتاه‌مدت شدن افقِ سیاست‌گذاری مدیران — که باید با نهادهای حرفه‌ای و مستقلِ غیرحزبی (مثل بانک مرکزی و سازمان برنامهٔ مستقل) جبران شود."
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
                "consequences": "استقلال قضایی هم حقوق شهروندان را حفظ می‌کند و هم سرمایه‌گذاری اقتصادی را (چون قراردادها امن می‌شوند). نیاز به بررسی علمی: سازوکار دقیقِ پاسخگویی قضات فاسد بدون آسیب به استقلال قضات سالم."
            }
        ]
    },
    {
        "id": "L3",
        "title": "لایهٔ ۳ · بی‌طرفی دولت، تنوع فرهنگی و تمرکززدایی",
        "desc": "چطور ۸۷ میلیون نفر با زبان‌ها، باورها و استان‌های گوناگون در یک کشور واحد احساس «خانهٔ مشترک» کنند؟",
        "color": "#6A4C93",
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
                "consequences": "همزیستی مسالمت‌آمیز و کاهش شکاف دینی–حکومتی. نکتهٔ نیازمند بررسی علمی: تکلیفِ عادلانه و شفافِ موقوفات تاریخی و مدارس سنتی در دورهٔ گذار."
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
                "consequences": "موضوعِ بسیار حساس در ایران؛ یکی از بهترین نامزدها برای «ارجاع به کمیتهٔ علمی» جهت مقایسهٔ مدل‌های تمرکززدایی (مثل اسپانیا، آلمان، فرانسه، ژاپن) با جغرافیا و اقتصاد ایران."
            }
        ]
    },
    {
        "id": "L4",
        "title": "لایهٔ ۴ · اقتصاد شفاف، ثروت ملی و حق نسل‌های آینده",
        "desc": "چطور رانت نفتی، چاپ پولِ بی‌ضابطه و نابودی آب و خاک را در سطح قانون اساسی قفل کنیم؟",
        "color": "#B45309",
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
                "sciences": ["اقتصاد سیاسی", "مالیهٔ عمومی", "ارزیابی اثر قانون"],
                "consequences": "الگوی صندوق ثروت نروژ و استقلال بانک مرکزی تورم را مهار و رانت را کم می‌کند. نیاز به سنجش علمی: در ۳ سال اول پس از گذار (که زیرساخت‌ها نیاز به بازسازی فوری دارند) چه سقفِ موقتی برای برداشت از درآمد نفت منطقی است؟"
            },
            {
                "id": "A9",
                "num": "اصل ۹",
                "title": "حق آب، هوای پاک و حفاظت از محیط‌زیست برای نسل‌های آینده",
                "plain": "آب، خاک، جنگل، تالاب و هوای پاک امانتِ نسل‌های آینده است؛ هیچ پروژهٔ دولتی یا خصوصی بدون ارزیابی مستقلِ اثر محیط‌زیستی (EIA) و انتشار علنی آن حق اجرا ندارد.",
                "clauses": [
                    "تبصرهٔ ۱: حقابهٔ زیست‌محیطی تالاب‌ها، رودخانه‌ها و سفره‌های زیرزمینی بر طرح‌های توسعه‌ایِ پرمصرف اولویت قانونی دارد.",
                    "تبصرهٔ ۲: هر شهروند یا انجمن محلی حق دارد علیه تخریب محیط‌زیست یا آلودگیِ صنعتی در دادگاه شکایت کند (دعوای نفع عمومی)."
                ],
                "story": "شرکتی می‌خواهد کارخانهٔ آب‌برِ فولاد در دل یک دشتِ خشکِ مرکزی بسازد. با اصل ۹، قبل از کلنگ‌زنی باید گزارش مستقل آب و فرونشست علنی منتشر شود و کشاورزان و ساکنان همان دشت با تبصرهٔ ۲ می‌توانند در دادگاه جلوی پروژه را بگیرند.",
                "trap": "اگر حق محیط‌زیست فقط یک جملهٔ تشریفاتی بدون «حق شکایت شهروندی» باشد، در برابر فشار پروژه‌های بزرگ هیچ کارایی ندارد.",
                "sciences": ["حقوق محیط‌زیست", "اقتصاد منابع آب", "ارزیابی اثر قانون"],
                "consequences": "نجات بلندمدت زیست‌پذیری ایران. چالش نیازمند بررسی علمی: توازن میان حفظ سفره‌های آب و حمایت معیشتی از کشاورزانی که شغلشان به آبِ فعلی وابسته است."
            }
        ]
    },
    {
        "id": "L5",
        "title": "لایهٔ ۵ · حقوق دیجیتال، حریم خصوصی و مهار وضعیت اضطراری",
        "desc": "قانون اساسیِ قرن بیست‌ویکم: ممنوعیت قطع اینترنت، شنود بی‌حکم و جلوگیری از سوءاستفاده از شرایط بحران.",
        "color": "#355C7D",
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
                "consequences": "رشد اقتصاد دیجیتال، شفافیت و ایمنی در بحران. نکتهٔ نیازمند بررسی کمیتهٔ علمی: سازوکار دقیق و قضاییِ مقابله با جرائم سایبری و سوءاستفاده از کودکان بدون ایجاد زیرساخت سانسور عمومی."
            },
            {
                "id": "A11",
                "num": "اصل ۱۱",
                "title": "سقف سخت برای «وضعیت اضطراری» (قفلِ ضدکودتا)",
                "plain": "دولت تنها در جنگ واقعی یا فاجعهٔ طبیعیِ شدید می‌تواند با رأی دوسوم مجلس وضعیت اضطراریِ محدود اعلام کند؛ آن‌هم حداکثر برای ۳۰ روز و بدون تعلیق حقوق بنیادین (منع شکنجه، حق وکیل، آزادی مطبوعات).",
                "clauses": [
                    "تبصرهٔ ۱: مجلس در وضعیت اضطراری قابل انحلال نیست و تمدید هر ۳۰ روز دوباره به رأی دوسوم مجلس نیاز دارد.",
                    "تبصرهٔ ۲: پس از پایان وضعیت اضطراری، همهٔ تصمیم‌های گرفتهشده به‌صورت خودکار لغو و توسط دادگاه قانون اساسی حسابرسی می‌شوند."
                ],
                "story": "در تاریخ جهان (از جمهوری وایمار تا ده‌ها کشور دیگر)، بیشتر دموکراسی‌ها نه با تانک، بلکه با یک «وضعیت اضطراریِ موقت» که سال‌ها تمدید شد سقوط کردند. اصل ۱۱ اجازه نمی‌دهد ترسِ یک بحران به پایانِ آزادی تبدیل شود.",
                "trap": "دادن اختیار اعلام وضعیت اضطراری به تنهایی به رئیس‌جمهور یا امکان تعلیق مجلس و دادگاه در بحران.",
                "sciences": ["تاریخ حقوقی", "روان‌شناسی سیاسی", "نظریهٔ بازی"],
                "consequences": "سد محکم در برابر کودتای قانونی؛ نیاز به بررسی علمی دربارهٔ سرعت واکنش در بحران‌های فوری (مثل زلزلهٔ بزرگ) ظرف ۲۴ ساعت اول پیش از تشکیل جلسهٔ مجلس."
            }
        ]
    },
    {
        "id": "L6",
        "title": "لایهٔ ۶ · قفلِ اصلاح قانون اساسی (تغییرپذیر ولی غیرقابل‌مصادره)",
        "desc": "قانون اساسی نه باید سنگی و تغییرناپذیر باشد و نه آن‌قدر سست که هر مجلسِ موقتی آن را به نفع خودش عوض کند.",
        "color": "#5B4B8A",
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
                "sciences": ["حقوق اساسی تطبیقی", "ارزیابی اثر قانون", "زبان‌شناسی حقوقی"],
                "consequences": "ایجاد توازن میان ثبات قانون و حق نسل‌های آینده برای اصلاح آن."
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
<meta name="description" content="کارگاه تعاملی و داستان‌محور نوشتن قانون اساسی ایران: ۱۲ علمِ لازم، لایه‌ها و تبصره‌ها به زبان ساده، رأی شهروندی (موافق/مخالف/ممتنع) و ارجاع به کمیتهٔ بررسی علمی و سنجش عواقب.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink)}
main.wrap{padding-block:var(--s6) var(--s16)}
h1{font-size:clamp(1.75rem,4.2vw,2.45rem);margin:0 0 var(--s2);line-height:1.3}
.lead{color:var(--ink-2);max-width:76ch;line-height:1.95;margin:0 0 var(--s5)}
.nav-pills{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 var(--s6)}
.nav-pills a{font-size:.82rem;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);text-decoration:none}
.nav-pills a:hover{border-color:var(--primary);color:var(--primary)}

/* 12 Sciences Map */
.sec-box{margin:0 0 var(--s8);padding:var(--s5);border-radius:16px;border:1px solid var(--line);background:var(--surface);scroll-margin-top:68px}
.sec-box h2{margin:0 0 6px;font-size:1.3rem}
.sec-sub{margin:0 0 var(--s4);font-size:.9rem;color:var(--ink-2);line-height:1.85;max-width:76ch}
.sci-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:10px}
.sci-card{display:grid;gap:5px;align-content:start;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--paper);text-decoration:none;color:var(--ink)}
.sci-card.gap{border-style:dashed;background:color-mix(in srgb,#b7791f 5%,var(--paper))}
.sci-card:hover{border-color:var(--primary);text-decoration:none}
.sci-card:hover *{text-decoration:none}
.sci-top{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.sci-top b{font-size:.92rem}
.st-tag{font-size:.7rem;font-weight:700;padding:1px 8px;border-radius:999px;white-space:nowrap}
.st-active{background:#dcefe6;color:#1d5a3f}
.st-partial{background:#e4eef5;color:#1f4e79}
.st-gap{background:#fbeed2;color:#7a4b06}
.sci-card p{margin:0;font-size:.81rem;line-height:1.75;color:var(--ink-2)}

/* Summary Bar */
.tally-bar{position:sticky;top:44px;z-index:20;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:10px 15px;border-radius:14px;border:1px solid var(--line-strong);background:color-mix(in srgb,var(--surface) 95%,transparent);backdrop-filter:blur(6px);margin:0 0 var(--s6);box-shadow:0 4px 16px rgba(0,0,0,.05)}
.tally-nums{display:flex;flex-wrap:wrap;gap:8px;font-size:.82rem}
.t-chip{padding:3px 10px;border-radius:999px;border:1px solid var(--line);background:var(--paper);font-weight:600}
.t-yes{color:#1d5a3f;border-color:#9fd3b8}.t-no{color:#9f1239;border-color:#e5a3b3}.t-abs{color:var(--ink-2)}.t-sci{color:#7a4b06;border-color:#e3bf76;background:#fdf6e7}
.tally-acts{display:flex;flex-wrap:wrap;gap:6px}
.tally-acts button{font:inherit;font-size:.8rem;padding:5px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink);cursor:pointer}
.tally-acts button.pri{background:var(--primary);border-color:var(--primary);color:#fff;font-weight:700}

/* Constitution Layers & Articles */
.layer-block{margin:0 0 var(--s8);scroll-margin-top:110px}
.layer-h{padding:14px 18px;border-radius:14px;border-inline-start:6px solid var(--lc);background:color-mix(in srgb,var(--lc) 7%,var(--surface));border-top:1px solid var(--line);border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line);margin-bottom:14px}
.layer-h h2{margin:0 0 4px;font-size:1.22rem;color:var(--ink)}
.layer-h p{margin:0;font-size:.88rem;color:var(--ink-2);line-height:1.8}
.art-list{display:grid;gap:14px}
.art-card{padding:18px 20px;border-radius:14px;border:1px solid var(--line);background:var(--surface);display:grid;gap:12px}
.art-head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:8px}
.art-head h3{margin:0;font-size:1.1rem;line-height:1.5}
.art-num{font-size:.76rem;font-weight:800;padding:2px 10px;border-radius:999px;background:var(--lc);color:#fff;margin-inline-end:8px}
.art-plain{margin:0;font-size:.98rem;line-height:1.9;padding:10px 14px;border-radius:10px;background:var(--paper);border-inline-start:3px solid var(--lc);font-weight:500}
.clauses{margin:0;padding-inline-start:1.2em;display:grid;gap:6px;font-size:.88rem;line-height:1.85;color:var(--ink-2)}
.info-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:10px}
.info-box{padding:11px 14px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font-size:.84rem;line-height:1.85;color:var(--ink-2)}
.info-box b{display:block;color:var(--ink);margin-bottom:3px;font-size:.86rem}
.info-box.story{border-inline-start:3px solid #0A6B60}
.info-box.trap{border-inline-start:3px solid #9F1239}
.info-box.cons{border-inline-start:3px solid #B45309}
.sci-tags{display:flex;flex-wrap:wrap;gap:5px;align-items:center;font-size:.75rem;color:var(--ink-3)}
.sci-tags span{padding:2px 9px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink-2)}

/* 4-way Citizen Vote Row */
.vote-row{display:flex;flex-wrap:wrap;gap:7px;padding-top:10px;border-top:1px dashed var(--line);align-items:center}
.vbtn{font:inherit;font-size:.82rem;padding:6px 13px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink);cursor:pointer;transition:.14s}
.vbtn:hover{border-color:var(--ink)}
.vbtn[aria-pressed=true].v-yes{background:#1d5a3f;border-color:#1d5a3f;color:#fff;font-weight:700}
.vbtn[aria-pressed=true].v-no{background:#9f1239;border-color:#9f1239;color:#fff;font-weight:700}
.vbtn[aria-pressed=true].v-abs{background:#5c574f;border-color:#5c574f;color:#fff;font-weight:700}
.vbtn[aria-pressed=true].v-sci{background:#b45309;border-color:#b45309;color:#fff;font-weight:700}
.sci-note-wrap{display:none;margin-top:8px;padding:10px 12px;border-radius:10px;border:1px dashed #b45309;background:color-mix(in srgb,#b45309 6%,var(--paper))}
.sci-note-wrap.on{display:grid;gap:6px}
.sci-note-wrap label{font-size:.82rem;font-weight:700;color:#7a4b06}
.sci-note-wrap textarea{font:inherit;font-size:.85rem;padding:7px 10px;border-radius:8px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);min-height:66px;resize:vertical}

/* Committee Queue & Propose Form */
.form-grid{display:grid;gap:10px;max-width:740px}
.form-grid label{display:grid;gap:4px;font-size:.84rem;font-weight:600}
.form-grid input,.form-grid select,.form-grid textarea{font:inherit;font-size:.88rem;padding:8px 12px;border-radius:10px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink)}
.form-grid textarea{min-height:84px;resize:vertical}
.q-list{display:grid;gap:8px;margin-top:10px}
.q-item{padding:10px 13px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font-size:.84rem;line-height:1.8}
@media (max-width:680px){.art-card{padding:14px}.tally-bar{position:static}}
</style>
</head><body>
<main class="wrap">
  <h1>کارگاه نوشتن قانون اساسی ایران به زبان ساده</h1>
  <p class="lead">قانون اساسی نباید متنی بسته و پر از اصطلاحاتِ پیچیدهٔ حقوقی باشد که فقط متخصصان بفهمند. اینجا هر اصل و تبصره را <b>به زبان ساده</b> و همراه با <b>داستان واقعیِ زندگی روزمره</b>، <b>تلهٔ واژه‌های مبهم</b> و <b>شواهد علمی</b> می‌بینیم؛ و هر شهروند می‌تواند روی هر اصل <b>رأی موافق، رأی مخالف، ممتنع</b> بدهد یا آن را برای <b>سنجش علمیِ عواقب و جمع‌آوری شواهد به کمیتهٔ علمی ارجاع دهد</b>.</p>

  <nav class="nav-pills" aria-label="بخش‌های کارگاه قانون اساسی">
    <a href="#sciences">۱۲ علمِ لازم برای قانون اساسی</a>
    <a href="#L1">۱ · حقوق بنیادین</a>
    <a href="#L2">۲ · تقسیم قدرت</a>
    <a href="#L3">۳ · بی‌طرفی و تنوع</a>
    <a href="#L4">۴ · اقتصاد و محیط‌زیست</a>
    <a href="#L5">۵ · دیجیتال و اضطراری</a>
    <a href="#L6">۶ · قفل اصلاح</a>
    <a href="#committee">کمیتهٔ علمی و کارنامهٔ من</a>
    <a href="#propose">پیشنهاد اصل یا تبصرهٔ جدید</a>
  </nav>

  <section class="sec-box" id="sciences">
    <h2>برای نوشتن یک قانون اساسیِ ماندگار چه علم‌هایی لازم داریم؟</h2>
    <p class="sec-sub">نوشتن قانون اساسی فقط کارِ حقوق‌دان نیست؛ یک پروژهٔ ۱۲‌رشته‌ای است. اینجا دقیقاً می‌بینی هر علم چه نقشی دارد، کدام‌ها در لایهٔ ۱ دانش‌سرا فعال‌اند و کدام‌ها جای خالی دارند و باید برایشان علم و داده جمع کنیم:</p>
    <div class="sci-grid" id="sciGrid"></div>
  </section>

  <div class="tally-bar" id="tallyBar">
    <div class="tally-nums" id="tallyNums"></div>
    <div class="tally-acts">
      <button type="button" class="pri" id="btnCopyReport">کپی کارنامهٔ رأی‌ها و ارجاع‌های علمی</button>
      <button type="button" id="btnResetVotes">پاک کردن رأی‌های این مرورگر</button>
      <span id="copyMsg" style="font-size:.78rem;color:var(--primary);align-self:center"></span>
    </div>
  </div>

  <div id="layersRoot"></div>

  <section class="sec-box" id="committee">
    <h2>کمیتهٔ بررسی علمی و سنجش عواقب (پرونده‌های ارجاع‌شدهٔ تو)</h2>
    <p class="sec-sub">هر اصلی که گزینهٔ <b>«🔬 نیاز به بررسی علمی و سنجش عواقب»</b> را برایش بزنی، اینجا به‌صورت پروندهٔ پژوهشی ثبت می‌شود تا دقیقاً بدانیم برای آن قانون چه عواقبی باید سنجیده شود و چه علمی باید جمع‌آوری کنیم:</p>
    <div class="q-list" id="committeeList"></div>
  </section>

  <section class="sec-box" id="propose">
    <h2>پیشنهاد اصل، تبصره یا داستان جدید</h2>
    <p class="sec-sub">اگر اصلی در این پیش‌نویس جا افتاده (مثلاً حقوق کودکان، حیوانات، آموزش رایگان، کارگران یا هنر)، همین‌جا به زبان ساده و با یک داستان واقعی پیشنهادش را بنویس تا در کارنامهٔ تو ذخیره شود و بتوانی کپی کنی و بفرستی:</p>
    <div class="form-grid">
      <label>مربوط به کدام لایه؟
        <select id="pLayer">
          <option value="لایهٔ ۱ · حقوق بنیادین">لایهٔ ۱ · حقوق بنیادین</option>
          <option value="لایهٔ ۲ · تقسیم قدرت">لایهٔ ۲ · تقسیم قدرت</option>
          <option value="لایهٔ ۳ · بی‌طرفی و تنوع">لایهٔ ۳ · بی‌طرفی و تنوع</option>
          <option value="لایهٔ ۴ · اقتصاد و محیط‌زیست">لایهٔ ۴ · اقتصاد و محیط‌زیست</option>
          <option value="لایهٔ ۵ · دیجیتال و اضطراری">لایهٔ ۵ · دیجیتال و اضطراری</option>
          <option value="لایهٔ ۶ · اصلاح قانون اساسی">لایهٔ ۶ · اصلاح قانون اساسی</option>
        </select>
      </label>
      <label>عنوان اصل یا تبصرهٔ پیشنهادی
        <input id="pTitle" type="text" placeholder="مثلاً: حق آموزش رایگان و باکیفیت بدون ایدئولوژی">
      </label>
      <label>متن ساده + داستانِ واقعی (چرا نبودنش به مردم آسیب می‌زند؟)
        <textarea id="pBody" placeholder="به زبان ساده بگو این قانون چه می‌گوید، چه داستانی در زندگی روزمره را عوض می‌کند، و چه عواقبی باید از نظر علمی بررسی شود..."></textarea>
      </label>
      <div class="tally-acts">
        <button type="button" class="pri" id="btnAddProp">ثبت پیشنهاد در کارنامهٔ من</button>
        <span id="propMsg" style="font-size:.8rem;color:var(--primary);align-self:center"></span>
      </div>
    </div>
    <div class="q-list" id="propList"></div>
  </section>

  <section class="sec-box" id="library">
    <h2>کتابخانه و منابعِ قانون اساسی و طراحی نهادها</h2>
    <p class="sec-sub">همهٔ منابع حقوقی، فلسفی و تجربه‌های تطبیقی قانون‌گذاری در دانش‌سرا:</p>
    <div class="nav-pills" style="margin:0">
      <a href="fields.html#d-law">صندلی‌های حقوق و عدالت انتقالی در لایهٔ ۴ ←</a>
      <a href="fields.html#d-library">کتابخانهٔ ساخت فردا و گذار ←</a>
      <a href="../phil/entries.html#montesquieu-law-liberty-separation-of-powers">تفکیک قوا (منتسکیو) در ویکی فلسفه ←</a>
      <a href="../core/library.html#sources">جست‌وجو در همهٔ منابع دانش‌سرا ←</a>
    </div>
  </section>
</main>
<script>
const SCIENCES = __SCIENCES__;
const LAYERS = __LAYERS__;
const KEY = "ds-const-votes-v1";
const PKEY = "ds-const-props-v1";
const fa = n => String(n).replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const load = (k, def) => { try { return JSON.parse(localStorage.getItem(k) || "null") || def; } catch(_) { return def; } };
const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch(_) {} };

const ST_LBL = { active: ["فعال در لایهٔ ۱", "st-active"], partial: ["بخشی موجود", "st-partial"], gap: ["جای خالی · نیازمند تکمیل", "st-gap"] };
document.getElementById("sciGrid").innerHTML = SCIENCES.map((s, i) => {
  const [lbl, cls] = ST_LBL[s.status];
  return `<a class="sci-card ${s.status === "gap" ? "gap" : ""}" href="${esc(s.link)}"><div class="sci-top"><b>${fa(i+1)}. ${esc(s.name)}</b><span class="st-tag ${cls}">${lbl}</span></div><p>${esc(s.role)}</p></a>`;
}).join("");

let votes = load(KEY, {}); // { A1: { choice: 'yes'|'no'|'abs'|'sci', note: '' } }
let props = load(PKEY, []);

const allArticles = LAYERS.flatMap(l => l.articles.map(a => ({ ...a, layerTitle: l.title, color: l.color })));

function renderArticles() {
  const root = document.getElementById("layersRoot");
  root.innerHTML = LAYERS.map(l => `
    <section class="layer-block" id="${l.id}" style="--lc:${l.color}">
      <div class="layer-h"><h2>${esc(l.title)}</h2><p>${esc(l.desc)}</p></div>
      <div class="art-list">${l.articles.map(a => {
        const v = votes[a.id] || {};
        const ch = v.choice || "";
        return `
        <article class="art-card" id="art-${a.id}">
          <div class="art-head">
            <h3><span class="art-num">${esc(a.num)}</span>${esc(a.title)}</h3>
            <div class="sci-tags">علم‌های پشت اصل: ${a.sciences.map(x => `<span>${esc(x)}</span>`).join("")}</div>
          </div>
          <p class="art-plain">${esc(a.plain)}</p>
          <ul class="clauses">${a.clauses.map(c => `<li>${esc(c)}</li>`).join("")}</ul>
          <div class="info-grid">
            <div class="info-box story"><b>به زبان داستان یعنی چی؟</b>${esc(a.story)}</div>
            <div class="info-box trap"><b>تلهٔ واژه‌های مبهم (چرا این تبصره مهم است؟)</b>${esc(a.trap)}</div>
            <div class="info-box cons"><b>شواهد علمی و عواقبِ احتمالی</b>${esc(a.consequences)}</div>
          </div>
          <div class="vote-row" data-aid="${a.id}">
            <button type="button" class="vbtn v-yes" data-ch="yes" aria-pressed="${ch==="yes"}">✓ موافقم (باشد)</button>
            <button type="button" class="vbtn v-no"  data-ch="no"  aria-pressed="${ch==="no"}">✕ مخالفم (نباشد)</button>
            <button type="button" class="vbtn v-abs" data-ch="abs" aria-pressed="${ch==="abs"}">⏸ رأی نمی‌دهم</button>
            <button type="button" class="vbtn v-sci" data-ch="sci" aria-pressed="${ch==="sci"}">🔬 نیاز به کمیتهٔ بررسی علمی و سنجش عواقب</button>
          </div>
          <div class="sci-note-wrap ${ch==="sci" ? "on" : ""}" id="sn-${a.id}">
            <label for="ta-${a.id}">دقیقاً چه عواقبی از این اصل باید توسط کمیتهٔ علمی سنجیده شود یا چه داده‌ای باید جمع کنیم؟</label>
            <textarea id="ta-${a.id}" data-note-for="${a.id}" placeholder="مثلاً: اثر این تبصره بر اقتصاد استان‌های مرزی یا تجربهٔ کشورهای مشابه را بررسی کنید...">${esc(v.note || "")}</textarea>
          </div>
        </article>`;
      }).join("")}</div>
    </section>`).join("");
  updateTally();
}

function updateTally() {
  let y=0, n=0, ab=0, sc=0;
  const scItems = [];
  allArticles.forEach(a => {
    const v = votes[a.id];
    if (!v || !v.choice) return;
    if (v.choice === "yes") y++;
    else if (v.choice === "no") n++;
    else if (v.choice === "abs") ab++;
    else if (v.choice === "sci") { sc++; scItems.push({ a, note: v.note || "" }); }
  });
  document.getElementById("tallyNums").innerHTML =
    `<span class="t-chip t-yes">✓ موافق: ${fa(y)}</span>` +
    `<span class="t-chip t-no">✕ مخالف: ${fa(n)}</span>` +
    `<span class="t-chip t-abs">⏸ ممتنع: ${fa(ab)}</span>` +
    `<span class="t-chip t-sci">🔬 ارجاع به کمیتهٔ علمی: ${fa(sc)}</span>` +
    `<span class="t-chip">کل اصل‌ها: ${fa(allArticles.length)}</span>`;
  document.getElementById("committeeList").innerHTML = scItems.length
    ? scItems.map(({ a, note }) => `<div class="q-item"><b>${esc(a.num)} — ${esc(a.title)}</b> <span style="color:var(--ink-3);font-size:.78rem">(${esc(a.sciences.join("، "))})</span><div style="color:var(--ink-2);margin-top:4px">${note ? esc(note) : "نیازمند گردآوری شواهد تطبیقی و سنجش عواقب اقتصادی/اجتماعی پیش از تصویب."}</div></div>`).join("")
    : '<p class="sec-sub" style="margin:0">هنوز هیچ اصلی را به کمیتهٔ علمی ارجاع نداده‌ای. روی هر اصل دکمهٔ «🔬 نیاز به کمیتهٔ بررسی علمی» را بزن تا پرونده‌اش اینجا باز شود.</p>';
}

function renderProps() {
  document.getElementById("propList").innerHTML = props.length
    ? props.map((p, i) => `<div class="q-item"><b>${fa(i+1)}. ${esc(p.title)}</b> <span style="color:var(--ink-3);font-size:.78rem">[${esc(p.layer)}]</span><div style="color:var(--ink-2);margin-top:4px">${esc(p.body)}</div></div>`).join("")
    : '<p class="sec-sub" style="margin:0">هنوز اصل یا تبصرهٔ جدیدی ثبت نکرده‌ای.</p>';
}

document.getElementById("layersRoot").addEventListener("click", ev => {
  const b = ev.target.closest(".vbtn"); if (!b) return;
  const aid = b.parentNode.dataset.aid, ch = b.dataset.ch;
  const cur = votes[aid] || {};
  votes[aid] = cur.choice === ch ? { choice: "", note: cur.note || "" } : { choice: ch, note: cur.note || "" };
  save(KEY, votes);
  b.parentNode.querySelectorAll(".vbtn").forEach(x => x.setAttribute("aria-pressed", String(x.dataset.ch === votes[aid].choice)));
  const nw = document.getElementById("sn-" + aid);
  if (nw) nw.classList.toggle("on", votes[aid].choice === "sci");
  updateTally();
});

document.getElementById("layersRoot").addEventListener("input", ev => {
  const ta = ev.target.closest("[data-note-for]"); if (!ta) return;
  const aid = ta.dataset.noteFor;
  votes[aid] = { ...(votes[aid] || { choice: "sci" }), note: ta.value };
  save(KEY, votes);
  updateTally();
});

document.getElementById("btnAddProp").addEventListener("click", () => {
  const title = document.getElementById("pTitle").value.trim();
  const body = document.getElementById("pBody").value.trim();
  const layer = document.getElementById("pLayer").value;
  if (!title) { document.getElementById("propMsg").textContent = "اول یک عنوان برای اصل پیشنهادی بنویس."; return; }
  props.unshift({ layer, title, body });
  save(PKEY, props);
  document.getElementById("pTitle").value = ""; document.getElementById("pBody").value = "";
  document.getElementById("propMsg").textContent = "در کارنامهٔ تو ذخیره شد.";
  renderProps();
});

document.getElementById("btnCopyReport").addEventListener("click", async () => {
  const lbl = { yes: "موافق", no: "مخالف", abs: "ممتنع", sci: "ارجاع به کمیتهٔ علمی" };
  const lines = ["=== کارنامهٔ رأی و بررسی علمیِ قانون اساسی (دانش‌سرا) ==="];
  allArticles.forEach(a => {
    const v = votes[a.id];
    if (v && v.choice) lines.push(`- ${a.num} (${a.title}): ${lbl[v.choice]}${v.note ? " | یادداشت علمی: " + v.note : ""}`);
  });
  if (props.length) {
    lines.push("\n=== پیشنهادهای تازه ===");
    props.forEach((p, i) => lines.push(`${i+1}. [${p.layer}] ${p.title}\n   ${p.body}`));
  }
  try { await navigator.clipboard.writeText(lines.join("\n")); document.getElementById("copyMsg").textContent = "کپی شد؛ می‌توانی همین متن را به اشتراک بگذاری یا در چت بفرستی."; }
  catch(_) { document.getElementById("copyMsg").textContent = "کپی خودکار ممکن نبود."; }
});

document.getElementById("btnResetVotes").addEventListener("click", () => {
  votes = {}; save(KEY, votes); renderArticles();
  document.getElementById("copyMsg").textContent = "رأی‌های این مرورگر پاک شد.";
});

renderArticles();
renderProps();
if (location.hash) {
  const _el = document.getElementById(location.hash.slice(1));
  if (_el) setTimeout(() => _el.scrollIntoView({ behavior: "smooth", block: "start" }), 40);
}
</script>
</body></html>'''

out = (PAGE
    .replace('__CSP__', CSP)
    .replace('__SCIENCES__', json.dumps(SCIENCES_12, ensure_ascii=False))
    .replace('__LAYERS__', json.dumps(LAYERS_DATA, ensure_ascii=False)))
open(f'{R}/sakht/constitution.html', 'w', encoding='utf-8').write(out)
print('Built sakht/constitution.html:', len(out) // 1024, 'KB;', len(SCIENCES_12), 'sciences;', sum(len(l['articles']) for l in LAYERS_DATA), 'articles across', len(LAYERS_DATA), 'layers')
