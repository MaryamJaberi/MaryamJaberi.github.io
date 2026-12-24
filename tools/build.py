#!/usr/bin/env python3
"""Builds the portfolio in English (/) and Persian (/fa/) from one source.

Run from the repo root:  python3 tools/build.py
Edit the copy in the EN and FA dictionaries below, never the generated HTML.
Screenshots live in assets/img/en and assets/img/fa, one set per language.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPRITE = (ROOT / "assets/icons.svg").read_text(encoding="utf-8")
LI = "https://www.linkedin.com/in/maryam-jaberi-05b988140/"
GH = "https://github.com/MaryamJaberi"
MAIL = "m.jaberi1212@gmail.com"
SITE = "https://maryamjaberi.github.io/"
PLAY_LANGUAGE = "https://play.google.com/store/apps/details?id=com.solonovate.dour"
BETA_GROUP = "https://groups.google.com/g/language-learning-party-game-dour"
BETA_ANDROID = "https://play.google.com/store/apps/details?id=io.github.maryamjaberi.dour"
BETA_WEB = "https://play.google.com/apps/testing/io.github.maryamjaberi.dour"

# Product links (same for both languages; the apps pick their own language).
URL = {
    "tw": "wellbeing-check/", "planet": "iran-myth-atlas/", "tik": SITE + "Dour/",
    "poly": SITE + "Language-Learning-Party-Game/", "bazaar": "daneshsara/", "night": "mafia/",
    "verse": SITE + "ganjoor-no/", "side": "https://index-alpha-one-81.vercel.app/", "darang": "darang/",
}
URL_CHRONO = SITE + "earth-through-time/"
URL_TABAR = "daneshsara/tabar/"
URL_SIMORGH = "daneshsara/simorgh/"
CODE = {
    "planet": GH + "/earth-through-time-new", "tik": GH + "/Dour-new", "poly": GH + "/Language-Learning-Party-Game-new",
    "night": GH + "/Mafia-new", "verse": GH + "/ganjoor-no-new",
    "side": GH + "/hamrah", "park": GH + "/ParkShare",
}

EN = dict(
    lang="en", dir="ltr", other="fa", other_label="فا", other_name="فارسی",
    title="Maryam Jaberi — Product Manager & Product Designer, Rotterdam",
    desc="Maryam Jaberi, Product Manager and Product Designer in Rotterdam. Six years in product at search, streaming and education platforms with millions of users; ten products of her own.",
    skip="Skip to selected work",
    nav=dict(work="Work", how="How I work", xp="Experience", cv="CV", contact="Contact"),
    names=dict(tw="Teamweather", planet="Myth & Time Atlas", tik="Tik-Tak", poly="Polyglot Party",
               bazaar="Knowledge Bazaar", night="Night Shift", verse="Slow Verse", side="Side by Side",
               darang="Pause", park="ParkShare"),
    kicker="Product Manager & Product Designer · Rotterdam",
    h1="I turn fuzzy ideas into <em>products people use.</em>",
    lede="Six years in product at search, streaming and education platforms with millions of users. These days I also build the first version myself, so a team can test an idea instead of debating it.",
    cta_work="Explore selected work", cta_cv="Download CV",
    avail="Open to Product Owner, PM & Product Designer roles · EU work permit",
    dock_title="10 products I built",
    home_caption="Click any app to open it.",
    sky_caption="Rotterdam sky, live",
    copy_email="Copy email", copied="Copied!",
    f_all="All", f_live="Live apps", f_code="Code only",
    last_change="Last change", 
    loom_h="Every change is a knot",
    loom_p="This loom weaves itself. Every six hours it reads the history of my products and ties a knot for every week one of them changed. The bare threads are the weeks still to come.",
    loom_cap="Woven since 26 October 2026: {done} of 52 weeks.",
    loom_last="The last knot was tied {when}.",
    loom_week="week of {d}", loom_changes="{n} changes", loom_change="1 change", loom_now="this week",
    proof=[("6 years in product", "Product Owner and Product Manager, 2016–2022"),
           ("60K to 5M+ users", "on the streaming product I helped grow"),
           ("Scrum, introduced", "at Shaya; agile rituals across 12 services at MCI"),
           ("MSc Industrial Engineering", "Iran University of Science and Technology"),
           ("Persian, English, Dutch", "native, B2 and B1")],
    work_h="Selected work",
    work_p="Early-stage, and honest about it: tested by me and shown to experts, not yet used at scale. The case studies include what I would change.",
    case="Case study", read_case="Read the case study", open_product="Open the product",
    play="Play", play_tik="Play Tik-Tak", play_poly="Play Polyglot Party", play_store="Polyglot Party on Google Play", open="Open", code="Code", soon="In progress", live="Live", code_only="Code only",
    beta_html=f'<div class="beta-box"><b>Join the Android closed test of Tik-Tak (Dour)</b><ol><li>First, join the tester group: <a href="{BETA_GROUP}" target="_blank" rel="noopener">Google Group</a></li><li>Then join the test: <a href="{BETA_ANDROID}" target="_blank" rel="noopener">Join on Android</a> · <a href="{BETA_WEB}" target="_blank" rel="noopener">Join on the web</a></li></ol></div>',
    labels=dict(role="Role", built="Built", status="Status", decision="Decision"),
    aka="Live as", aka_wip="Working name",
    features=[
        dict(key="tw", aka="Workplace Wellbeing Check", tags=["B2B service"], case="case/wellbeing-check.html", lens="pm",
             p="A weather report for a team's inner climate. Employees answer anonymously; HR gets a group report by job level and a plan of workshops.",
             facts=[("role", "Founder: problem framing, service design, scoring method"),
                    ("built", "Survey in 9 languages, report by job level, workshop plan, absence-cost calculator"),
                    ("status", "Shown to psychologists and HR managers; looking for first pilot organisations")]),
        dict(key="tik", aka="Dour and Dour: Language", tags=["Games", "Learning"], case="case/dour.html", phones=True, lens="pm design",
             p="Tik-Tak is a pass-the-phone word game a group can start in ten seconds, with no account, in nine languages. Polyglot Party turns the same loop into language practice.",
             facts=[("role", "Game and product design, spec, QA, release"),
                    ("built", "Both live as installable web apps; the CEFR-levelled language game is also on Google Play"),
                    ("status", "Both live on the web, Polyglot Party also on Google Play; playtests with real groups are next")]),
        dict(key="verse", aka="Ganjoor No & Daneshsara", tags=["Knowledge architecture", "Data visualisation"], dual_knowledge=True, lens="design",
             p="Two linked Persian knowledge ecosystems: Ganjoor No maps more than 240 poets across timelines, birthplaces and Shahnameh trees (linked directly into Daneshsara's myth patterns); Daneshsara unifies interlinked wikis across psychology, sociology, Tabar & genetics, philosophy, linguistics and history — plus public Simorgh, Iran and Sakht-e-Iran layers.",
             facts=[("role", "Product & information architecture, shared JSON schema, automated validation"),
                    ("built", "5 pan-and-zoom literary views on Ganjoor's API + interlinked wikis (including Tabar & genetics), public Simorgh & Iran layers, validate.py CI"),
                    ("decision", "Show the whole map first, grade every source, and keep cross-disciplinary bridges verifiable")]),
    ],
    spotlight=dict(
        eyebrow="Spotlight · Unified Deep-Time, Myths & Genetics",
        title="Iran-Zamin & Deep-Time Atlas",
        aka="Iran Myth Atlas · Chrono Atlas · Tabar & Genetics",
        p="Chrono Atlas (Earth Through Time) evolved into two connected destinations: the unified Iran-Zamin & Earth Myth Atlas — merging tectonic deep time with illustrated comparative myth journeys (Cyrus/Oedipus, Haft-Khan/Odyssey/Gilgamesh, Siavash, Rostam, Iskandar) — while its human-origins and genetics branch became Tabar inside Daneshsara.",
        cta_open="Open Myth & Time Atlas",
        cta_tabar="Tabar & Genetics",
        cta_chrono="Deep-time slider",
        cta_case="Read the case study",
        layer_labels=["Earth & map", "Life & genetics", "Myths & humans", "Science & sources"],
        eras=[
            ("13.8B years ago", "Big Bang & early Earth", "Universe expands; billions of years later Earth cools into crust and oceans.", "Pre-biotic chemistry; no living organisms yet.", "99.997% of deep time precedes human stories.", "Cosmology, planetary formation and deep-time stratigraphy."),
            ("250M years ago", "Pangaea & Iran-Zamin", "Plate model (Merdith et al. 2021) anchors today's Iran on the Cimmerian margin.", "Permian recovery gives way to early dinosaurs and conifers.", "Geological stage set long before human settlement.", "Paleogeography, plate tectonics and published plate models."),
            ("300K years ago", "Tabar: Human origins", "Ice-age corridors open and close across Africa, the Iranian plateau and Eurasia.", "Ancient DNA & population genetics tracked inside Daneshsara's Tabar wiki.", "Homo sapiens migrations and early peoples' traits.", "Paleoanthropology, ancient DNA and archaeological dating."),
            ("Ancient eras", "Comparative Myth Atlas", "Three calm map views uniting Iran-Zamin with Mesopotamia, Greece and India.", "Cultural evolution alongside genetic and geographic lineages.", "Illustrated step-by-step dossiers: Oedipus/Cyrus/Fereydun, Odyssey/Gilgamesh/Haft-Khan, Siavash, Iskandar.", "Comparative mythology linked directly to Ganjoor No and Daneshsara."),
        ],
    ),
    lenses=[
        ("all", "All work", "Showing all flagship products across PM strategy, B2B service design, games and knowledge systems."),
        ("pm", "PM hiring lens", "Highlighting enterprise-ready B2B framing, Dutch compliance, Google Play release and QA discipline."),
        ("design", "Design & data lens", "Highlighting information architecture, unified myth/time/genetics atlases, literary visualisations and game UX."),
    ],
    open_ganjoor="Open Ganjoor No", open_danesh="Open Daneshsara", open_simorgh="Simorgh",
    more_h="Product lab",
    more_p="Four more live and code-only experiments — from full-stack Next.js community software to browser-native AI tools and neighbourly parking.",
    more=[
        ("night", "Miz Khoda", "The Mafia narrator's assistant, all on one phone: deal roles, run the night, count the votes. 19 ready scenarios for 6 to 18 players, or build your own."),
        ("side", "Hamrah", "Find someone to work, learn or go out with — body doubling, language exchange and mentorship. Live MVP built with Next.js and Supabase; the next six releases are specified."),
        ("darang", "Darang", "Paste one short Persian sentence, see every unintended reading with its ambiguity type, pick what you meant, and get two clean rewrites. Runs in the browser with your own API key."),
        ("park", "ParkShare", "A simple web app for one residential building: neighbours lend each other a parking spot for a few hours or days, for example for a guest. Booking is instant, with no approval step; owners set the limits, and a spot can be released early with one tap. A first version is built; next come the first residents."),
    ],
    how_h="How I work",
    how_p="The same five steps for a team of twenty or a team of one. AI writes most of my code now; the judgement is in the framing, the spec and the testing.",
    steps=[("Frame the problem", "Who is stuck, how often, and what it costs them. One sentence I can test.", "case/wellbeing-check.html", "Teamweather"),
           ("Research", "People, evidence and what already exists. For Teamweather: Dutch absence data and validated scales.", "case/chrono-atlas.html", "Chrono Atlas"),
           ("Write the spec", "User stories with acceptance criteria, a data model and open questions, so anyone can build from it.", "#more", "Hamrah & ParkShare"),
           ("Build the first version", "With AI coding tools (Claude, Google AI Studio, Antigravity), one milestone at a time.", "#work", "Ganjoor No & Daneshsara"),
           ("Test and iterate", "Against my own checklist first, then with experts and users. Tik-Tak has a 10-scenario release checklist.", "case/dour.html", "Dour QA checklist")],
    xp_h="Experience",
    skills=[("Product", ["Roadmaps and backlog ownership", "Discovery and prioritisation", "Stakeholder management", "Agile and Scrum", "Metrics and A/B testing"]),
            ("Design", ["UX research and usability testing", "Information architecture", "Data visualisation and information design", "Service and game design", "Prototyping"]),
            ("Education", ["MSc Industrial Engineering, 2023", "Google UX Design certificate", "IBM Product Manager certificate", "Agile and Scrum, IBM / SkillUp"])],
    jobs=[("2022 – now", "Independent product and game designer", "Rotterdam",
           "Built ten products of my own: nine are live, one is built and shared as code. Founded SoloNovate to offer Teamweather to Dutch organisations."),
          ("2020 – 2022", "Product Manager, Search", "Hamrahe Aval (MCI), 1,000+ employees",
           "Led the shopping-search roadmap. Started Persian speech recognition from zero with 3,000 hours of validated audio. Onboarded 1,000+ retailers, launched answer boxes on 20+ services (+10% correct clicks) and cut cross-team release errors by 10%."),
          ("2018 – 2020", "Associate Product Manager", "Arshan Media (GapFilm)",
           "Owned video-on-demand across Android, Android TV, web, kids and CMS. Grew users from 60,000 to over 5 million, added about five minutes to average sessions and scaled the CMS to 100+ admins."),
          ("2016 – 2018", "Product Owner", "Shaya Smart Technologies",
           "Introduced Scrum (about 10% fewer bugs) and owned the backlog for Payame Noor University's platform, 19 million students. Co-launched MediaAd, later Iran's second-largest native advertising platform.")],
    contact_h="Looking for a product person who also ships?",
    contact_p="Rotterdam. Authorised to work in the Netherlands and the EU.",
    footer="Made in Rotterdam, between Dutch lessons.",
)

FA = dict(
    lang="fa", dir="rtl", other="en", other_label="EN", other_name="English",
    title="مریم جابری — مدیر محصول و طراح محصول، روتردام",
    desc="مریم جابری، مدیر محصول و طراح محصول در روتردام. شش سال کار محصول در جست‌وجو، ویدیوی آنلاین و آموزش با میلیون‌ها کاربر؛ و ده محصول از خودش.",
    skip="رفتن به نمونه‌کارها",
    nav=dict(work="کارها", how="روش کار", xp="سابقه", cv="رزومه", contact="تماس"),
    names=dict(tw="هوای تیم", planet="اطلس ایران‌زمین و زمان", tik="تیک‌تاک", poly="مهمانی زبان‌ها",
               bazaar="بازارچهٔ دانش", night="شب‌گردان", verse="شعرِ آهسته", side="شانه‌به‌شانه",
               darang="درنگ", park="پارک‌شر"),
    kicker="مدیر محصول و طراح محصول · روتردام",
    h1="ایده‌های مبهم را به <em>محصولی واقعی</em> تبدیل می‌کنم.",
    lede="شش سال کار محصول در جست‌وجو، ویدیوی آنلاین و آموزش، با میلیون‌ها کاربر. این روزها نسخهٔ اول را هم خودم می‌سازم تا تیم به‌جای بحث دربارهٔ ایده، خودِ ایده را آزمایش کند.",
    cta_work="دیدن نمونه‌کارها", cta_cv="دانلود رزومه",
    avail="آمادهٔ همکاری در نقش‌های PO، مدیر محصول و طراح محصول · اجازهٔ کار در اروپا",
    dock_title="۱۰ محصولی که ساخته‌ام",
    home_caption="روی هر محصول بزنید تا باز شود.",
    sky_caption="آسمان زندهٔ روتردام",
    copy_email="کپی ایمیل", copied="کپی شد!",
    f_all="همه", f_live="محصولات زنده", f_code="فقط کد",
    last_change="آخرین تغییر",
    loom_h="هر تغییر، یک گره",
    loom_p="این دار قالی خودش می‌بافد. هر شش ساعت تاریخچهٔ محصول‌هایم را می‌خواند و برای هر هفته‌ای که یکی‌شان تغییر کرده، گره‌ای می‌زند. تارهای خالی، هفته‌هایی‌اند که هنوز نیامده‌اند.",
    loom_cap="بافته‌شده از ۲۶ اکتبر ۲۰۲۶: {done} هفته از ۵۲ هفته.",
    loom_last="آخرین گره {when} زده شد.",
    loom_week="هفتهٔ {d}", loom_changes="{n} تغییر", loom_change="۱ تغییر", loom_now="این هفته",
    proof=[("شش سال کار محصول", "Product Owner و مدیر محصول، ۲۰۱۶ تا ۲۰۲۲"),
           ("از ۶۰ هزار به بیش از ۵ میلیون کاربر", "در سرویس ویدیویی‌ای که در رشدش نقش داشتم"),
           ("راه‌اندازی اسکرام", "در شایا؛ و یکسان‌سازی آیین‌های اجایل در ۱۲ سرویس همراه اول"),
           ("کارشناسی ارشد مهندسی صنایع", "دانشگاه علم و صنعت ایران"),
           ("فارسی، انگلیسی، هلندی", "زبان مادری، B2 و B1")],
    work_h="نمونه‌کارهای برگزیده",
    work_p="هنوز در مرحلهٔ اول‌اند و این را پنهان نمی‌کنم: خودم تستشان کرده‌ام و به متخصص‌ها نشانشان داده‌ام، ولی هنوز کاربر واقعی در مقیاس ندارند. در کیس‌استادی‌ها نوشته‌ام چه چیزی را عوض می‌کردم.",
    case="کیس‌استادی", read_case="خواندن کیس‌استادی", open_product="باز کردن محصول",
    play="بازی کنید", play_tik="بازی تیک‌تاک", play_poly="بازی مهمانی زبان‌ها", play_store="مهمانی زبان‌ها در گوگل پلی", open="باز کردن", code="کد", soon="در حال ساخت", live="زنده", code_only="فقط کد",
    beta_html=f'<div class="beta-box"><b>عضویت در تست بستهٔ اندروید تیک‌تاک (دور)</b><ol><li>اول عضو گروه تسترها شوید: <a href="{BETA_GROUP}" target="_blank" rel="noopener">گروه گوگل</a></li><li>سپس وارد تست شوید: <a href="{BETA_ANDROID}" target="_blank" rel="noopener">عضویت و نصب در اندروید</a> · <a href="{BETA_WEB}" target="_blank" rel="noopener">عضویت از طریق وب</a></li></ol></div>',
    labels=dict(role="نقش من", built="ساخته‌شده", status="وضعیت", decision="تصمیم"),
    aka="نام محصول", aka_wip="نام کاری",
    features=[
        dict(key="tw", aka="Workplace Wellbeing Check", tags=["خدمت سازمانی"], case="case/wellbeing-check.html", lens="pm",
             p="گزارش هوای درونی تیم. کارکنان ناشناس پاسخ می‌دهند؛ منابع انسانی گزارشی به تفکیک ردهٔ شغلی و برنامهٔ کارگاه می‌گیرد.",
             facts=[("role", "بنیان‌گذار: تعریف مسئله، طراحی خدمت، روش امتیازدهی"),
                    ("built", "پرسش‌نامه به ۹ زبان، گزارش به تفکیک رده، برنامهٔ کارگاه، ماشین‌حساب هزینهٔ غیبت"),
                    ("status", "به روان‌شناس‌ها و مدیران منابع انسانی نشان داده شده؛ دنبال اولین سازمان‌ها برای اجرای آزمایشی")]),
        dict(key="tik", aka="دور و دور: زبان", tags=["بازی", "یادگیری"], case="case/dour.html", phones=True, lens="pm design",
             p="تیک‌تاک بازی کلمه‌ای است که با یک گوشیِ دست‌به‌دست، در ده ثانیه، بدون حساب کاربری و به نُه زبان شروع می‌شود. مهمانی زبان‌ها همین حلقه را به تمرین زبان تبدیل می‌کند.",
             facts=[("role", "طراحی بازی و محصول، مستندات، تست، انتشار"),
                    ("built", "هر دو به شکل وب‌اپ نصب‌شدنی؛ نسخهٔ آموزشی با سطح‌بندی CEFR در گوگل پلی هم هست"),
                    ("status", "هر دو در وب منتشر شده‌اند و مهمانی زبان‌ها در گوگل پلی هم؛ قدم بعدی بازی‌آزمایی با گروه‌های واقعی است")]),
        dict(key="verse", aka="گنجور نو و دانش‌سرا", tags=["معماری دانش", "مصورسازی داده"], dual_knowledge=True, lens="design",
             p="دو زیست‌بوم به‌هم‌پیوستهٔ دانش فارسی: «گنجور نو» بیش از ۲۴۰ شاعر را روی خط زمان بزرگ‌شدنی، نقشهٔ زادگاه و شجره‌نامهٔ شاهنامه می‌چیند و به الگوهای اسطوره‌ای دانش‌سرا وصل می‌شود؛ «دانش‌سرا» ویکی‌های روان‌شناسی، جامعه، تبار و ژنتیک، فلسفه، زبان‌شناسی و تاریخ را به همراه بخش‌های عمومی سیمرغ، ایران و ساخت ایران به هم پیوند می‌دهد.",
             facts=[("role", "معماری اطلاعات و محصول، اسکیمای مشترک داده، اعتبارسنجی خودکار"),
                    ("built", "۵ نمای گردش‌پذیر روی رابط باز گنجور + ویکی‌های پیوسته (از جمله تبار و ژنتیک)، لایه‌های عمومی سیمرغ و ایران، validate.py"),
                    ("decision", "اول کل نقشه و بعد جزئیات؛ هر منبع درجه‌بندی می‌شود و پل‌های میان‌رشته‌ای قابل راستی‌آزمایی‌اند")]),
    ],
    spotlight=dict(
        eyebrow="بخش ویژه · ادغام زمان عمیق، اسطوره و ژنتیک",
        title="اطلس ایران‌زمین و زمان",
        aka="اطلس اسطوره‌ها · کرونو اطلس · تبار و ژنتیک",
        p="پروژهٔ کرونو اطلس (زمین در گذر زمان) در دو مسیر زنده ادغام و کامل شد: یک سو به «اطلس تاریخ و اسطوره‌های ایران‌زمین» پیوست (نقشهٔ زمان عمیق کنار پرونده‌های تطبیقی کوروش/ادیپ، هفت‌خوان/ادیسه/گیلگمش، سیاوش، رستم و اسکندر) و سوی دیگرش دربارهٔ خاستگاه انسان به ویکی «تبار و ژنتیک» در دانش‌سرا منتقل شد.",
        cta_open="باز کردن اطلس ایران‌زمین",
        cta_tabar="تبار و ژنتیک در دانش‌سرا",
        cta_chrono="خط زمان زمین",
        cta_case="خواندن کیس‌استادی",
        layer_labels=["زمین و نقشه", "زیست و ژنتیک", "اسطوره و انسان", "علم و منابع"],
        eras=[
            ("۱۳٫۸ میلیارد سال پیش", "مهبانگ تا زمین آغازین", "جهان منبسط می‌شود؛ میلیاردها سال بعد زمین با پوسته و اقیانوس سرد می‌شود.", "شیمی پیشازیستی؛ هنوز موجود زنده‌ای شکل نگرفته است.", "۹۹٫۹۹۷٪ تاریخ زمین پیش از داستان‌های انسان گذشته است.", "کیهان‌شناسی، شکل‌گیری سیاره‌ها و چینه‌شناسی."),
            ("۲۵۰ میلیون سال پیش", "پانگه‌آ و ایران‌زمین", "مدل ورقه‌های تکتونیک (Merdith 2021) جای ایرانِ امروز را در حاشیهٔ سیمری نشان می‌دهد.", "بازگشت زیست پس از پرمین و آغاز عصر دایناسورها و مخروطیان.", "صحنهٔ جغرافیایی میلیون‌ها سال پیش از استقرار انسان.", "جغرافیای دیرینه، زمین‌ساخت ورقه‌ای و مدل‌های علمی."),
            ("۳۰۰ هزار سال پیش", "تبار: خاستگاه و ژنتیک", "گذرگاه‌های عصر یخبندان در آفریقا، فلات ایران و اوراسیا باز و بسته می‌شوند.", "DNA باستانی و ژنتیک جمعیت‌ها در ویکی «تبار و ژنتیک» دانش‌سرا.", "مهاجرت‌های هوموساپینس و ویژگی‌های مردمان کهن.", "دیرین‌انسان‌شناسی، ژنتیک باستانی و باستان‌شناسی."),
            ("دوران کهن", "اطلس تطبیقی اسطوره‌ها", "سه نمای آرام نقشه که ایران‌زمین را به میان‌رودان، یونان و هند وصل می‌کند.", "تکامل فرهنگی هم‌پای تبار ژنتیکی و جغرافیایی.", "پرونده‌های مصور گام‌به‌گام: ادیپ/کوروش/فریدون، ادیسه/گیلگمش/هفت‌خوان، سیاوش، رستم و اسکندر.", "اسطوره‌شناسی تطبیقی با پیوند مستقیم به گنجور نو و دانش‌سرا."),
        ],
    ),
    lenses=[
        ("all", "همهٔ کارها", "نمایش همهٔ پرچمدارها در مدیریت محصول، طراحی خدمت B2B، بازی و معماری دانش."),
        ("pm", "لنز مدیریت محصول (PM)", "برجسته‌کردن تعریف مسئلهٔ B2B، انطباق با قوانین هلند، انتشار گوگل پلی و انضباط QA."),
        ("design", "لنز طراحی و داده (UX)", "برجسته‌کردن معماری اطلاعات، اطلس یکپارچهٔ زمان/اسطوره/ژنتیک، مصورسازی ادبی و تجربهٔ بازی."),
    ],
    open_ganjoor="باز کردن گنجور نو", open_danesh="باز کردن دانش‌سرا", open_simorgh="ویکی سیمرغ",
    more_h="آزمایشگاه محصول",
    more_p="چهار تجربهٔ زنده و کدباز دیگر — از پلتفرم فول‌استک Next.js تا ابزار هوش مصنوعی در مرورگر و پارکینگ همسایگی.",
    more=[
        ("night", "میز خدا", "دستیار گردانندهٔ مافیا، همه روی یک گوشی: پخش نقش، اجرای شب، شمارش رأی. ۱۹ سناریوی آماده برای ۶ تا ۱۸ نفر، یا سناریوی خودتان."),
        ("side", "همراه", "کسی را پیدا کنید که با او کار کنید، زبان تمرین کنید یا منتور بگیرید. نسخهٔ اول زنده با Next.js و Supabase ساخته شده؛ شش انتشار بعدی مستند شده‌اند."),
        ("darang", "درنگ", "یک جملهٔ کوتاه فارسی بنویسید تا خوانش‌های پنهان و نوع ابهام آن را نشان دهد؛ منظورتان را انتخاب کنید و دو بازنویسی روشن بگیرید. مستقیم در مرورگر و با کلید خودتان."),
        ("park", "ParkShare", "وب‌اپی ساده برای یک ساختمان مسکونی: همسایه‌ها جای پارکشان را برای چند ساعت یا چند روز، مثلاً برای مهمان، به هم قرض می‌دهند. رزرو فوری است و تأیید کسی لازم ندارد؛ صاحب جا محدودیت‌ها را تعیین می‌کند و اگر کار زودتر تمام شود، جا با یک ضربه آزاد می‌شود. نسخهٔ اول ساخته شده و قدم بعدی، اولین ساکنان است."),
    ],
    how_h="روش کار من",
    how_p="همین پنج قدم، چه تیم بیست نفر باشد چه یک نفر. این روزها بیشتر کد را هوش مصنوعی می‌نویسد؛ قضاوت در تعریف مسئله، مستندات و تست است.",
    steps=[("تعریف مسئله", "چه کسی گیر کرده، چند وقت یک بار، و چه هزینه‌ای برایش دارد. یک جمله که بشود آزمودش.", "case/wellbeing-check.html", "هوای تیم"),
           ("پژوهش", "آدم‌ها، شواهد، و آنچه از قبل هست. برای هوای تیم: آمار غیبت در هلند و پرسش‌نامه‌های معتبر.", "case/chrono-atlas.html", "اطلس زمان"),
           ("نوشتن مستندات", "داستان‌های کاربری با معیار پذیرش، مدل داده و پرسش‌های باز، تا هر کسی بتواند از رویش بسازد.", "#more", "همراه و ParkShare"),
           ("ساختن نسخهٔ اول", "با ابزارهای کدنویسی هوش مصنوعی (Claude، Google AI Studio، Antigravity)، یک مرحله در هر بار.", "#work", "گنجور نو و دانش‌سرا"),
           ("تست و بهبود", "اول با چک‌لیست خودم، بعد با متخصص‌ها و کاربرها. تیک‌تاک یک چک‌لیست ۱۰ سناریویی برای هر انتشار دارد.", "case/dour.html", "چک‌لیست تست دور")],
    xp_h="سابقه",
    skills=[("مهارت‌های محصول", ["مالکیت نقشهٔ راه و بک‌لاگ", "کشف و اولویت‌بندی", "مدیریت ذی‌نفعان", "اجایل و اسکرام", "معیارها و تست A/B"]),
            ("مهارت‌های طراحی", ["پژوهش کاربر و تست کاربردپذیری", "معماری اطلاعات", "مصورسازی داده و طراحی اطلاعات", "طراحی خدمت و بازی", "نمونه‌سازی"]),
            ("تحصیلات", ["کارشناسی ارشد مهندسی صنایع، ۲۰۲۳", "گواهی طراحی UX گوگل", "گواهی مدیر محصول IBM", "اجایل و اسکرام، IBM / SkillUp"])],
    jobs=[("۲۰۲۲ تا امروز", "طراح مستقل محصول و بازی", "روتردام",
           "ده محصول از خودم ساخته‌ام: نُه‌تا زنده و منتشرشده‌اند و یکی ساخته شده و کدش در دسترس است. SoloNovate را راه انداختم تا هوای تیم را به سازمان‌های هلندی عرضه کنم."),
          ("۲۰۲۰ تا ۲۰۲۲", "مدیر محصول جست‌وجو", "همراه اول، بیش از ۱۰۰۰ کارمند",
           "نقشهٔ راه جست‌وجوی خرید را رهبری کردم. تشخیص گفتار فارسی را از صفر با ۳۰۰۰ ساعت صدای اعتبارسنجی‌شده شروع کردم. بیش از ۱۰۰۰ فروشنده را وارد کردم، جعبه‌های پاسخ را در بیش از ۲۰ سرویس راه انداختم (۱۰٪ کلیک درست بیشتر) و خطاهای انتشار بین‌تیمی را ۱۰٪ کم کردم."),
          ("۲۰۱۸ تا ۲۰۲۰", "Associate Product Manager", "آرشان مدیا (گپ‌فیلم)",
           "مالک ویدیوی درخواستی در اندروید، اندروید تی‌وی، وب، کودک و CMS بودم. کاربران را از ۶۰ هزار به بیش از ۵ میلیون رساندیم، میانگین نشست حدود پنج دقیقه بیشتر شد و CMS برای بیش از ۱۰۰ ادمین بزرگ شد."),
          ("۲۰۱۶ تا ۲۰۱۸", "Product Owner", "شایا فناوری‌های هوشمند",
           "اسکرام را راه انداختم (حدود ۱۰٪ باگ کمتر) و بک‌لاگ سامانهٔ دانشگاه پیام نور با ۱۹ میلیون دانشجو را مدیریت کردم. در راه‌اندازی مدیااد سهم داشتم که بعدها دومین پلتفرم بزرگ تبلیغات بومی ایران شد.")],
    contact_h="دنبال آدم محصولی هستید که خودش هم می‌سازد؟",
    contact_p="روتردام. اجازهٔ کار در هلند و اتحادیهٔ اروپا.",
    footer="ساخته‌شده در روتردام، بین کلاس‌های هلندی.",
)

PROOF_ICONS = [
    '<rect x="4" y="10" width="26" height="18" rx="3"/><path d="M12 10V7a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v3M4 17h26"/>',
    '<circle cx="13" cy="12" r="5"/><path d="M4 28c0-5 4-9 9-9s9 4 9 9"/><circle cx="24" cy="11" r="4"/><path d="M24 19c3.5 0 6 3 6 7"/>',
    '<path d="M27 13a11 11 0 0 0-19-4M7 21a11 11 0 0 0 19 4"/><path d="M8 4v5h5M26 30v-5h-5"/>',
    '<path d="M3 13 17 6l14 7-14 7z"/><path d="M9 16v7c0 2 4 4 8 4s8-2 8-4v-7M31 13v8"/>',
    '<circle cx="17" cy="17" r="12"/><path d="M5 17h24M17 5c4 4 4 20 0 24M17 5c-4 4-4 20 0 24"/>',
]
MARK = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M7 27C9 17 15 8 26 5c-1 9-7 16-16 18"/><path d="M7 27 21 11M12 20h6M15 15.5h6"/></svg>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..500&family=Markazi+Text:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Vazirmatn:wght@400;500;600;700&display=swap" rel="stylesheet">'


import hashlib
VER = {f: hashlib.sha1((ROOT / "assets" / f).read_bytes()).hexdigest()[:8] for f in ("site.css", "live.js")}


def icon(key, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{key}"/></svg>'


def head(t, title, desc, rel, path, og_img):
    """rel: prefix to the site root ('' or '../' or '../../'). path: page path for alternates, e.g. '' or 'case/dour.html'."""
    other = "fa/" if t["lang"] == "en" else ""
    en_url, fa_url = SITE + path, SITE + "fa/" + path
    canon = en_url if t["lang"] == "en" else fa_url
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="fa" href="{fa_url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B0E1A">
<link rel="icon" href="{rel}assets/mark.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{rel}assets/site.css?v={VER["site.css"]}">
'''


def nav(t, rel, home, switch_href, full=True):
    n = t["nav"]
    links = (f'<a class="l" href="{home}#work">{n["work"]}</a>\n<a class="l opt" href="{home}#how">{n["how"]}</a>\n<a class="l opt" href="{home}#experience">{n["xp"]}</a>\n'
             if full else f'<a class="l" href="{home}#work">{n["work"]}</a>\n')
    return f'''<nav class="nav" aria-label="Main">
<div class="wrap">
<a class="brand" href="{home}">{MARK}{"Maryam Jaberi" if t["lang"] == "en" else "مریم جابری"}</a>
{links}<a class="l cv" href="{rel}cv.pdf">{n["cv"]}</a>
<a class="lang" href="{switch_href}" hreflang="{t["other"]}" lang="{t["other"]}" title="{t["other_name"]}">{t["other_label"]}</a>
<a class="btn sm" href="{home}#contact">{n["contact"]}</a>
</div>
</nav>'''


SCRIPT = "<script>const n=document.querySelector('.nav');addEventListener('scroll',()=>{n.classList.toggle('scrolled',scrollY>8);const h=document.documentElement.scrollHeight-innerHeight;n.style.setProperty('--p',h>0?Math.min(1,scrollY/h):0)},{passive:true});</script>"


import json
from datetime import date, datetime, timedelta

PULSE = json.loads((ROOT / "assets/pulse.json").read_text(encoding="utf-8")) if (ROOT / "assets/pulse.json").exists() else {"start": "2026-10-26", "rows": {}}
LOOM_START = date.fromisoformat(PULSE["start"])
LOOM_ROWS = ["tw", "planet", "tik", "poly", "bazaar", "night", "verse", "side", "darang", "park"]
# knot colours on the dark field: (few changes, many changes)
KNOT = {"tw": ("#F7C04A", "#EE6F7C"), "planet": ("#8A8FF0", "#C3A8FF"), "tik": ("#F0509E", "#C59BFF"),
        "poly": ("#FF9A3C", "#F2457F"), "bazaar": ("#3FA982", "#8EE0B8"), "night": ("#9A7BE0", "#F2D06B"),
        "verse": ("#B98258", "#E8C49A"), "side": ("#4A9EE8", "#9ADDF7"), "darang": ("#C84266", "#F0B864"),
        "park": ("#3FB6C9", "#9DE8EE")}
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
FA_MONTHS = ["ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن", "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر"]


def num(t, n):
    return str(n).translate(FA_DIGITS) if t["lang"] == "fa" else str(n)


def day_label(t, d):
    if t["lang"] == "fa":
        return f"{d.day} {FA_MONTHS[d.month - 1]}".translate(FA_DIGITS)
    return f"{d.day} {d.strftime('%b')}"


def mix(a, b, k):
    a, b = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * k):02X}" for x, y in zip(a, b))


def pulse_line(t, *keys):
    # A card that covers two products shows the newer of their two dates.
    dated = [r for r in (PULSE["rows"].get(k) for k in keys) if r and r.get("last")]
    if not dated:
        return ""
    r = max(dated, key=lambda x: datetime.fromisoformat(x["last"]))
    d = datetime.fromisoformat(r["last"]).date()
    return f'<p class="pulse"><span>{t["last_change"]}: </span><time datetime="{r["last"]}" data-rel>{day_label(t, d)} {num(t, d.year)}</time></p>'


def loom_svg(t):
    """The loom: rows = products, columns = 52 weeks. Woven weeks are a dark carpet, the rest bare warp."""
    rtl = t["lang"] == "fa"
    rows = PULSE["rows"]
    weeks_all = [int(w) for r in rows.values() for w in r.get("w", {})]
    year = (max(weeks_all) // 52) if weeks_all else 0
    w0 = year * 52
    done = (max(weeks_all) - w0 + 1) if weeks_all else 0
    peak = max([c for r in rows.values() for c in r.get("w", {}).values()] or [1])
    LAB, CW, RH, FR, GB = 40, 20, 26, 22, 12      # label column, cell width, row height, fringe, guard band
    W = LAB + 52 * CW
    top = FR + GB
    H = top + RH * len(LOOM_ROWS) + GB + FR + 18
    X = (lambda i: W - LAB - (i + 1) * CW) if rtl else (lambda i: LAB + i * CW)
    lab_x = W - LAB if rtl else 0
    field_h = RH * len(LOOM_ROWS)
    g = []
    # warp threads with fringe, full year
    for i in range(52):
        cx = X(i) + CW / 2
        g.append(f'<line class="warp" x1="{cx}" y1="4" x2="{cx}" y2="{top + field_h + GB + FR - 4}"/>')
        g.append(f'<circle class="tassel" cx="{cx}" cy="4" r="1.6"/><circle class="tassel" cx="{cx}" cy="{top + field_h + GB + FR - 4}" r="1.6"/>')
    weave = []
    if done:
        fx = X(done - 1) if rtl else X(0)
        fw = done * CW
        weave.append(f'<rect class="field" x="{fx}" y="{FR}" width="{fw}" height="{field_h + 2 * GB}" rx="3"/>')
        for i in range(done):
            cx = X(i) + CW / 2
            weave.append(f'<path class="guard" d="M{cx} {FR + 2} l4 4 -4 4 -4 -4z"/><path class="guard" d="M{cx} {top + field_h + 2} l4 4 -4 4 -4 -4z"/>')
            weave.append(f'<line class="warp-in" x1="{cx}" y1="{top}" x2="{cx}" y2="{top + field_h}"/>')
        for r_i in range(len(LOOM_ROWS)):
            cy = top + r_i * RH + RH / 2
            weave.append(f'<line class="weft" x1="{fx + 3}" y1="{cy}" x2="{fx + fw - 3}" y2="{cy}"/>')
    knots = []
    import math
    for r_i, k in enumerate(LOOM_ROWS):
        wk = rows.get(k, {}).get("w", {})
        cy = top + r_i * RH + RH / 2
        for i in range(done):
            n = wk.get(str(w0 + i), 0)
            if not n:
                gx = X(i) + CW / 2
                knots.append(f'<path class="ground" d="M{gx} {cy - 2.6}l2.6 2.6 -2.6 2.6 -2.6 -2.6z"/>')
                continue
            q = math.log1p(n) / math.log1p(peak)
            sz = 3.2 + 6.3 * q
            col = mix(*KNOT[k], q)
            monday = LOOM_START + timedelta(weeks=w0 + i)
            tip = f'{t["names"][k]}, {t["loom_week"].format(d=day_label(t, monday))}: ' + (t["loom_change"] if n == 1 else t["loom_changes"].format(n=num(t, n)))
            cx = X(i) + CW / 2
            knots.append(f'<path class="knot" style="--d:{i * 90 + r_i * 25}ms" fill="{col}" d="M{cx} {cy - sz}l{sz} {sz} -{sz} {sz} -{sz} -{sz}z"><title>{tip}</title></path>')  # live.js turns the title into a label that follows the cursor
    labels = "".join(f'<use href="#i-{k}" x="{lab_x + 8}" y="{top + r_i * RH + 3}" width="20" height="20"/>' for r_i, k in enumerate(LOOM_ROWS))
    shuttle_y = top + field_h + GB + FR + 6
    shuttle = f'<g class="shuttle" data-w0="{w0}" data-start="{PULSE["start"]}" data-rtl="{int(rtl)}" data-x0="{LAB}" data-cw="{CW}" data-w="{W}"><path d="M0 {shuttle_y}l5 7h-10z" transform="translate({X(max(done - 1, 0)) + CW / 2} 0)"/></g>'
    last = max((r["last"] for r in rows.values() if r.get("last")), default=None)
    cap = t["loom_cap"].format(done=num(t, done))
    if last:
        d = datetime.fromisoformat(last).date()
        cap += " " + t["loom_last"].format(when=f'<time datetime="{last}" data-rel>{day_label(t, d)}</time>')
    names = "، ".join(t["names"][k] for k in LOOM_ROWS) if rtl else ", ".join(t["names"][k] for k in LOOM_ROWS)
    svg = (f'<svg class="loom" viewBox="0 0 {W} {H}" role="img" aria-label="{t["loom_h"]}: {names}">'
           f'<g class="threads">{"".join(g)}</g><g class="woven">{"".join(weave)}{"".join(knots)}</g>'
           f'<g class="labels">{labels}</g>{shuttle}</svg>')
    return f'<figure class="loom-fig"><div class="loom-scroll" tabindex="0">{svg}</div><figcaption class="small">{cap}</figcaption></figure>'


def rug_svg(t, order, href, wide=False):
    """The hero: a garden carpet. The apps sit in a ring around a medallion; the field is Rotterdam's sky.
    wide=True lays the same carpet on its side for large screens; ids get a prefix so both can share a page."""
    import math
    W, H = (1100, 500) if wide else (440, 600)
    fx, fy, fw, fh = 44, 50, W - 88, H - 100   # field
    pid = "rugw" if wide else "rug"
    cx, cy = W / 2, fy + fh / 2
    parts = ['<defs>',
             f'<linearGradient id="{pid}-sky" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" style="stop-color:var(--sky1)"/><stop offset="1" style="stop-color:var(--sky2)"/></linearGradient>',
             f'<pattern id="{pid}-band" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#2A2257"/><path d="M9 2.5l6.5 6.5-6.5 6.5-6.5-6.5z" fill="#E8B04B"/><path d="M9 6.5l2.5 2.5-2.5 2.5-2.5-2.5z" fill="#C2365A"/></pattern>',
             f'<pattern id="{pid}-knots" width="11" height="11" patternUnits="userSpaceOnUse"><path d="M5.5 3.5l2 2-2 2-2-2z" style="fill:var(--knot)"/></pattern>',
             '</defs>']
    # fringe
    fr = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="16"/><line x1="{x}" y1="{H - 16}" x2="{x}" y2="{H}"/>' for x in range(22, W - 18, 8))
    parts.append(f'<g class="fringe">{fr}</g>')
    body = [f'<rect x="12" y="16" width="{W - 24}" height="{H - 32}" rx="5" fill="url(#{pid}-band)"/>',
            f'<rect x="17" y="21" width="{W - 34}" height="{H - 42}" rx="3" class="guard-line"/>',
            f'<rect x="{fx - 6}" y="{fy - 6}" width="{fw + 12}" height="{fh + 12}" rx="3" fill="#2A2257"/>',
            f'<rect x="{fx - 3}" y="{fy - 3}" width="{fw + 6}" height="{fh + 6}" rx="3" class="guard-line"/>',
            f'<rect class="field" x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="url(#{pid}-sky)"/>',
            f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="url(#{pid}-knots)"/>']
    # corner pieces (lachak)
    for (x, y, a0) in ((fx, fy, 0), (fx + fw, fy, 90), (fx + fw, fy + fh, 180), (fx, fy + fh, 270)):
        r = 58
        sx, sy = x + r * math.cos(math.radians(a0)), y + r * math.sin(math.radians(a0))
        ex, ey = x + r * math.cos(math.radians(a0 + 90)), y + r * math.sin(math.radians(a0 + 90))
        body.append(f'<path class="lachak" d="M{x} {y}L{sx:.1f} {sy:.1f}A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}Z"/>')
    # medallion (toranj) with two pendants
    def star(r, rot):
        pts = []
        for i in range(16):
            rr = r if i % 2 == 0 else r * 0.74
            a = math.radians(rot + i * 22.5)
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
        return " ".join(pts)
    body.append(f'<polygon class="med-out" points="{star(70, -90)}"/>')
    body.append(f'<polygon class="med-in" points="{star(46, -78.75)}"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="24" fill="#C2365A"/>')
    body.append(f'<g transform="translate({cx - 13} {cy - 13}) scale(.82)" fill="none" stroke="#F4EEF9" stroke-width="1.8" stroke-linecap="round"><path d="M7 27C9 17 15 8 26 5c-1 9-7 16-16 18"/><path d="M7 27 21 11M12 20h6M15 15.5h6"/></g>')
    for d in (-1, 1):
        px, py = (cx + d * 104, cy) if wide else (cx, cy + d * 96)
        body.append(f'<path class="pendant" d="M{px} {py - 13}l11 13-11 13-11-13z"/><circle cx="{px}" cy="{py}" r="3.2" fill="#C2365A"/>')
    rug = f'<g class="rug-body">{"".join(body)}</g>'
    # the apps, in a ring
    apps = []
    for n, k in enumerate(order):
        a = math.radians(-90 + n * 360 / len(order))
        x, y = (cx + 408 * math.cos(a), cy + 148 * math.sin(a)) if wide else (cx + 132 * math.cos(a), cy + 188 * math.sin(a))
        s = 56 if wide else 50
        u = href(k)
        ext = ' target="_blank" rel="noopener"' if u.startswith("http") and not u.startswith(SITE) else ""
        label = t["names"][k]
        apps.append(f'<a class="rug-app" href="{u}"{ext} aria-label="{label}" style="--i:{n}"><title>{label}</title><use href="#i-{k}" x="{x - s / 2:.1f}" y="{y - s / 2 - 8:.1f}" width="{s}" height="{s}"/>'
                    f'<text x="{x:.1f}" y="{y + s / 2 + 6:.1f}" text-anchor="middle">{label}</text></a>')
    return (f'<svg class="rug {"rug-wide" if wide else "rug-tall"}" viewBox="0 0 {W} {H}" role="group" aria-label="{t["home_caption"]}">'
            + "".join(parts) + rug + f'<g class="rug-apps">{"".join(apps)}</g></svg>')


def home_page(t):
    L = t["lang"]
    rel = "" if L == "en" else "../"
    img = f"{rel}assets/img/{L}/"
    names = t["names"]
    out = [head(t, t["title"], t["desc"], rel, "", "assets/og.jpg" if L == "en" else "assets/og-fa.jpg")]
    out.append("<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('boot')</script>")
    out.append('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Maryam Jaberi","jobTitle":"Product Manager & Product Designer","address":{"@type":"PostalAddress","addressLocality":"Rotterdam","addressCountry":"NL"},"email":"mailto:' + MAIL + '","url":"' + SITE + '","sameAs":["' + LI + '","' + GH + '"],"knowsLanguage":["fa","en","nl"]}</script>\n</head>\n<body>')
    out.append(SPRITE)
    out.append(f'<a class="skip" href="#work">{t["skip"]}</a>')
    out.append(nav(t, rel, "./", "fa/" if L == "en" else "../"))
    # hero
    order = ["tw", "planet", "tik", "poly", "bazaar", "night", "verse", "side", "darang", "park"]
    def app_href(k):
        if k in NO_LIVE: return "#more"
        u = URL[k]
        return u if u.startswith("http") else rel + u
    dock_items = []
    for k in order:
        u = app_href(k)
        ext = ' target="_blank" rel="noopener"' if u.startswith("http") and not u.startswith(SITE) else ""
        dock_items.append(f'<a class="dock-app" href="{u}"{ext} aria-label="{names[k]}">{icon(k)}<span>{names[k]}</span></a>')
    proof = "\n".join(f'<li><b>{b}</b><span>{s}</span></li>' for b, s in t["proof"])
    out.append(f'''<header class="hero">
<div class="wrap">
<div class="hero-grid">
<div>
<p class="avail-pill"><i aria-hidden="true"></i>{t["avail"]}</p>
<h1>{t["h1"]}</h1>
<p class="lede">{t["lede"]}</p>
<div class="links"><a class="btn gold" href="#work">{t["cta_work"]}</a><a class="btn ghost" href="{rel}cv.pdf" download>{t["cta_cv"]}</a></div>
<p class="hero-sub">{t["kicker"]}</p>
</div>
<div class="dock-card" data-sky>
<div class="dock-head"><span class="dock-title">{MARK}{t["dock_title"]}</span><span class="dock-sky sky-cap" hidden>{t["sky_caption"]}</span></div>
<div class="dock-grid">
{chr(10).join(dock_items)}
</div>
<p class="dock-foot"><span>{t["home_caption"]}</span><span>{"9 live · 1 code" if L == "en" else "۹ زنده · ۱ کد"}</span></p>
</div>
</div>
</div>
</header>''')
    out.append(f'<section class="proof" aria-label="Highlights"><div class="wrap"><ul>\n{proof}\n</ul></div></section>\n<main>')
    # dedicated Chrono Atlas spotlight band with interactive 4-era mini-timeline
    sp = t["spotlight"]
    era_btns = []
    for idx, (when, label, earth, life, humans, sci) in enumerate(sp["eras"]):
        pressed = "true" if idx == 0 else "false"
        era_btns.append(
            f'<button type="button" class="era-btn" aria-pressed="{pressed}" '
            f'data-earth="{earth}" data-life="{life}" data-humans="{humans}" data-science="{sci}">'
            f'<b>{label}</b><span>{when}</span></button>'
        )
    e0 = sp["eras"][0]
    era_layers = "".join(
        f'<div class="era-layer"><span>{lbl}</span><p>{val}</p></div>'
        for lbl, val in zip(sp["layer_labels"], e0[2:6])
    )
    out.append(f'''<section class="sec spotlight-sec" id="chrono" aria-labelledby="chrono-h">
<div class="wrap">
<div class="spotlight-card">
<div class="spotlight-grid">
<div>
<p class="eyebrow">{sp["eyebrow"]}</p>
<div class="meta"><span class="pill live">{t["live"]}</span><span class="pill case">{t["case"]}</span></div>
<div class="title-row">{icon("planet", "ic lg")}<h2 id="chrono-h">{sp["title"]}</h2></div>
<p class="aka">{t["aka"]}: <span class="ltr">{sp["aka"]}</span></p>{pulse_line(t, "planet")}
<p class="lede">{sp["p"]}</p>
<div class="links">
<a class="btn gold" href="{rel + URL["planet"]}">{sp["cta_open"]}</a>
<a class="btn ghost" href="{rel + URL_TABAR}">{sp["cta_tabar"]}</a>
<a class="btn ghost" href="{URL_CHRONO}">{sp["cta_chrono"]}</a>
<a class="btn ghost sm" href="case/chrono-atlas.html">{sp["cta_case"]}</a>
</div>
</div>
<div class="spotlight-shot"><img src="{img}atlas.webp" alt="{sp["title"]}" loading="lazy" width="1200" height="750"></div>
</div>
<div class="era-panel" role="region" aria-label="{sp["title"]}">
<div class="era-tabs" role="group" aria-label="Eras">
{chr(10).join(era_btns)}
</div>
<div class="era-layers">
{era_layers}
</div>
</div>
</div>
</div>
</section>''')
    # selected work (Flagship Trio + Visitor Lens switcher)
    rows = []
    lab = t["labels"]
    for f in t["features"]:
        k = f["key"]
        covers = {"tik": ("tik", "poly"), "verse": ("verse", "bazaar")}.get(k, (k,))
        if f.get("phones"):
            shot = f'<div class="shot phones"><img src="{img}dour.webp" alt="{names["tik"]}" loading="lazy" width="390" height="780"><img src="{img}lang.webp" alt="{names["poly"]}" loading="lazy" width="390" height="780"></div>'
            title = f'{names["tik"]} & {names["poly"]}' if L == "en" else f'{names["tik"]} و {names["poly"]}'
            icons = icon("tik", "ic lg") + icon("poly", "ic lg")
        elif f.get("dual_knowledge"):
            shot = f'<div class="shot"><img src="{img}verse.webp" alt="{names["verse"]}" loading="lazy" width="1200" height="750"></div>'
            title = f'{names["verse"]} & {names["bazaar"]}' if L == "en" else f'{names["verse"]} و {names["bazaar"]}'
            icons = icon("verse", "ic lg") + icon("bazaar", "ic lg")
        else:
            src = {"tw": "wb-report", "verse": "verse"}.get(k, "atlas")
            shot = f'<div class="shot"><img src="{img}{src}.webp" alt="{names[k]}" loading="lazy" width="1200" height="750"></div>'
            title, icons = names[k], icon(k, "ic lg")
        pills = (f'<span class="pill live">{t["live"]}</span>'
                 + (f'<span class="pill case">{t["case"]}</span>' if f.get("case") else "")
                 + "".join(f'<span class="pill">{x}</span>' for x in f["tags"]))
        facts = "".join(f'<li><span>{lab[a]}</span>{b}</li>' for a, b in f["facts"])
        if f.get("case"):
            if f.get("phones"):
                links = (f'<a class="btn sm solid" href="{f["case"]}">{t["read_case"]}</a>'
                         f'<a class="btn sm" href="{PLAY_LANGUAGE}" target="_blank" rel="noopener">{t["play_store"]}</a>'
                         f'<a class="textlink" href="{URL["tik"]}">{t["play_tik"]}</a>'
                         f'<a class="textlink" href="{URL["poly"]}">{t["play_poly"]}</a>')
            else:
                u = rel + URL[k] if not URL[k].startswith("http") else URL[k]
                links = f'<a class="btn sm solid" href="{f["case"]}">{t["read_case"]}</a><a class="textlink" href="{u}">{t["open_product"]}</a>'
        elif f.get("dual_knowledge"):
            links = (f'<a class="btn sm solid" href="{rel + URL["bazaar"]}">{t["open_danesh"]}</a>'
                     f'<a class="btn sm" href="{URL["verse"]}">{t["open_ganjoor"]}</a>'
                     f'<a class="textlink" href="{rel + URL_SIMORGH}">{t["open_simorgh"]}</a>'
                     f'<a class="textlink" href="{CODE["verse"]}" target="_blank" rel="noopener">{t["code"]}</a>')
        else:
            links = f'<a class="btn sm" href="{URL[k]}">{t["open"]}</a><a class="textlink" href="{CODE[k]}" target="_blank" rel="noopener">{t["code"]}</a>'
        beta = t["beta_html"] if f.get("phones") else ""
        lens_attr = f' data-lens="{f.get("lens", "all")}"'
        rows.append(f'''<article class="feature"{lens_attr}>
{shot}
<div>
<div class="meta">{pills}</div>
<div class="title-row">{icons}<h3>{title}</h3></div>
<p class="aka">{t["aka"]}: <span class="ltr">{f["aka"]}</span></p>{pulse_line(t, *covers)}
<p>{f["p"]}</p>
<ul class="facts">{facts}</ul>
{beta}
<div class="links">{links}</div>
</div>
</article>''')
    lens_btns = "".join(
        f'<button type="button" class="lbtn" data-lens="{lid}" data-note="{lnote}" aria-pressed="{"true" if i == 0 else "false"}">{llabel}</button>'
        for i, (lid, llabel, lnote) in enumerate(t["lenses"])
    )
    out.append(f'''<section class="sec" id="work" aria-labelledby="work-h">
<div class="wrap">
<div class="sec-head"><h2 id="work-h">{t["work_h"]}</h2><p>{t["work_p"]}</p></div>
<div class="lens-wrap">
<div class="lens-tabs" role="group" aria-label="Visitor lens">{lens_btns}</div>
<p class="lens-note">{t["lenses"][0][2]}</p>
</div>
<div class="features">
{chr(10).join(rows)}
</div>
</div>
</section>''')
    # more projects
    items = []
    for k, aka, p in t["more"]:
        if k in NO_LIVE:
            kind = "code"
            badge = f'<span class="pill">{t["code_only"]}</span>'
            links = f'<a class="textlink" href="{CODE[k]}" target="_blank" rel="noopener">{t["code"]}</a>' if k in CODE else ""
        else:
            kind = "live"
            badge = f'<span class="pill live">{t["live"]}</span>'
            u = URL[k] if URL[k].startswith("http") else rel + URL[k]
            ext = ' target="_blank" rel="noopener"' if u.startswith("http") and not u.startswith(SITE) else ""
            links = f'<a class="btn sm" href="{u}"{ext}>{t["open"]}</a>' + (f'<a class="textlink" href="{CODE[k]}" target="_blank" rel="noopener">{t["code"]}</a>' if k in CODE else "")
        items.append(f'<li data-kind="{kind}"><div class="mhead">{icon(k, "ic lg")}{badge}</div><div><h3>{names[k]}</h3><p class="aka" style="margin:0">{t["aka"]}: <span class="ltr">{aka}</span></p><p>{p}</p>{pulse_line(t, k)}<div class="links">{links}</div></div></li>')
    out.append(f'''<section class="sec" id="more" aria-labelledby="more-h">
<div class="wrap">
<div class="sec-head"><h2 id="more-h">{t["more_h"]}</h2><p>{t["more_p"]}</p></div>
<div class="filter-bar" role="group" aria-label="Filter projects">
<button type="button" class="fbtn" data-filter="all" aria-pressed="true">{t["f_all"]}</button>
<button type="button" class="fbtn" data-filter="live" aria-pressed="false">{t["f_live"]}</button>
<button type="button" class="fbtn" data-filter="code" aria-pressed="false">{t["f_code"]}</button>
</div>
<ul class="mlist">
{chr(10).join(items)}
</ul>
</div>
</section>''')
    steps = "".join(f'<li><h3>{a}</h3><p>{b}</p><div class="step-proof"><a href="{href}">{plab} ↗</a></div></li>' for a, b, href, plab in t["steps"])
    out.append(f'''<section class="sec loom-sec" id="loom" aria-labelledby="loom-h">
<div class="wrap">
<div class="loom-card">
<div class="sec-head"><h2 id="loom-h">{t["loom_h"]}</h2><p>{t["loom_p"]}</p></div>
{loom_svg(t)}
</div>
</div>
</section>''')
    out.append(f'''<section class="process-band" id="how" aria-labelledby="how-h">
<div class="wrap">
<div class="sec-head"><h2 id="how-h">{t["how_h"]}</h2><p>{t["how_p"]}</p></div>
<ol class="process">{steps}</ol>
</div>
</section>''')
    side = "".join(f'<div class="skill-group"><h3>{h}</h3><ul class="chips">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for h, xs in t["skills"])
    jobs = "".join(f'<div class="job"><div class="yr">{y}</div><div><h3>{a}</h3><p class="co">{c}</p><p>{d}</p></div></div>' for y, a, c, d in t["jobs"])
    out.append(f'''<section class="sec" id="experience" aria-labelledby="xp-h">
<div class="wrap xp">
<div class="side"><h2 id="xp-h">{t["xp_h"]}</h2>{side}</div>
<div class="timeline">{jobs}</div>
</div>
</section>
</main>''')
    out.append(f'''<section class="contact" id="contact" aria-labelledby="contact-h">
<div class="wrap">
<div><h2 id="contact-h">{t["contact_h"]}</h2></div>
<div>
<div class="mail-row"><a class="mail ltr" href="mailto:{MAIL}">{MAIL}</a><button type="button" class="copy-btn" data-copy="{MAIL}" data-done="{t["copied"]}">{t["copy_email"]}</button></div>
<p class="small">{t["contact_p"]}</p>
<div class="links" style="margin-top:22px"><a class="btn gold" href="{rel}cv.pdf" download>{t["cta_cv"]}</a><a class="btn ghost" href="{LI}" target="_blank" rel="noopener">LinkedIn</a><a class="btn ghost" href="{GH}" target="_blank" rel="noopener">GitHub</a></div>
</div>
</div>
</section>
<footer><div class="wrap"><span>© 2026 {"Maryam Jaberi" if L == "en" else "مریم جابری"}</span><span>{t["footer"]}</span></div></footer>
{SCRIPT}
<script defer src="{rel}assets/live.js?v={VER["live.js"]}"></script>
</body>
</html>
''')
    return "\n".join(out)


# ---------------- case studies ----------------
CASES = {
    "wellbeing-check": dict(
        icon="tw",
        en=dict(
            title="Teamweather — case study — Maryam Jaberi",
            desc="Case study: an anonymous psychological-wellbeing check for Dutch organisations that ends in a plan, not just a score.",
            h1="A weather report for a team's inner climate",
            lede="How I designed Teamweather, an anonymous wellbeing assessment for Dutch organisations: validated science for employees, a clear report for HR, and a plan for whoever holds the budget.",
            aka="Live as Workplace Wellbeing Check",
            overview=[("My role", "Founder: problem framing, service design, scoring method, product"), ("When", "2026"),
                      ("Built with", "My spec, AI coding tools, published scientific questionnaires"), ("Status", "Pilot-ready; looking for first organisations")],
            cover=("wb-home", "Teamweather home page with a sample organisation report of eight scores"),
            primary=("Open the product", "wellbeing-check/"), secondary=("See the sample report", "wellbeing-check/#report"),
            chapters=[
                ("The problem", '''<p>Psychological health shows up on the balance sheet. In the Netherlands it is measurable, and large:</p>
<div class="stat-row"><div><b>1 in 5</b><span>Dutch employees report burnout complaints (20.7% in 2025). RIVM / NEA, CBS & TNO</span></div><div><b>€4.9 bn</b><span>absence cost from psychosocial workload in 2023. TNO Arbobalans 2024</span></div><div><b>RI&E</b><span>Dutch employers must assess psychosocial workload in their risk inventory</span></div></div>
<p>Yet when an organisation tries to measure it, three things go wrong:</p>
<ul><li><b>The questions are home-made</b>, so the numbers can't be compared or trusted.</li><li><b>Employees fear being identified</b>, so they answer politely instead of honestly.</li><li><b>A score doesn't say what to do next</b>, so the report ends up in a drawer.</li></ul>
<p class="quote">How might we give an organisation an honest picture of its people's psychological health, without exposing anyone, and turn it into action?</p>'''),
                ("Research and insights", '''<p>I studied the published questionnaires and the meta-analyses behind workplace interventions; Dutch and European rules (GDPR, Arbowet, the RI&E and the works council's right of consent); and who actually decides to buy a staff survey.</p>
<h3>Three users, not one</h3><p>The employee answers, HR reads, a manager pays. The employee needs safety and something in return; HR needs clarity; the budget holder needs a reason in euros.</p>
<h3>Anonymity has to be structural</h3><p>A privacy promise in the footer is not enough. If a team of three is visible in the report, people hold back. The rule has to live in the product.</p>
<h3>In the Netherlands, rules sell</h3><p>A survey like this usually goes past the works council (WOR art. 27). Arriving with the documents ready can save weeks.</p>'''),
                ("Decisions", '''<p>Every decision traded something away. These shaped the product most.</p>
<div class="decision"><div><b>Validated questionnaires only</b>Eight published scales, one per dimension, each with its source.</div><div class="no"><b>Instead of</b>Custom questions that read better but can't be compared or defended to a psychologist.</div></div>
<div class="decision"><div><b>Groups under 10 are never shown</b>Minimum 20 participants, 10 per job level or department, no names collected. An organisation can raise the minimum, never lower it.</div><div class="no"><b>Instead of</b>Detail on small teams, which managers ask for and which breaks trust.</div></div>
<div class="decision"><div><b>Give before you take</b>Every participant sees a personal summary and two tips straight away. Nothing goes to management.</div><div class="no"><b>Instead of</b>A one-way survey where honesty brings the person nothing.</div></div>
<div class="decision"><div><b>A rule that turns scores into priorities</b>A dimension is a priority when more than 25% of people are in "needs attention", or when a job level scores clearly below the others.</div><div class="no"><b>Instead of</b>A ranked chart that leaves HR to guess what matters.</div></div>
<div class="decision"><div><b>Each priority maps to a workshop</b>Goals, audience, duration and evidence, run by a qualified partner in the Netherlands.</div><div class="no"><b>Instead of</b>A list of generic wellbeing tips.</div></div>
<div class="decision"><div><b>Nine languages, 8 to 18 minutes</b>Dutch workforces are multilingual; a short core check keeps participation high.</div><div class="no"><b>Instead of</b>Dutch and English only, which quietly excludes part of the staff.</div></div>
<figure><img src="{img}wb-report.webp" alt="Organisation report with sample data for 180 respondents in four job levels" loading="lazy" width="1200" height="750"><figcaption>The organisation report with sample data: four numbers first, then a plain-language summary, then detail by job level.</figcaption></figure>
<figure><img src="{img}wb-workshops.webp" alt="Workshop catalogue with audience, duration, goals and evidence for each workshop" loading="lazy" width="1200" height="750"><figcaption>Each workshop states who it's for, how long it takes, its goals and the research behind it.</figcaption></figure>
<p>Then I wrapped it as a service a manager can say yes to: a four-week pilot (set up, collect, report, debrief), ready-made documents for the works council, staff and data processing, and an absence-cost calculator that shows what a small improvement is worth in euros.</p>'''),
                ("Result so far", '''<p>A complete, working pilot: the survey and personal summary in nine languages, plus the organisation report, workshop catalogue, method and sources, and the pilot documents. It is offered through SoloNovate, my company in Rotterdam.</p>
<p>It has no real users yet. Psychologists, HR managers and managers of large organisations have seen it, and I am looking for the first pilot organisations.</p>
<h3>What I'll measure in the first pilot</h3><ul><li>Participation per job level: is the anonymity trusted?</li><li>Time from report to first workshop booked: does the report lead to action?</li><li>If the organisation continues: change per dimension at the repeat measurement in month 6.</li></ul>'''),
                ("What I'd do differently", '''<p><b>Talk to buyers earlier.</b> I built the full report and nine languages before asking five HR managers how they buy. A one-page concept and a sample report would have tested the riskiest assumption, willingness to pay, in a week.</p>
<p><b>Start narrower.</b> Eight dimensions is thorough, but a first pilot with three would be quicker to explain and run.</p>
<p><b>Check licences first.</b> Some validated questionnaires have usage terms; listing them up front would have saved rework.</p>'''),
            ],
            next=("dour.html", "A party game that starts in ten seconds"),
        ),
        fa=dict(
            title="هوای تیم — کیس‌استادی — مریم جابری",
            desc="کیس‌استادی: سنجش ناشناس سلامت روانی کارکنان برای سازمان‌های هلندی که به برنامهٔ عمل می‌رسد، نه فقط به یک عدد.",
            h1="گزارش هوای درونی یک تیم",
            lede="چطور «هوای تیم» را طراحی کردم: سنجش ناشناس سلامت روانی برای سازمان‌های هلندی، با علم معتبر برای کارمند، گزارشی روشن برای منابع انسانی، و برنامه‌ای برای کسی که بودجه دستش است.",
            aka="نام محصول: Workplace Wellbeing Check",
            overview=[("نقش من", "بنیان‌گذار: تعریف مسئله، طراحی خدمت، روش امتیازدهی، محصول"), ("زمان", "۲۰۲۶"),
                      ("ابزار", "مستندات خودم، ابزارهای کدنویسی هوش مصنوعی، پرسش‌نامه‌های علمی منتشرشده"), ("وضعیت", "آمادهٔ اجرای آزمایشی؛ دنبال اولین سازمان‌ها")],
            cover=("wb-home", "صفحهٔ اول هوای تیم با نمونهٔ گزارش سازمان و هشت امتیاز"),
            primary=("باز کردن محصول", "wellbeing-check/"), secondary=("دیدن نمونهٔ گزارش", "wellbeing-check/#report"),
            chapters=[
                ("مسئله", '''<p>سلامت روانی در ترازنامهٔ سازمان دیده می‌شود. در هلند این را می‌شود اندازه گرفت، و بزرگ است:</p>
<div class="stat-row"><div><b>۱ از ۵</b><span>کارمند هلندی علائم فرسودگی شغلی گزارش می‌کند (۲۰٫۷٪ در ۲۰۲۵). RIVM / NEA، CBS و TNO</span></div><div><b>۴٫۹ میلیارد یورو</b><span>هزینهٔ غیبت ناشی از فشار روانی-اجتماعی در ۲۰۲۳. TNO Arbobalans 2024</span></div><div><b>RI&E</b><span>کارفرمای هلندی باید فشار روانی-اجتماعی را در ارزیابی ریسک بسنجد</span></div></div>
<p>اما وقتی سازمانی می‌خواهد آن را بسنجد، سه چیز خراب می‌شود:</p>
<ul><li><b>پرسش‌ها دست‌ساز است</b>، پس عددها نه قابل مقایسه‌اند نه قابل اعتماد.</li><li><b>کارمند می‌ترسد شناخته شود</b>، پس مؤدبانه جواب می‌دهد، نه صادقانه.</li><li><b>عدد نمی‌گوید قدم بعدی چیست</b>، پس گزارش در کشو می‌ماند.</li></ul>
<p class="quote">چطور می‌شود تصویری صادقانه از سلامت روانی کارکنان به سازمان داد، بی‌آنکه کسی لو برود، و آن را به عمل تبدیل کرد؟</p>'''),
                ("پژوهش و یافته‌ها", '''<p>پرسش‌نامه‌های منتشرشده و فراتحلیل‌های پشت مداخله‌های محیط کار را خواندم؛ قوانین هلند و اروپا را (GDPR، قانون شرایط کار، ارزیابی ریسک و حق موافقت شورای کار)؛ و اینکه چه کسی واقعاً تصمیم به خرید یک نظرسنجی کارکنان می‌گیرد.</p>
<h3>سه کاربر، نه یکی</h3><p>کارمند پاسخ می‌دهد، منابع انسانی می‌خواند، مدیر پول می‌دهد. کارمند امنیت و چیزی در عوض می‌خواهد؛ منابع انسانی وضوح؛ صاحب بودجه دلیلی به یورو.</p>
<h3>ناشناس‌ماندن باید در ساختار باشد</h3><p>قول حریم خصوصی در پایین صفحه کافی نیست. اگر تیمی سه‌نفره در گزارش دیده شود، آدم‌ها خودشان را نگه می‌دارند. قاعده باید در خود محصول باشد.</p>
<h3>در هلند، قانون می‌فروشد</h3><p>چنین نظرسنجی‌ای معمولاً از شورای کار می‌گذرد (مادهٔ ۲۷ قانون شوراهای کار). آمدن با مدارک آماده می‌تواند هفته‌ها جلو بیندازد.</p>'''),
                ("تصمیم‌ها", '''<p>هر تصمیم چیزی را قربانی کرد. این‌ها بیشترین اثر را روی محصول داشتند.</p>
<div class="decision"><div><b>فقط پرسش‌نامه‌های معتبر</b>هشت مقیاس منتشرشده، یکی برای هر بُعد، هرکدام با منبع.</div><div class="no"><b>به‌جای</b>پرسش‌های دلخواه که خوش‌خوان‌ترند ولی نه قابل مقایسه‌اند نه قابل دفاع پیش روان‌شناس.</div></div>
<div class="decision"><div><b>گروه زیر ۱۰ نفر هرگز نشان داده نمی‌شود</b>حداقل ۲۰ شرکت‌کننده، ۱۰ نفر در هر رده یا دپارتمان، بدون گرفتن نام. سازمان می‌تواند این حداقل را بالا ببرد، هرگز پایین نه.</div><div class="no"><b>به‌جای</b>جزئیات تیم‌های کوچک، که مدیران می‌خواهند و اعتماد را می‌شکند.</div></div>
<div class="decision"><div><b>اول بده، بعد بگیر</b>هر شرکت‌کننده فوراً خلاصهٔ شخصی و دو توصیه می‌بیند. چیزی به مدیریت نمی‌رسد.</div><div class="no"><b>به‌جای</b>نظرسنجی یک‌طرفه که صداقت برای پاسخ‌دهنده سودی ندارد.</div></div>
<div class="decision"><div><b>قاعده‌ای که عدد را به اولویت تبدیل می‌کند</b>یک بُعد اولویت است اگر بیش از ۲۵٪ افراد در «نیازمند توجه» باشند، یا یک ردهٔ شغلی به‌روشنی پایین‌تر از بقیه باشد.</div><div class="no"><b>به‌جای</b>نموداری رتبه‌بندی‌شده که حدس‌زدن را به منابع انسانی می‌سپارد.</div></div>
<div class="decision"><div><b>هر اولویت یک کارگاه دارد</b>با هدف، مخاطب، مدت و شواهد، به اجرای یک همکار متخصص در هلند.</div><div class="no"><b>به‌جای</b>فهرستی از توصیه‌های کلی.</div></div>
<div class="decision"><div><b>نُه زبان، ۸ تا ۱۸ دقیقه</b>نیروی کار هلند چندزبانه است؛ نسخهٔ کوتاه مشارکت را بالا نگه می‌دارد.</div><div class="no"><b>به‌جای</b>فقط هلندی و انگلیسی، که بی‌صدا بخشی از کارکنان را کنار می‌گذارد.</div></div>
<figure><img src="{img}wb-report.webp" alt="گزارش سازمان با دادهٔ نمونه برای ۱۸۰ پاسخ‌دهنده در چهار ردهٔ شغلی" loading="lazy" width="1200" height="750"><figcaption>گزارش سازمان با دادهٔ نمونه: اول چهار عدد، بعد خلاصه به زبان ساده، بعد جزئیات به تفکیک رده.</figcaption></figure>
<figure><img src="{img}wb-workshops.webp" alt="فهرست کارگاه‌ها با مخاطب، مدت، هدف و شواهد" loading="lazy" width="1200" height="750"><figcaption>هر کارگاه می‌گوید برای چه کسی است، چقدر طول می‌کشد، هدفش چیست و چه پژوهشی پشتش است.</figcaption></figure>
<p>بعد آن را به شکل خدمتی درآوردم که مدیر بتواند به آن «بله» بگوید: اجرای آزمایشی چهارهفته‌ای (راه‌اندازی، جمع‌آوری، گزارش، جلسهٔ جمع‌بندی)، مدارک آماده برای شورای کار، کارکنان و پردازش داده، و ماشین‌حساب هزینهٔ غیبت که نشان می‌دهد یک بهبود کوچک چند یورو می‌ارزد.</p>'''),
                ("نتیجه تا امروز", '''<p>یک نسخهٔ آزمایشیِ کامل و کارا: پرسش‌نامه و خلاصهٔ شخصی به نُه زبان، به‌علاوهٔ گزارش سازمان، فهرست کارگاه‌ها، روش و منابع، و مدارک اجرای آزمایشی. از طریق SoloNovate، شرکتم در روتردام، عرضه می‌شود.</p>
<p>هنوز کاربر واقعی ندارد. روان‌شناس‌ها، مدیران منابع انسانی و مدیران سازمان‌های بزرگ آن را دیده‌اند و دنبال اولین سازمان‌ها برای اجرای آزمایشی هستم.</p>
<h3>آنچه در اولین اجرا می‌سنجم</h3><ul><li>نرخ مشارکت در هر رده: آیا به ناشناس‌ماندن اعتماد شده؟</li><li>فاصلهٔ گزارش تا رزرو اولین کارگاه: آیا گزارش به عمل می‌رسد؟</li><li>اگر سازمان ادامه بدهد: تغییر هر بُعد در سنجش دوباره در ماه ۶.</li></ul>'''),
                ("اگر دوباره می‌ساختم", '''<p><b>زودتر با خریدار حرف می‌زدم.</b> گزارش کامل و نُه زبان را ساختم و بعد از پنج مدیر منابع انسانی پرسیدم چطور خرید می‌کنند. یک مفهوم یک‌صفحه‌ای و یک نمونه‌گزارش می‌توانست پرریسک‌ترین فرض، یعنی تمایل به پرداخت، را در یک هفته بیازماید.</p>
<p><b>کوچک‌تر شروع می‌کردم.</b> هشت بُعد کامل است، ولی اجرای اول با سه بُعد سریع‌تر توضیح داده و اجرا می‌شود.</p>
<p><b>اول مجوزها را بررسی می‌کردم.</b> بعضی پرسش‌نامه‌های معتبر شرایط استفاده دارند؛ فهرست‌کردنشان از اول، دوباره‌کاری را کم می‌کرد.</p>'''),
            ],
            next=("dour.html", "بازی مهمانی‌ای که در ده ثانیه شروع می‌شود"),
        ),
    ),
    "dour": dict(
        icon="tik",
        en=dict(
            title="Tik-Tak — case study — Maryam Jaberi",
            desc="Case study: a pass-the-phone party game a group can start in ten seconds, with no account, in nine languages, and the language-learning game that grew out of it.",
            h1="A party game that starts in ten seconds",
            lede="How I designed Tik-Tak, a word-guessing game for one phone passed around the room, and then reused its core loop so language practice feels like a game night.",
            aka="Live as Dour and Dour: Language",
            overview=[("My role", "Game and product design, spec, QA, release"), ("Platform", "Installable web app (PWA)"),
                      ("Languages", "Nine, from Persian to Ukrainian"), ("Status", "Live; playtests with real groups next")],
            phones=True,
            primary=("Play Tik-Tak", "https://maryamjaberi.github.io/Dour/"), secondary=("Play Polyglot Party", "https://maryamjaberi.github.io/Language-Learning-Party-Game/"),
            chapters=[
                ("The problem", '''<p>Word-guessing card games are a staple of family evenings and parties, Iranian homes included. But the box of cards speaks one language, and most app versions assume everyone reads English, want an account and a connection, and fall apart the moment someone taps the wrong button mid-round.</p>
<p class="quote">How might any group start a round in seconds, in the language they actually speak at that table?</p>'''),
                ("Constraints", '''<ul><li><b>One device for everyone.</b> Not everyone at a party will install an app; the host's phone has to be enough.</li><li><b>Mixed tables.</b> Different ages and languages in the same room.</li><li><b>No reliable Wi-Fi.</b> Gardens, trips, a relative's living room.</li><li><b>Noise and excitement.</b> People shout, grab the phone and tap the wrong thing. The game has to forgive that.</li></ul>'''),
                ("Decisions", '''<div class="decision"><div><b>Teams sit opposite each other</b>The phone always passes to the other team, so nobody needs telling whose turn it is.</div><div class="no"><b>Instead of</b>A turn indicator nobody reads mid-round.</div></div>
<div class="decision"><div><b>Undo without pausing</b>A floating undo button fixes an accidental tap while the clock keeps running.</div><div class="no"><b>Instead of</b>A pause-and-confirm dialog that kills the round's energy.</div></div>
<div class="decision"><div><b>Sound that doesn't stress</b>A soft wooden tick through the round (hence the name), and a short alarm only in the last five seconds.</div><div class="no"><b>Instead of</b>A constant beep that makes people anxious.</div></div>
<div class="decision"><div><b>Difficulty as content</b>Easy single words, medium short terms, hard longer phrases, proverbs and idioms.</div><div class="no"><b>Instead of</b>Shorter timers for "hard", which only makes it frantic.</div></div>
<div class="decision"><div><b>No account needed</b>Open and play. Cloud sign-in is optional, for keeping history.</div><div class="no"><b>Instead of</b>Sign-up first, which loses the group before round one.</div></div>'''),
                ("Build and test", '''<p>I wrote rules, screens and edge cases as a spec, built it with AI coding tools, and tested every release against my own ten-scenario checklist: startup, sound, no repeated words, timer, turn handover, winner screen, mobile layout, pause and reset, install, and offline play.</p>
<p>Writing the checklist before the build meant every bug report pointed to a scenario, and every fix could be checked against the same one.</p>'''),
                ("Polyglot Party", '''<p>Guessing a word from a teammate's description is exactly what a language learner needs to practise. So I rebuilt the loop as Polyglot Party:</p>
<ul><li>Cards with real vocabulary and phrases, levelled by CEFR from A0 to C2.</li><li>Up to four learning languages at once, so a mixed group can play together.</li><li>Group, two-player duel and solo modes, with spaced review of mistakes.</li><li>A freemium model where the free version keeps most features; I wrote the revenue model and the epics with user stories.</li></ul>
<p>In solo mode, an adaptive engine now makes cards harder or easier for the player. The next step is testing with real groups.</p>'''),
                ("Result and next", f'''<p>Both games are live as installable web apps, and Polyglot Party (Dour: Language) is also available on <a class="textlink" href="{PLAY_LANGUAGE}" target="_blank" rel="noopener">Google Play</a>. A Tik-Tak game keeps going if the connection drops, but opening it with no connection does not work yet; that is the next build step. After it come structured playtests with real groups, measuring:</p>
<ul><li>Rounds per session, and how many groups play again within a week.</li><li>How often undo is used, and where: a map of where taps go wrong.</li><li>The round where players stop, to tune length and difficulty.</li></ul>
<div class="beta-box"><b>Join the Android closed test of Tik-Tak (Dour)</b><ol><li>First, join the tester group: <a href="{BETA_GROUP}" target="_blank" rel="noopener">Google Group</a></li><li>Then join the test: <a href="{BETA_ANDROID}" target="_blank" rel="noopener">Join on Android</a> · <a href="{BETA_WEB}" target="_blank" rel="noopener">Join on the web</a></li></ol></div>
<h3>What I'd do differently</h3><p>I added nine languages before testing with a single group, and word lists of uneven quality are now a risk. Next time I'd prove the loop in one or two languages first, then expand.</p>'''),
            ],
            next=("chrono-atlas.html", "From the Big Bang to 1,000 years ahead"),
        ),
        fa=dict(
            title="تیک‌تاک — کیس‌استادی — مریم جابری",
            desc="کیس‌استادی: بازی کلمه‌ای با یک گوشیِ دست‌به‌دست که در ده ثانیه، بدون حساب کاربری و به نُه زبان شروع می‌شود، و بازی آموزش زبانی که از دلش درآمد.",
            h1="بازی مهمانی‌ای که در ده ثانیه شروع می‌شود",
            lede="چطور «تیک‌تاک» را طراحی کردم، بازی حدس کلمه برای یک گوشی که دور اتاق می‌چرخد، و بعد همان حلقه را دوباره به کار بردم تا تمرین زبان حس شب‌نشینی بدهد.",
            aka="نام محصول: دور و دور: زبان",
            overview=[("نقش من", "طراحی بازی و محصول، مستندات، تست، انتشار"), ("سکو", "وب‌اپ نصب‌شدنی (PWA)"),
                      ("زبان‌ها", "نُه زبان، از فارسی تا اوکراینی"), ("وضعیت", "منتشر شده؛ بعدی: بازی‌آزمایی با گروه‌های واقعی")],
            phones=True,
            primary=("بازی تیک‌تاک", "https://maryamjaberi.github.io/Dour/"), secondary=("بازی مهمانی زبان‌ها", "https://maryamjaberi.github.io/Language-Learning-Party-Game/"),
            chapters=[
                ("مسئله", '''<p>بازی‌های کارتی حدس کلمه پای ثابت شب‌نشینی‌ها و مهمانی‌هاست، در خانه‌های ایرانی هم. اما جعبهٔ کارت فقط یک زبان بلد است، و بیشتر نسخه‌های اپی فرض می‌کنند همه انگلیسی می‌خوانند، حساب کاربری و اینترنت می‌خواهند، و همین که کسی وسط دور دکمهٔ اشتباه را بزند، به هم می‌ریزند.</p>
<p class="quote">چطور هر جمعی بتواند در چند ثانیه، به همان زبانی که سر آن میز حرف می‌زند، دور را شروع کند؟</p>'''),
                ("محدودیت‌ها", '''<ul><li><b>یک گوشی برای همه.</b> همه در مهمانی اپ نصب نمی‌کنند؛ گوشی میزبان باید کافی باشد.</li><li><b>جمع‌های ناهمگون.</b> سن‌ها و زبان‌های مختلف در یک اتاق.</li><li><b>اینترنت مطمئن نیست.</b> باغ، سفر، خانهٔ فامیل.</li><li><b>سروصدا و هیجان.</b> داد می‌زنند، گوشی را می‌قاپند و دکمهٔ اشتباه را می‌زنند. بازی باید ببخشد.</li></ul>'''),
                ("تصمیم‌ها", '''<div class="decision"><div><b>تیم‌ها روبه‌روی هم می‌نشینند</b>گوشی همیشه به تیم مقابل می‌رسد و لازم نیست کسی بگوید نوبت کیست.</div><div class="no"><b>به‌جای</b>نشانگر نوبت که وسط دور کسی نمی‌خواندش.</div></div>
<div class="decision"><div><b>برگرداندن بدون توقف</b>دکمهٔ شناورِ برگشت، ضربهٔ اشتباه را درست می‌کند و ساعت ادامه می‌دهد.</div><div class="no"><b>به‌جای</b>پنجرهٔ توقف و تأیید که هیجان دور را می‌کُشد.</div></div>
<div class="decision"><div><b>صدایی که استرس نمی‌دهد</b>تیک‌تاک آرام چوبی در طول دور (اسمش هم از همین‌جاست) و فقط در پنج ثانیهٔ آخر یک زنگ کوتاه.</div><div class="no"><b>به‌جای</b>بوق مداوم که آدم را مضطرب می‌کند.</div></div>
<div class="decision"><div><b>سختی از جنس محتوا</b>آسان: یک کلمه؛ متوسط: ترکیب‌های کوتاه؛ سخت: عبارت‌های بلندتر، ضرب‌المثل و اصطلاح.</div><div class="no"><b>به‌جای</b>زمان کمتر برای «سخت»، که فقط بازی را هول‌هولکی می‌کند.</div></div>
<div class="decision"><div><b>بدون حساب کاربری</b>باز کن و بازی کن. ورود ابری اختیاری است، برای نگه‌داشتن تاریخچه.</div><div class="no"><b>به‌جای</b>ثبت‌نام اول کار، که جمع را قبل از دور اول از دست می‌دهد.</div></div>'''),
                ("ساخت و تست", '''<p>قانون‌ها، صفحه‌ها و حالت‌های مرزی را به شکل مستندات نوشتم، با ابزارهای کدنویسی هوش مصنوعی ساختم و هر انتشار را با چک‌لیست ده سناریویی خودم تست کردم: شروع، صدا، تکرارنشدن کلمه‌ها، تایمر، دست‌به‌دست شدن نوبت، صفحهٔ برنده، نمایش موبایل، توقف و از نو، نصب، و بازی آفلاین.</p>
<p>نوشتن چک‌لیست پیش از ساخت یعنی هر گزارش باگ به یک سناریو اشاره می‌کرد و هر رفع باگ با همان سناریو بررسی می‌شد.</p>'''),
                ("مهمانی زبان‌ها", '''<p>حدس‌زدن کلمه از روی توضیح هم‌تیمی دقیقاً همان تمرینی است که زبان‌آموز لازم دارد. پس حلقه را دوباره ساختم و شد «مهمانی زبان‌ها»:</p>
<ul><li>کارت‌هایی با واژه و عبارت واقعی، سطح‌بندی‌شده با CEFR از A0 تا C2.</li><li>تا چهار زبان یادگیری هم‌زمان، تا جمع چندزبانه با هم بازی کند.</li><li>حالت گروهی، دوئل دونفره و تک‌نفره، با مرور فاصله‌دار اشتباه‌ها.</li><li>مدل فریمیوم که نسخهٔ رایگانش بیشتر امکانات را دارد؛ مدل درآمدی و اپیک‌ها را با داستان‌های کاربری نوشتم.</li></ul>
<p>حالا در حالت تک‌نفره یک موتور تطبیقی کارت‌ها را برای بازیکن سخت‌تر یا آسان‌تر می‌کند. قدم بعدی آزمودن بازی با گروه‌های واقعی است.</p>'''),
                ("نتیجه و قدم بعد", f'''<p>هر دو بازی به شکل وب‌اپ نصب‌شدنی منتشر شده‌اند و نسخهٔ اندروید مهمانی زبان‌ها (دور: زبان) در <a class="textlink" href="{PLAY_LANGUAGE}" target="_blank" rel="noopener">گوگل پلی</a> هم در دسترس است. اگر وسط بازی تیک‌تاک اینترنت قطع شود، بازی ادامه پیدا می‌کند؛ ولی باز کردنش بدون اینترنت هنوز ممکن نیست و قدم بعدی ساخت همین است. بعد از آن نوبت بازی‌آزمایی منظم با گروه‌های واقعی است، با این سنجه‌ها:</p>
<ul><li>تعداد دور در هر نشست، و چند گروه در همان هفته دوباره بازی می‌کنند.</li><li>چند بار و کجا دکمهٔ برگشت زده می‌شود: نقشه‌ای از جاهایی که ضربه‌ها اشتباه می‌روند.</li><li>دوری که بازیکن‌ها در آن دست می‌کشند، برای تنظیم طول و سختی.</li></ul>
<div class="beta-box"><b>عضویت در تست بستهٔ اندروید تیک‌تاک (دور)</b><ol><li>اول عضو گروه تسترها شوید: <a href="{BETA_GROUP}" target="_blank" rel="noopener">گروه گوگل</a></li><li>سپس وارد تست شوید: <a href="{BETA_ANDROID}" target="_blank" rel="noopener">عضویت و نصب در اندروید</a> · <a href="{BETA_WEB}" target="_blank" rel="noopener">عضویت از طریق وب</a></li></ol></div>
<h3>اگر دوباره می‌ساختم</h3><p>نُه زبان را پیش از تست با حتی یک گروه اضافه کردم و حالا کیفیت ناهمسان فهرست کلمه‌ها یک ریسک است. دفعهٔ بعد اول حلقه را با یک یا دو زبان ثابت می‌کنم، بعد گسترش می‌دهم.</p>'''),
            ],
            next=("chrono-atlas.html", "از مهبانگ تا هزار سال بعد روی یک نوار"),
        ),
    ),
    "chrono-atlas": dict(
        icon="planet",
        en=dict(
            title="Iran-Zamin & Deep-Time Atlas — case study — Maryam Jaberi",
            desc="Case study: how Chrono Atlas (Earth Through Time) evolved and merged into the unified Iran-Zamin & Earth Myth Atlas and Daneshsara's Tabar & Genetics wiki.",
            h1="From deep time to comparative myths and genetics",
            lede="How Chrono Atlas (Earth Through Time) grew from a log-scale geological timeline into two unified destinations: the Iran-Zamin & Earth Myth Atlas on the map/narrative side, and Daneshsara's Tabar & Genetics wiki on the human-origins side.",
            aka="Live as Iran Myth Atlas · Chrono Atlas · Tabar & Genetics",
            overview=[("My role", "Product vision, information architecture, data principles, synthesis"), ("Merged into", "Iran Myth Atlas (iran-myth-atlas/) & Tabar & Genetics (daneshsara/tabar/)"),
                      ("Layers", "Earth & map, Life & genetics, Comparative myths, Sources"), ("Status", "Live unified ecosystem")],
            cover=("atlas", "Iran-Zamin & Deep-Time Atlas interactive map and logarithmic timeline"),
            primary=("Open Myth & Time Atlas", "https://maryamjaberi.github.io/iran-myth-atlas/"), secondary=("Open Tabar & Genetics", "https://maryamjaberi.github.io/daneshsara/tabar/"),
            chapters=[
                ("The problem", '''<p>Human intuition breaks across geological and cultural scales. Textbooks split plate tectonics, ancient genetics, and world mythology into separate silos — so learners never see how deep time, human migrations and comparative myths connect.</p>
<p class="quote">How might one coherent architecture connect 13.8 billion years of Earth history, human genetics, and comparative Iranian and world myths without losing scientific honesty?</p>'''),
                ("How the architecture evolved", '''<p>What started as a standalone deep-time slider (<a class="textlink" href="https://maryamjaberi.github.io/earth-through-time/">earth-through-time</a>) naturally split along two real user journeys and merged into stronger homes:</p>
<ul><li><b>Iran-Zamin &amp; Earth Myth Atlas (<a class="textlink" href="https://maryamjaberi.github.io/iran-myth-atlas/">iran-myth-atlas/</a>):</b> combines deep-time tectonic geography (Merdith et al. 2021) with three calm map views, illustrated step-by-step myth journeys, character evolution, and comparative dossiers (Oedipus/Cyrus/Fereydun/Krishna, Odyssey/Gilgamesh/Haft-Khan/Sinbad, Siavash, Rostam/Sohrab, Iskandar).</li><li><b>Tabar &amp; Genetics (<a class="textlink" href="https://maryamjaberi.github.io/daneshsara/tabar/">daneshsara/tabar/</a>):</b> the human-origins, ancient DNA and population-genetics branch moved directly into Daneshsara so it could link across psychology, sociology, philosophy and history with graded sources.</li></ul>'''),
                ("Decisions", '''<div class="decision"><div><b>Merge instead of duplicating</b>Rather than maintaining disconnected copies of human origins and myths, each branch merged into the ecosystem where readers actually explore it.</div><div class="no"><b>Instead of</b>Three overlapping standalone sites with diverging facts.</div></div>
<div class="decision"><div><b>Log-scale band + true-scale strip</b>The deep-time slider stays browsable while a linear strip underneath reveals how thin the human era really is.</div><div class="no"><b>Instead of</b>A distorted timeline that quietly exaggerates recent centuries.</div></div>
<div class="decision"><div><b>Show missing data as missing</b>Uncertain paleogeographic or historical records are marked explicitly, and future eras are labelled as projections, never forecasts.</div><div class="no"><b>Instead of</b>Rendering blank land or speculative futures with false certainty.</div></div>
<div class="decision"><div><b>Cross-ecosystem links</b>Myth dossiers link into Ganjoor No's poetry archive and Daneshsara's wikis so every story is verifiable.</div><div class="no"><b>Instead of</b>Unsourced trivia trapped in one page.</div></div>'''),
                ("Result and next", '''<p>The unified <a class="textlink" href="https://maryamjaberi.github.io/iran-myth-atlas/">Iran Myth Atlas</a>, <a class="textlink" href="https://maryamjaberi.github.io/daneshsara/tabar/">Tabar &amp; Genetics</a>, and the original <a class="textlink" href="https://maryamjaberi.github.io/earth-through-time/">deep-time slider</a> are all live and interlinked.</p>
<h3>What I'd do next</h3><ul><li>Usability sessions with learners moving between the myth map, Tabar genetics entries and Ganjoor No's verses.</li><li>Expanding comparative myth dossiers with museum artwork references and source grades.</li></ul>'''),
            ],
            next=("wellbeing-check.html", "A weather report for a team's inner climate"),
        ),
        fa=dict(
            title="اطلس ایران‌زمین و زمان — کیس‌استادی — مریم جابری",
            desc="کیس‌استادی: چطور کرونو اطلس (زمین در گذر زمان) با اطلس اسطوره‌های ایران‌زمین ادغام شد و شاخهٔ خاستگاه انسان آن به ویکی تبار و ژنتیک دانش‌سرا رفت.",
            h1="از زمان عمیق تا اسطوره‌های تطبیقی و تبار و ژنتیک",
            lede="چطور پروژهٔ کرونو اطلس (زمین در گذر زمان) از یک خط زمان زمین‌شناسی به دو مقصد یکپارچه تبدیل شد: «اطلس تاریخ و اسطوره‌های ایران‌زمین» در سوی نقشه و روایت، و ویکی «تبار و ژنتیک» در دانش‌سرا در سوی خاستگاه انسان.",
            aka="نام محصول: اطلس ایران‌زمین · کرونو اطلس · تبار و ژنتیک",
            overview=[("نقش من", "چشم‌انداز محصول، معماری اطلاعات، اصول داده، همگرایی"), ("ادغام‌شده در", "اطلس ایران‌زمین (iran-myth-atlas/) و تبار و ژنتیک (daneshsara/tabar/)"),
                      ("لایه‌ها", "زمین و نقشه، زیست و ژنتیک، اسطوره‌های تطبیقی، منابع"), ("وضعیت", "زیست‌بوم زنده و یکپارچه")],
            cover=("atlas", "اطلس ایران‌زمین و زمان با نقشهٔ تعاملی و خط زمان لگاریتمی"),
            primary=("باز کردن اطلس ایران‌زمین", "https://maryamjaberi.github.io/iran-myth-atlas/"), secondary=("تبار و ژنتیک در دانش‌سرا", "https://maryamjaberi.github.io/daneshsara/tabar/"),
            chapters=[
                ("مسئله", '''<p>شهود انسان در مقیاس‌های زمین‌شناسی و فرهنگی می‌شکند. کتاب‌های درسی تکتونیک ورقه‌ای، ژنتیک باستانی و اسطوره‌شناسی را در جزیره‌های جداگانه می‌آورند؛ در نتیجه خواننده هیچ‌وقت نمی‌بیند زمان عمیق، مهاجرت انسان‌ها و اسطوره‌های مشترک جهان چطور به هم گره می‌خورند.</p>
<p class="quote">چطور یک معماری منسجم می‌تواند ۱۴ میلیارد سال تاریخ زمین، ژنتیک انسانی و اسطوره‌های تطبیقی ایران و جهان را بدون از دست دادن دقت علمی به هم وصل کند؟</p>'''),
                ("چطور معماری پروژه تکامل یافت", '''<p>آنچه با یک نوار زمان مستقل (<a class="textlink" href="https://maryamjaberi.github.io/earth-through-time/">earth-through-time</a>) شروع شد، به‌طور طبیعی در دو مسیر واقعی کاربر به خانه‌های قوی‌تری پیوست:</p>
<ul><li><b>اطلس تاریخ و اسطوره‌های ایران‌زمین (<a class="textlink" href="https://maryamjaberi.github.io/iran-myth-atlas/">iran-myth-atlas/</a>):</b> جغرافیای دیرینه (مدل Merdith 2021) را با سه نمای آرام نقشه، مسیرهای مصور گام‌به‌گام اسطوره‌ها، تحول شخصیت‌ها و پرونده‌های تطبیقی (ادیپ/کوروش/فریدون/کریشنا، ادیسه/گیلگمش/هفت‌خوان/سندباد، سیاوش، رستم و سهراب، اسکندر) ترکیب می‌کند.</li><li><b>ویکی تبار و ژنتیک (<a class="textlink" href="https://maryamjaberi.github.io/daneshsara/tabar/">daneshsara/tabar/</a>):</b> شاخهٔ خاستگاه انسان، DNA باستانی و ژنتیک جمعیت‌ها مستقیم به دانش‌سرا منتقل شد تا با روان‌شناسی، جامعه‌شناسی، فلسفه و تاریخ و منابع درجه‌بندی‌شده پیوند بخورد.</li></ul>'''),
                ("تصمیم‌ها", '''<div class="decision"><div><b>ادغام به‌جای تکرار</b>به‌جای نگه‌داری نسخه‌های جدا از خاستگاه انسان و اسطوره، هر شاخه در زیست‌بومی ادغام شد که خواننده واقعاً دنبالش می‌گردد.</div><div class="no"><b>به‌جای</b>سه سایت جزیره‌ای با داده‌های واگرا.</div></div>
<div class="decision"><div><b>نوار لگاریتمی + نوار مقیاس واقعی</b>نوار اصلی قابل گشت‌وگذار می‌ماند و نوار خطی زیر آن نشان می‌دهد کل دوران انسان فقط یک خط باریک در لبهٔ انتهایی است.</div><div class="no"><b>به‌جای</b>یک خط زمان تحریف‌شده که بی‌صدا سده‌های اخیر را بزرگ‌نمایی می‌کند.</div></div>
<div class="decision"><div><b>شفافیت دربارهٔ نبود داده</b>هرجا شواهد تاریخی یا دیرینه‌جغرافیایی ناقص است صریح مشخص می‌شود، و آینده فقط با برچسب «برآورد» می‌آید نه پیش‌گویی.</div><div class="no"><b>به‌جای</b>کشیدن سرزمین خالی یا نمایش آینده با قطعیت جعلی.</div></div>
<div class="decision"><div><b>پیوند در سراسر زیست‌بوم</b>پرونده‌های اسطوره به گنجینهٔ شعر در گنجور نو و ویکی‌های دانش‌سرا لینک می‌شوند تا هر روایت قابل راستی‌آزمایی باشد.</div><div class="no"><b>به‌جای</b>متن‌های بی‌منبعِ محبوس در یک صفحه.</div></div>'''),
                ("نتیجه و قدم بعد", '''<p>نسخهٔ یکپارچهٔ <a class="textlink" href="https://maryamjaberi.github.io/iran-myth-atlas/">اطلس ایران‌زمین</a>، ویکی <a class="textlink" href="https://maryamjaberi.github.io/daneshsara/tabar/">تبار و ژنتیک</a> و <a class="textlink" href="https://maryamjaberi.github.io/earth-through-time/">نوار زمان زمین</a> هر سه زنده و به‌هم‌پیوسته‌اند.</p>
<h3>قدم بعدی</h3><ul><li>تست کاربردپذیری هنگام جابه‌جایی خواننده میان نقشهٔ اسطوره‌ها، مدخل‌های ژنتیک تبار و ابیات گنجور نو.</li><li>گسترش پرونده‌های تطبیقی با نگاره‌های موزه‌ها و درجه‌بندی دقیق‌تر منابع.</li></ul>'''),
            ],
            next=("wellbeing-check.html", "گزارش هوای درونی یک تیم"),
        ),
    ),
}


def case_page(slug, L):
    c = CASES[slug]
    t = EN if L == "en" else FA
    d = c[L]
    rel = "../" if L == "en" else "../../"
    img = f"{rel}assets/img/{L}/"
    switch = f"../../case/{slug}.html" if L == "fa" else f"../fa/case/{slug}.html"
    back_label = "Back to all work" if L == "en" else "بازگشت به همهٔ کارها"
    next_label = "Next case study" if L == "en" else "کیس‌استادی بعدی"
    read = "Read it" if L == "en" else "بخوانید"
    skip = "Skip to the case study" if L == "en" else "رفتن به کیس‌استادی"
    out = [head(t, d["title"], d["desc"], rel, f"case/{slug}.html", f"assets/img/{L}/" + ({"wellbeing-check": "wb-report.webp", "dour": "dour.webp", "chrono-atlas": "atlas.webp"}.get(slug, "atlas.webp"))), "</head>\n<body>", SPRITE,
           f'<a class="skip" href="#main">{skip}</a>', nav(t, rel, "../", switch, full=False)]
    ov = "".join(f'<div><span>{a}</span>{b}</div>' for a, b in d["overview"])
    if d.get("phones"):
        cover = f'<div class="phones-fig" style="margin-top:40px"><img src="{img}dour.webp" alt="{t["names"]["tik"]}" width="390" height="780"><img src="{img}lang.webp" alt="{t["names"]["poly"]}" width="390" height="780"></div>'
    else:
        cover = f'<figure class="cover"><img src="{img}{d["cover"][0]}.webp" alt="{d["cover"][1]}" width="1200" height="750"></figure>'
    def link(u): return u if u.startswith("http") or u.startswith("#") else rel + u
    out.append(f'''<main id="main">
<header class="case-hero">
<div class="wrap">
<a class="back" href="../">{back_label}</a>
<div class="title-row" style="margin-top:22px">{icon(c["icon"], "ic lg")}<p class="aka" style="margin:0">{d["aka"]}</p></div>
<h1>{d["h1"]}</h1>
<p class="lede">{d["lede"]}</p>
<div class="overview">{ov}</div>
{cover}
<div class="links" style="margin-top:20px"><a class="btn solid sm" href="{link(d["primary"][1])}">{d["primary"][0]}</a><a class="textlink" href="{link(d["secondary"][1])}">{d["secondary"][0]}</a></div>
</div>
</header>
<div class="wrap">''')
    for i, (h, body) in enumerate(d["chapters"], 1):
        out.append(f'<section class="chapter" aria-labelledby="c{i}"><h2 id="c{i}">{h}</h2><div class="body">{body.replace("{img}", img)}</div></section>')
    nh, nt = d["next"]
    out.append(f'''<div class="next-case"><p class="small">{next_label}</p><h2 style="margin:0 0 16px"><a href="{nh}" style="text-decoration:none">{nt}</a></h2><a class="textlink" href="{nh}">{read}</a></div>
</div>
</main>
<footer style="margin-top:80px"><div class="wrap"><span>© 2026 {"Maryam Jaberi" if L == "en" else "مریم جابری"}</span><a class="textlink ltr" href="mailto:{MAIL}">{MAIL}</a></div></footer>
{SCRIPT}
</body>
</html>
''')
    return "\n".join(out)


# Old addresses that still circulate (renamed repos, earlier Pages paths) -> the folder that is live now.
# Keys are lower-case first path segments; the 404 page sends visitors on.
NO_LIVE = ("park",)   # built, but no hosted copy: the card shows the code link instead of an Open button

MOVED = {
    "mafia": "mafia", "mafia-new": "mafia", "miz-khoda": "mafia",
    "dour": "Dour", "dour-new": "Dour",
    "language-learning-party-game": "Language-Learning-Party-Game", "language-learning-party-game-new": "Language-Learning-Party-Game",
    "earth-through-time": "earth-through-time", "earth-through-time-new": "earth-through-time", "chrono-atlas": "earth-through-time",
    "ganjoor-no": "ganjoor-no", "ganjoor-no-new": "ganjoor-no",
    "wellbeing-check": "wellbeing-check", "daneshsara": "daneshsara", "psychology-wiki": "psychology-wiki",
    "darang": "darang", "iran-myth-atlas": "iran-myth-atlas", "simorgh": "daneshsara/simorgh",
}


def projects():
    """One record per product: the machine-readable twin of the pages (assets/projects.json)."""
    en_p = {f["key"]: (f["aka"], f["p"]) for f in EN["features"]}
    fa_p = {f["key"]: (f["aka"], f["p"]) for f in FA["features"]}
    en_p.update({k: (aka, p) for k, aka, p in EN["more"]})
    fa_p.update({k: (aka, p) for k, aka, p in FA["more"]})
    # Standalone records for Chrono Atlas (spotlight), Dour/Dour: Language, and Ganjoor No/Daneshsara
    en_p["planet"], fa_p["planet"] = (EN["spotlight"]["aka"], EN["spotlight"]["p"]), (FA["spotlight"]["aka"], FA["spotlight"]["p"])
    en_p["poly"], fa_p["poly"] = ("Dour: Language", "A party game for language practice on one shared phone: 38 languages listed, 17 ready to practise, with cards levelled by CEFR."), ("دور: زبان", "بازی مهمانی برای تمرین زبان با یک گوشی مشترک: ۳۸ زبان در فهرست، ۱۷ زبان آمادهٔ تمرین، با کارت‌های سطح‌بندی‌شده با CEFR.")
    en_p["tik"], fa_p["tik"] = ("Dour", en_p["tik"][1]), ("دور", fa_p["tik"][1])
    en_p["verse"], fa_p["verse"] = ("Ganjoor No", en_p["verse"][1]), ("گنجور نو", fa_p["verse"][1])
    en_p["bazaar"] = ("Daneshsara", "Interlinked Persian knowledge wikis across psychology, sociology, Tabar & genetics, philosophy, linguistics and history — plus public Simorgh, Iran and Sakht-e-Iran layers, with graded sources.")
    fa_p["bazaar"] = ("دانش‌سرا", "ویکی‌های به‌هم‌پیوستهٔ فارسی در روان‌شناسی، جامعه، تبار و ژنتیک، فلسفه، زبان‌شناسی و تاریخ، به همراه لایه‌های عمومی سیمرغ، ایران و ساخت ایران با منابع درجه‌بندی‌شده.")
    out = []
    for k in ["tw", "tik", "poly", "planet", "bazaar", "night", "verse", "side", "darang", "park"]:
        u = URL.get(k)
        rec = {
            "key": k,
            "name": {"en": EN["names"][k], "fa": FA["names"][k]},
            "liveAs": {"en": en_p[k][0], "fa": fa_p[k][0]},
            "description": {"en": en_p[k][1], "fa": fa_p[k][1]},
            "url": (u if u.startswith("http") else SITE + u) if u else None,
            "code": CODE.get(k),
            "status": "live" if u else ("code only" if k == "park" else "in progress"),
            "lastChange": PULSE["rows"].get(k, {}).get("last"),
        }
        if k == "poly":
            rec["playStore"] = PLAY_LANGUAGE
        if k == "tik":
            rec["betaTest"] = {"group": BETA_GROUP, "android": BETA_ANDROID, "web": BETA_WEB}
        out.append(rec)
    return out


def not_found_page():
    """404.html: forwards old addresses to where the work lives now, otherwise offers the way home."""
    moved = json.dumps(MOVED, sort_keys=True)
    items = "".join(f'<li><a class="textlink" href="{p["url"]}">{p["liveAs"]["en"]}</a></li>' for p in projects() if p["url"])
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found — Maryam Jaberi</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0B0E1A">
<link rel="icon" href="/assets/mark.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={VER["site.css"]}">
<script>
// A renamed project or a different capitalisation: send the visitor to the live folder.
(function () {{
  var moved = {moved};
  var parts = location.pathname.split("/");
  var first = parts[1] || "";
  var to = moved[first.toLowerCase()];
  if (to && to !== first) {{
    parts[1] = to;
    location.replace(parts.join("/") + location.search + location.hash);
  }}
}})();
</script>
</head>
<body>
<nav class="nav" aria-label="Main">
<div class="wrap">
<a class="brand" href="/">{MARK}Maryam Jaberi</a>
<a class="l" href="/#work">Work</a>
<a class="lang" href="/fa/" hreflang="fa" lang="fa" title="فارسی">فا</a>
</div>
</nav>
<main id="main">
<div class="wrap" style="padding:96px 0 120px;max-width:720px">
<p class="aka" style="margin:0">404</p>
<h1 style="margin-top:8px">This page has moved, or was never here.</h1>
<p class="lede">Some of my projects changed address. Everything that is live is listed below.</p>
<p lang="fa" dir="rtl" class="lede" style="font-family:Vazirmatn,sans-serif">این صفحه جابه‌جا شده یا وجود نداشته است. همهٔ کارهای زنده در فهرست زیر هستند.</p>
<ul style="line-height:2.1;padding-inline-start:20px">{items}</ul>
<div class="links" style="margin-top:28px"><a class="btn solid sm" href="/">Home</a><a class="textlink" href="/fa/" lang="fa">صفحهٔ فارسی</a></div>
</div>
</main>
</body>
</html>
"""


def main():
    (ROOT / "fa/case").mkdir(parents=True, exist_ok=True)
    (ROOT / "case").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home_page(EN), encoding="utf-8")
    (ROOT / "fa/index.html").write_text(home_page(FA), encoding="utf-8")
    for slug in CASES:
        (ROOT / f"case/{slug}.html").write_text(case_page(slug, "en"), encoding="utf-8")
        (ROOT / f"fa/case/{slug}.html").write_text(case_page(slug, "fa"), encoding="utf-8")
    (ROOT / "assets/projects.json").write_text(json.dumps(projects(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "404.html").write_text(not_found_page(), encoding="utf-8")
    print("built: index.html, fa/index.html, case/*, fa/case/*, 404.html, assets/projects.json")


if __name__ == "__main__":
    main()
