# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html): پنج لایهٔ هم‌تراز بر پایهٔ ستون فقرات ۱۳ رشتهٔ علمی + بخش مستقل همیاری.
python build/home.py"""
import os, json, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
spine = json.load(open(f'{R}/data/spine-counts.json', encoding='utf-8'))

# عددهای ویکی روان از همان جایی خوانده می‌شوند که صفحهٔ خود ویکی نشان می‌دهد (مسیر مطلق، بی‌وابستگی به CWD).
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
    clean = p.split('#')[0]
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

# ستون فقرات ۱۳ رشتهٔ علمیِ مشترک میان لایه‌های ۱ تا ۴ (۷ فعال + ۶ جای خالی در اولویت)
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
                'هفت ویکیِ علم (فعال)',
                False,
                [
                    ('psy/', 'روان‌شناسی و اقتصاد رفتاری', f'ذهن، هیجان، عادت، تروما، روان‌شناسی سیاسی و روابط انسانی (با {fa(PSY_TOOLS)} ابزار تعاملی)', f'{fa(PSY_CONCEPTS)} مفهوم + {fa(PSY_PAGES)} صفحه', False),
                    ('soc/', 'جامعه، سیاست و نظریهٔ بازی', 'اعتماد اجتماعی، نظام‌های انتخاباتی، کنش جمعی، نهادها و طراحی مکانیزم', f'{fa(cnt.get("soc", 0))} مدخل', False),
                    ('phil/', 'فلسفه و اخلاق سیاسی', 'حقیقت، آزادی، کرامت انسانی، عدالت، بی‌طرفی دولت و نقد ایدئولوژی', f'{fa(cnt.get("phil", 0))} مدخل', False),
                    ('tarikh/', 'تاریخ و ایران‌شناسی حقوقی', 'از ایران باستان و مشروطهٔ ۱۲۸۵ تا آبان ۱۳۹۸، جنگ‌ها و تبارشناسی قدرت', f'{fa(cnt.get("tarikh", 0))} مدخل', False),
                    ('tabar/', 'تبار و ژنتیک', 'وراثت، تکامل انسان، کوچ‌های تاریخی و نسبت زیست و فرهنگ', f'{fa(cnt.get("tabar", 0))} مدخل', False),
                    ('zaban/', 'زبان، نشانه و نگارش سادهٔ قانون', 'نشانه‌شناسی، قدرت واژه، زبان‌شناسی حقوقی و حذف واژه‌های مبهم', 'ویکی و یادداشت', False),
                    ('soc/entries.html#myth-patterns', 'اسطوره‌ها و الگوهای کهن', 'اسطوره‌ها چطور ذهن جمعی، ترس‌ها و روایت قدرت را شکل می‌دهند', f'{fa(myth_cnt)} مدخل در ویکی‌ها', False),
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
                f'{fa(DISC_COUNT - 7)} جای خالیِ علمی (ببین چرا در اولویت‌اند ← لایهٔ ۳)',
                True,
                [
                    ('iran/problems.html#d-law', 'حقوق اساسی، قضا و قانون‌گذاری تطبیقی', 'تفکیک قوا، دادگاه قانون اساسی، حقوق بنیادین و تجربهٔ ۲۰۰+ قانون اساسی جهان', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-econ', 'اقتصاد سیاسی، مالیه و معیشت', 'استقلال بانک مرکزی، شفافیت بودجه، صندوق ثروت ملی، تورم و منع رانت', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-env', 'محیط‌زیست، آب و عدالت بین‌نسلی', 'حق آب، فرونشست، آلودگی هوا، ناترازی انرژی و حق نسل‌های آینده', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-intl', 'روابط بین‌الملل، دفاع و امنیت مدنی', 'سیاست خارجی، رفع تحریم، پیشگیری از جنگ و کنترل مدنی بر نیروهای مسلح', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-tech', 'فناوری، حریم خصوصی و حقوق دیجیتال', 'ممنوعیت قطع اینترنت و شنود بی‌حکم، شفافیت داده‌های دولتی و امنیت دیجیتال', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-policy', 'سیاست‌گذاری و سنجش پیشینی عواقب قانون', 'ارزیابی علمی عواقب اقتصادی، اجتماعی و روانیِ هر قانون پیش از تصویب', 'جای خالی · کمیتهٔ علمی', True),
                    ('iran/problems.html#d-health', 'سلامت و درمان', 'نظام درمان، دارو، بیمارستان و بهداشت عمومی', 'جای خالی · اولویت', True),
                    ('iran/problems.html#d-edu', 'آموزش، دانشگاه و پژوهش', 'مدارس، استقلال دانشگاه، سواد علمی و بازگشت نخبگان', 'جای خالی · اولویت', True),
                ],
            ),
        ],
    },
    {
        'num': '۲',
        'id': 'layer-2',
        'color': 'var(--fam-bio)',
        'title': 'علم دربارهٔ ایران',
        'subtitle': f'آمارها، پژوهش‌ها و کتابخانهٔ ایران به تفکیک {fa(DISC_COUNT)} رشتهٔ علمی',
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
                    ('iran/index.html#d-links', 'ارتباط علم‌ها در ایران و ابزارهای سنجش', 'پیوند آمارهای روان، اقتصاد، جامعه و تاریخ ایران + «اول حدس بزن» و راستی‌آزمایی', 'پیوند + ابزارها', False),
                    ('iran/index.html#d-library', 'کتابخانه و منابعِ ایران', 'همهٔ کتاب‌ها، سخنرانی‌ها، مقالات و گزارش‌های دربارهٔ ایران در یک قفسه', f'{fa(spine["iran_library"])} اثر دربارهٔ ایران', False),
                ],
            ),
            ('جاهای خالیِ داده در لایهٔ ایران', True, l2_gaps),
        ],
    },
    {
        'num': '۳',
        'id': 'layer-3',
        'color': 'var(--fam-soc)',
        'title': 'مشکل‌ها و آسیب‌های امروز ما',
        'subtitle': f'۲۴ گره، زنجیره‌های علّی، آبان ۹۸ و جنگ‌ها بر اساس {fa(DISC_COUNT)} رشته',
        'desc': (
            'این لایه موتورِ اولویت‌بندیِ کل دانش‌سراست: همهٔ آسیب‌ها و بحران‌های ایران بر پایهٔ رشته‌های علمی چیده شده‌اند '
            'تا هرجا آسیبی هست که علمِ پایه‌اش در لایهٔ ۱ و ۲ غایب است، دقیقاً اولویتِ ساخت مشخص شود.'
        ),
        'open': False,
        'groups': [
            ('آسیب‌ها در رشته‌های دارای ویکیِ پایه', False, l3_active),
            ('آسیب‌هایی که نیاز به ساخت ویکیِ پایه در لایهٔ ۱ دارند', True, l3_gaps),
            (
                'پیوند آسیب‌ها و کتابخانهٔ مشکل‌های ایران',
                False,
                [
                    ('naghshe.html', 'نقشهٔ پیوند آسیب‌ها و ریشه‌یابی', 'تصویر به‌هم‌پیوستهٔ بحران‌ها و ۷ زنجیرهٔ علّی میان رشته‌ها', 'نقشهٔ کلان', False),
                    ('iran/problems.html#d-library', 'کتابخانه و منابعِ آسیب‌ها و بحران‌ها', 'همهٔ کتاب‌ها، گزارش‌ها، سخنرانی‌ها و پرونده‌های مستندِ مشکل‌های ایران', 'کتابخانهٔ لایهٔ ۳', False),
                ],
            ),
        ],
    },
    {
        'num': '۴',
        'id': 'layer-4',
        'color': 'var(--ok)',
        'title': 'راه‌حل، قانون اساسی و ساختِ فردا',
        'subtitle': 'کارگاه قانون اساسی به زبان ساده + نهادها، متخصصان و نقشهٔ روزِ بعد',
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
            (
                'کتابخانه و منابعِ راه‌حل، قانون اساسی و ساخت فردا',
                False,
                [
                    ('sakht/fields.html#d-library', 'کتابخانه و منابعِ راه‌حل، قانون اساسی و گذار', 'گزارش‌های بانک جهانی، USIP، RAND، قوانین اساسی تطبیقی و سندهای نهادسازی', f'{fa(spine["sakht_sources"])} منبع گذار', False),
                ],
            ),
        ],
    },
    {
        'num': '۵',
        'id': 'layer-5',
        'color': 'var(--fam-hum)',
        'title': 'سیمرغ و بازی مافیای وارونه',
        'subtitle': 'پُل عبور از قفل لایهٔ ۳ به ساخت فردا (لایهٔ ۴) بدون فردمحوری',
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
        ],
    },
]

HAMYARI_CARDS = [
    ('psy/topics/crisis.html', 'کمک فوری در بحران روانی (۱۱۵ و ۱۲۳)', 'راهنمای آرام، گام‌به‌گام و عملی برای لحظه‌های فشار شدید، اضطراب یا خطر', 'کمک فوری'),
    ('psy/narcissism.html', 'پروندهٔ خودشیفتگی و روابط کنترل‌گرانه', 'راهنمای داستانی و عملی در ۲۰ پرسش + ۱۰ ابزار برای شکستن روابط کنترل‌گرانه', '۲۰ پرسش + ۱۰ ابزار'),
    ('core/hamyari.html#must-know', 'داده‌ها و راهنماهایی که همه باید بدانند', 'سنجش شایعه، آمادگی خانگی در بحران، سواد عمومی و راهنماهای بقا', 'سواد عمومی'),
    ('core/hamyari.html#mutual-aid', 'دستِ هم را بگیریم: همیاریِ محلی و تصمیم‌ها', 'الگوی حلقه‌های ۵ نفرهٔ حمایت، تابلوی تصمیم‌ها و فراخوان همکاری بی‌نام', 'همیاری محلی'),
    ('core/hamyari.html#intake', 'ثبت بی‌نام مشکلات و نیازهای مردم ایران', 'فرم آفلاین روی دستگاه خودت برای رساندن مشکلات واقعی مردم به اولویت‌های لایهٔ ۱ تا ۳', 'ثبت مشکل مردم'),
]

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
        cards = ''.join(
            f'<a class="subcard{" is-gap" if is_gap else ""}" href="{E(u)}" data-nopv>'
            f'<div class="sc-top"><b>{E(t)}</b>'
            + (f'<span class="sc-tag{" gap" if is_gap else ""}">{E(tag)}</span>' if tag else '')
            + f'</div><p>{E(d)}</p></a>'
            for u, t, d, tag, is_gap in valid
        )
        gcls = 'lgrp lgrp-gaps' if is_gap_grp else 'lgrp'
        scls = 'subgrid is-gap-grid' if is_gap_grp else ('subgrid is-single' if len(valid) == 1 else 'subgrid')
        groups_html.append(
            f'<div class="{gcls}">'
            + (f'<h4 class="lgrp-h">{E(g_title)}</h4>' if g_title else '')
            + f'<div class="{scls}">{cards}</div></div>'
        )
    open_attr = ' open' if layer.get('open') else ''
    cnt_txt = f'{fa(active_cnt)} فعال · {fa(gap_cnt)} جای خالی' if gap_cnt else f'{fa(active_cnt)} بخش'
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
        f'<div class="lbody"><p class="ldesc">{E(layer["desc"])}</p>{"".join(groups_html)}</div>'
        f'</details>'
    )

hamyari_html = ''.join(
    f'<a class="subcard" href="{E(u)}" data-nopv>'
    f'<div class="sc-top"><b>{E(t)}</b><span class="sc-tag">{E(tag)}</span></div>'
    f'<p>{E(d)}</p></a>'
    for u, t, d, tag in HAMYARI_CARDS if ex(u)
)

PAGE = r'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا — شناخت علمی ایران، حل بحران‌ها و ساختن فردا</title>
<meta name="description" content="دانش‌سرا: پنج لایهٔ به‌هم‌پیوسته از شناخت علمی و آمار واقعی ایران تا ریشه‌یابی بحران‌ها، نوشتن قانون اساسی به زبان ساده، ساخت فردا و سیمرغ، همراه با درگاه همیاری.">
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
.welcome{padding:var(--s5,24px) 0 var(--s1,4px);max-width:52em}
.welcome h1{font-size:clamp(1.55rem,4vw,2.2rem);margin:0 0 8px;line-height:1.32}
.welcome p{margin:0;font-size:.98rem;line-height:1.9;color:var(--ink-2)}

/* 5-layer header & causal thread */
.page-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding:var(--s5) 0 var(--s2)}
.page-top .pt-h{font-size:clamp(1.32rem,3.2vw,1.75rem);margin:0;line-height:1.3}
.flow-thread{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;font-size:.79rem;color:var(--ink-3);margin:0 0 var(--s3);padding:0;list-style:none}
.flow-thread li{display:inline-flex;align-items:center;gap:6px}
.flow-thread li+li::before{content:"←";opacity:.5}
.flow-thread a{color:var(--ink-2);text-decoration:none;font-weight:600}
.flow-thread a:hover{color:var(--primary);text-decoration:underline}

.layer-ctrls{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.layer-ctrls button{font:inherit;font-size:.8rem;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink-2);cursor:pointer;transition:.15s}
.layer-ctrls button:hover:not(:disabled){border-color:var(--primary);color:var(--primary)}
.layer-ctrls button:disabled{opacity:.45;cursor:default}
.layer-ctrls button[aria-pressed=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}

/* 5 Expandable Layers */
.layers-list{display:grid;gap:12px}
.layers-list.hide-gaps .lgrp-gaps,.layers-list.hide-gaps .subcard.is-gap{display:none}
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
.hamyari-sec{--lc:var(--ok);margin-top:var(--s8);padding:18px 20px;border-radius:16px;border:1.5px solid color-mix(in srgb,var(--ok) 42%,var(--line));background:color-mix(in srgb,var(--ok) 6%,var(--surface));display:grid;gap:12px}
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
  .page-top{padding:12px 0 6px;gap:6px}
  .page-top .pt-h{font-size:1.2rem}
  .flow-thread{font-size:.73rem;margin-bottom:8px;gap:2px 6px}
  .ds-sb,.ds-mapb,.theme-btn,.layer-ctrls button{min-height:36px;padding:4px 10px;font-size:.77rem;display:inline-flex;align-items:center}
  .ds-sb kbd{display:none}
  summary.lhead{grid-template-columns:30px minmax(0,1fr) auto;padding:10px 12px;gap:8px;align-items:center}
  .lnum{width:30px;height:30px;font-size:.95rem;border-radius:9px}
  .ltitle{font-size:.98rem}
  .lsub{font-size:.73rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ltog{padding:3px 8px;font-size:.69rem;gap:4px}
  .lbody{padding:10px 12px 12px;gap:10px}
  .ldesc{font-size:.82rem;line-height:1.7}
  .hamyari-sec{padding:15px}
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
  <p>پنج لایهٔ به‌هم‌پیوسته برای عبور از تاریکی و تکرار خطا: از علم پایه و داده‌های واقعی ایران تا ریشه‌یابی بحران‌های امروز، نوشتن قانون اساسی به زبان ساده و همبستگی جمعیِ بی‌چهره — در کنار درگاه همیاری همین امروز.</p>
 </section>

 <div class="page-top" id="rings">
  <h2 class="pt-h">پنج لایهٔ دانش‌سرا</h2>
  <div class="layer-ctrls">
   <button type="button" id="btnToggleGaps" aria-pressed="false">پنهان کردن جاهای خالی</button>
   <button type="button" id="btnExpandAll">باز کردن همه</button>
   <button type="button" id="btnCollapseAll">بستن همه</button>
  </div>
 </div>
 <ol class="flow-thread" aria-label="مسیر پیوستهٔ پنج لایه">
  <li><a href="#layer-1">۱. علم پایه</a></li>
  <li><a href="#layer-2">۲. تصویر ایران</a></li>
  <li><a href="#layer-3">۳. گره‌های امروز</a></li>
  <li><a href="#layer-4">۴. قانون اساسی و ساخت فردا</a></li>
  <li><a href="#layer-5">۵. سیمرغ (کنش جمعی)</a></li>
 </ol>

 <div class="layers-list" id="layersList">
__LAYERS__
 </div>

 <section class="hamyari-sec" id="hamyari" aria-label="همیاری و کمک عملی به مردم">
  <div class="hamyari-head">
   <h2>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم</h2>
   <a href="core/hamyari.html">ورود به درگاه کامل همیاری ←</a>
  </div>
  <p class="hamyari-lead">بخشِ جداگانه برای کمک مستقیم به مردم همین امروز: کمک فوری در بحران، راهنماها و داده‌هایی که همه باید بدانند، همیاریِ محلی و مسیر بی‌ردیابی برای رساندن مشکلات مردم ایران به اولویت‌های دانش‌سرا.</p>
  <div class="subgrid hamyari-grid">
__HAMYARI__
  </div>
 </section>

 <section class="bottom-meta" aria-label="اصول دانش‌سرا">
  <ul class="promise">
   <li><b>کاملاً بی‌نام و امن</b>نه حساب کاربری، نه ایمیل، نه ردیاب؛ همه‌چیز روی دستگاه خودت کار می‌کند.</li>
   <li><b>هر حرف با منبع و اعتبار</b>کنار هر ادعا منبع و درجهٔ اطمینانش هست تا مجبور نباشی حرف کسی را چشم‌بسته باور کنی.</li>
   <li><b>روراست با نادانسته‌ها</b>هرجا داده نداریم یا علمِ پایه‌اش خالی است، صریح نشانش داده‌ایم تا با هم کاملش کنیم.</li>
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

  const list = document.getElementById("layersList");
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
  if (bGaps && list) bGaps.addEventListener("click", () => {
    const hide = list.classList.toggle("hide-gaps");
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

out = PAGE.replace('__LAYERS__', '\n'.join(render_layer(l) for l in LAYERS)).replace('__HAMYARI__', hamyari_html)
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html rebuilt:', len(out) // 1024, 'KB;', len(LAYERS), 'expandable layers + standalone hamyari section')
