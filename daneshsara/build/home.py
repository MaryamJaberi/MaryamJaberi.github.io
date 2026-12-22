# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html):
  - منظومهٔ زنده و رواییِ کل پروژه (به‌جای فهرست سادهٔ ۱-۲-۳) با حلقه‌های بازخورد و کلیک تعاملی
  - نمودار روایی و ارتباطی اختصاصی درون هر ۵ لایه و بخش همیاری
  - ممیزی کامل جاهای خالیِ محتوایی در همهٔ بخش‌ها (حداقل عنوانِ هر محتوای غایب با کادر خط‌چین)
  - بخش مستقل همیاری با سرویس جدید «سفرهٔ محله» (الگوی Too Good To Go) و بدون پروندهٔ خودشیفتگی
Run: python build/home.py"""
import os, json, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
spine = json.load(open(f'{R}/data/spine-counts.json', encoding='utf-8'))

def _psy_counts():
    s = open(f'{R}/psy/index.html', encoding='utf-8').read()
    i = s.find('const W = '); j = s.find('\n', i)
    w = json.loads(s[i + 10:j].rstrip(';'))
    tools = len(re.findall(r'class="btn" href=', open(f'{R}/psy/tools/index.html', encoding='utf-8').read()))
    return len(w['nfa']), len(w['P']), tools

PSY_CONCEPTS, PSY_PAGES, PSY_TOOLS = _psy_counts()
cnt = {}
myth_cnt = 0
for k, v in reg.items():
    cnt[v['wiki']] = cnt.get(v['wiki'], 0) + 1
    if 'myth' in k or 'اسطوره' in ((v.get('title') or {}).get('fa') or ''):
        myth_cnt += 1

def ex(p):
    clean = p.split('#')[0].split('?')[0]
    return os.path.exists(f'{R}/' + (clean + 'index.html' if clean.endswith('/') else clean))

def l2_tag(did):
    c = spine['l2'].get(did, {'notes': 0, 'concepts': 0})
    n, m = c['notes'], c['concepts']
    if n and m: return f'{fa(n)} آمار · {fa(m)} مدخل', False
    if n: return f'{fa(n)} آمار', False
    if m: return f'{fa(m)} مدخل', False
    return 'جای خالی · نیاز به داده', True

def l3_tag(did, has_l1):
    c = spine['l3'].get(did, {'probs': 0, 'flows': 0, 'dossiers': 0})
    parts = []
    if c['probs']: parts.append(f'{fa(c["probs"])} گره')
    if c['flows']: parts.append(f'{fa(c["flows"])} زنجیره')
    if c['dossiers']: parts.append(f'{fa(c["dossiers"])} پرونده')
    total = c['probs'] + c['flows'] + c['dossiers']
    if not total:
        return 'جای خالی · در انتظار ثبت', True
    lbl = ' · '.join(parts)
    if not has_l1:
        return f'{lbl} · بی‌ویکی پایه', True
    return lbl, False

def l4_tag(did):
    c = spine['l4'].get(did, {'seats': 0, 'organs': 0, 'lanes': 0})
    parts = []
    if c['seats']: parts.append(f'{fa(c["seats"])} صندلی')
    if c['organs']: parts.append(f'{fa(c["organs"])} نهاد')
    if c['lanes']: parts.append(f'{fa(c["lanes"])} مسیر')
    if not parts:
        return 'جای خالی · در نوبت تکمیل', True
    return ' · '.join(parts), False

L2_SPECS = [
    ('psy',    'روان‌شناسی در ایران',               'آمار سلامت روان، آسیب کودکی (ACE)، استرس خانواده و تاب‌آوری در ایران'),
    ('soc',    'جامعه در ایران',                    'اعتماد عمومی، سرمایهٔ اجتماعی، مهاجرت، نسل‌ها و نهادها در ایران'),
    ('phil',   'فلسفه و اندیشه در ایران',           'بحث‌های آزادی، دین و دولت، مشروعیت و اخلاق عمومی در ایران'),
    ('tarikh', 'تاریخ و ایران‌شناسی',               'دوره‌های تاریخی، مشروطه، آبان ۹۸، جنگ‌ها و تبارشناسی قدرت'),
    ('tabar',  'تبار و ژنتیک در ایران',             'ژنتیک جمعیت ایران، ازدواج خویشاوندی و تنوع جمعیتی'),
    ('zaban',  'زبان، رسانه و نشانه در ایران',      'سانسور، فضای عمومی، زبان فارسی و زبان‌های ایران'),
    ('myth',   'اسطوره و روایت در ایران',           'اسطوره‌ها و نمادهای قدرت در ذهن جمعی ایرانیان'),
    ('econ',   'اقتصاد و معیشت ایران',              'آمار تورم، فقر، نابرابری درآمد، مسکن و اقتصاد سیاسی ایران'),
    ('env',    'محیط‌زیست، آب و انرژی ایران',       'داده‌های بحران آب، فرونشست، آلودگی هوا و ناترازی انرژی'),
    ('law',    'حقوق و قضا در ایران',               'داده‌های قضایی، کودک‌همسری، زندانیان و قوانین ایران'),
    ('health', 'سلامت و درمان در ایران',           'آمار درمان، دارو، بیمارستان و بهداشت عمومی در ایران'),
    ('edu',    'آموزش، دانشگاه و پژوهش در ایران',   'داده‌های مدارس، دانشگاه، سواد علمی و مهاجرت تخصصی'),
    ('intl',   'روابط بین‌الملل و امنیت در ایران',  'تحریم‌ها، سیاست خارجی، اثر جنگ‌ها و امنیت مدنی ایران'),
    ('tech',   'فناوری، اینترنت و حریم خصوصی ایران','داده‌های فیلترینگ، قطعی اینترنت و حقوق دیجیتال در ایران'),
    ('policy', 'سنجش عواقب قوانین در ایران',        'بررسی علمیِ عواقب واقعی قوانین تصویب‌شده در ایران'),
]
DISC_COUNT = len(L2_SPECS)
l2_active, l2_gaps = [], []
for did, title, desc in L2_SPECS:
    tag, is_gap = l2_tag(did)
    item = (f'iran/index.html#d-{did}', title, desc, tag, is_gap)
    (l2_gaps if is_gap else l2_active).append(item)

L3_SPECS = [
    ('psy',    True,  'آسیب‌های روانی و تروما',             'تجربه‌های ناگوار کودکی، فرسودگی، اضطراب، استرس خانواده و اعتیاد'),
    ('soc',    True,  'آسیب‌های اجتماعی و نهادی',           'بی‌اعتمادی عمومی، گسست نسلی، نابرابری و فرسایش سرمایهٔ اجتماعی'),
    ('phil',   True,  'بحران مشروعیت و اخلاق عمومی',        'ایدئولوژی‌زدگی، بی‌اعتمادی به قانون و تضاد ارزش‌ها'),
    ('tarikh', True,  'چرخه‌های تاریخی، آبان ۹۸ و جنگ‌ها',  'بازتولید استبداد، سرکوب خیزش‌ها و اثر جنگ‌های ایران و جهان'),
    ('tabar',  True,  'آسیب‌های تبار و جمعیت',              'ازدواج خویشاوندی، پیامدهای ژنتیکی و سیاست‌های جمعیتی'),
    ('zaban',  True,  'سانسور، رسانه و دست‌کاری زبان',      'سانسور نامرئی، پروپاگاندا و تخریب فضای گفت‌وگوی عمومی'),
    ('myth',   True,  'تلهٔ منجی‌گرایی و روایت ترس',        'بازتولید انتظار قهرمان و دوگانه‌سازیِ اسطوره‌ای'),
    ('econ',   False, 'بحران اقتصاد، تورم و فساد ساختاری',  'تورم، بیکاری، مسکن، بدهی خانوار و رانت نفتی'),
    ('env',    False, 'بحران آب، فرونشست، هوا و انرژی',     'آلودگی هوا، خشکی تالاب‌ها، ناترازی برق و گاز'),
    ('law',    False, 'بی‌قانونی، قضا و حقوق شهروندی',      'دادرسی ناعادلانه، زندان، کودک‌همسری و حقوق زنان'),
    ('health', False, 'بحران درمان، دارو و سلامت عمومی',    'هزینهٔ درمان، کمبود دارو و فرسودگی زیرساخت بیمارستانی'),
    ('edu',    False, 'بحران آموزش، دانشگاه و مهاجرت نخبگان','فرسودگی مدارس، افت آموزش علمی و خروج متخصصان'),
    ('intl',   False, 'تحریم، انزوای خارجی و نبود نظارت مدنی','اثر تحریم‌های پایدار، تنش نظامی و نبود کنترل مدنی بر نیروهای مسلح'),
    ('tech',   False, 'قطع اینترنت، فیلترینگ و شنود بی‌حکم','آسیب معیشتی، روانی و امنیتی سانسور دیجیتال'),
    ('policy', False, 'قانون‌گذاریِ بدون سنجش عواقب',       'تصویب قوانین مبهم و پرهزینه بدون ارزیابی علمیِ پیشینی'),
]
l3_active, l3_gaps = [], []
for did, has_l1, title, desc in L3_SPECS:
    tag, is_gap = l3_tag(did, has_l1)
    item = (f'iran/problems.html#d-{did}', title, desc, tag, is_gap)
    (l3_gaps if is_gap else l3_active).append(item)

# پرونده‌های مشکلِ غایب که در ممیزی محتوا شناسایی شدند (حداقل عنوانشان با کادر خط‌چین می‌آید)
L3_MISSING_DOSSIERS = [
    ('core/hamyari.html#intake', 'بحران صندوق‌های بازنشستگی و سالمندی', 'کسری مزمن صندوق‌ها و خطر فقر میلیونی بازنشستگان در دههٔ آینده', 'جای خالی · پروندهٔ جدید', True),
    ('core/hamyari.html#intake', 'کودکان کار، ترک‌تحصیل و حاشیه‌نشینی', 'افزایش ترک‌تحصیل در استان‌های کم‌برخوردار و چرخهٔ فقر نسلی', 'جای خالی · پروندهٔ جدید', True),
    ('core/hamyari.html#intake', 'مهاجرت کادر درمان و فرسودگی معلمان', 'خروج پرستاران و پزشکان جوان و افت انگیزه و معیشت معلمان مدارس', 'جای خالی · پروندهٔ جدید', True),
    ('core/hamyari.html#intake', 'خشونت خانگی و بی‌خانمانی در استان‌ها', 'نبود آمار مستقل، پناهگاه امن و پروتکل حمایتی بیرون از کلان‌شهرها', 'جای خالی · پروندهٔ جدید', True),
    ('core/hamyari.html#intake', 'ناترازی برق و گاز و ورشکستگی کارگاه‌های کوچک', 'قطعی برق و گاز صنایع خرد و از دست رفتن شغل‌های محلی', 'جای خالی · پروندهٔ جدید', True),
]

L4_SPECS = [
    ('law',    'حقوق، قانون موقت و عدالت انتقالی',    'صندلی حقوق‌دانان، اصول دولت موقت، دادرسی و امنیت بدون انتقام'),
    ('econ',   'اقتصاد، بانک مرکزی و معیشت روز بعد',  'تثبیت ارز، بودجهٔ شفاف، صندوق ثروت ملی و حمایت از اقشار آسیب‌پذیر'),
    ('env',    'آب، انرژی، زیرساخت و عدالت بین‌نسلی', 'سرپا نگه داشتن برق، آب، حمل‌ونقل و حفاظت قانونی از محیط‌زیست'),
    ('health', 'درمان، دارو و نظام سلامت',            'تأمین دارو، بیمارستان‌ها، بیمهٔ پایه و بهداشت همگانی'),
    ('edu',    'آموزش، دانشگاه آزاد و پژوهش',         'بازسازی مدارس، استقلال دانشگاه‌ها و بازگشت نخبگان'),
    ('intl',   'سیاست خارجی، رفع تحریم و کنترل مدنی', 'دیپلماسی متوازن، عادی‌سازی اقتصادی و پاسخ‌گویی نیروهای مسلح'),
    ('psy',    'سلامت روان و التیام جمعی',            'بازتوانی ترومای جمعی، حمایت از خانواده‌های داغدار و کودکان'),
    ('soc',    'نهادهای مدنی، اصناف و اعتمادسازی',    'بازسازی سرمایهٔ اجتماعی، شوراهای محلی و همبستگی صنفی'),
    ('zaban',  'رسانهٔ مستقل و نگارش سادهٔ قوانین',   'آزادی اطلاعات، گزارش‌دهی بی‌طرف و زبان روشنِ قانونی'),
    ('tarikh', 'حافظهٔ تاریخی و درس‌های گذار',        'آرشیو مستند، درس‌های مشروطه و ۵۷ و پرهیز از خطاهای تکرارشده'),
    ('tech',   'فناوری، اینترنت آزاد و حقوق دیجیتال', 'زیرساخت ارتباطی بدون سانسور، شفافیت داده‌های دولتی و حریم خصوصی'),
    ('policy', 'سیاست‌گذاری و سنجش پیشینی عواقب قانون','سازوکار بررسی علمیِ عواقب هر لایحه و سیاست پیش از اجرا'),
    ('phil',   'میثاق مدنی، آزادی و اخلاق عمومی',     'قواعد همزیستی، آزادی بیان و جلوگیری از بازگشت استبداد'),
    ('tabar',  'ژنتیک، سلامت جمعیت و اقوام',          'سیاست علمی جمعیت و عدالت بهداشتی در همهٔ استان‌ها'),
    ('myth',   'روایت مشترک و هویت مدنی',             'بازآفرینی نمادهای همبستگی بدون حذف و دشمن‌تراشی'),
]
l4_active, l4_gaps = [], []
for did, title, desc in L4_SPECS:
    tag, is_gap = l4_tag(did)
    item = (f'sakht/fields.html#d-{did}', title, desc, tag, is_gap)
    (l4_gaps if is_gap else l4_active).append(item)

L4_MISSING_BLUEPRINTS = [
    ('core/library.html?disc=econ#needs', 'نقشهٔ مهار تورم بدون شوکِ فقرزا', 'برنامهٔ مرحله‌ای مهار نقدینگی، استقلال بانک مرکزی و حمایت از دهک‌های پایین', 'جای خالی · طرح اجرایی', True),
    ('core/library.html?disc=econ#needs', 'طرح اصلاح صندوق‌های بازنشستگی و یارانه', 'بازطراحی پایدار بیمه‌ها و جایگزینی یارانهٔ پنهان انرژی با حمایت شفاف', 'جای خالی · طرح اجرایی', True),
    ('core/library.html?disc=env#needs', 'برنامهٔ احیای آب، کشاورزی کم‌آب‌بر و انرژی خورشیدی', 'بازگرداندن تعادل سفره‌های آب و انتقال سریع به انرژی تجدیدپذیر', 'جای خالی · طرح اجرایی', True),
    ('core/library.html?disc=law#needs', 'نقشهٔ عدالت انتقالی و اصلاح پلیس و قضا', 'دادرسی عادلانه، حقیقت‌یابی و بازسازی اعتماد بدون چرخهٔ انتقام', 'جای خالی · طرح اجرایی', True),
    ('core/library.html?disc=edu#needs', 'طرح بازسازی مدارس و بازگشت نخبگان', 'برنامهٔ عملی تجهیز مدارس مناطق محروم و پیوند شبکهٔ نخبگان خارج و داخل', 'جای خالی · طرح اجرایی', True),
]

# ── نمودارهای روایی و ارتباطی اختصاصی برای درونِ هر لایه (نه لیست ۱، ۲، ۳!) ──
LAYER_DIAGRAMS = {
    'layer-1': '''
<div class="lmap" aria-label="درختِ دانش و پل‌های میان‌رشته‌ای">
  <div class="lmap-cap"><b>نقشهٔ ارتباطِ شاخه‌های علم:</b> علم‌ها جزایر جدا نیستند — ۳ خوشهٔ علم از راه «پل‌های میان‌رشته‌ای» و «کتابخانه» به هم می‌رسند (خط‌چین = جای خالی در اولویت ساخت).</div>
  <svg viewBox="0 0 820 195" role="img" aria-label="درخت سه شاخه علم: ذهن و زیست، جامعه و معنا، و هشت علم غایب قانون اساسی">
    <path d="M410,96 C495,96 540,46 600,46" fill="none" stroke="#0A6B60" stroke-width="2.2"/>
    <path d="M410,96 C495,96 540,146 600,146" fill="none" stroke="#1F5E78" stroke-width="2.2"/>
    <path d="M410,96 C325,96 280,96 220,96" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="5 4"/>
    <a href="miyan/"><rect x="330" y="62" width="160" height="68" rx="14" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2.2"/><text x="410" y="90" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0A6B60">پلِ رشته‌ها و کتابخانه</text><text x="410" y="110" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">۲۵ پل علمی + ۱٬۹۱۹ منبع</text></a>
    <a href="psy/"><rect x="598" y="16" width="204" height="62" rx="12" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2"/><text x="700" y="42" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">شاخهٔ ذهن، روابط و زیست</text><text x="700" y="61" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">روان‌شناسی (خودشیفتگی، خشونت) ↔ تبار</text></a>
    <a href="soc/"><rect x="598" y="114" width="204" height="62" rx="12" fill="var(--surface,#fff)" stroke="#1F5E78" stroke-width="2"/><text x="700" y="140" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">شاخهٔ جامعه، تاریخ و معنا</text><text x="700" y="159" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">جامعه ↔ فلسفه ↔ تاریخ ↔ زبان ↔ اسطوره</text></a>
    <a href="core/library.html?disc=law#needs"><rect x="18" y="54" width="204" height="84" rx="12" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="120" y="81" text-anchor="middle" font-size="12" font-weight="800" fill="#B45309">۸ علمِ غایب (جای خالی)</text><text x="120" y="101" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">حقوق · اقتصاد · آب‌وهوا · سلامت</text><text x="120" y="119" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">آموزش · فناوری · دیپلماسی · سیاست‌گذاری</text></a>
  </svg>
</div>''',

    'layer-2': '''
<div class="lmap" aria-label="آینه ایران: داده‌های روشن در برابر جاهای تاریک">
  <div class="lmap-cap"><b>آینهٔ واقعیت ایران:</b> داده‌های علمی از راست وارد «آزمون حدس و راستی‌آزمایی» می‌شوند و هم‌زمان رشته‌های تاریک و بی‌عدد را برای تکمیل رو می‌کنند.</div>
  <svg viewBox="0 0 820 165" role="img" aria-label="جریان داده‌های ایران به ابزارهای راستی‌آزمایی و شکاف‌های آماری">
    <path d="M585,82 L495,82" fill="none" stroke="#A8481A" stroke-width="2.2"/>
    <path d="M325,82 L235,82" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="5 4"/>
    <a href="iran/"><rect x="585" y="34" width="215" height="96" rx="13" fill="var(--surface,#fff)" stroke="#A8481A" stroke-width="2"/><text x="692" y="64" text-anchor="middle" font-size="12.5" font-weight="800" fill="#A8481A">نیمهٔ روشن (داده‌های ثبت‌شده)</text><text x="692" y="86" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">آمارهای کیفیت A–D + مدخل‌های ایران</text><text x="692" y="106" text-anchor="middle" font-size="10" fill="var(--ink-3,#6b655b)">روان · جامعه · تاریخ · تبار · زبان</text></a>
    <a href="iran/tools/guess.html"><rect x="325" y="34" width="170" height="96" rx="13" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2"/><text x="410" y="66" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0A6B60">آینهٔ راستی‌آزمایی</text><text x="410" y="88" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">اول حدس بزن · سنجش ادعا</text><text x="410" y="108" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">آینهٔ رسانه‌ها + کتابخانهٔ ایران</text></a>
    <a href="iran/index.html#act-cov"><rect x="20" y="34" width="215" height="96" rx="13" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="127" y="64" text-anchor="middle" font-size="12.5" font-weight="800" fill="#B45309">نیمهٔ تاریک (جای خالی آمار)</text><text x="127" y="86" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">تورم مستقل · اطلس آب استان‌ها</text><text x="127" y="106" text-anchor="middle" font-size="10" fill="var(--ink-2,#5c574f)">دارو و درمان · عدالت قضایی · اینترنت</text></a>
  </svg>
</div>''',

    'layer-3': '''
<div class="lmap" aria-label="شبکه دومینوی بحران‌های ایران">
  <div class="lmap-cap"><b>شبکهٔ دومینوی گره‌های امروز:</b> بحران‌ها خطی و جدا نیستند؛ هر گره بعدی را تشدید می‌کند و همه با هم اولویت ساخت علم و راه‌حل را مشخص می‌کنند.</div>
  <svg viewBox="0 0 820 175" role="img" aria-label="زنجیره علّی تورم، فرسودگی روان، بی‌اعتمادی، بحران آب و انسداد قانون">
    <path d="M655,66 C590,34 555,34 505,60" fill="none" stroke="#B45309" stroke-width="2"/>
    <path d="M475,112 C425,142 385,142 335,114" fill="none" stroke="#8a4a6b" stroke-width="2"/>
    <path d="M315,62 C265,34 220,34 175,62" fill="none" stroke="#2A6F7A" stroke-width="2"/>
    <path d="M165,120 C320,168 520,168 670,120" fill="none" stroke="#9F1239" stroke-width="1.8" stroke-dasharray="5 4"/>
    <a href="iran/problems.html#d-econ"><rect x="640" y="54" width="162" height="62" rx="12" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="2"/><text x="721" y="81" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">تورم، مسکن و رانت</text><text x="721" y="100" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">فشار معیشت + بازنشستگی</text></a>
    <a href="iran/problems.html#d-psy"><rect x="435" y="54" width="162" height="62" rx="12" fill="var(--surface,#fff)" stroke="#8a4a6b" stroke-width="2"/><text x="516" y="81" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">فرسودگی روان و تروما</text><text x="516" y="100" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">آسیب کودکی + مهاجرت</text></a>
    <a href="iran/problems.html#d-env"><rect x="230" y="54" width="162" height="62" rx="12" fill="var(--surface,#fff)" stroke="#2A6F7A" stroke-width="2"/><text x="311" y="81" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">آب، هوا و ناترازی</text><text x="311" y="100" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">فرونشست + بحران کارگاه‌ها</text></a>
    <a href="iran/problems.html#d-law"><rect x="20" y="54" width="166" height="62" rx="12" fill="var(--surface,#fff)" stroke="#9F1239" stroke-width="2"/><text x="103" y="81" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink,#1c1915)">انسداد قانون و سانسور</text><text x="103" y="100" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">بی‌اعتمادی + سرکوب</text></a>
    <text x="415" y="164" text-anchor="middle" font-size="10.2" font-weight="700" fill="#9F1239">بازتولید چرخه: بی‌قانونی و رانت دوباره تورم و فرسودگی می‌سازند — کلید شکستن آن در لایهٔ ۴ است</text>
  </svg>
</div>''',

    'layer-4': '''
<div class="lmap" aria-label="معماری پل سه پایه گذار">
  <div class="lmap-cap"><b>معماریِ پُلِ گذار:</b> برای عبور بدون فروپاشی و بدون استبدادِ تازه، هر سه پایه باید هم‌زمان ساخته شوند (خط‌چین = طرح‌های اجرایی در نوبت تکمیل).</div>
  <svg viewBox="0 0 820 175" role="img" aria-label="پل سه پایه ساخت فردا: بقای ۹۰ روز اول، کارگاه قانون اساسی و ۱۵ صندلی تخصصی">
    <path d="M56,42 Q410,8 764,42" fill="none" stroke="#2F6B4F" stroke-width="4" stroke-linecap="round"/>
    <text x="410" y="23" text-anchor="middle" font-size="11.5" font-weight="800" fill="#2F6B4F">پُلِ عبورِ امن به ایرانِ پایدار و آزاد</text>
    <a href="sakht/fields.html#act-timeline"><rect x="560" y="56" width="225" height="96" rx="13" fill="var(--surface,#fff)" stroke="#2F6B4F" stroke-width="2"/><text x="672" y="84" text-anchor="middle" font-size="12.5" font-weight="800" fill="#2F6B4F">پایهٔ ۱ · بقای ۹۰ روزِ اول</text><text x="672" y="106" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">آب، برق، دارو، نان و اینترنت آزاد</text><text x="672" y="126" text-anchor="middle" font-size="10" fill="var(--ink-3,#6b655b)">خط زمان زندهٔ روزِ بعد</text></a>
    <a href="sakht/constitution.html"><rect x="297" y="56" width="225" height="96" rx="13" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2.2"/><text x="410" y="84" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0A6B60">پایهٔ ۲ · قانون اساسی ساده</text><text x="410" y="106" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">۶ لایه + ۱۲ اصل داستانی + رأی ۴گانه</text><text x="410" y="126" text-anchor="middle" font-size="10" fill="var(--ink-3,#6b655b)">کمیتهٔ بررسی علمیِ عواقب قانون</text></a>
    <a href="sakht/fields.html#act-ready"><rect x="35" y="56" width="225" height="96" rx="13" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="147" y="84" text-anchor="middle" font-size="12.5" font-weight="800" fill="#B45309">پایهٔ ۳ · صندلی‌ها و ۵ طرح خالی</text><text x="147" y="106" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">مهار تورم · آب · بازنشستگی</text><text x="147" y="126" text-anchor="middle" font-size="10" fill="var(--ink-3,#6b655b)">عدالت انتقالی · بازسازی مدارس</text></a>
  </svg>
</div>''',

    'layer-5': '''
<div class="lmap" aria-label="قوس پرواز سیمرغ از شناخت مافیا تا هسته ۵ نفره">
  <div class="lmap-cap"><b>قوسِ پروازِ سیمرغ:</b> از شناختِ قواعد میز مافیا ← تجربهٔ بازی ← آزمونِ گذار ← شکل‌دهی هسته‌های افقی ۵ نفره (بخش‌های خط‌چین در نوبت تکمیل‌اند).</div>
  <svg viewBox="0 0 820 165" role="img" aria-label="مسیر قوسی سیمرغ از اطلس مافیا و بازی شهر تا هسته‌های پنج نفره و راهنماهای غایب">
    <path d="M710,115 Q520,18 330,72 T90,112" fill="none" stroke="#5B4B8A" stroke-width="2.6" stroke-linecap="round"/>
    <a href="simorgh/par/evolution.html"><rect x="625" y="76" width="175" height="68" rx="12" fill="var(--surface,#fff)" stroke="#5B4B8A" stroke-width="2"/><text x="712" y="104" text-anchor="middle" font-size="11.8" font-weight="800" fill="#5B4B8A">۱ · شناخت میز مافیا</text><text x="712" y="124" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">۲۰ ایستگاه + ۲۸ جنگ + ۴۷ نقش</text></a>
    <a href="simorgh/sim.html"><rect x="425" y="28" width="175" height="68" rx="12" fill="var(--surface,#fff)" stroke="#5B4B8A" stroke-width="2"/><text x="512" y="56" text-anchor="middle" font-size="11.8" font-weight="800" fill="#5B4B8A">۲ · تجربهٔ بازی شهر</text><text x="512" y="76" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">بازی سه‌حالته + تحلیل گذارها</text></a>
    <a href="simorgh/birds.html"><rect x="225" y="54" width="175" height="68" rx="12" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2"/><text x="312" y="82" text-anchor="middle" font-size="11.8" font-weight="800" fill="#0A6B60">۳ · هستهٔ ۵ نفره</text><text x="312" y="102" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">همبستگی افقی بی‌فردمحوری</text></a>
    <a href="core/hamyari.html#intake"><rect x="20" y="76" width="180" height="68" rx="12" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="110" y="102" text-anchor="middle" font-size="11.5" font-weight="800" fill="#B45309">جای خالی · ۳ راهنمای عمل</text><text x="110" y="122" text-anchor="middle" font-size="9.5" fill="var(--ink-2,#5c574f)">هماهنگی صنفی · ائتلاف · ضدمعملیات روانی</text></a>
  </svg>
</div>'''
}

LAYERS = [
    {
        'num': '۱',
        'id': 'layer-1',
        'color': 'var(--fam-psy)',
        'title': 'علم به زبان ساده',
        'subtitle': f'۷ ویکیِ فعال + {fa(DISC_COUNT - 7)} جای خالیِ علمی (اولویت از لایهٔ ۳ و قانون اساسی)',
        'desc': (
            'پیش از داوری دربارهٔ ایران یا نوشتن قانون اساسی، سازوکارهای پایهٔ انسان، جامعه و قانون را با منبع درجه‌بندی‌شده می‌شناسیم. '
            f'هفت ویکیِ علمیِ فعال اینجا هستند و {fa(DISC_COUNT - 7)} رشتهٔ غایبِ ضروری به‌شکل جای خالیِ روشن مشخص شده‌اند.'
        ),
        'open': True,
        'groups': [
            (
                'هفت ویکیِ علم (فعال — هر کدام با آزمایشگاه زنده وسط روایت)',
                False,
                [
                    ('psy/', 'روان‌شناسی و روابط انسانی', f'ذهن، هیجان، عادت، تروما، پروندهٔ تعاملی خودشیفتگی، خشونت و {fa(PSY_TOOLS)} ابزار', f'{fa(PSY_CONCEPTS)} مفهوم + {fa(PSY_PAGES)} صفحه', False),
                    ('soc/', 'جامعه، سیاست و نظریهٔ بازی', 'اعتماد اجتماعی، تلهٔ سکوت، کنش جمعی، نهادها و طراحی مکانیزم', f'{fa(cnt.get("soc", 0))} مدخل', False),
                    ('phil/', 'فلسفه و اخلاق سیاسی', 'حجاب جهل رالز، آزادی، کرامت انسانی، بی‌طرفی دولت و نقد ایدئولوژی', f'{fa(cnt.get("phil", 0))} مدخل', False),
                    ('tarikh/', 'تاریخ و ایران‌شناسی حقوقی', 'از ایران باستان و مشروطهٔ ۱۲۸۵ تا آبان ۱۳۹۸، جنگ‌ها و تبارشناسی قدرت', f'{fa(cnt.get("tarikh", 0))} مدخل', False),
                    ('tabar/', 'تبار و ژنتیک', 'وراثت، افسانه‌زدایی نژادی، کوچ‌های تاریخی و سلامت جمعیت', f'{fa(cnt.get("tabar", 0))} مدخل', False),
                    ('zaban/', 'زبان، نشانه و نگارش سادهٔ قانون', 'نشانه‌شناسی، رمزگشایی قاب‌بندی رسانه‌ای و حذف واژه‌های کش‌دار', 'ویکی و یادداشت', False),
                    ('soc/entries.html#myth-patterns', 'اسطوره‌ها و الگوهای کهن', 'اسطوره‌ها چطور ذهن جمعی، ترس‌ها و روایت قدرت را شکل می‌دهند', f'{fa(myth_cnt)} مدخل در ویکی‌ها', False),
                    ('psy/body-sleep.html', 'سلامت جسم، خواب و استرس مزمن (جدید)', 'ساعت زیستی و CBT-I، نقشهٔ استرس بر بدن، یائسگی و ۵ فیلتر تشخیص شبه‌علم پزشکی', '۴ ابزار زنده · جدید', False),
                    ('iran/climate.html', 'طبیعت، اقلیم و بحران آب ایران (جدید)', 'آزمون سهم واقعی آب (FAO)، ۵ زخم اقلیم ایران و شبیه‌ساز نجات آب و معیشت کشاورز', '۳ ابزار زنده · جدید', False),
                    ('phil/bioethics.html', 'اخلاق زیستی و حقوق فردی مدرن (جدید)', 'اعدام‌درمانی، اختیار بدن و دوراهی سقط جنین، و تفکیک نقد عقیده از آسیب (ترنسکریپت فیوز)', '۳ ابزار زنده · جدید', False),
                ],
            ),
            (
                'ارتباط رشته‌ها و کتابخانهٔ علم',
                False,
                [
                    ('miyan/', 'ارتباط رشته‌ها و نقشهٔ جهان دانش', 'یکپارچه: ۲۵ پل میان‌رشته‌ای، نقشهٔ زوم‌پذیر جهان دانش و سرزمین پل‌سازان در یک درگاه', 'نقشه + ۲۵ پل', False),
                    ('core/library.html', 'کتابخانه، آپلود منابع و متخصصان', 'قفسهٔ یکپارچهٔ همهٔ کتاب‌ها و سخنرانی‌ها، جاهای خالی برای آپلود مستقیم و فهرست متخصصان مورد نیاز', f'{fa(spine["library_total"])} اثر + آپلود', False),
                ],
            ),
            (
                f'{fa(DISC_COUNT - 7)} جای خالیِ علمی (در نوبت ساخت و آپلود منبع)',
                True,
                [
                    ('core/library.html?disc=law#needs', 'حقوق اساسی، قضا و قانون‌گذاری تطبیقی', 'تفکیک قوا، دادگاه قانون اساسی، حقوق بنیادین و تجربهٔ ۲۰۰+ قانون اساسی جهان', 'جای خالی · قانون اساسی', True),
                    ('core/library.html?disc=econ#needs', 'اقتصاد سیاسی، مالیه و معیشت', 'استقلال بانک مرکزی، شفافیت بودجه، صندوق ثروت ملی، تورم و منع رانت', 'جای خالی · قانون اساسی', True),
                    ('core/library.html?disc=env#needs', 'محیط‌زیست، آب و عدالت بین‌نسلی', 'حق آب، فرونشست، آلودگی هوا، ناترازی انرژی و حق نسل‌های آینده', 'جای خالی · قانون اساسی', True),
                    ('core/library.html?disc=intl#needs', 'روابط بین‌الملل، دفاع و امنیت مدنی', 'سیاست خارجی، رفع تحریم، پیشگیری از جنگ و کنترل مدنی بر نیروهای مسلح', 'جای خالی · قانون اساسی', True),
                    ('core/library.html?disc=tech#needs', 'فناوری، حریم خصوصی و حقوق دیجیتال', 'ممنوعیت قطع اینترنت و شنود بی‌حکم، شفافیت داده‌های دولتی و امنیت دیجیتال', 'جای خالی · قانون اساسی', True),
                    ('core/library.html?disc=policy#needs', 'سیاست‌گذاری و سنجش پیشینی عواقب قانون', 'ارزیابی علمی عواقب اقتصادی، اجتماعی و روانیِ هر قانون پیش از تصویب', 'جای خالی · کمیتهٔ علمی', True),
                    ('core/library.html?disc=health#needs', 'سلامت و درمان', 'نظام درمان، دارو، بیمارستان و بهداشت عمومی', 'جای خالی · اولویت', True),
                    ('core/library.html?disc=edu#needs', 'آموزش، دانشگاه و پژوهش', 'مدارس، استقلال دانشگاه، سواد علمی و بازگشت نخبگان', 'جای خالی · اولویت', True),
                    ('core/library.html?disc=zaban#needs', 'ادبیات، سینما و هنر (از ۳ کانال یوتیوب)', '۸۴ ویدیوی ادبیات، سینما و روایت در مدرسه زندگی و فیوز — در نوبت ساخت ویکی اختصاصی', 'جای خالی تازه', True),
                ],
            ),
        ],
    },
    {
        'num': '۲',
        'id': 'layer-2',
        'color': 'var(--fam-bio)',
        'title': 'علم دربارهٔ ایران',
        'subtitle': f'روایتِ داده‌ها، آزمونِ «اول حدس بزن» و کتابخانهٔ ایران در {fa(DISC_COUNT)} رشته',
        'desc': (
            'همهٔ آمارهای کیفیت‌سنجی‌شده (A تا D) و مدخل‌های علمی ایران دقیقاً بر اساس رشته‌های لایهٔ اول چیده شده‌اند '
            'تا در هر علم ببینیم دربارهٔ ایران چه می‌دانیم، چطور به هم وصل‌اند و کدام رشته‌ها هنوز به داده نیاز دارند.'
        ),
        'open': False,
        'groups': [
            ('رشته‌های دارای آمار و مدخل دربارهٔ ایران', False, l2_active),
            (
                'ارتباط علم‌ها در ایران و کتابخانهٔ ایران',
                False,
                [
                    ('iran/index.html#act-guess', 'آزمون زندهٔ «اول حدس بزن» و راستی‌آزمایی', 'مقایسهٔ تصورت از ایران با عدد واقعی + آینهٔ رسانه‌ها و سنجش ادعا', 'آزمون زنده + ابزارها', False),
                    ('iran/index.html#ds-story-finale', 'کتابخانه و منابعِ ایران', 'همهٔ کتاب‌ها، سخنرانی‌ها، مقالات و گزارش‌های دربارهٔ ایران در یک قفسه', f'{fa(spine["iran_library"])} اثر دربارهٔ ایران', False),
                ],
            ),
            ('جاهای خالیِ آمار و داده در لایهٔ ایران', True, l2_gaps),
        ],
    },
    {
        'num': '۳',
        'id': 'layer-3',
        'color': 'var(--fam-soc)',
        'title': 'مشکل‌ها و آسیب‌های امروز ما',
        'subtitle': f'دومینوی ۲۴ گره، زنجیره‌های علّی، آبان ۹۸ و ۵ پروندهٔ جای خالی در {fa(DISC_COUNT)} رشته',
        'desc': (
            'این لایه موتورِ اولویت‌بندیِ کل دانش‌سراست: همهٔ آسیب‌ها و بحران‌های ایران بر پایهٔ رشته‌های علمی چیده شده‌اند '
            'تا هرجا آسیبی هست که علمِ پایه‌اش در لایهٔ ۱ و ۲ غایب است، دقیقاً اولویتِ ساخت مشخص شود.'
        ),
        'open': False,
        'groups': [
            ('آسیب‌ها در رشته‌های دارای ویکیِ پایه', False, l3_active),
            ('آسیب‌هایی که نیاز به ساخت ویکیِ پایه در لایهٔ ۱ دارند', True, l3_gaps),
            ('۵ پروندهٔ آسیبِ غایب (جای خالیِ محتوایی در نوبت نگارش)', True, L3_MISSING_DOSSIERS),
            (
                'پیوند آسیب‌ها و کتابخانهٔ مشکل‌های ایران',
                False,
                [
                    ('naghshe.html', 'نقشهٔ پیوند آسیب‌ها و ریشه‌یابی', 'تصویر به‌هم‌پیوستهٔ بحران‌ها و ۷ زنجیرهٔ علّی میان رشته‌ها', 'نقشهٔ کلان', False),
                    ('iran/problems.html#ds-story-finale', 'کتابخانه و منابعِ آسیب‌ها و بحران‌ها', 'همهٔ کتاب‌ها، گزارش‌ها، سخنرانی‌ها و پرونده‌های مستندِ مشکل‌های ایران', 'کتابخانهٔ لایهٔ ۳', False),
                ],
            ),
        ],
    },
    {
        'num': '۴',
        'id': 'layer-4',
        'color': 'var(--ok)',
        'title': 'راه‌حل، قانون اساسی و ساختِ فردا',
        'subtitle': 'خط زمان ۹۰ روز اول + کارگاه قانون اساسی + ۱۵ صندلی و ۵ طرح اجراییِ جای خالی',
        'desc': (
            'در این لایه دو کارِ اصلیِ ساخت فردا کنار هم آمده‌اند: نخست «کارگاه نوشتن قانون اساسی ایران به زبان ساده» با داستان‌های واقعی، رأی ۴گانه و کمیتهٔ بررسی علمی عواقب؛ '
            f'و سپس همهٔ نهادهای «ساخت ایران»، «نقشهٔ روزِ بعد» و «صندلی‌های تخصصی» روی همان {fa(DISC_COUNT)} رشتهٔ علمی.'
        ),
        'open': False,
        'groups': [
            (
                'قانون اساسی ایران به زبان ساده (نوشتن، رأی‌گیری و کمیتهٔ علمی)',
                False,
                [
                    ('sakht/constitution.html', 'کارگاه نوشتن قانون اساسی به زبان ساده', '۱۲ علم قانون‌گذاری، ۶ لایه و ۱۲ اصل و تبصره با داستان واقعی، تلهٔ واژه‌های مبهم و شواهد تطبیقی', '۶ لایه + ۱۲ اصل', False),
                    ('sakht/constitution.html#committee', 'کمیتهٔ بررسی علمی و سنجش عواقب قانون', 'پرونده‌هایی که شهروندان برای جمع‌آوری علم و سنجش عواقب اقتصادی/اجتماعی پیش از تصویب ارجاع داده‌اند', 'سنجش عواقب', False),
                    ('sakht/constitution.html#propose', 'پیشنهاد اصل، تبصره یا داستان جدید', 'ثبت اصل پیشنهادی به زبان ساده با داستان زندگی روزمره (بی‌ردیابی روی دستگاه خودت)', 'مشارکت شهروندی', False),
                ],
            ),
            (f'نهادها، متخصصان و نقشهٔ روزِ بعد — {fa(len(l4_active))} رشتهٔ فعال از {fa(DISC_COUNT)} رشته', False, l4_active),
            (f'{fa(len(l4_gaps))} رشتهٔ در نوبت تکمیلِ صندلی و نهاد', True, l4_gaps),
            ('۵ طرح اجراییِ غایب (جای خالیِ محتواییِ لایهٔ راه‌حل)', True, L4_MISSING_BLUEPRINTS),
            (
                'کتابخانه و منابعِ راه‌حل، قانون اساسی و ساخت فردا',
                False,
                [
                    ('sakht/fields.html#ds-story-finale', 'کتابخانه و منابعِ راه‌حل، قانون اساسی و گذار', 'گزارش‌های بانک جهانی، USIP، RAND، قوانین اساسی تطبیقی و سندهای نهادسازی', f'{fa(spine["sakht_sources"])} منبع گذار', False),
                ],
            ),
        ],
    },
    {
        'num': '۵',
        'id': 'layer-5',
        'color': 'var(--fam-hum)',
        'title': 'سیمرغ و بازی مافیای وارونه',
        'subtitle': 'پُل عبور از قفل لایهٔ ۳ به ساخت فردا (لایهٔ ۴) بدون فردمحوری + ۳ جای خالی',
        'desc': (
            'در قلهٔ پنج لایه، دانشِ لایه‌های ۱ تا ۴ به «موتورِ کنش جمعی و تغییر قواعد بازی» تبدیل می‌شود: '
            'تبارشناسی مافیای پیوستهٔ ایران (از صفویه و مشروطه تا آبان ۹۸، جنگ‌ها و ۱۴۰۵)، ۵ آیندهٔ احتمالی، بازی سه‌حالتهٔ شهر و الگوی هسته‌های ۵ نفره.'
        ),
        'open': False,
        'groups': [
            (
                'اطلس مافیا، بازی‌ها، گذار و کتابخانهٔ سیمرغ',
                False,
                [
                    ('simorgh/', 'دروازه و ویکی سیمرغ', 'تصویر کلانِ منطق بازی، داستان مردم و مسیر همگرایی', 'نقطهٔ ورود', False),
                    ('simorgh/par/evolution.html', 'اطلس تحول میز مافیا و جنگ‌ها', '۲۰ ایستگاه تاریخی (از جمله آبان ۹۸)، ۲۸ جنگ ایران و جهان، شبیه‌ساز ۲۰۰ عامل و ۵ میز آینده', '۲۰ ایستگاه + ۲۸ جنگ', False),
                    ('simorgh/sim.html', 'بازی سه‌حالتهٔ شهر', 'تجربهٔ تعاملی مافیای در سایه، میز امروز ۱۴۰۵ و آزمون گذار', 'بازی تعاملی', False),
                    ('simorgh/birds.html', 'سی مرغ و هستهٔ ۵ نفره', 'شناخت نقش‌های مکمل و شکل‌دهیِ هسته‌های افقیِ بدون فردمحوری', 'الگوی سازماندهی', False),
                    ('simorgh/transitions.html', 'گذارها و شرط‌های جلوگیری از بهار دروغین', 'مقایسهٔ مسیرهای گذار و پیوند با صندلی‌های لایهٔ ۴', 'تحلیل گذار', False),
                    ('simorgh/par/roles.html', 'دفترچهٔ ۴۷ نقشِ میز مافیا', 'شمار، قدرت، نقطه‌ضعف و جایگاه هر گروه اجتماعی و حکومتی روی میز امروز', '۴۷ نقش مستند', False),
                    ('core/archive.html', 'کتابخانه و بایگانی منابعِ سیمرغ', 'کتاب‌ها، سخنرانی‌ها، ۱٬۰۱۴ ترنسکریپت و منابع پژوهشی ۱۲ حوزه', 'کتابخانهٔ لایهٔ ۵', False),
                ],
            ),
            (
                '۳ جای خالیِ محتوایی در لایهٔ سیمرغ (در نوبت نگارش)',
                True,
                [
                    ('core/hamyari.html#intake', 'راهنمای امنِ هماهنگیِ صنفی و محله‌ای', 'چطور معلمان، کسبه، پرستاران و همسایه‌ها بدون ساختار متمرکزِ آسیب‌پذیر هم‌صدا شوند', 'جای خالی · راهنمای عمل', True),
                    ('core/hamyari.html#intake', 'شبیه‌ساز ائتلاف‌سازی بدون فردمحوری', 'آزمون تعاملیِ تعارض منافع میان گروه‌های مختلف جامعه و پیدا کردن خط‌های مشترک', 'جای خالی · بازی جدید', True),
                    ('core/hamyari.html#intake', 'چک‌لیست مقابله با تفرقه‌افکنی و عملیات روانی', 'شناخت الگوهای نفوذ، برچسب‌زنی و جنگِ روانیِ طراحی‌شده برای پراکنده کردن اکثریت', 'جای خالی · ایمنی جمعی', True),
                ],
            ),
        ],
    },
]

# بخش مستقل همیاری — بدون پروندهٔ خودشیفتگی! با سرویس جدید «سفرهٔ محله» (Too Good To Go) + ۵ جای خالی
HAMYARI_ACTIVE = [
    ('core/sofreh.html', 'سفرهٔ محله (MVP زنده · الگوی Too Good To Go)', 'همین الان امتحان کن: رزرو بستهٔ غافلگیری با ۶۵٪ تخفیف، ثبت بسته توسط مغازه‌دار، کد تحویل ۴ رقمی و بستهٔ مهربانی', 'MVP زنده · پایلوت', False),
    ('core/literacy.html', 'سواد مالی، هوش مصنوعی و سپر دیجیتال (جدید)', 'رادار تشخیص رویافروشی و ترید، تلهٔ پرونده‌سازی مجازی، آیندهٔ شغلی با AI و چک‌لیست امنیت دیجیتال', 'سپر امروز · جدید', False),
    ('psy/topics/crisis.html', 'کمک فوری در بحران روانی (۱۱۵ و ۱۲۳)', 'راهنمای آرام، گام‌به‌گام و عملی برای لحظه‌های فشار شدید، اضطراب یا خطر', 'کمک فوری', False),
    ('psy/relations.html', 'روابط سالم، مرزها، سوگ و تاب‌آوری (جدید)', '۴ آزمایشگاه زنده برای مرزهای رابطه، پنجرهٔ تحمل، عذاب وجدان بازماندگان و مهار ولع روزمره', 'پروندهٔ تازه', False),
    ('core/hamyari.html#urgent', 'داده‌ها و راهنماهایی که همه باید بدانند', 'سنجش شایعه پیش از بازنشر، آمادگی خانگی در بحران و ۲۳ عدد واقعی ایران', 'سواد بقا', False),
    ('simorgh/birds.html', 'دستِ هم را بگیریم: هسته‌های ۵ نفرهٔ همیاری', 'الگوی حلقه‌های کوچک، افقی و امن برای حمایت عاطفی، مالیِ خرد و هم‌فکری در محله', 'همیاری محلی', False),
    ('core/hamyari.html#intake', 'ثبت بی‌نام مشکلات و نیازهای مردم ایران', 'فرم آفلاین روی دستگاه خودت برای رساندن مشکلات واقعی مردم به اولویت‌های لایهٔ ۱ تا ۳', 'ثبت مشکل مردم', False),
]

HAMYARI_GAPS = [
    ('core/hamyari.html#gaps-sec', 'بانک دارو و تجهیزات پزشکیِ محله', 'اتصال امنِ تجهیزات توانبخشی (ویلچر، عصا، اکسیژن‌ساز) و داروهای کمیاب با نظارت داروساز داوطلب', 'جای خالی · سلامت', True),
    ('core/hamyari.html#gaps-sec', 'کتابخانهٔ اشیا و ابزارِ محله (Library of Things)', 'قرض‌گرفتن ابزار فنی و وسایل کم‌مصرف میان همسایه‌ها به‌جای خرید پرهزینهٔ تکراری', 'جای خالی · صرفه‌جویی', True),
    ('core/hamyari.html#gaps-sec', 'تعاونیِ خریدِ مستقیمِ محله‌ای', 'خرید گروهیِ اقلام پایه مستقیم از تولیدکننده و کشاورز برای کاهش هزینهٔ سبد خانوار', 'جای خالی · معیشت', True),
    ('core/hamyari.html#gaps-sec', 'شبکهٔ همیاریِ اجاره، کارآموزی و مهارت', 'معرفی بی‌واسطهٔ کارآموزی، آموزش مهارت درآمدزا و هم‌خانه‌شدن امن برای جوانان', 'جای خالی · کار و مسکن', True),
]

def render_cards(items):
    return ''.join(
        f'<a class="subcard{" is-gap" if is_gap else ""}" href="{E(u)}" data-nopv>'
        f'<div class="sc-top"><b>{E(t)}</b>'
        + (f'<span class="sc-tag{" gap" if is_gap else ""}">{E(tag)}</span>' if tag else '')
        + f'</div><p>{E(d)}</p></a>'
        for u, t, d, tag, is_gap in items if ex(u)
    )

def render_layer(layer):
    active_cnt = 0
    gap_cnt = 0
    groups_html = []
    for g_title, is_gap_grp, items in layer['groups']:
        valid = [it for it in items if ex(it[0])]
        if not valid:
            continue
        for it in valid:
            if it[4]: gap_cnt += 1
            else: active_cnt += 1
        cards = render_cards(valid)
        gcls = 'lgrp lgrp-gaps' if is_gap_grp else 'lgrp'
        scls = 'subgrid is-gap-grid' if is_gap_grp else ('subgrid is-single' if len(valid) == 1 else 'subgrid')
        groups_html.append(
            f'<div class="{gcls}">'
            + (f'<h4 class="lgrp-h">{E(g_title)}</h4>' if g_title else '')
            + f'<div class="{scls}">{cards}</div></div>'
        )
    open_attr = ' open' if layer.get('open') else ''
    cnt_txt = f'{fa(active_cnt)} فعال · {fa(gap_cnt)} جای خالی' if gap_cnt else f'{fa(active_cnt)} بخش'
    diag = LAYER_DIAGRAMS.get(layer['id'], '')
    return (
        f'<details class="layer" id="{layer["id"]}" style="--lc:{layer["color"]}"{open_attr}>'
        f'<summary class="lhead">'
        f'<span class="lnum" aria-hidden="true">{layer["num"]}</span>'
        f'<div class="linfo">'
        f'<h3 class="ltitle">{E(layer["title"])}</h3>'
        f'<span class="lsub">{E(layer["subtitle"])}</span>'
        f'</div>'
        f'<span class="ltog"><span class="lcnt">{cnt_txt}</span><i class="chev" aria-hidden="true">▾</i></span>'
        f'</summary>'
        f'<div class="lbody"><p class="ldesc">{E(layer["desc"])}</p>{diag}{"".join(groups_html)}</div>'
        f'</details>'
    )

hamyari_active_html = render_cards(HAMYARI_ACTIVE)
hamyari_gaps_html = render_cards(HAMYARI_GAPS)

PAGE = r'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا — شناخت علمی ایران، حل بحران‌ها و ساختن فردا</title>
<meta name="description" content="دانش‌سرا: منظومهٔ به‌هم‌پیوستهٔ پنج لایه از علم ساده و آمار ایران تا دومینوی بحران‌ها، قانون اساسی و سیمرغ — همراه با درگاه همیاری و سفرهٔ محله (Too Good To Go).">
<link rel="stylesheet" href="core/design/tokens.css">
<style>
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink)}
main{padding-bottom:56px}
#rings,details.layer,#hamyari{scroll-margin-top:calc(var(--header-h,64px) + 12px)}

/* Single top bar (search, map & theme toggle) */
header.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--paper) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:10px;min-height:var(--header-h,54px);flex-wrap:wrap;padding-block:6px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--ink);text-decoration:none;font-size:1.05rem;min-height:38px}
.brand svg{width:28px;height:28px;flex:none}
.ds-actions{display:flex;align-items:center;gap:6px;margin-inline-start:auto;flex-wrap:wrap}
.theme-btn{font:inherit;font-size:.8rem;min-height:34px;padding:3px 11px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer}
.theme-btn:hover{border-color:var(--primary);color:var(--primary)}

/* Welcome hero */
.welcome{padding:var(--s5,24px) 0 var(--s2,8px);max-width:56em}
.welcome h1{font-size:clamp(1.55rem,4vw,2.2rem);margin:0 0 8px;line-height:1.32}
.welcome p{margin:0;font-size:.97rem;line-height:1.9;color:var(--ink-2)}

/* Macro Interactive Storytelling Ecosystem Map (replaces plain 1-2-3 list!) */
.eco-stage{margin:14px 0 22px;padding:16px 18px;border-radius:18px;border:1px solid var(--line);background:linear-gradient(180deg,color-mix(in srgb,var(--primary) 5%,var(--surface)),var(--surface));display:grid;gap:12px}
.eco-head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:8px}
.eco-head h2{margin:0;font-size:1.08rem;color:var(--ink)}
.eco-head span{font-size:.78rem;color:var(--ink-3)}
.eco-canvas{width:100%;height:auto;display:block;border-radius:14px;background:var(--paper);border:1px solid var(--line)}
.eco-node{cursor:pointer;transition:transform .16s}
.eco-node rect{transition:stroke-width .15s,fill .15s}
.eco-node.on rect{stroke-width:3.2!important;filter:drop-shadow(0 4px 10px rgba(0,0,0,.12))}
.eco-edge{transition:opacity .18s,stroke-width .18s}
.eco-canvas.has-sel .eco-edge{opacity:.22}
.eco-canvas.has-sel .eco-edge.lit{opacity:1;stroke-width:3.2}
.eco-detail{padding:12px 15px;border-radius:13px;border:1px solid var(--line-strong);border-inline-start:4px solid var(--ec,var(--primary));background:var(--paper);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}
.eco-detail .ed-txt{display:grid;gap:3px;min-width:0;flex:1 1 320px}
.eco-detail b{font-size:.94rem;color:var(--ink)}
.eco-detail p{margin:0;font-size:.82rem;line-height:1.8;color:var(--ink-2)}
.eco-detail .ed-go{font:inherit;font-size:.82rem;font-weight:700;min-height:36px;padding:6px 15px;border-radius:999px;border:0;background:var(--ec,var(--primary));color:#fff;cursor:pointer;white-space:nowrap}
.eco-detail .ed-go:hover{opacity:.92}

/* Layer controls */
.page-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding:6px 0 10px}
.page-top .pt-h{font-size:clamp(1.25rem,3vw,1.62rem);margin:0;line-height:1.3}
.layer-ctrls{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.layer-ctrls button{font:inherit;font-size:.8rem;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer;transition:.15s}
.layer-ctrls button:hover:not(:disabled){border-color:var(--primary);color:var(--primary)}
.layer-ctrls button:disabled{opacity:.45;cursor:default}
.layer-ctrls button[aria-pressed=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}

/* Per-layer bespoke SVG story diagram */
.lmap{padding:12px 14px;border-radius:14px;border:1px solid var(--line);background:var(--surface);display:grid;gap:8px}
.lmap-cap{font-size:.8rem;line-height:1.75;color:var(--ink-2)}
.lmap-cap b{color:var(--ink)}
.lmap svg{width:100%;height:auto;display:block;border-radius:10px;background:var(--paper)}
.lmap svg a{text-decoration:none}
.lmap svg a:hover rect{stroke-width:2.8}

/* 5 Expandable Layers */
.layers-list{display:grid;gap:12px}
body.hide-gaps .lgrp-gaps,body.hide-gaps .subcard.is-gap{display:none}
details.layer{border:1px solid var(--line);border-inline-start:5px solid var(--lc);border-radius:16px;background:var(--surface);transition:border-color .18s,box-shadow .18s}
details.layer[open]{border-color:color-mix(in srgb,var(--lc) 45%,var(--line));border-inline-start-color:var(--lc);box-shadow:0 8px 26px rgba(0,0,0,.05)}
summary.lhead{list-style:none;cursor:pointer;display:grid;grid-template-columns:38px minmax(0,1fr) auto;gap:12px;align-items:center;padding:14px 18px;user-select:none;border-radius:14px}
summary.lhead::-webkit-details-marker{display:none}
summary.lhead:hover{background:color-mix(in srgb,var(--lc) 5%,var(--surface))}
summary.lhead:focus-visible{outline:2px solid var(--lc);outline-offset:-3px}
.lnum{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;background:var(--lc);color:var(--paper);font-weight:800;font-size:1.1rem;flex:none}
.linfo{min-width:0;display:grid;gap:2px}
.ltitle{margin:0;font-size:clamp(1.08rem,2.3vw,1.3rem);line-height:1.35;color:var(--ink)}
.lsub{font-size:.82rem;font-weight:600;color:var(--lc);line-height:1.55}
.ltog{display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:999px;border:1px solid color-mix(in srgb,var(--lc) 38%,var(--line));background:color-mix(in srgb,var(--lc) 8%,var(--paper));color:var(--lc);font-size:.76rem;font-weight:700;white-space:nowrap}
.ltog .chev{font-style:normal;font-size:.88rem;transition:transform .2s;display:inline-block}
details.layer[open] .ltog .chev{transform:rotate(180deg)}

.lbody{padding:12px 18px 18px;border-top:1px solid var(--line);border-radius:0 0 15px 15px;background:color-mix(in srgb,var(--lc) 3%,var(--paper));display:grid;gap:14px}
.ldesc{margin:0;font-size:.88rem;line-height:1.85;color:var(--ink-2);max-width:78ch}
.lgrp{display:grid;gap:8px}
.lgrp-h{margin:0;font-size:.79rem;font-weight:700;color:var(--ink-3);letter-spacing:.01em}
.subgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:10px}
.subgrid.is-single{grid-template-columns:minmax(0,540px)}
.subgrid.is-gap-grid{grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:8px}

.subcard{display:grid;gap:5px;align-content:start;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--surface);text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s,box-shadow .15s}
.subcard.is-gap{padding:10px 12px;gap:4px;border-style:dashed;border-color:color-mix(in srgb,var(--warn) 40%,var(--line));background:color-mix(in srgb,var(--warn) 4%,var(--surface))}
.subcard:hover{border-color:var(--lc);transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.06);text-decoration:none}
.subcard:focus-visible{outline:2px solid var(--lc);outline-offset:2px;border-color:var(--lc);text-decoration:none}
.subcard:hover *,.subcard:focus-visible *{text-decoration:none}
.subcard:hover .sc-top b{color:var(--lc)}
.sc-top{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 8px}
.sc-top b{font-size:.93rem;line-height:1.45;color:var(--ink)}
.sc-top b::after{content:"\00a0←";color:var(--lc);font-weight:700;opacity:.75}
.sc-tag{font-size:.7rem;font-weight:600;padding:1px 8px;border-radius:999px;background:color-mix(in srgb,var(--lc) 11%,var(--paper));color:var(--lc);white-space:nowrap;flex:none}
.sc-tag.gap{background:color-mix(in srgb,var(--warn) 14%,var(--surface));color:var(--warn);border:1px solid color-mix(in srgb,var(--warn) 34%,transparent)}
.subcard p{margin:0;font-size:.81rem;line-height:1.75;color:var(--ink-2)}
.subcard.is-gap p{font-size:.77rem;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}

/* Standalone People's Help & Mutual Aid Section */
.hamyari-sec{--lc:var(--ok);margin-top:var(--s8);padding:18px 20px;border-radius:16px;border:1.5px solid color-mix(in srgb,var(--ok) 42%,var(--line));background:color-mix(in srgb,var(--ok) 6%,var(--surface));display:grid;gap:14px}
.hamyari-head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.hamyari-head h2{margin:0;font-size:clamp(1.15rem,2.4vw,1.38rem);color:var(--ink)}
.hamyari-head a{display:inline-flex;align-items:center;min-height:38px;padding:4px 12px;border-radius:999px;font-size:.84rem;font-weight:700;color:var(--ok);text-decoration:none;border:1px solid color-mix(in srgb,var(--ok) 35%,transparent)}
.hamyari-head a:hover{background:color-mix(in srgb,var(--ok) 10%,var(--surface));text-decoration:none}
.hamyari-lead{margin:0;font-size:.89rem;line-height:1.85;color:var(--ink-2);max-width:74ch}
@media (min-width:860px){
  .hamyari-grid{grid-template-columns:repeat(6,minmax(0,1fr))}
  .hamyari-grid .subcard:nth-child(-n+3){grid-column:span 2}
  .hamyari-grid .subcard:nth-child(n+4){grid-column:span 3}
}

/* Bottom trust promises */
.bottom-meta{margin-top:var(--s8);padding-top:var(--s5);border-top:1px solid var(--line);display:grid;gap:14px}
.promise{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}
.promise li{padding:13px 15px;border-radius:12px;background:var(--surface);border:1px solid var(--line);font-size:.84rem;line-height:1.8;color:var(--ink-2)}
.promise b{display:block;color:var(--ink);margin-bottom:2px;font-size:.9rem}

@media (max-width:720px){
  .welcome{padding:14px 0 4px}
  .welcome h1{font-size:1.35rem;margin-bottom:5px}
  .welcome p{font-size:.88rem;line-height:1.75}
  .eco-stage{padding:12px;margin:10px 0 16px}
  .page-top{padding:8px 0 6px;gap:6px}
  .page-top .pt-h{font-size:1.18rem}
  .ds-sb,.ds-mapb,.theme-btn,.layer-ctrls button{min-height:36px;padding:4px 10px;font-size:.77rem;display:inline-flex;align-items:center}
  .ds-sb kbd{display:none}
  summary.lhead{grid-template-columns:30px minmax(0,1fr) auto;padding:10px 12px;gap:8px;align-items:center}
  .lnum{width:30px;height:30px;font-size:.95rem;border-radius:9px}
  .ltitle{font-size:.98rem}
  .lsub{font-size:.73rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ltog{padding:3px 8px;font-size:.69rem;gap:4px}
  .lbody{padding:10px 12px 12px;gap:10px}
  .ldesc{font-size:.82rem;line-height:1.7}
  .hamyari-sec{padding:14px}
  .promise{grid-template-columns:1fr}
}
</style>
</head>
<body>
<header class="top"><div class="wrap">
 <a class="brand" href="./">
  <svg viewBox="0 0 28 28" fill="none" aria-hidden="true">
   <rect x="3" y="21" width="22" height="3" rx="1.5" fill="#0A6B60"/>
   <rect x="4.5" y="16.5" width="19" height="3" rx="1.5" fill="#A8481A"/>
   <rect x="6" y="12" width="16" height="3" rx="1.5" fill="#2A6F7A"/>
   <rect x="7.5" y="7.5" width="13" height="3" rx="1.5" fill="#2F6B4F"/>
   <path d="M14 2L19.5 6H8.5L14 2Z" fill="#C59B27"/>
  </svg>
  <span>دانش‌سرا</span>
 </a>
 <div class="ds-actions" id="ds-home-actions">
  <button type="button" class="theme-btn" id="btnTheme" aria-label="تغییر حالت روشن یا تاریک" title="تغییر تم روشن/تاریک">◐ تم</button>
 </div>
</div></header>

<main class="wrap">
 <section class="welcome" aria-labelledby="w-h">
  <h1 id="w-h">شناخت علمی ایران، حل بحران‌ها و ساختن فردا</h1>
  <p>بخش‌های دانش‌سرا یک فهرستِ سادهٔ ۱ و ۲ و ۳ نیستند؛ یک <b>چرخهٔ زنده</b> هستند که همدیگر را تغذیه می‌کنند: گره‌های واقعیِ مردم اولویتِ علم را تعیین می‌کنند، علم و عدد تصویر ایران را روشن می‌کنند، و از دلش قانون اساسی، همیاری امروز (از جمله «سفرهٔ محله») و کنش جمعیِ سیمرغ بیرون می‌آید.</p>
 </section>

 <section class="eco-stage" id="story-constellation" aria-label="نقشهٔ زندهٔ پیوند بخش‌های دانش‌سرا">
  <div class="eco-head">
   <h2>نقشهٔ زندهٔ داستانِ دانش‌سرا (روی هر بخش بزن تا پیوندها و جاهای خالی‌اش را ببینی)</h2>
   <span>پُررنگ = مسیر اصلی · خط‌چین = حلقهٔ بازخورد و اولویت‌دهی</span>
  </div>
  <svg class="eco-canvas" id="ecoSvg" viewBox="0 0 920 332" role="img" aria-label="منظومهٔ پیوند ۵ لایهٔ دانش‌سرا و بخش همیاری امروز">
   <defs>
    <marker id="arM" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="var(--ink-3,#6b655b)"/></marker>
    <marker id="arW" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#B45309"/></marker>
    <marker id="arG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#2F6B4F"/></marker>
   </defs>
   <!-- پیوندهای روایی بین بخش‌ها -->
   <path class="eco-edge" data-from="layer-1" data-to="layer-2" d="M726,108 C672,108 652,108 612,108" fill="none" stroke="#0A6B60" stroke-width="2.4" marker-end="url(#arM)"/>
   <path class="eco-edge" data-from="layer-2" data-to="layer-3" d="M446,108 C412,108 396,108 362,108" fill="none" stroke="#A8481A" stroke-width="2.4" marker-end="url(#arM)"/>
   <path class="eco-edge" data-from="layer-3" data-to="layer-1" d="M292,68 C425,22 645,22 785,68" fill="none" stroke="#B45309" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arW)"/>
   <rect x="335" y="10" width="405" height="22" rx="11" fill="var(--paper,#f7f4ef)"/>
   <text x="537" y="25" text-anchor="middle" font-size="10.2" font-weight="700" fill="#B45309">حلقهٔ بازخورد: دردهای امروز تعیین می‌کنند کدام ۸ علمِ غایب اولویت دارند ⤴</text>
   <path class="eco-edge" data-from="layer-3" data-to="layer-4" d="M222,144 C195,172 205,196 250,201" fill="none" stroke="#2A6F7A" stroke-width="2.4" marker-end="url(#arM)"/>
   <path class="eco-edge" data-from="layer-4" data-to="layer-5" d="M250,208 C195,208 175,166 155,144" fill="none" stroke="#2F6B4F" stroke-width="2.4" marker-end="url(#arM)"/>
   <path class="eco-edge" data-from="layer-3" data-to="layer-5" d="M196,108 L176,108" fill="none" stroke="#5B4B8A" stroke-width="2.2" marker-end="url(#arM)"/>
   <path class="eco-edge" data-from="hamyari" data-to="layer-3" d="M495,264 C405,248 325,201 288,148" fill="none" stroke="#2F6B4F" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#arG)"/>
   <path class="eco-edge" data-from="layer-1" data-to="hamyari" d="M788,148 C780,226 735,262 675,270" fill="none" stroke="#0A6B60" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arG)"/>

   <!-- گره‌های منظومه -->
   <g class="eco-node on" data-target="layer-1" tabindex="0" role="button" aria-label="لایه ۱: علم به زبان ساده">
    <rect x="726" y="70" width="174" height="76" rx="14" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2.2"/>
    <text x="813" y="97" text-anchor="middle" font-size="13" font-weight="800" fill="#0A6B60">ریشه‌های علم</text>
    <text x="813" y="117" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">۷ ویکی فعال + ۸ جای خالی</text>
    <text x="813" y="134" text-anchor="middle" font-size="9.6" fill="var(--ink-3,#6b655b)">کتابخانه ۱٬۹۱۹ اثر</text>
   </g>
   <g class="eco-node" data-target="layer-2" tabindex="0" role="button" aria-label="لایه ۲: علم درباره ایران">
    <rect x="446" y="70" width="166" height="76" rx="14" fill="var(--surface,#fff)" stroke="#A8481A" stroke-width="2"/>
    <text x="529" y="97" text-anchor="middle" font-size="13" font-weight="800" fill="#A8481A">آینهٔ واقعیت ایران</text>
    <text x="529" y="117" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">عددهای A–D + حدس بزن</text>
    <text x="529" y="134" text-anchor="middle" font-size="9.6" fill="var(--ink-3,#6b655b)">روشن در برابر تاریک</text>
   </g>
   <g class="eco-node" data-target="layer-3" tabindex="0" role="button" aria-label="لایه ۳: مشکل‌ها و آسیب‌های امروز">
    <rect x="196" y="70" width="166" height="76" rx="14" fill="var(--surface,#fff)" stroke="#2A6F7A" stroke-width="2"/>
    <text x="279" y="97" text-anchor="middle" font-size="13" font-weight="800" fill="#2A6F7A">دومینوی گره‌ها</text>
    <text x="279" y="117" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">۲۴ بحران + آبان ۹۸ و جنگ‌ها</text>
    <text x="279" y="134" text-anchor="middle" font-size="9.6" fill="var(--ink-3,#6b655b)">+ ۵ پروندهٔ جای خالی</text>
   </g>
   <g class="eco-node" data-target="layer-4" tabindex="0" role="button" aria-label="لایه ۴: قانون اساسی و ساخت فردا">
    <rect x="252" y="176" width="210" height="72" rx="14" fill="var(--surface,#fff)" stroke="#2F6B4F" stroke-width="2"/>
    <text x="357" y="202" text-anchor="middle" font-size="13" font-weight="800" fill="#2F6B4F">پُلِ فردا و قانون اساسی</text>
    <text x="357" y="221" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">۹۰ روز اول + ۱۲ اصل + ۱۵ صندلی</text>
    <text x="357" y="238" text-anchor="middle" font-size="9.6" fill="var(--ink-3,#6b655b)">+ ۵ طرح اجراییِ جای خالی</text>
   </g>
   <g class="eco-node" data-target="layer-5" tabindex="0" role="button" aria-label="لایه ۵: سیمرغ و کنش جمعی">
    <rect x="18" y="70" width="158" height="76" rx="14" fill="var(--surface,#fff)" stroke="#5B4B8A" stroke-width="2"/>
    <text x="97" y="97" text-anchor="middle" font-size="13" font-weight="800" fill="#5B4B8A">پروازِ سیمرغ</text>
    <text x="97" y="117" text-anchor="middle" font-size="10.2" fill="var(--ink-2,#5c574f)">میز مافیا · بازی · هستهٔ ۵ نفره</text>
    <text x="97" y="134" text-anchor="middle" font-size="9.6" fill="var(--ink-3,#6b655b)">+ ۳ راهنمای جای خالی</text>
   </g>
   <g class="eco-node" data-target="hamyari" tabindex="0" role="button" aria-label="همیاری امروز و سفره محله">
    <rect x="470" y="258" width="430" height="60" rx="14" fill="color-mix(in srgb,#2F6B4F 9%,var(--surface,#fff))" stroke="#2F6B4F" stroke-width="2.2"/>
    <text x="685" y="283" text-anchor="middle" font-size="12.8" font-weight="800" fill="#2F6B4F">همیاریِ همین امروز · سفرهٔ محله (Too Good To Go) + بحران</text>
    <text x="685" y="303" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">کمک به زندگی امروز + ۵ سرویسِ محله‌ای جای خالی (ارسال دردها به لایهٔ ۳ ⤴)</text>
   </g>
  </svg>
  <div class="eco-detail" id="ecoDetail" style="--ec:#0A6B60">
   <div class="ed-txt">
    <b id="edTitle">ریشه‌های علم (لایهٔ ۱) — نقطهٔ شروع فهمِ بی‌تعصب</b>
    <p id="edDesc">ورودی از بازخوردِ «گره‌های امروز» می‌گیرد تا ۸ علمِ غایب (حقوق، اقتصاد، آب، فناوری…) را بسازد و شواهد معتبر را به «آینهٔ ایران» و «همیاری امروز» می‌رساند.</p>
   </div>
   <button type="button" class="ed-go" id="edGo" data-go="layer-1">باز کردن این بخش ←</button>
  </div>
 </section>

 <div class="page-top" id="rings">
  <h2 class="pt-h">پنج لایهٔ به‌هم‌پیوستهٔ دانش‌سرا</h2>
  <div class="layer-ctrls">
   <button type="button" id="btnToggleGaps" aria-pressed="false">پنهان کردن جاهای خالی</button>
   <button type="button" id="btnExpandAll">باز کردن همه</button>
   <button type="button" id="btnCollapseAll">بستن همه</button>
  </div>
 </div>

 <div class="layers-list" id="layersList">
__LAYERS__
 </div>

 <section class="hamyari-sec" id="hamyari" aria-label="همیاری و کمک عملی به مردم">
  <div class="hamyari-head">
   <h2>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم</h2>
   <a href="core/hamyari.html">ورود به درگاه کامل همیاری ←</a>
  </div>
  <p class="hamyari-lead">بخشِ جداگانه برای سرویس‌های عملیِ زندگیِ همین امروزِ مردم ایران: از راه‌اندازی <b>«سفرهٔ محله» (هم‌الگوی Too Good To Go برای نجات غذای مازاد)</b> تا کمک فوری در بحران (۱۱۵/۱۲۳)، دانستنی‌های بقا، همیاری محلی و ۵ سرویسِ بعدی که جایشان خالی است.</p>
  <div class="lmap" aria-label="منظومه همیاری امروز">
   <div class="lmap-cap"><b>نقشهٔ همیاریِ محله:</b> مرکزِ همهٔ این سرویس‌ها زندگی امروزِ مردم است — سمت چپ فعال و سمت راست ۵ سرویسِ جای خالی برای راه‌اندازیِ مشترک.</div>
   <svg viewBox="0 0 820 170" role="img" aria-label="نقشه سرویس‌های فعال و جای خالی همیاری امروز">
    <path d="M410,85 L580,45" fill="none" stroke="#2F6B4F" stroke-width="2.2"/>
    <path d="M410,85 L580,125" fill="none" stroke="#0A6B60" stroke-width="2"/>
    <path d="M410,85 L240,45" fill="none" stroke="#B45309" stroke-width="1.8" stroke-dasharray="5 4"/>
    <path d="M410,85 L240,125" fill="none" stroke="#B45309" stroke-width="1.8" stroke-dasharray="5 4"/>
    <circle cx="410" cy="85" r="48" fill="#2F6B4F"/>
    <text x="410" y="81" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">همیاری امروز</text>
    <text x="410" y="99" text-anchor="middle" font-size="9.5" fill="#e9f5ee">دستِ هم را بگیریم</text>
    <a href="core/sofreh.html"><rect x="576" y="14" width="224" height="62" rx="12" fill="var(--surface,#fff)" stroke="#2F6B4F" stroke-width="2.2"/><text x="688" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#2F6B4F">سفرهٔ محله (Too Good To Go)</text><text x="688" y="59" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">بستهٔ غافلگیری ۶۵٪ ارزان‌تر + پایلوت</text></a>
    <a href="psy/topics/crisis.html"><rect x="576" y="94" width="224" height="62" rx="12" fill="var(--surface,#fff)" stroke="#0A6B60" stroke-width="2"/><text x="688" y="120" text-anchor="middle" font-size="12" font-weight="800" fill="#0A6B60">بحران (۱۱۵/۱۲۳) + بقا + هستهٔ ۵ نفره</text><text x="688" y="139" text-anchor="middle" font-size="9.8" fill="var(--ink-2,#5c574f)">سنجش شایعه و ثبت بی‌نام مشکلات</text></a>
    <a href="core/hamyari.html#gaps-sec"><rect x="20" y="14" width="224" height="62" rx="12" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="132" y="40" text-anchor="middle" font-size="11.5" font-weight="800" fill="#B45309">جای خالی: دارو، اشیا و تعاونی</text><text x="132" y="59" text-anchor="middle" font-size="9.6" fill="var(--ink-2,#5c574f)">بانک دارو · کتابخانهٔ اشیا · خرید مستقیم</text></a>
    <a href="core/hamyari.html#gaps-sec"><rect x="20" y="94" width="224" height="62" rx="12" fill="var(--surface,#fff)" stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"/><text x="132" y="120" text-anchor="middle" font-size="11.5" font-weight="800" fill="#B45309">جای خالی: ایمنی دیجیتال و مسکن</text><text x="132" y="139" text-anchor="middle" font-size="9.6" fill="var(--ink-2,#5c574f)">حقوق در بحران · همیاری اجاره و مهارت</text></a>
   </svg>
  </div>
  <div class="subgrid hamyari-grid">
__HAMYARI_ACTIVE__
  </div>
  <div class="lgrp lgrp-gaps">
   <h4 class="lgrp-h">۵ سرویسِ جای خالی در همیاریِ امروز (در نوبت طراحی و راه‌اندازی با مشارکت مردم)</h4>
   <div class="subgrid is-gap-grid">
__HAMYARI_GAPS__
   </div>
  </div>
 </section>

 <section class="bottom-meta" aria-label="اصول دانش‌سرا">
  <ul class="promise">
   <li><b>کاملاً بی‌نام و امن</b>نه حساب کاربری، نه ایمیل، نه ردیاب؛ همه‌چیز روی دستگاه خودت کار می‌کند.</li>
   <li><b>هر حرف با منبع و اعتبار</b>کنار هر ادعا منبع و درجهٔ اطمینانش هست تا مجبور نباشی حرف کسی را چشم‌بسته باور کنی.</li>
   <li><b>روراست با نادانسته‌ها</b>هرجا داده نداریم، علمِ پایه‌اش خالی است یا سرویسی هنوز ساخته نشده، عنوانش را صریح گذاشته‌ایم تا با هم کاملش کنیم.</li>
  </ul>
 </section>
</main>

<script src="core/nav.js" defer></script>
<script>
(() => {
  const root = document.documentElement;
  const savedTheme = (() => { try { return localStorage.getItem("ds-theme"); } catch(_) { return null; } })();
  if (savedTheme === "dark" || savedTheme === "light") root.setAttribute("data-theme", savedTheme);
  const bTheme = document.getElementById("btnTheme");
  if (bTheme) bTheme.addEventListener("click", () => {
    const isDark = root.getAttribute("data-theme") === "dark" || (!root.getAttribute("data-theme") && matchMedia("(prefers-color-scheme:dark)").matches);
    const next = isDark ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("ds-theme", next); } catch(_) {}
  });

  /* منظومهٔ زندهٔ کل پروژه */
  const ECO = {
    "layer-1": ["#0A6B60", "ریشه‌های علم (لایهٔ ۱) — ۷ ویکی فعال + ۸ علمِ غایب", "ورودی از بازخوردِ «گره‌های امروز» می‌گیرد تا ۸ علمِ غایب (حقوق، اقتصاد، آب، فناوری…) را بسازد و شواهد معتبر را به «آینهٔ ایران» و «همیاری امروز» می‌رساند."],
    "layer-2": ["#A8481A", "آینهٔ واقعیت ایران (لایهٔ ۲) — داده‌های روشن در برابر تاریک", "علمِ پایه را روی واقعیت ایران می‌آورد؛ با «اول حدس بزن» و آمارهای A–D نشان می‌دهد کجا عدد داریم و در کدام رشته‌ها هنوز کور و خالی هستیم."],
    "layer-3": ["#2A6F7A", "دومینوی گره‌های امروز (لایهٔ ۳) — موتورِ اولویت‌بندی کل پروژه", "همهٔ بحران‌ها را به‌شکل زنجیرهٔ علّی وصل می‌کند، ۵ پروندهٔ آسیبِ غایب را مشخص می‌کند و هم به لایهٔ ۱ اولویت می‌دهد و هم به لایهٔ ۴ دستور کار می‌فرستد."],
    "layer-4": ["#2F6B4F", "پُلِ فردا و قانون اساسی (لایهٔ ۴) — عبورِ امن بدون فروپاشی", "پاسخِ عملیِ گره‌های لایهٔ ۳ است: خط زمان ۹۰ روز اول، کارگاه قانون اساسی به زبان ساده، ۱۵ صندلی تخصصی و ۵ طرح اجراییِ جای خالی."],
    "layer-5": ["#5B4B8A", "پروازِ سیمرغ (لایهٔ ۵) — شکستنِ تلهٔ سکوت و مافیا", "شناختِ تاریخی میز مافیا و ۲۸ جنگ را به بازی سه‌حالته، تحلیل گذار و هسته‌های افقی ۵ نفره تبدیل می‌کند (+ ۳ راهنمای عملی در جای خالی)."],
    "hamyari": ["#2F6B4F", "همیاریِ همین امروز — سفرهٔ محله (Too Good To Go) و کمک فوری", "مستقیم برای زندگیِ امروز مردم است: نجات غذای مازاد با ۶۵٪ تخفیف، کمک فوری ۱۱۵/۱۲۳، ۵ سرویسِ محله‌ایِ جای خالی و ارسال دردهای واقعی به لایهٔ ۳."]
  };
  const svg = document.getElementById("ecoSvg");
  const det = document.getElementById("ecoDetail");
  const edT = document.getElementById("edTitle"), edD = document.getElementById("edDesc"), edGo = document.getElementById("edGo");
  function selectEco(id) {
    const info = ECO[id]; if (!info || !svg) return;
    svg.classList.add("has-sel");
    svg.querySelectorAll(".eco-node").forEach(n => n.classList.toggle("on", n.dataset.target === id));
    svg.querySelectorAll(".eco-edge").forEach(e => e.classList.toggle("lit", e.dataset.from === id || e.dataset.to === id));
    det.style.setProperty("--ec", info[0]);
    edT.textContent = info[1];
    edD.textContent = info[2];
    edGo.dataset.go = id;
  }
  function jumpTo(id) {
    const el = document.getElementById(id);
    if (!el) return;
    if (el.tagName === "DETAILS") { el.open = true; syncBtns(); }
    el.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  if (svg) {
    svg.addEventListener("click", e => {
      const n = e.target.closest(".eco-node");
      if (!n) return;
      const id = n.dataset.target;
      if (edGo.dataset.go === id && svg.classList.contains("has-sel")) jumpTo(id);
      else selectEco(id);
    });
    svg.addEventListener("keydown", e => {
      if (e.key !== "Enter" && e.key !== " ") return;
      const n = e.target.closest(".eco-node");
      if (!n) return;
      e.preventDefault(); selectEco(n.dataset.target);
    });
  }
  if (edGo) edGo.addEventListener("click", () => jumpTo(edGo.dataset.go));
  selectEco("layer-1");

  const all = () => [...document.querySelectorAll("details.layer")];
  const bOpen = document.getElementById("btnExpandAll");
  const bClose = document.getElementById("btnCollapseAll");
  const bGaps = document.getElementById("btnToggleGaps");

  const syncBtns = () => {
    const ds = all();
    if (bOpen) bOpen.disabled = ds.every(d => d.open);
    if (bClose) bClose.disabled = ds.every(d => !d.open);
  };
  all().forEach(d => d.addEventListener("toggle", syncBtns));
  if (bOpen) bOpen.addEventListener("click", () => { all().forEach(d => { d.open = true; }); syncBtns(); });
  if (bClose) bClose.addEventListener("click", () => { all().forEach(d => { d.open = false; }); syncBtns(); });
  if (bGaps) bGaps.addEventListener("click", () => {
    const hide = document.body.classList.toggle("hide-gaps");
    bGaps.setAttribute("aria-pressed", String(hide));
    bGaps.textContent = hide ? "نمایش جاهای خالی" : "پنهان کردن جاهای خالی";
  });

  const openHash = () => {
    const h = location.hash.slice(1);
    if (!h) return;
    const el = document.getElementById(h);
    if (el && el.tagName === "DETAILS") { el.open = true; syncBtns(); el.scrollIntoView({behavior: "smooth", block: "start"}); }
  };
  addEventListener("hashchange", openHash);
  openHash();
  syncBtns();
})();
</script>
</body>
</html>
'''

out = (PAGE.replace('__LAYERS__', '\n'.join(render_layer(l) for l in LAYERS))
           .replace('__HAMYARI_ACTIVE__', hamyari_active_html)
           .replace('__HAMYARI_GAPS__', hamyari_gaps_html))
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html rebuilt:', len(out) // 1024, 'KB; macro constellation + 6 creative SVG diagrams + full gap audit + Sofreh Mahalleh')
