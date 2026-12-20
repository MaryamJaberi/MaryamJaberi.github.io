# -*- coding: utf-8 -*-
"""برنامهٔ اصلاحی کاربردپذیری ویکی روان (آذر ۱۴۰۵). Idempotent: هر بلوک بین نشانه‌های <!--ux-…--> است و هر بار از نو ساخته می‌شود.
- پرسشِ صفحه بالای عنوان (صفحه‌هایی که از صفحهٔ اول ویکی به آن‌ها می‌رسیم)
- جعبهٔ «در یک نگاه» زیر خلاصهٔ بالای صفحه: کار امروز + پیوند به سه قدم کامل
- صفحهٔ عادت‌ها: عنوان پرسشی و جواب سه‌خطی با مثال (نمونهٔ آزمایشی قالب)
- «قدم بعدی»: یک پیشنهاد، پیش از فهرست «در ادامه بخوانید»
- حذف ارجاع‌های اسلایدی از متن (در فهرست منابع می‌مانند)
- کمک فوری بین‌المللی در صفحهٔ بحران، و جعبهٔ «لینک را از کسی گرفته‌ای؟» در پروندهٔ خودشیفتگی
python3 build/psy_ux.py   (بعد از psy_help.py)"""
import glob, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
E = html.escape
HELP = json.load(open(f'{R}/data/psy/help.json', encoding='utf-8'))

Q = {  # پرسشی که خواننده با آن به صفحه می‌رسد
    'lessons/s8': 'آیا اراده مثل ماهیچه خسته می‌شود و تمام می‌شود؟',
    'topics/compassion': 'مهربانی با خود آدم را تنبل نمی‌کند؟',
    'topics/workshop': 'چرا با اینکه رنج می‌کشیم، نگرانی را رها نمی‌کنیم؟',
    'topics/happiness': 'پول چقدر خوشبختی می‌آورد؟',
    'topics/prestige': 'چرا گاهی رهبر زورگو را به رهبر دانا ترجیح می‌دهیم؟',
    'topics/jensen': 'هوش چقدر ارثی است و این یعنی چه؟',
    'topics/conspiracy': 'چرا آدم‌های باهوش هم به نظریهٔ توطئه باور می‌کنند؟',
    'lessons/s15': 'چرا گاهی از حال خوب خودمان فرار می‌کنیم؟',
    'topics/memory': 'خاطره‌هایمان چقدر قابل اعتمادند؟',
    'topics/solitude': 'تنها بودن خوب است یا بد؟',
    'lessons/s1': 'فرسودگی شغلی بیماری است یا مشکل سازمان؟',
    'topics/anhedonia': 'چرا دیگر از هیچ چیز لذت نمی‌برم؟',
    'topics/conflict': 'دعوا را چطور جلو ببرم؟',
    'topics/motivation': 'انگیزه‌ام کجا رفت؟',
}
# جواب سه‌خطی + مثال؛ فعلاً فقط صفحهٔ آزمایشی. هر خط باید از متن خود صفحه پشتیبانی شود.
SHORT = {
    'topics/habits': {
        'h1': 'چطور یک عادت بد را واقعاً ترک کنیم؟',
        'sub': 'کارگاه خویشتنداری و عادت‌ها: هدف، پیشرفت، بازخورد، عادت و محیط',
        'lines': ['آدم‌های خویشتن‌دار بیشتر از بقیه با وسوسه نمی‌جنگند؛ کمتر در موقعیت وسوسه قرار می‌گیرند.',
                  'پس به‌جای تکیه بر اراده، محیط را عوض کن تا کار بد سخت‌تر و کار خوب آسان‌تر شود.',
                  'عادت تازه را به یک کار ثابت روزانه بچسبان و آن‌قدر کوچک شروع کن که نه گفتن به آن سخت باشد.'],
        'ex': 'اگر شب‌ها تا دیروقت با گوشی بیداری، شارژر را به آشپزخانه ببر. لازم نیست هر شب با خودت بجنگی؛ گوشی دیگر دم دستت نیست.',
    },
}
CSS = ('<style>.ux-q{font-size:.9rem;font-weight:650;color:var(--primary,#0a6b60);margin:0 0 4px}'
       '.ux-sub{margin:-4px 0 12px;color:var(--ink-3,var(--muted,#667));font-size:.95rem}'
       '.ux-glance{margin:18px 0 22px;padding:16px 18px;border:2px solid var(--primary,#0a6b60);border-radius:16px;background:color-mix(in srgb,var(--primary,#0a6b60) 5%,var(--paper,#fff));line-height:1.95}'
       '.ux-glance h2{margin:0 0 6px;font-size:1.1rem}.ux-glance ol{margin:0 0 8px;padding-inline-start:1.3em;list-style:persian;display:grid;gap:4px}'
       '.ux-glance p{margin:6px 0 0}.ux-glance .ex{padding:8px 12px;border-radius:10px;background:var(--surface-subtle,#f4f1ea)}'
       '.ux-glance .go{font-size:.9rem}.ux-next{margin:28px 0 8px;padding:14px 18px;border-radius:14px;border:1px dashed var(--line-strong,#cfc9bc)}'
       '.ux-next a{font-weight:650}</style>')


def strip_blocks(s):
    s = re.sub(r'<!--ux-(\w+)-->.*?<!--/ux-\1-->\n?', '', s, flags=re.S)
    return s


def first_lede_end(s):
    i = s.find('<p class="lede-sub">')
    if i < 0: return -1
    return s.find('</p>', i) + 4


def page(slug):
    p = f'{R}/psy/{slug}.html'
    if not os.path.isfile(p): print('missing', slug); return
    s = strip_blocks(open(p, encoding='utf-8').read())
    hs = HELP.get(slug.split('/')[-1]) if slug.startswith('topics/') else None
    sh = SHORT.get(slug)
    # عنوان پرسشی (فقط صفحه‌های آزمایشی): متن عنوان قدیم زیرعنوان می‌شود
    if sh:
        m = re.search(r'<h1>(.*?)</h1>', s, re.S)
        if m:
            s = s[:m.start()] + f'<h1>{E(sh["h1"])}</h1><!--ux-sub--><p class="ux-sub">{E(sh["sub"])}</p><!--/ux-sub-->' + s[m.end():]
        s = s.replace('(بخش‌های اول تا سوم؛ عنوان فایل بخش دوم: «معمای پیچیدهٔ هوس»)', '(بخش‌های اول تا سوم)')
        s = s.replace('نُه «نکتهٔ عملی» روی اسلایدها، در', 'نُه نکتهٔ عملی، در')
    elif slug in Q:
        i = s.find('<h1')
        if i > 0: s = s[:i] + f'<!--ux-q--><p class="ux-q">پرسش این صفحه: {E(Q[slug])}</p><!--/ux-q-->' + s[i:]
    # در یک نگاه
    if hs or sh:
        body = ''
        if sh:
            body += '<ol>' + ''.join(f'<li>{E(x)}</li>' for x in sh['lines']) + '</ol>'
            body += f'<p class="ex"><b>مثال:</b> {E(sh["ex"])}</p>'
        if hs:
            body += f'<p><b>کار امروز:</b> {E(hs[1][0])}</p>'
        body += '<p class="go">' + ('<a href="#help">سه قدم کامل و اینکه کی سراغ متخصص بروم ↓</a> · ' if hs else '') + 'متن کامل در ادامه است؛ لازم نیست همه را یک‌جا بخوانی.</p>'
        box = f'<!--ux-glance-->{CSS}<section class="ux-glance" aria-labelledby="ux-g-h"><h2 id="ux-g-h">{"جواب کوتاه" if sh else "در یک نگاه"}</h2>{body}</section><!--/ux-glance-->'
        j = first_lede_end(s)
        if j > 0: s = s[:j] + box + s[j:]
    # قدم بعدی
    k = s.find('<section class="nextbox"')
    if k > 0:
        m = re.search(r'<a href="([^"]+)"[^>]*><i></i>([^<]+)</a>', s[k:])
        if m:
            nb = (f'<!--ux-next-->{CSS if not (hs or sh) else ""}<p class="ux-next">قدم بعدی: '
                  f'<a href="{m.group(1)}">{m.group(2)} ←</a></p><!--/ux-next-->')
            w = s.rfind('<div class="nd-', 0, k)
            at = w if w > 0 and k - w < 40 else k
            s = s[:at] + nb + s[at:]
    # ارجاع‌های اسلایدی، جز در فهرست منابع
    out = []
    for line in s.split('\n'):
        if 'id="r-' not in line:
            line = re.sub(r'\s?\((?:اسلاید|اسلایدهای)(?:\s[۰-۹0-9]+(?:\s*(?:،|و|تا|-|–)\s*[۰-۹0-9]+)*)?\)', '', line)
        out.append(line)
    s = '\n'.join(out)
    open(p, 'w', encoding='utf-8').write(s)


slugs = sorted({os.path.relpath(p, f'{R}/psy')[:-5] for p in glob.glob(f'{R}/psy/topics/*.html') + glob.glob(f'{R}/psy/lessons/*.html')})
slugs = [x for x in slugs if 'http-equiv="refresh"' not in open(f'{R}/psy/{x}.html', encoding='utf-8').read(3000)]
for sl in slugs: page(sl)

# کمک فوری: برای ایران و بیرون از ایران (بلافاصله زیر عنوان h1 تا در موبایل هم بالای خط تا باشد)
NOW = ('<!--ux-now--><section id="now" style="margin:10px 0 20px;padding:14px 16px;border:2px solid var(--err,#b3261e);border-radius:14px;background:color-mix(in srgb,var(--err,#b3261e) 6%,var(--surface,#fff));line-height:1.9">'
       '<h2 style="margin:0 0 6px;font-size:1.08rem;color:var(--err,#b3261e)">کمک فوری، همین حالا</h2>'
       '<p style="margin:0 0 6px">اگر در خطری یا فکر آسیب به خودت داری، تنها نمان. با یک نفر مورد اعتماد حرف بزن و یکی از این شماره‌ها را بگیر:</p>'
       '<ul style="margin:0;padding-inline-start:1.2em">'
       '<li><b>ایران:</b> اورژانس ۱۱۵ · اورژانس اجتماعی ۱۲۳ · صدای مشاور بهزیستی ۱۴۸۰</li>'
       '<li><b>اروپا:</b> اورژانس <span dir="ltr">112</span> · <b>هلند:</b> <span dir="ltr">113</span> · <b>آلمان:</b> <span dir="ltr">0800 111 0 111</span> · <b>بریتانیا:</b> <span dir="ltr">116 123</span> · <b>آمریکا/کانادا:</b> <span dir="ltr">988</span></li>'
       '<li><b>کشورهای دیگر:</b> <a href="https://findahelpline.com" rel="noopener" lang="en" dir="ltr" style="color:var(--primary,#0a6b60);font-weight:700;text-decoration:underline">findahelpline.com</a></li>'
       '</ul></section><!--/ux-now-->')
p = f'{R}/psy/topics/crisis.html'; s = strip_blocks(open(p, encoding='utf-8').read())
m_h1 = re.search(r'<h1[^>]*>.*?</h1>', s, re.S)
if m_h1:
    s = s[:m_h1.end()] + NOW + s[m_h1.end():]
else:
    i = s.find('<h1'); s = s[:i] + NOW + s[i:]
open(p, 'w', encoding='utf-8').write(s)

# پروندهٔ خودشیفتگی: برای کسی که لینک را از شریک یا خانواده گرفته
PART = ('<!--ux-partner--><aside style="margin:14px 0;padding:12px 16px;border-inline-start:4px solid var(--primary,#0a6b60);border-radius:10px;background:var(--surface-subtle,#f4f1ea);line-height:1.95">'
        '<b>این لینک را کسی برایت فرستاده؟</b> این صفحه کسی را متهم یا برچسب‌گذاری نمی‌کند. رفتارها را می‌سنجد، نه آدم‌ها را، و به هر دو طرف رابطه کمک می‌کند. '
        'شاید فرستنده فقط می‌خواهد دربارهٔ یک الگو با هم حرف بزنید. <a href="tools/control-check.html">آزمون دوطرفه</a> را می‌شود با هم پر کرد.</aside><!--/ux-partner-->')
p = f'{R}/psy/narcissism.html'; s = strip_blocks(open(p, encoding='utf-8').read())
k = s.find('<section class="quick"')
assert k > 0, 'narcissism anchor'
s = s[:k] + PART + s[k:]; open(p, 'w', encoding='utf-8').write(s)
print(f'psy ux: {len(slugs)} pages, crisis + narcissism boxes')


# ---- دو صفحهٔ اعتماد: «چطور ساخته می‌شود» و «منابع روان‌شناسی» ----
_tix = open(f'{R}/psy/tools/index.html', encoding='utf-8').read()
CRUMBS_CSS = re.search(r'<style id="ds-crumbs-css">.*?</style>', _tix, re.S).group(0)


def shell(fn, title, desc, crumb, body):
    head = ('<!doctype html>\n<html lang="fa" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data:; font-src \'self\'; connect-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            f'<title>{E(title)} | ویکی روان‌شناسی | دانش‌سرا</title>\n<meta name="description" content="{E(desc)}">\n'
            '<link rel="stylesheet" href="../core/fonts/fonts.css">\n<link rel="stylesheet" href="../core/design/tokens.css">\n'
            '<style>body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--f-body,Vazirmatn,Tahoma,sans-serif);font-size:17px;line-height:2}'
            '.pg{max-width:46em;margin:0 auto;padding:24px 18px 60px}.pg h1{font-size:clamp(1.8rem,4.5vw,2.5rem);line-height:1.4;margin:10px 0 12px}'
            '.pg h2{font-size:1.25rem;margin:30px 0 8px}.pg .lead{font-size:1.08rem;color:var(--ink-2)}'
            '.pg table{width:100%;border-collapse:collapse;font-size:.93rem;margin:8px 0}.pg th,.pg td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:start;vertical-align:top}'
            '.pg th{color:var(--ink-3);font-weight:600}.pg a{color:var(--primary,#0a6b60)}.pg .ltr{direction:ltr;unicode-bidi:isolate}'
            '.pg .note{padding:12px 16px;border-radius:12px;background:var(--surface-subtle,#f1ede6);font-size:.95rem}</style>\n</head>\n<body>\n' +
            CRUMBS_CSS + '<nav class="ds-crumbs" aria-label="مسیر صفحه"><a href="../index.html">دانش‌سرا</a><i>›</i><a href="../index.html#rings">لایهٔ علم</a><i>›</i>'
            f'<a href="./">ویکی روان‌شناسی</a><i>›</i><b>{E(crumb)}</b></nav><script src="../core/nav.js" defer></script>\n')
    open(f'{R}/psy/{fn}', 'w', encoding='utf-8').write(head + f'<main class="pg"><article>\n{body}\n</article></main>\n</body></html>\n')


shell('about.html', 'این ویکی چطور ساخته می‌شود؟', 'چه کسی ویکی روان‌شناسی دانش‌سرا را می‌نویسد، از چه منبع‌هایی، چه کسی بازبینی می‌کند و چطور اشکال را گزارش کنیم.', 'چطور ساخته می‌شود', '''
<h1>این ویکی چطور ساخته می‌شود؟</h1>
<p class="lead">کوتاه: یک نفر می‌نویسد، هر ادعا منبع دارد، و هنوز متخصص روان‌شناسی همهٔ صفحه‌ها را بازبینی نکرده است. برای همین این صفحه‌ها آموزش عمومی‌اند، نه تشخیص یا درمان.</p>
<h2>چه کسی می‌نویسد؟</h2>
<p>مریم جابری ویکی را می‌نویسد و ویرایش می‌کند. پایهٔ بیشتر صفحه‌ها سخنرانی‌ها، کارگاه‌ها و کتاب‌هایی است که دکتر آذرخش مکری در کلاس‌هایش معرفی کرده است. نام کلاس و منبع هر صفحه پایین همان صفحه آمده است.</p>
<h2>از چه منبع‌هایی؟</h2>
<p>هر ادعای مهم شمارهٔ منبع دارد و منبع‌ها رده‌بندی می‌شوند: از مرور نظام‌مند و کتاب درسی تا یک مقاله یا یک سخنرانی. جایی که پژوهشگرها با هم اختلاف دارند، دیدگاه‌ها کنار هم می‌آیند. فهرست منبع‌های عمومی که برای خواندن بیشتر پیشنهاد می‌کنیم در <a href="sources-guide.html">منابع روان‌شناسی</a> است.</p>
<h2>چه کسی بازبینی می‌کند؟</h2>
<p>در حال جذب دو سه روان‌شناس برای بازبینی صفحه‌های حساس هستیم: خودشیفتگی و کنترل، خشونت، تروما، بحران و سلامت روان. نام بازبین و تاریخ بازبینی زیر هر صفحه‌ای که بازبینی شود می‌آید.</p>
<h2>سه قاعده</h2>
<ul><li><b>رفتار به‌جای برچسب:</b> هیچ صفحه یا ابزاری به کسی برچسب نمی‌زند.</li><li><b>هر عدد با منبع:</b> اگر یافته‌ای سست است، همین را می‌نویسیم.</li><li><b>هیچ داده‌ای جمع نمی‌شود:</b> ثبت‌نام لازم نیست و پاسخ ابزارها و پرسشنامه‌ها از دستگاه خودت بیرون نمی‌رود.</li></ul>
<h2>اشکالی دیدی؟</h2>
<p>اگر اشتباهی دیدی یا جایی نامفهوم بود، در <a href="https://github.com/MaryamJaberi/MaryamJaberi.github.io/issues" rel="noopener">صفحهٔ گزارش اشکال در GitHub</a> بنویس (حساب GitHub لازم است). نام صفحه و جملهٔ مورد نظر را بنویس.</p>
<p class="note">اگر همین حالا حالت خیلی بد است، <a href="topics/crisis.html#now">شماره‌های کمک فوری</a> را ببین.</p>''')

SRC = [  # نام، نشانی، به چه کاری می‌آید، نکته
    ('متن پایه و تعریف‌ها', [
        ('OpenStax Psychology', 'https://openstax.org/details/books/psychology-2e', 'کتاب درسی کامل و رایگان روان‌شناسی پایه', 'مجوز CC BY: با ذکر منبع می‌شود ترجمه و بازنویسی کرد'),
        ('Noba Project', 'https://nobaproject.com', 'بیش از صد درس کوتاه به قلم روان‌شناسان شناخته‌شده', 'فقط استفادهٔ غیرتجاری، با همان مجوز'),
        ('واژه‌نامهٔ APA', 'https://dictionary.apa.org', 'تعریف دقیق اصطلاح‌ها', 'رایگان؛ برای یکدست‌کردن اصطلاح‌ها'),
        ('Simply Psychology', 'https://www.simplypsychology.org', 'توضیح ساده نظریه‌ها برای دانشجو', 'برای فهم سریع؛ منبع نهایی نیست'),
        ('دانشنامهٔ فلسفهٔ استنفورد', 'https://plato.stanford.edu', 'پل به فلسفهٔ ذهن و اخلاق', 'مقاله‌های داوری‌شده'),
    ]),
    ('پژوهش و سلامت روان', [
        ('PubMed Central', 'https://pmc.ncbi.nlm.nih.gov', 'متن کامل رایگان مقاله‌های پزشکی و روان‌شناسی', 'کیفیت مقاله‌ها یکسان نیست'),
        ('Cochrane Library', 'https://www.cochranelibrary.com', 'مرور نظام‌مند درمان‌ها', 'از محکم‌ترین شواهد دربارهٔ اثر درمان'),
        ('NIMH', 'https://www.nimh.nih.gov', 'توضیح اختلال‌ها و درمان‌ها', 'مؤسسهٔ ملی سلامت روان آمریکا'),
        ('سازمان جهانی بهداشت', 'https://www.who.int/health-topics/mental-health', 'آمار و راهنمای جهانی سلامت روان', ''),
        ('PsyArXiv', 'https://psyarxiv.com', 'پیش‌چاپ پژوهش‌های تازه', 'هنوز داوری نشده؛ با احتیاط'),
    ]),
    ('منبع‌های فارسی', [
        ('پرتال جامع علوم انسانی', 'https://ensani.ir', 'مقاله‌های فارسی با دسته‌بندی موضوعی', 'سراغ مقاله‌های علمی‌پژوهشی برو، نه مجله‌های عمومی'),
        ('SID', 'https://www.sid.ir', 'پایگاه مقاله‌های علمی ایران', 'بسیاری با متن کامل'),
        ('مجلهٔ روان‌پزشکی و روان‌شناسی بالینی ایران', 'https://ijpcp.iums.ac.ir', 'پژوهش‌های بالینی دربارهٔ ایران', 'مجلهٔ داوری‌شده'),
        ('سیویلیکا', 'https://civilica.com', 'مقاله‌های همایشی', 'کیفیت یکسان نیست'),
        ('مگیران و نورمگز', 'https://www.magiran.com', 'آرشیو مجله‌های فارسی', 'بخشی پولی است'),
    ]),
]
rows = ''
for g, items in SRC:
    rows += f'<h2>{E(g)}</h2><table><thead><tr><th>منبع</th><th>به چه کاری می‌آید</th><th>نکته</th></tr></thead><tbody>'
    rows += ''.join(f'<tr><td><a href="{u}" rel="noopener">{E(n)}</a></td><td>{E(w)}</td><td>{E(c)}</td></tr>' for n, u, w, c in items)
    rows += '</tbody></table>'
shell('sources-guide.html', 'منابع روان‌شناسی', 'منبع‌های خارجی و فارسی روان‌شناسی برای خواندن بیشتر، با کاربرد و درجهٔ احتیاط هر کدام.', 'منابع روان‌شناسی', f'''
<h1>منابع روان‌شناسی</h1>
<p class="lead">این ویکی جای این سایت‌ها را نمی‌گیرد؛ پلی است به آن‌ها. برای عمق بیشتر از این‌ها شروع کن.</p>
<p class="note"><b>برای هر موضوع:</b> تعریف را از واژه‌نامهٔ APA بگیر، توضیح را از OpenStax یا Noba، شواهد را از PubMed Central یا Cochrane، و وضعیت ایران را از SID و پرتال علوم انسانی.</p>
{rows}
<p style="margin-top:28px"><a href="about.html">این ویکی چطور ساخته می‌شود؟</a></p>''')
print('psy about + sources-guide')
