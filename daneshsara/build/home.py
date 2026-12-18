# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html): پنج لایهٔ هم‌تراز بر پایهٔ یک ستون فقرات رشته‌ای واحد + بخش مستقل همیاری.
python build/home.py"""
import os, json, html, glob

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
# عددهای ویکی روان از همان جایی خوانده می‌شوند که صفحهٔ خود ویکی نشان می‌دهد، تا دو عدد متفاوت دیده نشود.
def _psy_counts():
    import json as _j, re as _r
    s = open('psy/index.html', encoding='utf-8').read(); i = s.find('const W = '); j = s.find('\n', i)
    w = _j.loads(s[i + 10:j].rstrip(';'))
    tools = len(_r.findall(r'class="btn" href=', open('psy/tools/index.html', encoding='utf-8').read()))
    return len(w['nfa']), len(w['P']), tools
PSY_CONCEPTS, PSY_PAGES, PSY_TOOLS = _psy_counts()
cnt = {}
for v in reg.values():
    cnt[v['wiki']] = cnt.get(v['wiki'], 0) + 1

def ex(p):
    clean = p.split('#')[0]
    return os.path.exists(f'{R}/' + (clean + 'index.html' if clean.endswith('/') else clean))

# ستون فقرات ۱۱ رشتهٔ علمیِ مشترک میان لایه‌های ۱ تا ۴
# (۷ رشتهٔ فعال + ۴ جای خالیِ علمی که اولویتشان از آسیب‌های لایهٔ ۳ می‌آید)
LAYERS = [
    {
        'num': '۱',
        'id': 'layer-1',
        'color': '#0A6B60',
        'title': 'علم به زبان ساده',
        'subtitle': 'پایهٔ شناخت انسان، جامعه، تاریخ و زبان + جاهای خالیِ علمی در نوبت ساخت',
        'desc': (
            'پیش از داوری دربارهٔ ایران یا نوشتن قانون اساسی، سازوکارهای پایهٔ انسان، جامعه و قانون را با منبع درجه‌بندی‌شده می‌شناسیم. '
            'هفت ویکیِ علمیِ فعال اینجا هستند و شش رشتهٔ غایبِ ضروری (که اولویتشان از آسیب‌های لایهٔ ۳ و نیازهای قانون اساسی می‌آید) به‌شکل جای خالیِ روشن مشخص شده‌اند.'
        ),
        'open': True,
        'groups': [
            (
                'هفت ویکیِ علم (فعال)',
                [
                    ('psy/', 'روان‌شناسی و اقتصاد رفتاری', f'ذهن، هیجان، عادت، تروما، روان‌شناسی سیاسی و روابط انسانی (با {fa(PSY_TOOLS)} ابزار تعاملی)', f'{fa(PSY_CONCEPTS)} مفهوم + {fa(PSY_PAGES)} صفحه', False),
                    ('soc/', 'جامعه، سیاست و نظریهٔ بازی', 'اعتماد اجتماعی، نظام‌های انتخاباتی، کنش جمعی، نهادها و طراحی مکانیزم', f'{fa(cnt.get("soc", 0))} مدخل', False),
                    ('phil/', 'فلسفه و اخلاق سیاسی', 'حقیقت، آزادی، کرامت انسانی، عدالت، بی‌طرفی دولت و نقد ایدئولوژی', f'{fa(cnt.get("phil", 0))} مدخل', False),
                    ('tarikh/', 'تاریخ و ایران‌شناسی حقوقی', 'از ایران باستان و مشروطهٔ ۱۲۸۵ تا آبان ۱۳۹۸، جنگ‌ها و تبارشناسی قدرت', f'{fa(cnt.get("tarikh", 0))} مدخل', False),
                    ('tabar/', 'تبار و ژنتیک', 'وراثت، تکامل انسان، کوچ‌های تاریخی و نسبت زیست و فرهنگ', f'{fa(cnt.get("tabar", 0))} مدخل', False),
                    ('zaban/', 'زبان، نشانه و نگارش سادهٔ قانون', 'نشانه‌شناسی، قدرت واژه، زبان‌شناسی حقوقی و حذف واژه‌های مبهم', 'ویکی و یادداشت', False),
                    ('soc/entries.html#myth-patterns', 'اسطوره‌ها و الگوهای کهن', 'اسطوره‌ها چطور ذهن جمعی، ترس‌ها و روایت قدرت را شکل می‌دهند', 'مدخل و الگوها', False),
                ],
            ),
            (
                'جاهای خالیِ علمی (اولویت از لایهٔ ۳ و قانون اساسی)',
                [
                    ('iran/problems.html#d-law', 'حقوق اساسی، قضا و قانون‌گذاری تطبیقی', 'تفکیک قوا، دادگاه قانون اساسی، حقوق بنیادین و تجربهٔ ۲۰۰+ قانون اساسی جهان', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-econ', 'اقتصاد سیاسی، مالیه و معیشت', 'استقلال بانک مرکزی، شفافیت بودجه، صندوق ثروت ملی، تورم و منع رانت', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-env', 'محیط‌زیست، آب و عدالت بین‌نسلی', 'حق آب، فرونشست، آلودگی هوا، ناترازی انرژی و حفاظت از حق نسل‌های آینده', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-tech', 'فناوری، حریم خصوصی و حقوق دیجیتال', 'ممنوعیت قطع اینترنت و شنود بی‌حکم، شفافیت داده‌های دولتی و امنیت دیجیتال', 'جای خالی · قانون اساسی', True),
                    ('iran/problems.html#d-policy', 'سیاست‌گذاری و ارزیابی علمی اثر قانون (RIA)', 'سنجش پیشینی عواقب اقتصادی، اجتماعی و روانیِ هر قانون و تبصره پیش از تصویب', 'جای خالی · کمیتهٔ علمی', True),
                    ('iran/problems.html#d-health', 'سلامت و آموزش', 'نظام درمان، بهداشت عمومی و آموزش‌وپرورش — نیاز به ویکی پایه', 'جای خالی · اولویت', True),
                ],
            ),
            (
                'ارتباط رشته‌ها و کتابخانهٔ علم',
                [
                    ('miyan/', 'ارتباط رشته‌ها و نقشهٔ جهان دانش', 'یکپارچه: ۲۵ پل میان‌رشته‌ای، نقشهٔ زوم‌پذیر جهان دانش و سرزمین پل‌سازان در یک درگاه', 'نقشه + ۲۵ پل', False),
                    ('core/library.html', 'کتابخانه و منابعِ علم پایه', 'همهٔ کتاب‌ها، سخنرانی‌ها، مقالات و نوشته‌های علمی با ردهٔ اعتبار و نقد', 'همهٔ منابع', False),
                ],
            ),
        ],
    },
    {
        'num': '۲',
        'id': 'layer-2',
        'color': '#A8481A',
        'title': 'علم دربارهٔ ایران',
        'subtitle': 'همهٔ داده‌ها، آمارها و پژوهش‌های ایران به تفکیک همان رشته‌های علمی',
        'desc': (
            'به‌جای پراکندگی در ابزارهای جداگانه، همهٔ آمارها، پرونده‌های کیفیت‌سنجی‌شده و مدخل‌های ایران دقیقاً بر اساس رشته‌های علمیِ لایهٔ اول چیده شده‌اند '
            'تا در هر علم ببینیم دربارهٔ ایران چه می‌دانیم، چطور به هم وصل‌اند و کجاها خالی است و به داده نیاز داریم.'
        ),
        'open': False,
        'groups': [
            (
                'رشته‌های علمی دربارهٔ ایران (آمار، پژوهش و جاهای خالی)',
                [
                    ('iran/index.html#d-psy', 'روان‌شناسی در ایران', 'آمار سلامت روان، آسیب کودکی (ACE)، استرس خانواده و تاب‌آوری در ایران', 'آمار + مدخل', False),
                    ('iran/index.html#d-soc', 'جامعه در ایران', 'اعتماد عمومی، سرمایهٔ اجتماعی، مهاجرت، نسل‌ها و نهادها در ایران', 'آمار + مدخل', False),
                    ('iran/index.html#d-phil', 'فلسفه و اندیشه در ایران', 'بحث‌های آزادی، دین و دولت، مشروعیت و اخلاق عمومی در ایران', 'مدخل‌ها', False),
                    ('iran/index.html#d-tarikh', 'تاریخ و ایران‌شناسی', 'دوره‌های تاریخی، مشروطه، آبان ۹۸، جنگ‌ها و تبارشناسی قدرت', 'پرونده‌ها', False),
                    ('iran/index.html#d-tabar', 'تبار و ژنتیک در ایران', 'ژنتیک جمعیت ایران، ازدواج خویشاوندی و تنوع جمعیتی', 'آمار + مدخل', False),
                    ('iran/index.html#d-zaban', 'زبان، رسانه و نشانه در ایران', 'سانسور، فیلترینگ، فضای مجازی، زبان فارسی و زبان‌های ایران', 'داده و مدخل', False),
                    ('iran/index.html#d-myth', 'اسطوره و روایت در ایران', 'اسطوره‌ها و نمادهای قدرت در ذهن جمعی ایرانیان', 'مدخل‌ها', False),
                    ('iran/index.html#d-econ', 'اقتصاد و معیشت ایران', 'آمار تورم، فقر، نابرابری و مسکن — نیازمند تکمیل داده‌های ساختاریافته', 'نیاز به تکمیل', True),
                    ('iran/index.html#d-env', 'محیط‌زیست، آب و انرژی ایران', 'داده‌های بحران آب، فرونشست و آلودگی — جای خالیِ دادهٔ مستند', 'جای خالی · داده', True),
                    ('iran/index.html#d-law', 'حقوق و قضا در ایران', 'داده‌های قضایی، کودک‌همسری، زندانیان و قوانین — نیازمند تکمیل برای قانون اساسی', 'نیاز به تکمیل', True),
                    ('iran/index.html#d-tech', 'فناوری، اینترنت و حریم خصوصی در ایران', 'داده‌های فیلترینگ، قطعی اینترنت و حقوق دیجیتال در ایران — جای خالی داده', 'جای خالی · داده', True),
                    ('iran/index.html#d-policy', 'ارزیابی اثر قوانین در ایران (RIA)', 'بررسی عواقب واقعی قوانینِ تصویب‌شده در ایران — جای خالی پژوهشی', 'جای خالی · داده', True),
                    ('iran/index.html#d-health', 'سلامت و آموزش در ایران', 'آمار درمان، مدارس و مهاجرت تخصصی — جای خالیِ دادهٔ مستند', 'جای خالی · داده', True),
                ],
            ),
            (
                'ارتباط علم‌ها در ایران و کتابخانهٔ ایران',
                [
                    ('iran/index.html#d-links', 'ارتباط علم‌ها در ایران و نقشهٔ جاهای خالی', 'پیوند میان آمارهای روان، اقتصاد، جامعه و تاریخ ایران + ابزارهای سنجش ادعا', 'پیوند + ابزارها', False),
                    ('iran/index.html#d-library', 'کتابخانه و منابعِ ایران', 'همهٔ کتاب‌ها، سخنرانی‌ها، مقالات و گزارش‌های دربارهٔ ایران در یک قفسه', 'کتابخانهٔ ایران', False),
                ],
            ),
        ],
    },
    {
        'num': '۳',
        'id': 'layer-3',
        'color': '#2A6F7A',
        'title': 'مشکل‌ها و آسیب‌های امروز ما',
        'subtitle': 'دسته‌بندی ۲۴ گره و آسیب‌های ایران بر اساس رشته‌های علمی (تعیین‌کنندهٔ اولویتِ لایهٔ ۱ و ۲)',
        'desc': (
            'همهٔ بحران‌ها، ۲۴ مشکل اصلی، زنجیره‌های علّی آسیب، موج‌های اعتراضی و اثر جنگ‌ها بر پایهٔ رشته‌های علمی دسته‌بندی شده‌اند. '
            'این لایه موتورِ اولویت‌بندیِ کل دانش‌سراست: هرجا آسیبی داریم که علمِ پایه‌اش در لایهٔ ۱ و ۲ نیست، جای خالی‌اش دقیقاً اینجا نشان داده می‌شود.'
        ),
        'open': False,
        'groups': [
            (
                'آسیب‌ها و مشکل‌های ایران به تفکیک رشته‌های علمی',
                [
                    ('iran/problems.html#d-psy', 'آسیب‌های روانی و تروما', 'تجربه‌های ناگوار کودکی، فرسودگی، اضطراب، استرس خانواده و اعتیاد', 'آسیب + زنجیره', False),
                    ('iran/problems.html#d-soc', 'آسیب‌های اجتماعی و نهادی', 'بی‌اعتمادی عمومی، گسست نسلی، نابرابری و فرسایش سرمایهٔ اجتماعی', 'آسیب + زنجیره', False),
                    ('iran/problems.html#d-phil', 'بحران مشروعیت و اخلاق عمومی', 'ایدئولوژی‌زدگی، بی‌اعتمادی به قانون و تضاد ارزش‌ها', 'پرونده', False),
                    ('iran/problems.html#d-tarikh', 'چرخه‌های تاریخی، آبان ۹۸ و جنگ‌ها', 'بازتولید استبداد، سرکوب خیزش‌ها و اثر جنگ‌های ایران و جهان', 'پروندهٔ مستند', False),
                    ('iran/problems.html#d-tabar', 'آسیب‌های تبار و جمعیت', 'ازدواج خویشاوندی، پیامدهای ژنتیکی و سیاست‌های جمعیتی', 'زنجیرهٔ علّی', False),
                    ('iran/problems.html#d-zaban', 'سانسور، پروپاگاندا و قطبی‌سازی', 'دست‌کاری زبان، فیلترینگ و تخریب فضای گفت‌وگو', 'گره‌های رسانه', False),
                    ('iran/problems.html#d-myth', 'تلهٔ منجی‌گرایی و روایت ترس', 'بازتولید انتظار قهرمان و دوگانه‌سازیِ اسطوره‌ای', 'تحلیل روایت', False),
                    ('iran/problems.html#d-econ', 'بحران اقتصاد، تورم و فساد ساختاری', 'تورم، بیکاری، مسکن، بدهی خانوار — نیازمند ویکی پایه در لایهٔ ۱ و ۲', 'نیاز به ویکی پایه', True),
                    ('iran/problems.html#d-env', 'بحران آب، فرونشست، هوا و انرژی', 'آلودگی هوا، خشکی تالاب‌ها، ناترازی برق و گاز — نیازمند ویکی پایه', 'نیاز به ویکی پایه', True),
                    ('iran/problems.html#d-law', 'بی‌قانونی، قضا و حقوق شهروندی', 'دادرسی ناعادلانه، زندان، کودک‌همسری و حقوق زنان — نیازمند ویکی پایه', 'نیاز به ویکی پایه', True),
                    ('iran/problems.html#d-tech', 'قطع اینترنت، فیلترینگ و شنود بی‌ضابطه', 'آسیب معیشتی، روانی و امنیتی سانسور دیجیتال — نیازمند ویکی پایه', 'نیاز به ویکی پایه', True),
                    ('iran/problems.html#d-policy', 'قانون‌گذاریِ بدون ارزیابی عواقب (RIA)', 'تصویب قوانین مبهم و پرهزینه بدون سنجش علمیِ پیشینی — نیازمند ویکی پایه', 'نیاز به ویکی پایه', True),
                    ('iran/problems.html#d-health', 'بحران درمان، آموزش و مهاجرت نخبگان', 'هزینهٔ درمان، فرسودگی مدارس و خروج متخصصان — نیازمند ویکی پایه', 'نیاز به ویکی پایه', True),
                ],
            ),
            (
                'پیوند آسیب‌ها و کتابخانهٔ مشکل‌های ایران',
                [
                    ('naghshe.html', 'نقشهٔ پیوند آسیب‌ها و ریشه‌یابی', 'تصویر به‌هم‌پیوستهٔ بحران‌ها و زنجیره‌های علّی میان رشته‌ها', 'نقشهٔ کلان', False),
                    ('iran/problems.html#d-library', 'کتابخانه و منابعِ آسیب‌ها و بحران‌ها', 'همهٔ کتاب‌ها، گزارش‌ها، سخنرانی‌ها و پرونده‌های مستندِ مشکل‌های ایران', 'کتابخانهٔ لایهٔ ۳', False),
                ],
            ),
        ],
    },
    {
        'num': '۴',
        'id': 'layer-4',
        'color': '#2F6B4F',
        'title': 'راه‌حل، قانون اساسی و ساختِ فردا',
        'subtitle': 'نوشتن قانون اساسی به زبان ساده + نهادها، متخصصان و نقشهٔ روزِ بعد به تفکیک ۱۳ رشتهٔ علمی',
        'desc': (
            'در این لایه دو کارِ اصلیِ ساخت فردا کنار هم آمده‌اند: نخست «کارگاه نوشتن قانون اساسی ایران به زبان ساده» با داستان‌های واقعی، رأی ۴گانه و کمیتهٔ بررسی علمی عواقب؛ '
            'و سپس همهٔ نهادهای «ساخت ایران»، «نقشهٔ روزِ بعد» و «صندلی‌های تخصصی» چیده‌شده روی همان ۱۳ رشتهٔ علمیِ لایه‌های ۱ تا ۳.'
        ),
        'open': False,
        'groups': [
            (
                'قانون اساسی ایران به زبان ساده (نوشتن، رأی‌گیری و کمیتهٔ علمی)',
                [
                    ('sakht/constitution.html', 'کارگاه نوشتن قانون اساسی به زبان ساده', '۱۲ علم لازم، ۶ لایه و ۱۲ اصل و تبصره با داستان واقعی، تلهٔ واژه‌های مبهم و شواهد تطبیقی', '۶ لایه + ۱۲ اصل', False),
                    ('sakht/constitution.html#committee', 'کمیتهٔ بررسی علمی و سنجش عواقب قانون', 'پرونده‌هایی که مردم برای جمع‌آوری علم و بررسی عواقب اقتصادی/اجتماعی پیش از تصویب ارجاع داده‌اند', 'سنجش عواقب (RIA)', False),
                    ('sakht/constitution.html#propose', 'پیشنهاد اصل، تبصره یا داستان جدید', 'ثبت اصل پیشنهادی به زبان ساده با داستان زندگی روزمره (بی‌ردیابی روی دستگاه خودت)', 'مشارکت شهروندی', False),
                ],
            ),
            (
                'نهادها، متخصصان و نقشهٔ روزِ بعد به تفکیک ۱۳ رشتهٔ علمی',
                [
                    ('sakht/fields.html#d-law', 'حقوق، قانون موقت و عدالت انتقالی', 'صندلی حقوق‌دانان، اصول دولت موقت، دادرسی و امنیت بدون انتقام', 'صندلی + نهاد', False),
                    ('sakht/fields.html#d-econ', 'اقتصاد، بانک مرکزی و معیشت روز بعد', 'تثبیت ارز، بودجهٔ شفاف، صندوق ثروت ملی و حمایت از اقشار آسیب‌پذیر', 'صندلی + نهاد', False),
                    ('sakht/fields.html#d-env', 'آب، انرژی، زیرساخت و عدالت بین‌نسلی', 'سرپا نگه داشتن برق، آب، حمل‌ونقل و حفاظت قانونی از محیط‌زیست', 'صندلی + نهاد', False),
                    ('sakht/fields.html#d-tech', 'فناوری، اینترنت آزاد و حقوق دیجیتال', 'زیرساخت ارتباطی بدون سانسور، شفافیت داده‌های دولتی و حریم خصوصی', 'صندلی + ابزار', False),
                    ('sakht/fields.html#d-policy', 'سیاست‌گذاری و ارزیابی علمی اثر قانون (RIA)', 'سازوکار بررسی علمیِ عواقب هر لایحه و سیاست پیش از اجرا', 'کمیتهٔ علمی', True),
                    ('sakht/fields.html#d-health', 'درمان، بیمارستان و بازسازی آموزش', 'تأمین دارو، نظام سلامت و بازسازی مدارس و دانشگاه‌ها', 'صندلی + نهاد', False),
                    ('sakht/fields.html#d-psy', 'سلامت روان و التیام جمعی', 'بازتوانی ترومای جمعی، حمایت از خانواده‌های داغدار و کودکان', 'صندلی + برنامه', False),
                    ('sakht/fields.html#d-soc', 'نهادهای مدنی، اصناف و اعتمادسازی', 'بازسازی سرمایهٔ اجتماعی، شوراهای محلی و همبستگی صنفی', 'صندلی + نهاد', False),
                    ('sakht/fields.html#d-zaban', 'رسانهٔ مستقل و نگارش سادهٔ قوانین', 'آزادی اطلاعات، گزارش‌دهی بی‌طرف و زبان روشنِ قانونی', 'صندلی + ابزار', False),
                    ('sakht/fields.html#d-phil', 'میثاق مدنی، آزادی و اخلاق عمومی', 'قواعد همزیستی، آزادی بیان و جلوگیری از بازگشت استبداد', 'چارچوب میثاق', False),
                    ('sakht/fields.html#d-tarikh', 'حافظهٔ تاریخی و درس‌های گذار', 'آرشیو مستند، درس‌های مشروطه و ۵۷ و پرهیز از خطاهای تکرارشده', 'حافظه و درس', False),
                    ('sakht/fields.html#d-tabar', 'ژنتیک، سلامت جمعیت و اقوام', 'سیاست علمی جمعیت و عدالت بهداشتی در همهٔ استان‌ها', 'در نوبت تکمیل', True),
                    ('sakht/fields.html#d-myth', 'روایت مشترک و هویت مدنی', 'بازآفرینی نمادهای همبستگی بدون حذف و دشمن‌تراشی', 'در نوبت تکمیل', True),
                ],
            ),
            (
                'کتابخانه و منابعِ راه‌حل، قانون اساسی و ساخت فردا',
                [
                    ('sakht/fields.html#d-library', 'کتابخانه و منابعِ راه‌حل، قانون اساسی و گذار', 'گزارش‌های بانک جهانی، USIP، RAND، قوانین اساسی تطبیقی و سندهای نهادسازی', 'کتابخانهٔ لایهٔ ۴', False),
                ],
            ),
        ],
    },
    {
        'num': '۵',
        'id': 'layer-5',
        'color': '#5B4B8A',
        'title': 'سیمرغ و بازی مافیای وارونه',
        'subtitle': 'چطور از قفل لایهٔ ۳ عبور کنیم و به ساخت فردا (لایهٔ ۴) برسیم؟',
        'desc': (
            'در قلهٔ پنج لایه، دانشِ لایه‌های ۱ تا ۴ به «موتورِ کنش جمعی و تغییر قواعد بازی» تبدیل می‌شود: '
            'تبارشناسی مافیای پیوستهٔ ایران (از صفویه و مشروطه تا آبان ۹۸، جنگ‌ها و ۱۴۰۵)، ۵ آیندهٔ احتمالی، بازی سه‌حالتهٔ شهر و الگوی هسته‌های ۵ نفرهٔ افقی بدون فردمحوری.'
        ),
        'open': False,
        'groups': [
            (
                'اطلس مافیا، بازی‌ها، گذار و کتابخانهٔ سیمرغ',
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
    ('core/hamyari.html#intake', 'همیاری، تصمیم‌های جمعی و ثبت مشکلات مردم', 'دستِ هم را بگیریم + فرم بی‌ردیابی برای رساندن مشکلات واقعی مردم به اولویت‌های دانش‌سرا', 'همیاری و ثبت مشکل'),
]

def render_layer(layer):
    total_items = 0
    groups_html = []
    for g_title, items in layer['groups']:
        valid = [it for it in items if ex(it[0])]
        if not valid:
            continue
        total_items += len(valid)
        cards = ''.join(
            f'<a class="subcard{" is-gap" if is_gap else ""}" href="{E(u)}">'
            f'<div class="sc-top"><b>{E(t)}</b>'
            + (f'<span class="sc-tag{" gap" if is_gap else ""}">{E(tag)}</span>' if tag else '')
            + f'</div><p>{E(d)}</p></a>'
            for u, t, d, tag, is_gap in valid
        )
        groups_html.append(
            f'<div class="lgrp">'
            + (f'<div class="lgrp-h">{E(g_title)}</div>' if g_title else '')
            + f'<div class="subgrid">{cards}</div></div>'
        )
    open_attr = ' open' if layer.get('open') else ''
    return (
        f'<details class="layer" id="{layer["id"]}" style="--lc:{layer["color"]}"{open_attr}>'
        f'<summary class="lhead">'
        f'<span class="lnum" aria-hidden="true">{layer["num"]}</span>'
        f'<div class="linfo">'
        f'<div class="ltitle-row"><h2>{E(layer["title"])}</h2><span class="lsub">{E(layer["subtitle"])}</span></div>'
        f'<p class="ldesc">{E(layer["desc"])}</p>'
        f'</div>'
        f'<span class="ltog"><span class="lcnt">{fa(total_items)} بخش</span><i class="chev" aria-hidden="true">▾</i></span>'
        f'</summary>'
        f'<div class="lbody">{"".join(groups_html)}</div>'
        f'</details>'
    )

hamyari_html = ''.join(
    f'<a class="subcard" href="{E(u)}">'
    f'<div class="sc-top"><b>{E(t)}</b><span class="sc-tag">{E(tag)}</span></div>'
    f'<p>{E(d)}</p></a>'
    for u, t, d, tag in HAMYARI_CARDS if ex(u)
)

PAGE = '''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا — از علم ساده تا ساختن سیمرغ</title>
<meta name="description" content="دانش‌سرا: پنج لایهٔ هم‌تراز بر پایهٔ رشته‌های علمی از علم ساده و آمار ایران تا آسیب‌ها، ساخت فردا و سیمرغ، همراه با بخش همیاری و کمک عملی مردم.">
<link rel="stylesheet" href="core/design/tokens.css">
<style>
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink)}
main{padding-bottom:56px}

/* Single top bar (search & map live here via nav.js + plus.js) */
header.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--paper) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:10px;min-height:var(--header-h,54px);flex-wrap:wrap;padding-block:6px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--ink);text-decoration:none;font-size:1.05rem}
.brand svg{width:28px;height:28px;flex:none}
.ds-actions{display:flex;align-items:center;gap:6px;margin-inline-start:auto;flex-wrap:wrap}

/* Clean minimal page header */
.page-top{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:12px;padding:var(--s6) 0 var(--s4)}
.page-top h1{font-size:clamp(1.85rem,4.5vw,2.5rem);margin:0;line-height:1.25}
.page-top .pt-h{font-size:clamp(1.4rem,3.5vw,1.9rem);margin:0;line-height:1.3}
.welcome{padding:var(--s6,32px) 0 var(--s2,8px);max-width:46em}
.welcome h1{font-size:clamp(1.7rem,4.5vw,2.4rem);margin:0 0 10px;line-height:1.35}
.welcome p{margin:0 0 16px;font-size:1.05rem;line-height:2;color:var(--ink-2)}
.w-go{display:flex;flex-wrap:wrap;gap:10px}
.w-go a{display:inline-flex;align-items:center;min-height:44px;padding:6px 18px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface,#fff);color:var(--ink);text-decoration:none;font-weight:600}
.w-go a:hover{border-color:var(--primary);color:var(--primary)}
.w-go a.w-main{background:var(--primary,#0a6b60);border-color:var(--primary,#0a6b60);color:var(--paper,#fff)}
.layer-ctrls{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.layer-ctrls button{font:inherit;font-size:.82rem;padding:5px 14px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface,#fff);color:var(--ink-2);cursor:pointer;transition:.15s}
.layer-ctrls button:hover{border-color:var(--primary);color:var(--primary)}

/* 5 Expandable Layers */
.layers-list{display:grid;gap:14px}
details.layer{border:1px solid var(--line);border-inline-start:5px solid var(--lc);border-radius:16px;background:var(--surface,#fff);overflow:hidden;transition:border-color .18s,box-shadow .18s}
details.layer[open]{border-color:color-mix(in srgb,var(--lc) 45%,var(--line));border-inline-start-color:var(--lc);box-shadow:0 8px 26px rgba(0,0,0,.05)}
summary.lhead{list-style:none;cursor:pointer;display:grid;grid-template-columns:40px minmax(0,1fr) auto;gap:14px;align-items:start;padding:18px 20px;user-select:none}
summary.lhead::-webkit-details-marker{display:none}
summary.lhead:hover{background:color-mix(in srgb,var(--lc) 4%,var(--surface,#fff))}
.lnum{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--lc);color:#fff;font-weight:800;font-size:1.15rem;flex:none;margin-top:2px}
.linfo{min-width:0;display:grid;gap:6px}
.ltitle-row{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 12px}
.ltitle-row h2{margin:0;font-size:clamp(1.15rem,2.4vw,1.38rem);line-height:1.35;color:var(--ink)}
.lsub{font-size:.84rem;font-weight:600;color:var(--lc)}
.ldesc{margin:0;font-size:.92rem;line-height:1.9;color:var(--ink-2);max-width:76ch}
.ltog{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;border:1px solid color-mix(in srgb,var(--lc) 35%,var(--line));background:color-mix(in srgb,var(--lc) 7%,var(--paper));color:var(--lc);font-size:.78rem;font-weight:700;white-space:nowrap;margin-top:4px}
.ltog .chev{font-style:normal;font-size:.9rem;transition:transform .2s;display:inline-block}
details.layer[open] .ltog .chev{transform:rotate(180deg)}

.lbody{padding:4px 20px 20px;border-top:1px solid var(--line);background:color-mix(in srgb,var(--lc) 2.5%,var(--paper));display:grid;gap:16px}
.lgrp{display:grid;gap:10px;padding-top:12px}
.lgrp-h{font-size:.8rem;font-weight:700;color:var(--ink-3);letter-spacing:.01em}
.subgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:10px}
.subcard{display:grid;gap:6px;align-content:start;padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--surface,#fff);text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s,box-shadow .15s}
.subcard.is-gap{border-style:dashed;background:color-mix(in srgb,#b7791f 4%,var(--surface,#fff))}
.subcard:hover,.subcard:focus-visible{border-color:var(--lc);transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.06);outline:none;text-decoration:none}
.subcard:hover *,.subcard:focus-visible *{text-decoration:none}
.subcard:hover .sc-top b{color:var(--lc)}
.sc-top{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.sc-top b{font-size:.95rem;line-height:1.45;color:var(--ink)}
.sc-top b::after{content:" ←";color:var(--lc);font-weight:700;opacity:.75}
.sc-tag{font-size:.7rem;font-weight:600;padding:1px 8px;border-radius:999px;background:color-mix(in srgb,var(--lc) 10%,var(--paper));color:var(--lc);white-space:nowrap;flex:none}
.sc-tag.gap{background:#fbeed2;color:#7a4b06}
.subcard p{margin:0;font-size:.82rem;line-height:1.75;color:var(--ink-2)}

/* Standalone People's Help & Mutual Aid Section (separate from the 5 research layers) */
.hamyari-sec{--lc:#2F6B4F;margin-top:var(--s8);padding:20px;border-radius:16px;border:1.5px solid color-mix(in srgb,#2F6B4F 42%,var(--line));background:color-mix(in srgb,#2F6B4F 5%,var(--surface,#fff));display:grid;gap:14px}
.hamyari-head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:8px}
.hamyari-head h2{margin:0;font-size:clamp(1.18rem,2.4vw,1.42rem);color:var(--ink)}
.hamyari-head a{font-size:.84rem;font-weight:700;color:#2F6B4F;text-decoration:none}
.hamyari-head a:hover{text-decoration:underline}
.hamyari-lead{margin:0;font-size:.9rem;line-height:1.85;color:var(--ink-2);max-width:74ch}

/* Bottom trust promises */
.bottom-meta{margin-top:var(--s8);padding-top:var(--s6);border-top:1px solid var(--line);display:grid;gap:14px}
.promise{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}
.promise li{padding:13px 15px;border-radius:12px;background:var(--surface,#fff);border:1px solid var(--line);font-size:.84rem;line-height:1.8;color:var(--ink-2)}
.promise b{display:block;color:var(--ink);margin-bottom:2px;font-size:.9rem}

@media (max-width:720px){
  summary.lhead{grid-template-columns:34px minmax(0,1fr);padding:14px 14px;gap:10px}
  .lnum{width:34px;height:34px;font-size:1rem}
  .ltog{grid-column:1/-1;justify-self:start;margin-top:2px}
  .lbody{padding:4px 14px 16px}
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
 <div class="ds-actions" id="ds-home-actions"></div>
</div></header>

<main class="wrap">
 <section class="welcome" aria-labelledby="w-h">
  <h1 id="w-h">علم دربارهٔ آدم و جامعه، به زبان ساده و با منبع</h1>
  <p>اینجا جواب‌های کوتاه و مستند به پرسش‌های روزمره پیدا می‌کنی: چرا نگرانی رها نمی‌شود، چطور عادتی را ترک کنیم، کنترل در رابطه چه شکلی دارد. هر صفحه با یک کار کوچک برای همین امروز تمام می‌شود.</p>
  <div class="w-go">
   <a class="w-main" href="psy/">از روان‌شناسی شروع کن ←</a>
   <a href="psy/topics/crisis.html">حالم خیلی بد است؛ کمک فوری</a>
   <a href="#rings">همهٔ بخش‌ها</a>
  </div>
 </section>
 <div class="page-top" id="rings">
  <h2 class="pt-h">پنج لایهٔ دانش‌سرا</h2>
  <div class="layer-ctrls">
   <button type="button" id="btnExpandAll">باز کردن همهٔ لایه‌ها</button>
   <button type="button" id="btnCollapseAll">بستن همه</button>
  </div>
 </div>

 <div class="layers-list">
__LAYERS__
 </div>

 <section class="hamyari-sec" id="hamyari" aria-label="همیاری و کمک عملی به مردم">
  <div class="hamyari-head">
   <h2>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم</h2>
   <a href="core/hamyari.html">ورود به درگاه کامل همیاری ←</a>
  </div>
  <p class="hamyari-lead">بخشِ جداگانه برای کمک مستقیم به مردم همین امروز: کمک فوری در بحران، راهنماها و داده‌هایی که همه باید بدانند، تصمیم‌ها و همیاریِ محلی، و مسیر بی‌ردیابی برای رساندن مشکلات مردم ایران به اولویت‌های دانش‌سرا.</p>
  <div class="subgrid">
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
  const all = () => [...document.querySelectorAll("details.layer")];
  const bOpen = document.getElementById("btnExpandAll");
  const bClose = document.getElementById("btnCollapseAll");
  if (bOpen) bOpen.addEventListener("click", () => all().forEach(d => { d.open = true; }));
  if (bClose) bClose.addEventListener("click", () => all().forEach(d => { d.open = false; }));
  const openHash = () => {
    const h = location.hash.slice(1);
    if (!h) return;
    const el = document.getElementById(h);
    if (el && el.tagName === "DETAILS") { el.open = true; el.scrollIntoView({behavior: "smooth", block: "start"}); }
  };
  addEventListener("hashchange", openHash);
  openHash();
})();
</script>
</body>
</html>
'''

out = PAGE.replace('__LAYERS__', '\n'.join(render_layer(l) for l in LAYERS)).replace('__HAMYARI__', hamyari_html)
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html rebuilt:', len(out) // 1024, 'KB;', len(LAYERS), 'expandable layers + standalone hamyari section')
