# -*- coding: utf-8 -*-
"""Build unified discipline-aligned hubs for Layers 2, 3, 4 and the standalone People's Help section:
  - iran/index.html      (Layer 2: Science about Iran by 11 disciplines + Iran cross-links + Iran Library)
  - iran/problems.html   (Layer 3: Today's Problems & Harms by 11 disciplines + missing-science gaps + Crisis Library)
  - sakht/fields.html    (Layer 4: Solutions, Specialists & Day-After by 11 disciplines + Transition Library)
  - core/hamyari.html    (Standalone bottom section: People's Help, Must-Know Data, Mutual Aid & Problem Intake)
Run: python build/discipline_hubs.py
"""
import os, json, glob, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
fa_year = lambda y: str(y).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
load = lambda p: json.load(open(p, encoding='utf-8'))

def cut_word(text, limit=175):
    s = re.sub(r'\s+', ' ', str(text or '')).strip()
    if len(s) <= limit:
        return s
    return s[:limit].rsplit(' ', 1)[0].rstrip('،؛:. ') + '…'

# ── Shared 15-Discipline Scientific Spine (7 active wikis + 8 gap sciences demanded by Iran's problems & constitution) ──
DISCIPLINES = [
    {'id': 'psy',    'name': 'روان‌شناسی',             'color': '#0A6B60', 'has_l1': True,  'l1_url': '../psy/',                           'desc': 'ذهن، هیجان، تروما، عادت، روابط و سلامت روان'},
    {'id': 'soc',    'name': 'جامعه',                  'color': '#1F5E78', 'has_l1': True,  'l1_url': '../soc/',                           'desc': 'اعتماد اجتماعی، کنش جمعی، نابرابری، نهادها و نظریهٔ بازی'},
    {'id': 'phil',   'name': 'فلسفه',                  'color': '#6A4C93', 'has_l1': True,  'l1_url': '../phil/',                          'desc': 'اخلاق، آزادی، عدالت، فلسفهٔ سیاسی و نقد ایدئولوژی'},
    {'id': 'tarikh', 'name': 'تاریخ و ایران‌شناسی',    'color': '#8A5A2B', 'has_l1': True,  'l1_url': '../tarikh/',                        'desc': 'تبارشناسی قدرت، مشروطه، آبان ۹۸، جنگ‌ها و تاریخ معاصر'},
    {'id': 'tabar',  'name': 'تبار و ژنتیک',           'color': '#2E7D5B', 'has_l1': True,  'l1_url': '../tabar/',                         'desc': 'وراثت، ژنتیک جمعیت، تکامل انسان و سلامت ژنتیکی'},
    {'id': 'zaban',  'name': 'زبان و نشانه',           'color': '#4F776A', 'has_l1': True,  'l1_url': '../zaban/',                         'desc': 'نشانه‌شناسی، زبان، رسانه، پروپاگاندا و ساخت معنا'},
    {'id': 'myth',   'name': 'اسطوره‌ها و الگوهای کهن','color': '#7A543E', 'has_l1': True,  'l1_url': '../soc/entries.html#myth-patterns', 'desc': 'الگوهای کهن، ذهن جمعی، ترس‌ها و روایت قدرت'},
    {'id': 'econ',   'name': 'اقتصاد، مالیه و معیشت',         'color': '#B45309', 'has_l1': False, 'l1_url': None,                                'desc': 'تورم، فقر، بودجهٔ شفاف، استقلال بانک مرکزی، رانت نفتی و فساد ساختاری (لازم برای قانون اساسی)'},
    {'id': 'env',    'name': 'محیط‌زیست، آب و عدالت بین‌نسلی','color': '#2B6E5C', 'has_l1': False, 'l1_url': None,                                'desc': 'بحران آب، فرونشست، آلودگی هوا، ناترازی انرژی و حق نسل‌های آینده (لازم برای قانون اساسی)'},
    {'id': 'law',    'name': 'حقوق، قضا و قانون اساسی',       'color': '#7B341E', 'has_l1': False, 'l1_url': None,                                'desc': 'حقوق اساسی تطبیقی، تفکیک قوا، دادرسی عادلانه، حقوق زنان و عدالت انتقالی (لازم برای قانون اساسی)'},
    {'id': 'health', 'name': 'سلامت و درمان',                 'color': '#355C7D', 'has_l1': False, 'l1_url': None,                                'desc': 'نظام درمان، دارو، بیمارستان، بهداشت عمومی و سلامت جسمی و روانی'},
    {'id': 'edu',    'name': 'آموزش، دانشگاه و پژوهش',        'color': '#4A6FA5', 'has_l1': False, 'l1_url': None,                                'desc': 'مدارس، دانشگاه آزاد، سواد علمی و بازگرداندن سرمایهٔ علمی و نخبگان'},
    {'id': 'intl',   'name': 'روابط بین‌الملل، دفاع و امنیت مدنی','color': '#5B4B6B','has_l1': False, 'l1_url': None,                              'desc': 'سیاست خارجی، تحریم، پیشگیری از جنگ و کنترل مدنیِ نیروهای مسلح (لازم برای قانون اساسی)'},
    {'id': 'tech',   'name': 'فناوری، حریم خصوصی و حقوق دیجیتال','color': '#2E5A88','has_l1': False, 'l1_url': None,                                'desc': 'اینترنت آزاد، منع شنود بی‌حکم، شفافیت داده‌های دولتی و امنیت دیجیتال (لازم برای قانون اساسی)'},
    {'id': 'policy', 'name': 'سیاست‌گذاری و سنجش عواقب قانون','color': '#6D4C41','has_l1': False,'l1_url': None,                             'desc': 'ارزیابی علمی پیشینی عواقب اقتصادی، اجتماعی و روانی هر قانون و سیاست پیش از تصویب (لازم برای قانون اساسی)'},
]
DISC_MAP = {d['id']: d for d in DISCIPLINES}

CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: blob:; font-src \'self\'; connect-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'">'

SHARED_CSS = '''
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink)}
main.wrap{padding-block:var(--s6) var(--s16)}
h1{font-size:clamp(1.7rem,4vw,2.4rem);margin:0 0 var(--s2);line-height:1.3}
.lead{color:var(--ink-2);max-width:74ch;line-height:1.9;margin:0 0 var(--s5)}
.pill-bar{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 var(--s6)}
.pill-bar a,.pill-bar button{font:inherit;font-size:.82rem;min-height:36px;padding:5px 13px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);text-decoration:none;cursor:pointer;display:inline-flex;align-items:center;gap:6px;flex:none}
.pill-bar a:hover,.pill-bar button:hover{border-color:var(--primary);color:var(--primary)}
@media (max-width:720px){
  .pill-bar{flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;padding-bottom:6px;margin-bottom:var(--s4);scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .pill-bar::-webkit-scrollbar{display:none}
  .disc-sec{padding:14px}
}
.pill-bar .gap-pill{border-style:dashed;color:var(--ink-2)}
.pill-bar b{font-size:.74rem;padding:0 7px;border-radius:999px;background:var(--surface-subtle);color:var(--ink-2)}
.disc-sec{margin:0 0 var(--s6);padding:var(--s5);border-radius:16px;border:1px solid var(--line);border-inline-start:5px solid var(--dc,var(--primary));background:var(--surface);scroll-margin-top:68px}
.disc-sec.is-gap{border-style:dashed;border-inline-start-style:solid;background:color-mix(in srgb,var(--dc,var(--primary)) 4%,var(--paper))}
.disc-h{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:8px;margin:0 0 var(--s3)}
.disc-h h2{margin:0;font-size:1.22rem;color:var(--ink);display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.badge{font-size:.73rem;font-weight:700;padding:2px 10px;border-radius:999px;background:color-mix(in srgb,var(--dc,var(--primary)) 12%,var(--paper));color:var(--dc,var(--primary))}
.badge.gap{background:color-mix(in srgb,var(--warn) 14%,var(--surface));color:var(--warn);border:1px dashed color-mix(in srgb,var(--warn) 48%,var(--line))}
.disc-sub{margin:0 0 var(--s3);font-size:.88rem;color:var(--ink-2);line-height:1.8}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:10px}
.card{display:grid;gap:6px;align-content:start;padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;transition:border-color .15s}
a.card:hover{border-color:var(--dc,var(--primary));text-decoration:none}
a.card:hover *{text-decoration:none}
.card h3{margin:0;font-size:.95rem;line-height:1.5;color:var(--ink)}
.card p{margin:0;font-size:.83rem;line-height:1.8;color:var(--ink-2)}
.card .meta{font-size:.75rem;color:var(--ink-3);display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.tag{font-size:.72rem;padding:1px 8px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-2);background:var(--surface)}
.grade{font-weight:700;color:#fff;padding:1px 8px;border-radius:999px;font-size:.7rem}
.gA{background:var(--ok)}.gB{background:var(--primary)}.gC{background:var(--warn)}.gD{background:var(--err)}
.gap-box{padding:12px 15px;border-radius:10px;border:1px dashed color-mix(in srgb,var(--warn) 50%,var(--line));background:color-mix(in srgb,var(--warn) 7%,var(--surface));font-size:.86rem;line-height:1.85;color:var(--ink-2)}
.gap-box b{color:var(--ink)}
details.more{margin-top:10px}
details.more summary{cursor:pointer;font-size:.84rem;font-weight:600;color:var(--primary);padding:4px 0}
.chip-links{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.chip-links a{font-size:.8rem;padding:3px 11px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink);text-decoration:none}
.chip-links a:hover{border-color:var(--primary);color:var(--primary)}
.tool-strip{display:flex;flex-wrap:wrap;gap:8px;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--surface-subtle);margin:0 0 var(--s6);align-items:center}
.tool-strip span{font-size:.8rem;font-weight:700;color:var(--ink-2)}
.tool-strip a{font-size:.8rem;padding:4px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);text-decoration:none}
.tool-strip a:hover{border-color:var(--primary);color:var(--primary)}
.lib-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:8px}
.lib-item{padding:10px 13px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font-size:.83rem;line-height:1.7}
.lib-item b{display:block;color:var(--ink);margin-bottom:2px}
.lib-item small{color:var(--ink-3)}
'''

# ── Load shared datasets ──
iran_notes = [load(p) for p in sorted(glob.glob(f'{R}/iran/*.json'))]
lib_data = load(f'{R}/data/library/library.json')
lib_items = lib_data['items']
problems_data = load(f'{R}/data/simorgh/problems.json')['problems']
flows = [load(p) for p in sorted(glob.glob(f'{R}/data/flows/*.json')) if not os.path.basename(p).startswith('_')]
sakht_data = load(f'{R}/data/sakht/sakht.json')
day_data = load(f'{R}/data/sakht/day.json')
work_data = load(f'{R}/data/sakht/work.json')

# Load Iran-specific concepts from wikis
iran_concepts_by_disc = {d['id']: [] for d in DISCIPLINES}
for w in ('psy', 'soc', 'phil', 'tabar', 'tarikh'):
    for p in sorted(glob.glob(f'{R}/data/{w}/concepts/*.json')):
        c = load(p)
        if c.get('kind') not in ('concept', 'subfield'):
            continue
        tfa = (c.get('title') or {}).get('fa', '')
        sfa = ((c.get('summary') or {}).get('fa') or '')
        slug = c['id'].split(':')[1]
        if not (c.get('iran') or 'iran' in slug or 'ایران' in tfa or 'آبان' in tfa or 'مشروطه' in tfa or 'قاجار' in tfa or 'صفوی' in tfa or 'پهلوی' in tfa):
            continue
        url = f'../{w}/entries.html#{slug}'
        # Classify into 11 disciplines accurately
        disc = w
        if 'اسطوره' in tfa or 'شاهنامه' in tfa or 'myth' in slug:
            disc = 'myth'
        elif any(k in tfa for k in ('اینترنت', 'فیلتر', 'شنود', 'دیجیتال', 'سایبری', 'الگوریتم')):
            disc = 'tech'
        elif any(k in tfa for k in ('ارزیابی اثر', 'سیاست‌گذاری عمومی', 'طراحی مکانیزم', 'حکمرانی')):
            disc = 'policy'
        elif any(k in tfa for k in ('زبان', 'رسانه', 'تلگرام', 'مطبوعات', 'سخن')):
            disc = 'zaban'
        elif any(k in tfa for k in ('تورم', 'اقتصاد', 'نفت', 'قیمت', 'فقر', 'بازار', 'مالیات', 'فساد')):
            disc = 'econ'
        elif any(k in tfa for k in ('آب', 'محیط', 'اقلیم', 'انرژی', 'خاک')):
            disc = 'env'
        elif any(k in tfa for k in ('قانون', 'دادگاه', 'قضا', 'حقوق', 'کیفری', 'عدالت انتقالی')):
            disc = 'law'
        elif any(k in tfa for k in ('دیپلماسی', 'تحریم', 'سیاست خارجی', 'امنیت ملی', 'ارتش', 'نظامی')):
            disc = 'intl'
        elif any(k in tfa for k in ('آموزش', 'مدرسه', 'دانشگاه', 'پژوهش', 'سواد')):
            disc = 'edu'
        elif any(k in tfa for k in ('درمان', 'بهداشت', 'سلامت', 'پزشک', 'بیمارستان')):
            disc = 'health'
        iran_concepts_by_disc[disc].append({'t': tfa, 's': sfa[:160], 'u': url, 'w': w})

# Classify the 41 iran/*.json statistical notes into the 15 disciplines by EXACT slug (zero misclassifications!)
IRAN_NOTE_DISC = {
    'aces-prevalence': 'psy', 'child-sexual-abuse': 'psy', 'drug-use-disorders': 'psy',
    'happiness-rank': 'psy', 'mental-disorder-prevalence': 'psy', 'suicide-rate': 'psy',
    'consanguinity': 'tabar', 'genetic-heterogeneity': 'tabar', 'iranome': 'tabar',
    'steppe-ancestry': 'tabar', 'thalassemia-screening': 'tabar', 'zagros-neolithic': 'tabar',
    'cost-of-living-2026': 'econ', 'gini': 'econ', 'inflation': 'econ', 'poverty-rate': 'econ',
    'air-pollution-deaths': 'env', 'electricity-deficit': 'env', 'groundwater-depletion': 'env',
    'lake-urmia': 'env', 'land-subsidence': 'env', 'tehran-water-2025': 'env', 'zagros-oak-decline': 'env',
    'child-marriage': 'law', 'corruption-perceptions': 'law', 'executions-2025': 'law', 'violence-against-women': 'law',
    'emigration': 'health', 'road-deaths': 'health',
    'out-of-school-children': 'edu',
    'internet-shutdown-2026': 'tech',
    'press-freedom': 'zaban',
    'world-heritage': 'tarikh',
    'child-labour': 'soc', 'deserted-villages': 'soc', 'fertility': 'soc',
    'political-attitudes-2026': 'soc', 'religiosity': 'soc', 'social-trust': 'soc',
    'urbanization': 'soc', 'values-shift': 'soc',
}
iran_notes_by_disc = {d['id']: [] for d in DISCIPLINES}
for n in iran_notes:
    slug = n['id'].split(':')[1]
    disc = IRAN_NOTE_DISC.get(slug, n.get('domain', 'soc'))
    if disc not in iran_notes_by_disc:
        disc = 'soc'
    iran_notes_by_disc[disc].append(n)

# Classify Iran-relevant library items (books, lectures, papers)
iran_lib = [it for it in lib_items if any(k in (it.get('t', '') + ' ' + it.get('shelf', '')) for k in ('ایران', 'مشروطه', 'قاجار', 'صفوی', 'پهلوی', 'انقلاب', 'تهران', 'آذربایجان', 'کرد', 'خراسان', 'بلوچ', 'iran', 'modern-'))]

# ══════════════════════════════════════════════════════════════════════════════
# 1. BUILD LAYER 2: iran/index.html
# ══════════════════════════════════════════════════════════════════════════════
def build_iran_layer2():
    pills = []
    secs = []
    for d in DISCIPLINES:
        did = d['id']
        notes = iran_notes_by_disc[did]
        concepts = iran_concepts_by_disc[did]
        total = len(notes) + len(concepts)
        is_gap = (total == 0) or (not d['has_l1'] and len(notes) < 2)
        pills.append(
            f'<a href="#d-{did}" class="{"gap-pill" if is_gap else ""}">'
            f'{E(d["name"])}<b>{fa(total) if total else "جای خالی"}</b></a>'
        )

        cards_html = []
        if did == 'env':
            cards_html.append(
                '<a class="card" href="climate.html" style="border-color:var(--dc)">'
                '<div class="meta"><span class="grade gA">پروندهٔ تعاملی · جدید</span><span class="tag">۳ ابزار زنده + FAO / Madani</span></div>'
                '<h3>طبیعت، اقلیم و ورشکستگی آبی ایران ←</h3>'
                '<p>آزمون سهم واقعی کشاورزی از آب، ۵ زخم اقلیمی (فرونشست، ارومیه، زاگرس، ریزگرد، برق) و شبیه‌ساز توازن آب و معیشت کشاورز.</p></a>'
            )
            cards_html.append(
                '<a class="card" href="energy-grid.html" style="border-color:var(--dc)">'
                '<div class="meta"><span class="grade gA">پروندهٔ تعاملی · جدید</span><span class="tag">۳ ابزار زنده + ناترازی برق و گاز</span></div>'
                '<h3>ناترازی برق و گاز، خاموشی کارگاه‌ها و نقشهٔ نجات انرژی ←</h3>'
                '<p>محاسبه‌گر خسارت خاموشی، پارادوکس انرژی و مازوت‌سوزی، و شبیه‌ساز نجات شبکه با خورشیدی و عایق‌سازی.</p></a>'
            )
        if did == 'econ':
            cards_html.append(
                '<a class="card" href="economy-banks.html" style="border-color:var(--dc)">'
                '<div class="meta"><span class="grade gA">پروندهٔ تعاملی · جدید</span><span class="tag">۳ ابزار زنده + سپر ۹۰ روزه</span></div>'
                '<h3>تورم، بانک‌های ناتراز، صندوق‌های بازنشستگی و سپر معیشت ←</h3>'
                '<p>شبیه‌ساز آب‌رفتنِ قدرت خرید، موتور ۴ ضلعی تورم و صندوق‌ها، و نقشهٔ حفاظت از سپرده‌های مردم عادی در روزِ بعد.</p></a>'
            )
        for n in notes:
            slug = n['id'].split(':')[1]
            g = n.get('grade', 'C')
            cards_html.append(
                f'<a class="card" href="entries.html#{E(slug)}">'
                f'<div class="meta"><span class="grade g{E(g)}">کیفیت {E(g)}</span>'
                f'<span class="tag">آمار ایران · {E(str(n.get("year") or ""))}</span></div>'
                f'<h3>{E((n.get("question") or {}).get("fa", ""))}</h3>'
                f'<p>{E(cut_word((n.get("finding") or {}).get("fa", ""), 175))}</p></a>'
            )

        shown_concepts = concepts[:6]
        more_concepts = concepts[6:]
        for c in shown_concepts:
            cards_html.append(
                f'<a class="card" href="{E(c["u"])}">'
                f'<div class="meta"><span class="tag">مدخل علمی دربارهٔ ایران</span></div>'
                f'<h3>{E(c["t"])}</h3>'
                f'<p>{E(cut_word(c["s"], 160))}</p></a>'
            )

        body = ''
        if cards_html:
            body += f'<div class="grid">{"".join(cards_html)}</div>'
        if more_concepts:
            body += (
                f'<details class="more"><summary>نمایش {fa(len(more_concepts))} مدخل دیگرِ ایران در {E(d["name"])} ▾</summary>'
                f'<div class="chip-links">'
                + ''.join(f'<a href="{E(c["u"])}">{E(c["t"])}</a>' for c in more_concepts)
                + '</div></details>'
            )
        if is_gap:
            need_msg = (
                f'در رشتهٔ <b>{E(d["name"])}</b> هنوز دادهٔ آماریِ کافی در لایهٔ ایران ثبت نشده'
                + (' (و ویکی پایهٔ این رشته هم در لایهٔ ۱ هنوز جای خالی دارد).' if not d['has_l1'] else '.')
                + ' <a href="../core/hamyari.html#intake">یادداشت داده یا منبع برای این جای خالی ←</a>'
            )
            body += f'<div class="gap-box" style="margin-top:10px">{need_msg}</div>'

        body += (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../core/library.html?disc={did}#needs">📚 قفسه و جاهای خالی ({E(d["name"])}) ←</a>'
            f'<a href="../core/library.html?disc={did}#talent">👥 متخصصان مورد نیاز و معرفی ({E(d["name"])}) ←</a>'
            f'</div>'
        )
        l1_link = f'<a class="tag" href="{E(d["l1_url"])}" style="text-decoration:none">ویکی پایه در لایهٔ ۱ ←</a>' if d['has_l1'] else '<span class="badge gap">جای خالی در لایهٔ ۱</span>'
        secs.append(
            f'<section class="disc-sec{" is-gap" if is_gap else ""}" id="d-{did}" style="--dc:{d["color"]}">'
            f'<div class="disc-h"><h2>{E(d["name"])} <span class="badge">{fa(len(notes))} آمار · {fa(len(concepts))} مدخل</span></h2>{l1_link}</div>'
            f'<p class="disc-sub">{E(d["desc"])} در واقعیت امروز و تاریخ ایران.</p>'
            f'{body}</section>'
        )

    # Cross-discipline links in Iran section
    links_sec = f'''
<section class="disc-sec" id="d-links" style="--dc:#0A6B60">
  <div class="disc-h"><h2>ارتباط علم‌ها در ایران و نقشهٔ جاهای خالی</h2><span class="badge">پیوند میان‌رشته‌ای</span></div>
  <p class="disc-sub">داده‌های ایران جدا از هم نیستند: مثلاً فشار اقتصادی (اقتصاد) به فرسودگی روانی و آسیب کودکی (روان‌شناسی) وصل است و آن هم به بی‌اعتمادی اجتماعی (جامعه) و بحران نهادها (حقوق). اینجا می‌توانی هم پیوند این رشته‌ها را ببینی و هم جاهای خالی را پیدا کنی:</p>
  <div class="grid">
    <a class="card" href="../miyan/roots.html"><h3>زنجیره‌های علّیِ میان‌رشته‌ای در ایران ←</h3><p>چطور روان، زیست، اقتصاد و نهاد در ایران همدیگر را تقویت یا تضعیف می‌کنند.</p></a>
    <a class="card" href="../naghshe.html"><h3>نقشهٔ مسئلهٔ ایران ←</h3><p>پیوند ۲۴ بحران امروز با داده‌های ایران و مدخل‌های علمی.</p></a>
    <a class="card" href="problems.html"><h3>لایهٔ ۳: آسیب‌ها و اولویتِ علم‌های غایب ←</h3><p>ببین کدام مشکل‌های امروز ایران هنوز رشتهٔ علمیِ کامل در لایهٔ ۱ و ۲ ندارند.</p></a>
  </div>
</section>'''

    # Iran Library section
    lib_cards = ''.join(
        f'<div class="lib-item"><b>{E(it["t"])}</b>'
        f'<small>{E(it.get("a") or "منبع ثبت‌شده")} · {"درس‌گفتار" if it.get("kind")=="lecture" else "کتاب/مجموعه"}'
        + (f' · ردهٔ {fa(it["tier"])}' if it.get('tier') else '')
        + '</small></div>'
        for it in iran_lib[:18]
    )
    # Build coverage bar chart rows dynamically for all 15 disciplines
    cov_rows = []
    max_cov = max([len(iran_notes_by_disc[d['id']]) + len(iran_concepts_by_disc[d['id']]) for d in DISCIPLINES] + [1])
    for d in DISCIPLINES:
        did = d['id']
        tot = len(iran_notes_by_disc[did]) + len(iran_concepts_by_disc[did])
        pct = min(100, max(5 if tot else 2, round((tot / max_cov) * 100)))
        bc = d['color'] if tot >= 2 else '#B45309'
        lbl = f'{fa(tot)} مورد' if tot else 'جای خالی'
        cov_rows.append(
            f'<div class="ds-brow"><a href="#d-{did}" style="color:var(--ink);text-decoration:none;font-weight:600">{E(d["name"])}</a>'
            f'<span class="ds-btrack"><i class="ds-bfill" style="width:{pct}%;--bc:{bc}"></i></span>'
            f'<span class="ds-bval">{lbl}</span></div>'
        )

    lib_sec = f'''
<section id="ds-story-finale" class="ds-finale" aria-label="کتابخانه و دعوت به همکاری برای داده‌های ایران">
  <div class="ds-finale-top">
    <span class="ds-finale-kick">فصلِ پایانی · از داده‌های ایران تا حلِ گره‌ها و همکاری</span>
    <a class="ds-fbtn" style="min-height:32px;padding:3px 11px;font-size:.76rem" href="problems.html">فصل بعد: لایهٔ ۳ (مشکل‌های امروز ما) ←</a>
  </div>
  <h2>کدام عددهای ایران هنوز خالی‌اند و چطور با هم کاملشان کنیم؟</h2>
  <p class="ds-finale-lead">همانطور که در نمودار بالا دیدی، در ۸ رشتهٔ کلیدی (حقوق، اقتصاد، محیط‌زیست، سلامت، آموزش، فناوری، سیاست‌گذاری و روابط بین‌الملل) هنوز آمار و پژوهشِ کافی دربارهٔ ایران نداریم. فهرست چیزهایی که کم داریم اینجاست:</p>
  <div class="ds-finale-cta">
    <a class="ds-fbtn pri" href="../core/library.html?disc=econ#needs">📚 گزارش، کتاب و سخنرانی‌هایی که دربارهٔ ایران کم داریم</a>
    <a class="ds-fbtn" href="../core/library.html?disc=econ#talent">👥 معرفی پژوهشگر و متخصصِ داده‌های ایران</a>
    <a class="ds-fbtn" href="problems.html">ادامهٔ داستان: لایهٔ ۳ (مشکل‌های امروز ایران) ←</a>
  </div>
  <div id="d-library" data-ds-shelf data-scope="iran" data-title="قفسهٔ کتاب‌ها، جاهای خالی و متخصصانِ ایران"></div>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>علم دربارهٔ ایران (روایت داده‌ها به تفکیک ۱۵ رشتهٔ علمی) | دانش‌سرا</title>
<meta name="description" content="روایت تعاملی داده‌ها و پژوهش‌های ایران: آزمون زندهٔ حدس بزن، نمودار پوشش ۱۵ علم، آمارهای کیفی‌سنجی‌شده (A تا D)، کتابخانه و دعوت به همکاری.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}
.story-hero{{padding:20px 22px;border-radius:18px;border:1px solid color-mix(in srgb,#A8481A 30%,var(--line));background:linear-gradient(135deg,color-mix(in srgb,#A8481A 7%,var(--surface)),var(--surface));margin:0 0 var(--s4);display:grid;gap:10px}}
.guess-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:10px}}
.gcard{{padding:13px 15px;border-radius:13px;border:1px solid var(--line);background:var(--surface);display:grid;gap:8px;align-content:start}}
.gcard h4{{margin:0;font-size:.92rem;line-height:1.55;color:var(--ink)}}
.gcard input[type=range]{{width:100%;accent-color:#A8481A}}
.gcard .gval{{display:flex;justify-content:space-between;font-size:.82rem;font-weight:700;color:var(--ink-2)}}
.gcard .grev{{padding:9px 11px;border-radius:9px;background:color-mix(in srgb,#0A6B60 8%,var(--paper));border-inline-start:3px solid #0A6B60;font-size:.81rem;line-height:1.8;color:var(--ink-2)}}
</style>
</head><body data-ds-disc="iran">
<main class="wrap">
  <div class="story-hero">
    <span class="ds-act-kicker" style="--ac:#A8481A">لایهٔ ۲ · روایتِ تعاملیِ داده‌های ایران</span>
    <h1>علم دربارهٔ ایران: بینِ دو روایتِ افراطی، عددِ واقعی کجاست؟</h1>
    <p class="lead" style="margin:0">دربارهٔ ایران دو روایتِ پرسر‌وصدا در هواست: یکی همه‌چیز را بی‌عدد سیاه می‌کند و دیگری بحران‌ها را انکار می‌کند. اینجا به‌جای شعار، داستانِ ایران را از زبان <b>عددهای مستند با ردهٔ کیفیت (A تا D)</b> در ۱۵ رشتهٔ علمی می‌خوانی — و اول خودت حدس می‌زنی!</p>
  </div>

  <nav class="ds-rail" aria-label="فصل‌های لایهٔ علم دربارهٔ ایران">
    <a href="#act-guess"><i>۱</i>اول حدس بزن!</a>
    <a href="#act-cov"><i>۲</i>نقشهٔ پر و خالیِ ۱۵ علم</a>
    <a href="#act-discs"><i>۳</i>داده‌ها در ۱۵ رشته</a>
    <a href="#d-links"><i>۴</i>پیوند رشته‌ها</a>
    <a href="#ds-story-finale"><i>۵</i>جاهای خالی و همکاری</a>
  </nav>

  <section class="ds-act" id="act-guess" style="--ac:#A8481A">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۱ · آزمونِ زنده وسط روایت</span>
      <h2>اول حدس بزن: تصورت از ایرانِ امروز با عددِ واقعی چقدر فاصله دارد؟</h2>
      <p class="ds-act-lead">لغزندهٔ هر پرسش را روی حدس خودت بگذار و بعد «ببین عدد واقعی چیست» را بزن تا واقعیتِ مستند را کنار حدست ببینی:</p>
    </div>
    <div class="guess-grid" id="iran-guess-lab">
      <div class="gcard" data-real="52" data-unit="٪" data-note="بیش از نیمی از دانشجویان و پذیرفته‌شدگان دانشگاه‌های ایران زنان هستند؛ شکاف بزرگ نه در ورود به دانشگاه بلکه در نرخ مشارکت اقتصادی زنان (حدود ۱۴٪) است." data-src="مرکز آمار ایران / یونسکو (کیفیت A)">
        <h4>۱ · از هر ۱۰۰ دانشجوی دانشگاه در ایران، چند نفر زن هستند؟</h4>
        <input type="range" min="0" max="100" value="40" aria-label="حدس سهم زنان در دانشگاه">
        <div class="gval"><span>حدس تو:</span><b class="gv">۴۰٪</b></div>
        <button type="button" class="ds-lab-btn" data-rev="1">ببین عدد واقعی چیست</button>
        <div class="grev" hidden></div>
      </div>
      <div class="gcard" data-real="13" data-unit="٪" data-note="در پیمایش ارزش‌های جهانی (WVS موج ۷ · ۲۰۲۰)، تنها حدود ۱۲٫۵٪ (یک نفر از هر هشت نفر) در ایران گفتند «به بیشتر مردم می‌شود اعتماد کرد» — نرخ بسیار پایینی که کنش جمعی و همیاری را پرهزینه می‌کند." data-src="پیمایش ارزش‌های جهانی WVS موج ۷ (کیفیت B · هماهنگ با پروندهٔ اعتماد اجتماعی)">
        <h4>۲ · از هر ۱۰۰ نفر در ایران، چند نفر گفته‌اند «به بیشتر مردم می‌شود اعتماد کرد»؟</h4>
        <input type="range" min="0" max="100" value="35" aria-label="حدس اعتماد اجتماعی">
        <div class="gval"><span>حدس تو:</span><b class="gv">۳۵٪</b></div>
        <button type="button" class="ds-lab-btn" data-rev="1">ببین عدد واقعی چیست</button>
        <div class="grev" hidden></div>
      </div>
      <div class="gcard" data-real="82" data-unit="٪" data-note="برآورد فائو (AQUASTAT) نشان می‌دهد ایران بیش از ۸۰٪ آب تجدیدپذیرش را برداشت می‌کند؛ در حالی که مرزِ ایمن جهانی ۴۰٪ است — به همین دلیل فرونشست دشت‌ها به بحران حیاتی رسیده." data-src="FAO AQUASTAT (کیفیت A)">
        <h4>۳ · ایران چند درصد از کل آبِ تجدیدپذیر خود را هر سال برداشت می‌کند؟ (مرز ایمن ۴۰٪ است)</h4>
        <input type="range" min="0" max="100" value="55" aria-label="حدس برداشت آب">
        <div class="gval"><span>حدس تو:</span><b class="gv">۵۵٪</b></div>
        <button type="button" class="ds-lab-btn" data-rev="1">ببین عدد واقعی چیست</button>
        <div class="grev" hidden></div>
      </div>
    </div>
    <div class="tool-strip" style="margin:0">
      <span>ابزارهای کامل‌ترِ راستی‌آزمایی:</span>
      <a href="tools/guess.html">آزمونِ کامل ۲۳ عددیِ ایران ←</a>
      <a href="tools/check.html">راستی‌آزمای ادعا</a>
      <a href="tools/media-mirror.html">آینهٔ رسانه‌ها</a>
      <a href="entries.html">فهرست همهٔ {fa(len(iran_notes))} پروندهٔ آماری</a>
    </div>
  </section>

  <section class="ds-act" id="act-cov" style="--ac:#0A6B60">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۲ · نمودارِ پوشش و جاهای خالی</span>
      <h2>کدام علم‌ها در ایران داده دارند و کجاها هنوز کور و خالی است؟</h2>
      <p class="ds-act-lead">هر میله نشان می‌دهد در آن رشتهٔ علمی چقدر آمار و مدخل دربارهٔ ایران داریم. میله‌های نارنجی همان جاهای خالی‌اند که برای تکمیلشان به همکاری و منبع نیاز داریم (روی هر نام بزن تا مستقیم بپری سر بخشش):</p>
    </div>
    <div class="ds-viz"><div class="ds-bars">{"".join(cov_rows)}</div></div>
  </section>

  <div id="act-discs" style="scroll-margin-top:110px">
    <nav class="pill-bar" aria-label="رشته‌های علمی در ایران">
      {"".join(pills)}
      <a href="#d-links">ارتباط علم‌ها در ایران</a>
      <a href="#ds-story-finale">کتابخانه و همکاری<b>{fa(len(iran_lib))}</b></a>
    </nav>
    {"".join(secs)}
  </div>
  {links_sec}
  {lib_sec}
</main>
<script>
(()=>{{
  /* هدایت امنِ پیوندهای قدیمیِ #slug به entries.html#slug */
  const h = location.hash.slice(1);
  const KNOWN = new Set(["act-guess","act-cov","act-discs","d-links","d-library","ds-story-finale"]);
  if (h && !h.startsWith("d-") && !KNOWN.has(h)) {{
    location.replace("entries.html#" + encodeURIComponent(decodeURIComponent(h)));
    return;
  }}
  const fa = n => String(n).replace(/\\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
  const host = document.getElementById("iran-guess-lab");
  if (!host) return;
  host.addEventListener("input", e => {{
    const r = e.target.closest('input[type="range"]');
    if (!r) return;
    const c = r.closest(".gcard");
    c.querySelector(".gv").textContent = fa(r.value) + (c.dataset.unit || "");
  }});
  host.addEventListener("click", e => {{
    const b = e.target.closest("[data-rev]");
    if (!b) return;
    const c = b.closest(".gcard");
    const g = Number(c.querySelector('input[type="range"]').value);
    const real = Number(c.dataset.real);
    const u = c.dataset.unit || "";
    const diff = Math.abs(g - real);
    const rev = c.querySelector(".grev");
    rev.hidden = false;
    rev.innerHTML = `<div class="ds-bars" style="margin-bottom:6px">
      <div class="ds-brow"><span>حدس تو</span><span class="ds-btrack"><i class="ds-bfill" style="width:${{g}}%;--bc:#8a6d3b"></i></span><span class="ds-bval">${{fa(g)}}${{u}}</span></div>
      <div class="ds-brow"><span>عدد واقعی</span><span class="ds-btrack"><i class="ds-bfill" style="width:${{real}}%;--bc:#0A6B60"></i></span><span class="ds-bval">${{fa(real)}}${{u}}</span></div>
    </div><b>فاصلهٔ حدس تو: ${{fa(diff)}} واحد.</b> ${{c.dataset.note}}<br><small style="color:var(--ink-3)">منبع: ${{c.dataset.src}}</small>`;
    b.textContent = "عدد واقعی نمایش داده شد ✓";
  }});
}})();
</script>
</body></html>'''
    open(f'{R}/iran/index.html', 'w', encoding='utf-8').write(page)
    print(f'Built iran/index.html: {len(iran_notes)} notes, {sum(len(v) for v in iran_concepts_by_disc.values())} iran concepts, {len(iran_lib)} iran library items')

# ══════════════════════════════════════════════════════════════════════════════
# 2. BUILD LAYER 3: iran/problems.html
# ══════════════════════════════════════════════════════════════════════════════
PROB_DOMAIN_TO_DISC = {
    'econ': 'econ', 'work': 'econ',
    'city': 'env', 'water': 'env', 'env': 'env', 'energy': 'env',
    'health': 'health', 'edu': 'edu',
    'sec': 'intl', 'intl': 'intl',
    'law': 'law', 'rights': 'law', 'gov': 'policy',
    'psy': 'psy', 'mind': 'psy',
    'soc': 'soc', 'trust': 'soc', 'ethnic': 'soc',
    'pol': 'phil', 'media': 'zaban', 'hist': 'tarikh',
}

PROBLEM_SUMMARIES = {
    'tavarom': 'تورم مزمن بالای ۳۰ تا ۵۰ درصد (گزارش بانک جهانی و مرکز آمار) قدرت خرید حقوق‌بگیران، کارگران و بازنشستگان را هر سال آب می‌کند و برنامه‌ریزی برای یک سال آینده را ناممکن کرده است.',
    'bikari': 'اشتغالِ ناپایدار، قراردادهای موقت بدون امنیت، و نرخ مشارکت اقتصادیِ بسیار پایین زنان (حدود ۱۴٪) رغم سهم ۵۲ درصدی زنان در دانشگاه‌ها.',
    'maskan': 'سهم اجاره‌خانه در کلان‌شهرها از نیمی تا دو‌سوم درآمد خانوار گذشته؛ زوج‌های جوان و کارگران به حاشیهٔ شهرها رانده شده‌اند.',
    'keyfiat': 'فرسودگی بافت‌های شهری، ناایمنی در برابر زلزله و نبود استاندارد حرارتی که هم مصرف گاز را بالا می‌برد و هم خطر جانی می‌سازد.',
    'darman': 'پرداخت مستقیم از جیبِ خانوار در درمان و کمبود دوره‌ای داروهای حیاتی؛ یک بیماریِ سخت می‌تواند خانوادهٔ طبقهٔ متوسط را یک‌شبه زیر خط فقر ببرد.',
    'bedehi': 'فشار وام‌های مصرفی، چک‌های برگشتی و قرض‌های خرد که آرامش خانواده را می‌سوزاند و به تنش، جرم و افسردگی دامن می‌زند.',
    'aloodegi': 'وارونگی دما و مازوت‌سوزیِ نیروگاه‌ها در شهرهای بزرگ که بنا بر برآوردهای رسمی و جهانی سالانه ده‌ها هزار مرگ زودرس و تعطیلی مدارس می‌آفریند.',
    'terafik': 'اتلاف میلیون‌ها ساعت عمر در ترافیک روزانه و فرسودگی حمل‌ونقل عمومی؛ هزینهٔ پنهانِ اعصاب، سوخت و آلودگی هوا.',
    'boroukrasi': 'صف‌های فرساینده، مجوزهای مبهم و رانتِ امضاهای طلایی که کسب‌وکارهای خرد را خفه و فسادِ اداری را عادی می‌کند.',
    'ravan': 'شیوع بالای اضطراب و افسردگیِ مزمن زیر فشار ناامنیِ معیشتی و اجتماعی، در کنار نبودِ دسترسی رایگان و بی‌انگ به درمانِ تخصصی.',
    'tanhaee': 'فرسایشِ اعتماد عمومی (تنها حدود ۱۲٫۵٪ در WVS) و گسست پیوندهای محله‌ای که شهروندان را در برابر بحران‌ها تنها می‌گذارد.',
    'khoshoonat': 'خشونت خانگی و کنترل اجباری در نبودِ قانونِ بازدارندهٔ کارآمد، پناهگاه‌های امنِ استانی و آمارهای شفافِ مستقل.',
    'farsoodegi': 'فشارِ سنگین و بی‌پشتوانه بر زنان و خانواده‌هایی که مراقبت از سالمند، بیمار مزمن یا کودک را یک‌تنه بر دوش دارند.',
    'bimari': 'هزینهٔ پیوستهٔ دیابت، سرطان و بیماری‌های قلبی–عروقی در کنار نوسان قیمت دارو و پوشش ناکافی بیمه‌ها.',
    'maloliat': 'مناسب‌سازی‌نشدن شهرها و نبودِ حمایتِ شغلی و توانبخشی که میلیون‌ها شهروند دارای معلولیت را از زندگی عمومی حذف می‌کند.',
    'etiad': 'آسیبِ مزمن اعتیاد و سیاستِ مجازات‌محور به‌جای درمان و کاهش آسیب که هم خانواده‌ها را ویران می‌کند و هم جمعیت زندان را بالا می‌برد.',
    'bikhanemani': 'گسترش کارتن‌خوابی و اسکان غیررسمی در حاشیهٔ شهرها زیر فشار جهش اجاره‌بها و نبود مسکن حمایتی.',
    'bohran': 'آمادگیِ پایین و پاسخِ دیرهنگام در زلزله، سیل و آتش‌سوزی؛ جایی که بی‌اعتمادی به نهادهای رسمی هماهنگیِ نجات را کند می‌کند.',
    'tark': 'ترک‌تحصیلِ صدها هزار دانش‌آموز به‌ویژه در استان‌های کم‌برخوردار به‌دلیل فقر، نبودِ مدرسهٔ نزدیک و هزینه‌های پنهان آموزش.',
    'nabarabari': 'پیوند فرصت‌های شغلی با رابطه، گزینش عقیدتی و سهمیه‌ها به‌جای شایستگی — عامل اصلی ناامیدی و مهاجرت نسل جوان.',
    'digital': 'فیلترینگِ سراسری، اختلال و قطع اینترنت و نابرابری دسترسی که هم کسب‌وکارهای آنلاین را فلج می‌کند و هم آموزش و خبر آزاد را.',
    'tard': 'تبعیضِ اداری، رسانه‌ای و اقتصادی علیه اقلیت‌های دینی، قومی و زبانی که حس «خانهٔ مشترک» و همبستگی ملی را زخمی می‌کند.',
    'mohajer': 'موجِ بی‌سابقهٔ خروج پزشکان، پرستاران، مهندسان و جوانان و وضعیتِ بی‌پناهی میلیون‌ها مهاجر و پناهنده در داخل و خارج.',
    'salmand': 'سالمندشدن سریع جمعیت ایران (پس از افت شدید باروری) در حالی که زیرساخت مراقبت و صندوق‌های بازنشستگی در آستانهٔ ورشکستگی‌اند.',
}

FLOW_TO_DISC = {
    'aces': 'psy',
    'mental-health': 'psy',
    'family-stress': 'psy',
    'addiction-prison': 'law',
    'child-marriage': 'law',
    'consanguinity': 'tabar',
    'trust': 'soc',
}

def build_problems_layer3():
    probs_by_disc = {d['id']: [] for d in DISCIPLINES}
    for pr in problems_data:
        dom = pr.get('domain', 'soc')
        disc = PROB_DOMAIN_TO_DISC.get(dom, 'soc')
        t = pr.get('t', '')
        pid = pr.get('id', '')
        if pid in ('ravan', 'tanhaee', 'farsoodegi', 'etiad') or any(k in t for k in ('اعتیاد', 'روان', 'اضطراب', 'افسردگی', 'تروما')):
            disc = 'psy'
        elif pid in ('tavarom', 'bikari', 'maskan', 'bedehi', 'nabarabari') or any(k in t for k in ('مسکن', 'تورم', 'بیکاری', 'بدهی', 'فقر', 'فساد', 'معیشت')):
            disc = 'econ'
        elif pid in ('aloodegi', 'terafik', 'keyfiat') or any(k in t for k in ('آب', 'آلودگی', 'فرونشست', 'برق', 'گاز', 'انرژی', 'محیط')):
            disc = 'env'
        elif pid in ('bohran', 'mohajer') or any(k in t for k in ('تحریم', 'سیاست خارجی', 'انزوای بین‌المللی', 'جنگ', 'امنیت')):
            disc = 'intl'
        elif pid == 'tark' or any(k in t for k in ('آموزش', 'مدرسه', 'دانشگاه', 'مهاجرت نخبگان')):
            disc = 'edu'
        elif pid in ('darman', 'bimari', 'maloliat', 'salmand') or any(k in t for k in ('درمان', 'بیمارستان', 'دارو', 'بهداشت')):
            disc = 'health'
        elif pid in ('khoshoonat', 'tard') or any(k in t for k in ('قانون', 'قضا', 'زندانی', 'زنان', 'آزادی', 'دادگاه', 'حجاب')):
            disc = 'law'
        elif pid == 'digital' or any(k in t for k in ('فیلتر', 'اینترنت', 'شنود', 'دیجیتال')):
            disc = 'tech'
        elif pid == 'boroukrasi':
            disc = 'policy'
        elif any(k in t for k in ('سانسور', 'رسانه')):
            disc = 'zaban'
        elif pid == 'bikhanemani':
            disc = 'soc'
        probs_by_disc[disc].append(pr)

    flows_by_disc = {d['id']: [] for d in DISCIPLINES}
    for fl in flows:
        fid = fl.get('id', '')
        flows_by_disc[FLOW_TO_DISC.get(fid, 'soc')].append(fl)

    # Extra key historical/structural dossiers + explicit missing crisis dossiers (synced with index.html#layer-3)
    # tuple: (title, desc, url, is_gap)
    extra_dossiers = {
        'tarikh': [
            ('آبان ۱۳۹۸ و موج‌های اعتراضی (۱۳۸۸–۱۴۰۱)', 'بررسی مستند و چندمنبعیِ خیزش‌ها و تغییر الگوی سرکوب (از ۱۳۸۸ تا آبان ۹۸ و ۱۴۰۱).', '../tarikh/entries.html#aban-1398-november-2019', False),
            ('همهٔ جنگ‌های ایران و جهان', 'اثر جنگ‌ها بر جمعیت، اقتصاد، مرزها و ساختار قدرت ایران.', '../tarikh/entries.html#iran-wars-overview', False),
            ('جنگ ایران و عراق (۱۳۵۹–۱۳۶۷)', 'چطور هشت سال جنگ ساختار امنیتی و اقتصادی کشور را دگرگون کرد.', '../tarikh/entries.html#iran-iraq-war', False),
        ],
        'phil': [
            ('بحران مشروعیت، اعتماد و کارآمدی دولت', 'وقتی حکومت از کارآمدی و اعتماد عمومی تهی می‌شود و تنها به اجبار تکیه می‌کند.', '../soc/entries.html#legitimacy-trust-function', False),
        ],
        'zaban': [
            ('سانسور، سانسور نامرئی در رسانه و دست‌کاری زبان', 'چطور ساختار انحصاری رسانه و واژه‌های مبهم، واقعیت و گفت‌وگوی عمومی را مخدوش می‌کنند.', '../soc/entries.html#bourdieu-on-television-invisible-censorship', False),
        ],
        'myth': [
            ('تلهٔ منجی‌گرایی و دوگانه‌سازیِ اسطوره‌ای', 'چطور روایت‌های اسطوره‌ای ترس، دشمن‌تراشی و انتظار منجی را بازتولید می‌کنند.', '../soc/entries.html#mythic-power-symbols-iran', False),
        ],
        'env': [
            ('ورشکستگی آبی، فرونشست دشت‌ها و خشک‌شدن تالاب‌ها', 'برداشت بیش از ۸۰٪ آب تجدیدپذیر (FAO / کاوه مدنی)؛ پروندهٔ تعاملی اقلیم ایران با ۳ ابزار زنده.', 'climate.html', False),
            ('ناترازی برق و گاز، خاموشی کارگاه‌ها و مازوت‌سوزی (پروندهٔ تعاملی جدید)', 'محاسبه‌گر خسارت خاموشی، پارادوکس انرژی و نقشهٔ ۹۰ روزه و ۵ سالهٔ نجات شبکهٔ برق و هوای پاک.', 'energy-grid.html', False),
        ],
        'econ': [
            ('تورم، بانک‌های ناتراز، صندوق‌های بازنشستگی و سپر معیشت (پروندهٔ تعاملی جدید)', 'شبیه‌ساز آب‌رفتنِ قدرت خرید، کالبدشکافی کسری بودجه، خلق پول، صندوق‌های بازنشستگی و سپر ۹۰ روزهٔ سپرده‌ها.', 'economy-banks.html', False),
        ],
        'health': [
            ('مهاجرت پزشکان و پرستاران و فرسودگی کادر درمان', 'خروج شتابان متخصصان پزشکی و پرستاری و فشار شدید بر بیمارستان‌های دولتی در استان‌ها.', 'entries.html#emigration', False),
        ],
        'edu': [
            ('فرسودگی معلمان، کودکان کار و ترک‌تحصیل در استان‌ها (جای خالی پرونده)', 'ترک‌تحصیل در مناطق کم‌برخوردار، ایدئولوژیک‌شدن کتاب‌های درسی و سقوط معیشت معلمان — نیازمند داده‌های استانی.', '../core/library.html?disc=edu#needs', True),
        ],
        'law': [
            ('تبعیض‌های قانونی علیه زنان و نبود پناهگاه امنِ خشونت خانگی', 'شکاف‌های حقوقی در خانواده، اشتغال، سفر و حفاظت قضایی در برابر خشونت خانگی.', 'entries.html#violence-against-women', False),
        ],
        'tech': [
            ('فیلترینگ سراسری، قطع اینترنت و شنود بی‌ضابطه', 'آسیب معیشتی، روانی و امنیتی قطع اینترنت و نبود حریم خصوصی دیجیتال در ایران (اصل ۱۰ قانون اساسی).', '../sakht/constitution.html#L5', False),
        ],
        'intl': [
            ('تحریم، انزوای بین‌المللی و کنترل مدنیِ نیروهای مسلح', 'چطور تنش خارجی، تحریم‌های پایدار و نبود نظارت مدنی بر نیروهای مسلح (تبصرهٔ ۱ اصل ۴) اقتصاد و امنیت ایران را فرسوده است.', '../sakht/constitution.html#L2', False),
        ],
        'policy': [
            ('قانون‌گذاریِ بدون سنجش علمیِ عواقب', 'تصویب قوانین شتاب‌زده و پر از واژه‌های مبهم بدون سنجش اثر اقتصادی و اجتماعی پیش از اجرا.', '../sakht/constitution.html#committee', False),
        ],
    }

    pills = []
    secs = []
    for d in DISCIPLINES:
        did = d['id']
        prs = probs_by_disc[did]
        fls = flows_by_disc[did]
        exs = extra_dossiers.get(did, [])
        cnt = len(prs) + len(fls) + len(exs)
        pills.append(
            f'<a href="#d-{did}" class="{"gap-pill" if not d["has_l1"] else ""}">'
            f'{E(d["name"])}<b>{fa(cnt) if cnt else "در انتظار ثبت"}</b></a>'
        )
        cards = []
        for pr in prs:
            pid = pr['id']
            psummary = pr.get('d') or pr.get('sum') or PROBLEM_SUMMARIES.get(pid) or 'بررسی جزئیات، ریشه‌ها و شواهد این گره در پروندهٔ ۲۴ مشکل اصلی ایران.'
            cards.append(
                f'<a class="card" href="../simorgh/par/problems.html#{E(pid)}">'
                f'<div class="meta"><span class="tag">گرهٔ ساختاری ایران</span></div>'
                f'<h3>{E(pr["t"])}</h3>'
                f'<p>{E(psummary)}</p></a>'
            )
        for fl in flows_by_disc[did]:
            ft = fl.get('title')
            fs = fl.get('summary') or fl.get('subtitle')
            ft_s = ft.get('fa', '') if isinstance(ft, dict) else str(ft or fl.get('id', ''))
            fs_s = fs.get('fa', '') if isinstance(fs, dict) else str(fs or 'بررسی زنجیرهٔ علت و معلولی این آسیب در ایران.')
            cards.append(
                f'<a class="card" href="../miyan/roots.html#{E(fl.get("id", ""))}">'
                f'<div class="meta"><span class="tag">زنجیرهٔ علّیِ آسیب</span></div>'
                f'<h3>{E(ft_s)}</h3>'
                f'<p>{E(cut_word(fs_s, 175))}</p></a>'
            )
        for t, desc, u, is_g in exs:
            cards.append(
                f'<a class="card" href="{E(u)}"{" style=\"border-style:dashed;border-color:var(--warn)\"" if is_g else ""}>'
                f'<div class="meta"><span class="{"badge gap" if is_g else "tag"}">{"جای خالی · پروندهٔ جدید" if is_g else "پروندهٔ مستند"}</span></div>'
                f'<h3>{E(t)}</h3><p>{E(desc)}</p></a>'
            )

        gap_html = ''
        if not d['has_l1']:
            gap_html = (
                f'<div class="gap-box" style="margin-top:10px">'
                f'<b>اولویتِ جای خالی علمی:</b> این آسیب‌ها مستقیماً به رشتهٔ <b>{E(d["name"])}</b> تعلق دارند، اما هنوز ویکیِ پایهٔ این رشته در لایهٔ ۱ و پروندهٔ کاملش در لایهٔ ۲ ساخته نشده است. '
                f'با توجه به شدت این گره‌ها، ساختن ویکی و داده‌های <b>{E(d["name"])}</b> در اولویت بعدی است. '
                f'<a href="../core/hamyari.html#intake">پیشنهاد یا منبعی برای این رشته یادداشت کن ←</a></div>'
            )
        elif not cards:
            gap_html = (
                f'<div class="gap-box">هنوز آسیبِ مستقلی در این دسته ثبت نشده است. '
                f'<a href="../core/hamyari.html#intake">یادداشت مشکل یا آسیب واقعی مردم در {E(d["name"])} ←</a></div>'
            )

        disc_actions = (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../sakht/fields.html#d-{did}">🛠️ راه‌حل و صندلیِ {E(d["name"])} در لایهٔ ۴ ←</a>'
            f'<a href="../core/library.html?disc={did}#needs">📚 منابعی که کم داریم ({E(d["name"])}) ←</a>'
            f'<a href="../core/library.html?disc={did}#talent">👥 متخصصان مورد نیاز ({E(d["name"])}) ←</a>'
            f'</div>'
        )
        badge = '<span class="badge gap">نیاز به ساخت ویکیِ پایه در لایهٔ ۱ و ۲</span>' if not d['has_l1'] else f'<a class="tag" href="index.html#d-{did}" style="text-decoration:none">داده‌های ایران در این رشته ←</a>'
        secs.append(
            f'<section class="disc-sec{" is-gap" if not d["has_l1"] else ""}" id="d-{did}" style="--dc:{d["color"]}">'
            f'<div class="disc-h"><h2>{E(d["name"])} <span class="badge">{fa(cnt)} مورد</span></h2>{badge}</div>'
            f'<p class="disc-sub">{E(d["desc"])}</p>'
            + (f'<div class="grid">{"".join(cards)}</div>' if cards else '')
            + gap_html + disc_actions + '</section>'
        )

    # Gap priority bar chart rows for Layer 3
    p_rows = []
    max_p = max([len(probs_by_disc[d['id']]) + len(flows_by_disc[d['id']]) + len(extra_dossiers.get(d['id'], [])) for d in DISCIPLINES] + [1])
    for d in DISCIPLINES:
        did = d['id']
        cnt = len(probs_by_disc[did]) + len(flows_by_disc[did]) + len(extra_dossiers.get(did, []))
        pct = min(100, max(6 if cnt else 3, round((cnt / max_p) * 100)))
        bc = '#B45309' if not d['has_l1'] else d['color']
        st_lbl = f'{fa(cnt)} گره · ویکی غایب!' if not d['has_l1'] else f'{fa(cnt)} گره'
        p_rows.append(
            f'<div class="ds-brow"><a href="#d-{did}" style="color:var(--ink);text-decoration:none;font-weight:600">{E(d["name"])}</a>'
            f'<span class="ds-btrack"><i class="ds-bfill" style="width:{pct}%;--bc:{bc}"></i></span>'
            f'<span class="ds-bval">{st_lbl}</span></div>'
        )

    lib_sec = f'''
<section id="ds-story-finale" class="ds-finale" aria-label="یادداشت مشکل مردم ایران و دعوت به همکاری">
  <div class="ds-finale-top">
    <span class="ds-finale-kick">فصلِ پایانی · صدای مردم ایران، منابع خالی و رفتن به راه‌حل</span>
    <a class="ds-fbtn" style="min-height:32px;padding:3px 11px;font-size:.76rem" href="../sakht/fields.html">فصل بعد: لایهٔ ۴ (راه‌حل و ساخت فردا) ←</a>
  </div>
  <h2>کدام گرهِ واقعیِ زندگی در ایران هنوز در این صفحه نیست؟ تو چه می‌بینی؟</h2>
  <p class="ds-finale-lead">مشکل‌هایی که مردم همین امروز در کوچه، خانه، مدرسه، بیمارستان و بازار تجربه می‌کنند، اولویتِ ساخت علم و قانون در دانش‌سرا را تعیین می‌کنند. می‌توانی ببینی چه کتاب و گزارشی کم داریم، یا یک گرهِ جدید را برای خودت یادداشت و کپی کنی. این سایت هنوز راهی برای فرستادن ندارد و نوشته‌ات روی دستگاه خودت می‌ماند:</p>
  <div class="ds-finale-cta">
    <a class="ds-fbtn pri" href="../core/hamyari.html#intake">✍️ یادداشت یک مشکل واقعی (فقط روی دستگاه خودت)</a>
    <a class="ds-fbtn" href="../core/library.html?disc=law#needs">📚 منابعی که برای علم‌های غایب کم داریم</a>
    <a class="ds-fbtn" href="../core/library.html?disc=law#talent">👥 معرفی متخصص برای حل این گره‌ها</a>
    <a class="ds-fbtn" href="../sakht/fields.html">ادامهٔ داستان: لایهٔ ۴ (راه‌حل و ساخت فردا) ←</a>
  </div>
  <div id="d-library" data-ds-shelf data-scope="problems" data-title="قفسهٔ منابع، جاهای خالی و متخصصانِ آسیب‌ها و بحران‌های ایران"></div>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>مشکل‌ها و آسیب‌های امروز ایران (روایت زنجیرهٔ گره‌ها در ۱۵ رشته) | دانش‌سرا</title>
<meta name="description" content="روایت تعاملی بحران‌ها و گره‌های امروز ایران: ماشین دومینوی علّی، نمودار شکاف علم‌های غایب، ۲۴ مشکل اصلی در ۱۵ رشته و دعوت به همکاری.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}
.story-hero{{padding:20px 22px;border-radius:18px;border:1px solid color-mix(in srgb,#2A6F7A 30%,var(--line));background:linear-gradient(135deg,color-mix(in srgb,#2A6F7A 8%,var(--surface)),var(--surface));margin:0 0 var(--s4);display:grid;gap:10px}}
.domino-steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:10px}}
.dstep{{padding:13px 14px;border-radius:13px;border:1px solid var(--line);border-top:4px solid var(--sc,#2A6F7A);background:var(--surface);display:grid;gap:5px;align-content:start}}
.dstep span.dk{{font-size:.73rem;font-weight:800;color:var(--sc,#2A6F7A)}}
.dstep b{{font-size:.92rem;color:var(--ink);line-height:1.5}}
.dstep p{{margin:0;font-size:.82rem;color:var(--ink-2);line-height:1.8}}
</style>
</head><body data-ds-disc="iran">
<main class="wrap">
  <div class="story-hero">
    <span class="ds-act-kicker" style="--ac:#2A6F7A">لایهٔ ۳ · روایتِ تعاملیِ گره‌های به‌هم‌قفل‌شدهٔ امروز ایران</span>
    <h1>مشکل‌ها و آسیب‌های امروز ما: چرا هیچ بحرانی در ایران تنها نیست؟</h1>
    <p class="lead" style="margin:0">تورم، بحران آب، فرسودگی روان و انسداد قانون چهار پروندهٔ جداگانه نیستند؛ مثل مهره‌های دومینو به هم قفل شده‌اند. این صفحه اول به تو نشان می‌دهد این زنجیره چطور می‌چرخد، بعد با نمودار نشان می‌دهد کدام علم‌ها برای حلش هنوز خالی‌اند، و در پایان از تو می‌خواهد گره‌ها و منابعِ جاافتاده را کامل کنی.</p>
  </div>

  <nav class="ds-rail" aria-label="فصل‌های لایهٔ مشکل‌های امروز">
    <a href="#act-domino"><i>۱</i>ماشینِ دومینوی بحران‌ها</a>
    <a href="#act-gapchart"><i>۲</i>کجا علم غایب است؟</a>
    <a href="#act-discs"><i>۳</i>همهٔ گره‌ها در ۱۵ رشته</a>
    <a href="#ds-story-finale"><i>۴</i>یادداشت مشکل و همکاری</a>
  </nav>

  <section class="ds-act" id="act-domino" style="--ac:#2A6F7A">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۱ · شبیه‌سازِ زندهٔ زنجیرهٔ علّی</span>
      <h2>یک گرهِ روزمره را انتخاب کن و ببین دومینویش چطور در کل ایران می‌چرخد</h2>
      <p class="ds-act-lead">روی هر کدام از این ۴ دردِ ملموس بزن تا ببینی از زندگی روزمره تا علمِ غایب و کلیدِ شکستن چرخه در لایهٔ ۴ چه مسیری طی می‌شود:</p>
    </div>
    <div class="ds-lab-btns" id="dom-btns">
      <button type="button" class="ds-lab-btn" data-dk="econ" aria-pressed="true">💸 تورم و بحران مسکن</button>
      <button type="button" class="ds-lab-btn" data-dk="env" aria-pressed="false">💧 بحران آب و فرونشست</button>
      <button type="button" class="ds-lab-btn" data-dk="psy" aria-pressed="false">🧠 فرسودگی روان و تروما</button>
      <button type="button" class="ds-lab-btn" data-dk="law" aria-pressed="false">⚖️ انسداد قانون و بی‌اعتمادی</button>
    </div>
    <div class="domino-steps" id="dom-out"></div>
    <div class="tool-strip" style="margin:0">
      <span>نقشه‌های عمیق‌ترِ این فصل:</span>
      <a href="../simorgh/par/problems.html">پروندهٔ تفصیلی ۲۴ مشکل ایران ←</a>
      <a href="../miyan/roots.html">زنجیره‌های ریشه‌یابی آسیب‌ها</a>
      <a href="climate.html">پروندهٔ آب و اقلیم ایران</a>
      <a href="../naghshe.html">نقشهٔ کلانِ دانش‌سرا</a>
    </div>
  </section>

  <section class="ds-act" id="act-gapchart" style="--ac:#B45309">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۲ · نمودارِ اولویتِ علم‌های غایب</span>
      <h2>کدام مشکل‌ها بیشترین فشار را دارند اما ویکیِ علمی‌شان هنوز ساخته نشده؟</h2>
      <p class="ds-act-lead">میله‌های نارنجی نشان‌دهندهٔ ۸ رشتهٔ علمی هستند که آسیب‌هایشان هر روز زندگی مردم ایران را می‌سوزاند اما ویکیِ پایهٔ آن‌ها هنوز در اولویت ساخت است:</p>
    </div>
    <div class="ds-viz"><div class="ds-bars">{"".join(p_rows)}</div></div>
  </section>

  <div id="act-discs" style="scroll-margin-top:110px">
    <nav class="pill-bar" aria-label="رشته‌های علمی آسیب‌ها">
      {"".join(pills)}
      <a href="#ds-story-finale">کتابخانه و همکاری</a>
    </nav>
    {"".join(secs)}
  </div>
  {lib_sec}
</main>
<script>
(()=>{{
  const DOM = {{
    econ: [
      ["پلهٔ ۱ · دردِ ملموس امروز", "#B45309", "تورمِ مزمن، جهش اجاره‌خانه و آب‌رفتنِ پس‌انداز", "خانواده بیشترِ درآمدش را صرفِ اجاره و خوراک پایه می‌کند و توان برنامه‌ریزی برای یک سال آینده از بین می‌رود."],
      ["پلهٔ ۲ · دومینو به روان و جامعه", "#8a4a6b", "تنش خانوادگی، فرسودگی، مهاجرت و سقوط اعتماد", "فشار معیشتیِ مداوم، استرس مزمن و آسیب‌های کودکی (ACEs) را بالا می‌برد و سرمایهٔ اجتماعی محله و شهر را فرسوده می‌کند."],
      ["پلهٔ ۳ · علمِ غایبِ اولویت‌دار", "#9F1239", "اقتصادِ سیاسی، بودجهٔ شفاف و استقلال بانک مرکزی", "هنوز ویکیِ پایهٔ «اقتصاد و معیشت» در لایهٔ ۱ خالی است و باید با منابع ردهٔ ۱ (بانک جهانی، WID و بودجهٔ باز) کامل شود."],
      ["پلهٔ ۴ · کلید شکستن چرخه", "#2F6B4F", "شفافیت مالی + استقلال بانک مرکزی در قانون اساسی", "<a href='../sakht/constitution.html#L4'>دیدن اصلِ شفافیت بودجه در کارگاه قانون اساسی ←</a> · <a href='../sakht/fields.html#d-econ'>صندلی‌های اقتصادیِ روز بعد ←</a>"]
    ],
    env: [
      ["پلهٔ ۱ · دردِ ملموس امروز", "#2B6E5C", "خشک‌شدنِ تالاب‌ها، فرونشست دشت‌ها و ناترازی برق و گاز", "برداشتِ بیش از ۸۰٪ آب تجدیدپذیر، کشاورزیِ پرمصرف و آلودگی هوا جان و سرزمینِ نسل‌های آینده را می‌خورد."],
      ["پلهٔ ۲ · دومینو به اقتصاد و مهاجرت", "#B45309", "مهاجرت اقلیمی به حاشیهٔ شهرها و تنشِ محلی بر سر آب", "روستاها خالی می‌شوند، حاشیه‌نشینی و بیکاری اوج می‌گیرد و خطر تنش‌های محلی و منطقه‌ای بالا می‌رود."],
      ["پلهٔ ۳ · علمِ غایبِ اولویت‌دار", "#9F1239", "حکمرانی آب، محیط‌زیست و عدالت بین‌نسلی", "ویکی پایهٔ محیط‌زیست در لایهٔ ۱ هنوز جای خالی دارد و نیازمند متخصصان آب، اقلیم و انرژی پاک است."],
      ["پلهٔ ۴ · کلید شکستن چرخه", "#2F6B4F", "حقِ نسل‌های آینده در قانون اساسی + نقشهٔ احیای آب", "<a href='../sakht/constitution.html#L4'>دیدن اصلِ محیط‌زیست (اصل ۹) در قانون اساسی ←</a> · <a href='climate.html'>پروندهٔ تعاملی آب و اقلیم ←</a> · <a href='../sakht/fields.html#d-env'>صندلی‌های آب و انرژی ←</a>"]
    ],
    psy: [
      ["پلهٔ ۱ · دردِ ملموس امروز", "#0A6B60", "اضطرابِ مزمن، افسردگی، تروما و کنترل‌گری در روابط", "فشار اقتصادی، ناامنی اجتماعی و سرکوبِ مداوم، ذهن و خوابِ میلیون‌ها انسان را در وضعیت «آماده‌باش دائم» قفل کرده."],
      ["پلهٔ ۲ · دومینو به نسل بعد و سیاست", "#5B4B8A", "بازتولیدِ شخصیتِ اقتدارگرا و بی‌اعتمادی در خانه و شهر", "آسیب‌های درمان‌نشده از خانه به مدرسه و محیط کار سرایت می‌کنند و جامعه را در چرخهٔ سکوت و خشم نگه می‌دارند."],
      ["پلهٔ ۳ · شکافِ داده در ایران", "#B45309", "نبود آمار مستقل سلامت روان و دسترسی رایگان به درمان", "ویکی روان‌شناسی قوی است اما داده‌های بومیِ ایران و راهنماهای رایگانِ تروما هنوز جای خالی بزرگ دارند."],
      ["پلهٔ ۴ · کلید شکستن چرخه", "#2F6B4F", "درمانِ همگانی + آموزش مهارت و شکستن چرخهٔ کنترل", "<a href='../psy/narcissism.html'>داستان تعاملی خودشیفتگی و کنترل ←</a> · <a href='../core/hamyari.html'>کمک فوری و همیاری امروز ←</a>"]
    ],
    law: [
      ["پلهٔ ۱ · دردِ ملموس امروز", "#7B341E", "قوانینِ مبهم، دادرسی ناعادلانه، تبعیض و فیلترینگ", "وقتی قانون به‌جای مهارِ قدرت، ابزارِ قدرت باشد، هیچ شهروندی احساس امنیتِ شغلی، مدنی یا قضایی نمی‌کند."],
      ["پلهٔ ۲ · دومینو به فرار سرمایه و نخبگان", "#B45309", "خروجِ سرمایه و متخصصان و قفل‌شدنِ کنشِ جمعی", "بی‌قانونی هم سرمایه‌گذاری اقتصادی را فراری می‌دهد و هم هزینهٔ اعتراضِ مسالمت‌آمیز را سنگین می‌کند."],
      ["پلهٔ ۳ · علمِ غایبِ اولویت‌دار", "#9F1239", "حقوق اساسیِ تطبیقی، عدالت انتقالی و سنجش عواقب قانون", "هر سه رشتهٔ حقوق، فناوری دیجیتال و سیاست‌گذاری علمی هنوز ویکیِ پایهٔ کامل در لایهٔ ۱ ندارند."],
      ["پلهٔ ۴ · کلید شکستن چرخه", "#2F6B4F", "نوشتن قانون اساسی به زبان ساده + نظارت مدنی", "<a href='../sakht/constitution.html'>ورود به کارگاه قانون اساسی ایران ←</a> · <a href='../simorgh/par/evolution.html'>اطلس تحول میز مافیا ←</a>"]
    ]
  }};
  const btns = document.getElementById("dom-btns"), out = document.getElementById("dom-out");
  if (!btns || !out) return;
  const draw = k => {{
    btns.querySelectorAll("[data-dk]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.dk === k)));
    out.innerHTML = (DOM[k] || DOM.econ).map(([tag, c, h, p]) =>
      `<div class="dstep" style="--sc:${{c}}"><span class="dk">${{tag}}</span><b>${{h}}</b><p>${{p}}</p></div>`
    ).join("");
  }};
  btns.addEventListener("click", e => {{ const b = e.target.closest("[data-dk]"); if (b) draw(b.dataset.dk); }});
  draw("econ");
}})();
</script>
</body></html>'''
    open(f'{R}/iran/problems.html', 'w', encoding='utf-8').write(page)
    print(f'Built iran/problems.html: {len(problems_data)} problems, {len(flows)} causal flows')
    return {d['id']: {'probs': len(probs_by_disc[d['id']]), 'flows': len(flows_by_disc[d['id']]), 'dossiers': len(extra_dossiers.get(d['id'], []))} for d in DISCIPLINES}

# ══════════════════════════════════════════════════════════════════════════════
# 3. BUILD LAYER 4: sakht/fields.html
# ══════════════════════════════════════════════════════════════════════════════
SEAT_TO_DISC = {
    'law': 'law',
    'econ': 'econ', 'industry': 'econ',
    'water': 'env', 'energy': 'env', 'env': 'env', 'agri': 'env', 'city': 'env',
    'health': 'health',
    'edu': 'edu',
    'psy': 'psy', 'mind': 'psy',
    'soc': 'soc', 'reint': 'soc',
    'media': 'zaban', 'coord': 'zaban',
    'tech': 'tech', 'sec': 'tech', 'dev': 'tech', 'design': 'tech',
    'policy': 'policy', 'data': 'policy',
    'crisis': 'intl', 'intl': 'intl',
    'hist': 'tarikh', 'heritage': 'tarikh',
    'fest': 'myth',
}

SAKHT_MISSING_BLUEPRINTS = {
    'econ': [
        ('تورم، بانک‌های ناتراز، بازنشستگی و سپر ۹۰ روزهٔ معیشت (پروندهٔ تعاملی جدید)', 'شبیه‌ساز سپر ۹۰ روزهٔ معیشت، استقلال بانک مرکزی، حفظ سپرده‌های مردم عادی و اصلاح صندوق‌های بازنشستگی.', '../iran/economy-banks.html', False),
    ],
    'env': [
        ('برنامهٔ نجات شبکهٔ برق و گاز + احیای آب و انرژی خورشیدی (پروندهٔ تعاملی جدید)', 'شبیه‌ساز نوسازی توربین‌ها، نیروگاه‌های خورشیدی، عایق‌سازی و پایان دادن به مازوت‌سوزی و خاموشی.', '../iran/energy-grid.html', False),
    ],
    'law': [
        ('عدالت انتقالیِ فردمحور و منشور تضمین کارمندان (پروندهٔ تعاملی جدید)', 'مقایسهٔ پاک‌سازی جمعی با عدالت فردمحور (ICTJ / اصل ۱۳) و پاسخ شفاف به ۵ گروه از پرستار و کارمند تا دادخواه.', 'transitional-justice.html', False),
    ],
    'tech': [
        ('سامانهٔ ملی یکپارچهٔ گواهینامه و صلاحیت وسایل نقلیه (طرح کامل ۷ مرحله‌ای)', 'مسیرسنج هوشمند ۶ حوزه (جاده‌ای، موتورسیکلت، سنگین، ویژه، ریلی، دریایی و هوایی)، الگوی آلمان/هلند/بریتانیا/استرالیا، معماری ۳ لایهٔ ضدِفساد و نقشهٔ راه MVP.', 'licensing.html', False),
    ],
    'edu': [
        ('طرح بازسازی مدارس مناطق محروم و بازگشت نخبگان (جای خالی طرح اجرایی)', 'بهبود معیشت معلمان، برنامهٔ درسی غیرایدئولوژیک و پیوند شبکهٔ متخصصان خارج و داخل.', '../core/library.html?disc=edu#needs', True),
    ],
}

def classify_sakht_text(text):
    if any(k in text for k in ('سیاست خارجی', 'دیپلماسی', 'تحریم', 'ارتش', 'نظامی', 'امنیت ملی', 'پلیس', 'دفاع')):
        return 'intl'
    if any(k in text for k in ('حقوق', 'قضا', 'قانون', 'دادگاه', 'عدالت', 'انتخابات', 'مجلس', 'دولت موقت', 'انتقالی')):
        return 'law'
    if any(k in text for k in ('اقتصاد', 'بانک', 'بودجه', 'مالیات', 'تورم', 'یارانه', 'بازار', 'نفت', 'صنعت', 'بانکی')):
        return 'econ'
    if any(k in text for k in ('آب', 'برق', 'انرژی', 'محیط', 'شهر', 'زیرساخت', 'کشاورزی', 'حمل‌ونقل', 'خاک')):
        return 'env'
    if any(k in text for k in ('آموزش', 'مدرسه', 'دانشگاه', 'پژوهش', 'معلم', 'سواد')):
        return 'edu'
    if any(k in text for k in ('درمان', 'بیمارستان', 'بهداشت', 'پزشک', 'دارو')):
        return 'health'
    if any(k in text for k in ('روان', 'تروما', 'بحران روانی', 'بهزیستی', 'کودک')):
        return 'psy'
    if any(k in text for k in ('اینترنت', 'دیجیتال', 'فناوری', 'داده', 'شفافیت', 'سایبری')):
        return 'tech'
    if any(k in text for k in ('ارزیابی', 'سیاست‌گذاری', 'طراحی قانون', 'پایش')):
        return 'policy'
    if any(k in text for k in ('رسانه', 'خبر', 'زبان')):
        return 'zaban'
    if any(k in text for k in ('تاریخ', 'آرشیو', 'موزه', 'حافظه')):
        return 'tarikh'
    if any(k in text for k in ('اخلاق', 'میثاق', 'آزادی', 'فلسفه')):
        return 'phil'
    return 'soc'

def build_sakht_layer4():
    organs_by_disc = {d['id']: [] for d in DISCIPLINES}
    for org in sakht_data.get('organs', []):
        blob = (org.get('t') or org.get('k') or '') + ' ' + (org.get('d') or org.get('what') or '')
        organs_by_disc[classify_sakht_text(blob)].append(org)

    seats_by_disc = {d['id']: [] for d in DISCIPLINES}
    for s in work_data.get('seats', []):
        sid = s.get('id', '')
        disc = SEAT_TO_DISC.get(sid) or classify_sakht_text((s.get('k') or '') + ' ' + (s.get('who') or ''))
        seats_by_disc[disc].append(s)

    lanes_by_disc = {d['id']: [] for d in DISCIPLINES}
    for ln in day_data.get('lanes', []):
        blob = (ln.get('k') or '') + ' ' + (ln.get('d') or '')
        lanes_by_disc[classify_sakht_text(blob)].append(ln)

    pills = []
    secs = []
    for d in DISCIPLINES:
        did = d['id']
        orgs = organs_by_disc[did]
        seats = seats_by_disc[did]
        lanes = lanes_by_disc[did]
        cnt = len(orgs) + len(seats) + len(lanes)
        pills.append(f'<a href="#d-{did}">{E(d["name"])}<b>{fa(cnt) if cnt else "جای خالی"}</b></a>')

        cards = []
        for s in seats:
            ntasks = len(s.get('tasks') or [])
            cards.append(
                f'<a class="card" href="work.html#{E(s.get("id", ""))}">'
                f'<div class="meta"><span class="tag">صندلی تخصصی</span>'
                f'<span class="tag">{fa(ntasks)} کارِ مشخص</span></div>'
                f'<h3>{E(s.get("k", ""))}</h3>'
                f'<p>{E(cut_word(s.get("who") or s.get("why") or "", 165))}</p></a>'
            )
        for org in orgs:
            t = org.get('t') or org.get('k') or org.get('name') or ''
            desc = org.get('d') or org.get('what') or org.get('why') or ''
            cards.append(
                f'<a class="card" href="index.html">'
                f'<div class="meta"><span class="tag">نهاد ضروری ساخت ایران</span></div>'
                f'<h3>{E(t)}</h3><p>{E(cut_word(desc, 165))}</p></a>'
            )
        for ln in lanes:
            first_step = ''
            cells = ln.get('cells') or []
            if cells and cells[0]:
                first_step = ' · '.join(cells[0][:2])
            cards.append(
                f'<a class="card" href="day.html">'
                f'<div class="meta"><span class="tag">نقشهٔ روزِ بعد</span></div>'
                f'<h3>مسیرِ {E(ln.get("k", ""))}</h3>'
                f'<p>{E(cut_word((ln.get("d") or "") + (" — " + first_step if first_step else ""), 180))}</p></a>'
            )

        extra_cnt = 0
        if did == 'phil':
            extra_cnt = 2
            cards.append(
                '<a class="card" href="constitution.html#L3">'
                '<div class="meta"><span class="tag">میثاق مدنی · قانون اساسی</span></div>'
                '<h3>بی‌طرفی دولت، آزادی وجدان و اخلاق عمومی</h3>'
                '<p>چارچوب فلسفیِ همزیستی در ایران متکثر، سکولاریسم مدنی و مهار ایدئولوژی‌زدگی در کارگاه قانون اساسی.</p></a>'
            )
            cards.append(
                '<a class="card" href="../phil/tools/path.html">'
                '<div class="meta"><span class="tag">مسیر یادگیری فلسفهٔ سیاسی</span></div>'
                '<h3>چرا باید از قانون اطاعت کرد و مرز آزادی کجاست؟</h3>'
                '<p>مسیر گام‌به‌گامِ اندیشهٔ سیاسی و اخلاق عمومی برای شهروندان و قانون‌گذاران.</p></a>'
            )
        for bt, bd, bu, is_g in SAKHT_MISSING_BLUEPRINTS.get(did, []):
            cards.append(
                f'<a class="card" href="{E(bu)}"{" style=\"border-style:dashed;border-color:var(--warn)\"" if is_g else " style=\"border-color:var(--dc)\""}>'
                f'<div class="meta"><span class="{"badge gap" if is_g else "grade gA"}">{"جای خالی · طرح اجرایی" if is_g else "پروندهٔ تعاملی · جدید"}</span></div>'
                f'<h3>{E(bt)}</h3><p>{E(bd)}</p></a>'
            )
        tot_items = len(seats) + len(orgs) + len(lanes) + extra_cnt
        pills[-1] = f'<a href="#d-{did}">{E(d["name"])}<b>{fa(tot_items) if tot_items else "جای خالی"}</b></a>'
        body = f'<div class="grid">{"".join(cards)}</div>' if cards else (
            f'<div class="gap-box">هنوز صندلی تخصصی یا نهادِ مشخصی برای <b>{E(d["name"])}</b> در نقشهٔ فردا ثبت نشده است. '
            f'<a href="../core/contribute.html">پیشنهاد یا همکاری تخصصی ←</a></div>'
        )
        disc_actions = (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../core/library.html?disc={did}#needs">📚 قفسه و جاهای خالیِ {E(d["name"])} ←</a>'
            f'<a href="../core/library.html?disc={did}#talent">👥 متخصصان و رزومه‌های لازمِ {E(d["name"])} ←</a>'
            f'</div>'
        )
        badge_txt = f'{fa(len(seats))} صندلی · {fa(len(orgs))} نهاد · {fa(len(lanes))} مسیر' + (f' · {fa(extra_cnt)} میثاق' if extra_cnt else '')
        secs.append(
            f'<section class="disc-sec{" is-gap" if not tot_items else ""}" id="d-{did}" style="--dc:{d["color"]}">'
            f'<div class="disc-h"><h2>{E(d["name"])} <span class="badge">{badge_txt}</span></h2>'
            f'<a class="tag" href="../iran/problems.html#d-{did}" style="text-decoration:none">مشکل‌های این رشته در لایهٔ ۳ ←</a></div>'
            f'<p class="disc-sub">{E(d["desc"])}</p>{body}{disc_actions}</section>'
        )

    # Sakht Library (all sources from sakht.json + transition books)
    sakht_srcs = list((sakht_data.get('sources') or {}).values())
    lib_cards = ''.join(
        f'<div class="lib-item"><b>{E((s.get("cite", "")[:125].rsplit(" ", 1)[0] + "…") if len(s.get("cite", "")) > 125 else s.get("cite", ""))}</b>'
        f'<small>سال: {fa_year(s["year"]) if s.get("year") else "—"} · ردهٔ {fa(s.get("tier", 2))}</small></div>'
        for s in sakht_srcs[:16]
    )
    # Readiness bar chart rows for Layer 4
    s_rows = []
    max_s = max([len(seats_by_disc[d['id']]) + len(organs_by_disc[d['id']]) + len(lanes_by_disc[d['id']]) for d in DISCIPLINES] + [1])
    for d in DISCIPLINES:
        did = d['id']
        cnt = len(seats_by_disc[did]) + len(organs_by_disc[did]) + len(lanes_by_disc[did])
        pct = min(100, max(6 if cnt else 3, round((cnt / max_s) * 100)))
        bc = d['color'] if cnt >= 2 else '#B45309'
        lbl = f'{fa(cnt)} مورد آماده' if cnt else 'صندلی خالی!'
        s_rows.append(
            f'<div class="ds-brow"><a href="#d-{did}" style="color:var(--ink);text-decoration:none;font-weight:600">{E(d["name"])}</a>'
            f'<span class="ds-btrack"><i class="ds-bfill" style="width:{pct}%;--bc:{bc}"></i></span>'
            f'<span class="ds-bval">{lbl}</span></div>'
        )

    lib_sec = f'''
<section id="ds-story-finale" class="ds-finale" aria-label="صندلی‌های خالی، منابع گذار و دعوت به همکاری">
  <div class="ds-finale-top">
    <span class="ds-finale-kick">فصلِ پایانی · کدام صندلی هنوز خالی است؟ دعوت به همکاری متخصصان</span>
    <a class="ds-fbtn" style="min-height:32px;padding:3px 11px;font-size:.76rem" href="../simorgh/">فصل بعد: لایهٔ ۵ (سیمرغ و کنش جمعی) ←</a>
  </div>
  <h2>نقشهٔ فردا بدون متخصصِ داوطلب و منابعِ معتبر روی کاغذ می‌ماند</h2>
  <p class="ds-finale-lead">اینجا می‌توانی مستقیم روی تبِ «متخصصان و منابع انسانی» بروی تا رزومهٔ لازمِ هر صندلی را ببینی، متخصصان شناخته‌شده را ببینی، یا فهرست کتاب‌ها و گزارش‌های گذار را که کم داریم نگاه کنی:</p>
  <div class="ds-finale-cta">
    <a class="ds-fbtn pri" href="../core/library.html?disc=law#talent">👥 دیدن صندلی‌های خالی و معرفی متخصص</a>
    <a class="ds-fbtn" href="../core/library.html?disc=law#needs">📚 سند و کتاب‌هایی که دربارهٔ گذار و قانون اساسی کم داریم</a>
    <a class="ds-fbtn" href="constitution.html">⚖️ رأی و مشارکت در قانون اساسی</a>
    <a class="ds-fbtn" href="../simorgh/">ادامهٔ داستان: لایهٔ ۵ (سیمرغ) ←</a>
  </div>
  <div id="d-library" data-ds-shelf data-scope="sakht" data-title="قفسهٔ کتاب‌ها، جاهای خالی و متخصصانِ ساخت فردا و گذار"></div>
  <details class="more" style="margin-top:8px"><summary>نمایش {fa(len(sakht_srcs))} سند و گزارش فنیِ ساخت ایران ▾</summary><div class="lib-list" style="margin-top:8px">{lib_cards}</div></details>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>راه‌حل، قانون اساسی و ساختِ فردا (روایت گذار در ۱۵ رشته) | دانش‌سرا</title>
<meta name="description" content="روایت تعاملی ساخت فردا و نقشهٔ روز بعد: خط زمان زندهٔ گذار، کارگاه قانون اساسی به زبان ساده، نمودار صندلی‌های تخصصی در ۱۵ رشته و دعوت به همکاری.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}
.story-hero{{padding:20px 22px;border-radius:18px;border:1px solid color-mix(in srgb,#2F6B4F 30%,var(--line));background:linear-gradient(135deg,color-mix(in srgb,#2F6B4F 8%,var(--surface)),var(--surface));margin:0 0 var(--s4);display:grid;gap:10px}}
.tgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}}
.tcard{{padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--surface);display:grid;gap:6px}}
.tcard b{{color:var(--ink);font-size:.93rem}}.tcard p{{margin:0;font-size:.82rem;color:var(--ink-2);line-height:1.8}}
</style>
</head><body data-ds-disc="sakht">
<main class="wrap">
  <div class="story-hero">
    <span class="ds-act-kicker" style="--ac:#2F6B4F">لایهٔ ۴ · روایتِ تعاملیِ راه‌حل، قانون اساسی و روزِ بعد</span>
    <h1>راه‌حل و ساختِ فردا: کشور در روزِ گذار چطور سر پا می‌ماند؟</h1>
    <p class="lead" style="margin:0">فروپاشیِ بی‌نقشه فاجعه می‌سازد و خلأ قدرت، استبداد تازه می‌آورد. این صفحه داستانِ گذارِ امن را گام‌به‌گام روایت می‌کند: اول روی خطِ زمانِ زنده ببین در ۷۲ ساعتِ اول تا سالِ اول دقیقاً چه کاری واجب است، بعد وارد کارگاه قانون اساسی شو، و آخرش ببین کدام صندلی‌های تخصصی در ۱۵ رشته هنوز خالی‌اند.</p>
  </div>

  <nav class="ds-rail" aria-label="فصل‌های لایهٔ ساخت فردا">
    <a href="#act-timeline"><i>۱</i>خطِ زمانِ زندهٔ گذار</a>
    <a href="#constitution-box"><i>۲</i>کارگاه قانون اساسی</a>
    <a href="#act-ready"><i>۳</i>نمودارِ صندلی‌ها</a>
    <a href="#act-discs"><i>۴</i>نهادها در ۱۵ رشته</a>
    <a href="#ds-story-finale"><i>۵</i>صندلی خالی و همکاری</a>
  </nav>

  <section class="ds-act" id="act-timeline" style="--ac:#2F6B4F">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۱ · خطِ زمانِ زندهٔ روزِ بعد</span>
      <h2>از ساعتِ اول تا سالِ اول: چه چیزی کشور را سر پا نگه می‌دارد؟</h2>
      <p class="ds-act-lead">روی هر بازهٔ زمانی بزن تا اولویتِ حیاتی، خطرِ غفلت و رشته‌های فعال را ببینی:</p>
    </div>
    <div class="ds-lab-btns" id="tl-btns">
      <button type="button" class="ds-lab-btn" data-ph="0" aria-pressed="true">۱ · ۷۲ ساعتِ اول (بقا و خدمات)</button>
      <button type="button" class="ds-lab-btn" data-ph="1" aria-pressed="false">۲ · هفتهٔ ۱ تا ماهِ ۱ (شفافیت و آرامش)</button>
      <button type="button" class="ds-lab-btn" data-ph="2" aria-pressed="false">۳ · ماهِ ۲ تا ۶ (قانون اساسی و دادرسی)</button>
      <button type="button" class="ds-lab-btn" data-ph="3" aria-pressed="false">۴ · سالِ اول (بازسازی و بازگشت نخبگان)</button>
    </div>
    <div class="tgrid" id="tl-out"></div>
    <div class="tool-strip" style="margin:0">
      <span>نماهای تخصصیِ گذار:</span>
      <a href="day.html">جدول کاملِ روزِ بعد ←</a>
      <a href="index.html">نهادهای ضروری ساخت ایران</a>
      <a href="work.html">فهرست همهٔ صندلی‌های تخصصی</a>
    </div>
  </section>

  <section class="disc-sec" id="guarantees-box" style="--dc:#2F6B4F">
    <div class="disc-h"><h2>تضمین‌های صریحِ روزِ بعد برای دو نگرانیِ بزرگ مردم (کارمندان و کاسبان)</h2><span class="badge">منشور آرامش گذار · ضدِ فروپاشی</span></div>
    <p class="disc-sub">بزرگ‌ترین ترسِ میلیون‌ها شهروندِ عادی در هر گذار سیاسی، بی‌نظمیِ معیشتی و انتقامِ کور است. علمِ گذارهای موفق (از جمله تجربه‌های اسپانیا، لهستان و آفریقای جنوبی · منبع: Linz &amp; Stepan، ICTJ و بانک جهانی) نشان می‌دهد بدون این دو تضمینِ کتبی، بدنهٔ جامعه به گذار اعتماد نمی‌کند:</p>
    <div class="grid">
      <div class="card" style="border-inline-start:4px solid #0A6B60">
        <div class="meta"><span class="tag">برای کارمندان، پرستاران، معلمان و سربازان وظیفه</span></div>
        <h3>۱ · منشور امنیت شغلی و عدالتِ فردمحور (منع پاک‌سازی جمعی)</h3>
        <p>تداومِ بی‌وقفهٔ حقوق و بازنشستگیِ کارمندانِ فنی، کادر درمان، معلمان، کارمندان بانک و بدنهٔ اداریِ عادی تضمین می‌شود. رسیدگیِ قضایی صرفاً <b>فردمحور و با دادگاه علنی</b> برای آمران شکنجه و اختلاس است؛ هیچ‌کس به صرفِ کارمندیِ دولت قبلی اخراج یا مجازات جمعی نمی‌شود. (<a href="transitional-justice.html">پروندهٔ کامل عدالت انتقالی ←</a> · <a href="constitution.html#L2">اصل ۱۳ ←</a>)</p>
      </div>
      <div class="card" style="border-inline-start:4px solid #B45309">
        <div class="meta"><span class="tag">برای کسبه، کارگران، بازنشستگان و خانواده‌ها</span></div>
        <h3>۲ · سپر ۹۰ روزهٔ معیشت، سپرده‌های بانکی و زنجیرهٔ نان و دارو</h3>
        <p>سپرده‌های بانکیِ شهروندانِ عادی کاملاً مصون می‌ماند؛ فقط حساب‌های رانتی و تحریمی با حکم قضایی قفل می‌شوند. برق، آب، گاز، دارو، نان و پرداختِ یارانه و مستمریِ بازنشستگان خطِ قرمزِ ۷۲ ساعت اول است تا هیچ شوک فقرزایی رخ ندهد. (<a href="../iran/economy-banks.html">شبیه‌ساز سپر ۹۰ روزهٔ معیشت ←</a> · <a href="constitution.html#L4">اصل ۱۴ ←</a>)</p>
      </div>
    </div>
  </section>

  <section class="disc-sec" id="constitution-box" style="--dc:#0A6B60">
    <div class="disc-h"><h2>فصل ۲ · کارگاه نوشتن قانون اساسی ایران به زبان ساده</h2><span class="badge">مشارکت شهروندی · رأی و کمیتهٔ علمی</span></div>
    <p class="disc-sub">همهٔ لایه‌ها، اصل‌ها و تبصره‌های قانون اساسی (شامل اصل ۱۳ عدالت انتقالی فردمحور و اصل ۱۴ امنیت معیشتی و بازنشستگی) با داستان‌های واقعی، تلهٔ واژه‌های مبهم، نقشهٔ ۱۲ علم لازم، رأی ۴گانه و پیشنهاد اصل جدید.</p>
    <div class="grid">
      <a class="card" href="constitution.html"><h3>ورود به کارگاه قانون اساسی (۶ لایه + ۱۴ اصل) ←</h3><p>خواندن هر اصل به زبان ساده و داستان، رأی دادن و دیدن شواهد علمی.</p></a>
      <a class="card" href="constitution.html#committee"><h3>کمیتهٔ بررسی علمی و سنجش عواقب ←</h3><p>پرونده‌هایی که شهروندان برای جمع‌آوری علم و سنجش عواقب ارجاع داده‌اند.</p></a>
      <a class="card" href="constitution.html#propose"><h3>پیشنهاد اصل یا تبصرهٔ جدید ←</h3><p>ثبت اصل تازه با داستان واقعی زندگی روزمره روی دستگاه خودت.</p></a>
    </div>
  </section>

  <section class="ds-act" id="act-ready" style="--ac:#0A6B60">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۳ · نمودارِ آمادگیِ صندلی‌ها و نهادها</span>
      <h2>در کدام رشته‌ها نقشه داریم و کدام صندلی‌ها هنوز خالی‌اند؟</h2>
      <p class="ds-act-lead">میله‌های نارنجی نشان‌دهندهٔ رشته‌هایی است که هنوز صندلی تخصصی و برنامهٔ روزِ بعدشان کم یا خالی است:</p>
    </div>
    <div class="ds-viz"><div class="ds-bars">{"".join(s_rows)}</div></div>
  </section>

  <div id="act-discs" style="scroll-margin-top:110px">
    <nav class="pill-bar" aria-label="رشته‌های علمی ساخت فردا">
      {"".join(pills)}
      <a href="#ds-story-finale">کتابخانه و صندلی خالی<b>{fa(len(sakht_srcs))}</b></a>
    </nav>
    {"".join(secs)}
  </div>
  {lib_sec}
</main>
<script>
(()=>{{
  const PH = [
    [
      ["اولویتِ مطلق ۷۲ ساعت اول", "آب، برق، گاز، داروخانه، بیمارستان، نان، اینترنت آزاد و پرداختِ حقوق کارمندان فنی بدون وقفه ادامه پیدا کند."],
      ["خطرِ بزرگِ این ساعت‌ها", "انتقام‌جوییِ خیابانی، غارت، یا توقف شبکهٔ بانکی و سوخت — به همین دلیل کنترلِ مدنیِ پلیس و حفظ کارمندانِ عادی حیاتی است."],
      ["رشته‌های درگیرِ خطِ مقدم", "سلامت و درمان · محیط‌زیست و آب‌وبرق · فناوری و اینترنت · امنیت مدنی و حقوق دادرسی."]
    ],
    [
      ["اولویتِ ماهِ اول", "آزادی زندانیان سیاسی، لغو سانسور و فیلترینگ، قفل‌کردنِ حساب‌های رانتی زیر نظر هیئت مستقل و اعلامِ شفافِ بودجهٔ کشور."],
      ["خطرِ بزرگِ ماهِ اول", "شوکِ قیمتیِ فقرزا یا مصادرهٔ قدرت توسط یک گروهِ مسلحِ تازه («بهارِ دروغین»)."],
      ["رشته‌های درگیر", "اقتصاد و بانک مرکزی · حقوق و عدالت انتقالی · رسانهٔ آزاد و شفافیت داده."]
    ],
    [
      ["اولویتِ ماه‌های ۲ تا ۶", "تشکیلِ مجلسِ مؤسسانِ آزاد، بررسی علمی عواقب هر اصل قانون اساسی با مشارکت عمومی و همه‌پرسی شفاف زیر نظر ناظران مستقل."],
      ["خطرِ بزرگِ این دوره", "نوشتن قانونِ پُر از واژه‌های کش‌دار و استثنا («مگر به تشخیص…») که راه را برای دیکتاتوری جدید باز بگذارد."],
      ["رشته‌های درگیر", "حقوق اساسی تطبیقی · سیاست‌گذاری و سنجش عواقب · فلسفهٔ سیاسی و جامعه‌شناسی."]
    ],
    [
      ["اولویتِ سالِ اول", "برگزاری انتخابات آزاد و چندحزبی، آغاز برنامهٔ احیای آب و انرژی، اصلاح نظام آموزش و ایجاد سازوکارِ بازگشتِ نخبگان و سرمایه."],
      ["خطرِ بزرگِ سالِ اول", "خستگیِ شهروندان از مشارکت و بازگشتِ فسادِ آرام در نبودِ رسانهٔ مستقل و دیوان محاسبات شفاف."],
      ["رشته‌های درگیر", "همهٔ ۱۵ رشتهٔ علمی در هماهنگیِ پیوسته با شورای محله‌ها و نهادهای مستقل."]
    ]
  ];
  const btns = document.getElementById("tl-btns"), out = document.getElementById("tl-out");
  if (!btns || !out) return;
  const draw = i => {{
    btns.querySelectorAll("[data-ph]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.ph) === i)));
    out.innerHTML = (PH[i] || PH[0]).map(([h, p]) => `<div class="tcard"><b>${{h}}</b><p>${{p}}</p></div>`).join("");
  }};
  btns.addEventListener("click", e => {{ const b = e.target.closest("[data-ph]"); if (b) draw(Number(b.dataset.ph)); }});
  draw(0);
}})();
</script>
</body></html>'''
    open(f'{R}/sakht/fields.html', 'w', encoding='utf-8').write(page)
    print(f'Built sakht/fields.html: {len(sakht_data.get("organs", []))} organs, {len(work_data.get("seats", []))} seats, {len(day_data.get("lanes", []))} day lanes')
    return {d['id']: {'seats': len(seats_by_disc[d['id']]), 'organs': len(organs_by_disc[d['id']]), 'lanes': len(lanes_by_disc[d['id']])} for d in DISCIPLINES}, len(sakht_srcs)

# ══════════════════════════════════════════════════════════════════════════════
# 4. BUILD STANDALONE BOTTOM SECTION PAGE: core/hamyari.html
# ══════════════════════════════════════════════════════════════════════════════
def build_hamyari_page():
    disc_opts = ''.join(f'<option value="{E(d["id"])}">{E(d["name"])}{" (جای خالی در لایهٔ ۱)" if not d["has_l1"] else ""}</option>' for d in DISCIPLINES)
    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم | دانش‌سرا</title>
<meta name="description" content="سرویس‌های عملی همیاری همین امروز: سفرهٔ محله (الگوی Too Good To Go برای نجات غذای مازاد)، کمک فوری در بحران (۱۱۵/۱۲۳)، دانستنی‌های بقا، همیاری محلی و جاهای خالی سرویس‌های بعدی.">
<link rel="stylesheet" href="design/tokens.css">
<style>
{SHARED_CSS}
.eco-svg{{width:100%;max-width:860px;height:auto;display:block;margin:4px auto;background:var(--paper);border:1px solid var(--line);border-radius:16px}}
.eco-svg a{{text-decoration:none}}
.eco-svg a:hover rect{{stroke-width:2.8}}
.intake-box{{padding:var(--s5);border-radius:16px;border:1.5px solid var(--primary);background:var(--surface);display:grid;gap:12px}}
.intake-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}}
.intake-box label{{display:grid;gap:4px;font-size:.84rem;font-weight:600;color:var(--ink)}}
.intake-box input,.intake-box select,.intake-box textarea{{font:inherit;font-size:.9rem;padding:8px 12px;border-radius:10px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink)}}
.intake-box textarea{{min-height:92px;resize:vertical}}
.btn-row{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.btn-p{{font:inherit;font-size:.88rem;font-weight:700;padding:9px 18px;border-radius:999px;border:0;background:var(--primary);color:#fff;cursor:pointer}}
.btn-g{{font:inherit;font-size:.85rem;padding:8px 15px;border-radius:999px;border:1px solid var(--line-strong);background:var(--paper);color:var(--ink);cursor:pointer}}
.saved-list{{display:grid;gap:8px;margin-top:6px}}
.saved-item{{padding:10px 13px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font-size:.84rem;line-height:1.75}}
.spot-card{{padding:16px 18px;border-radius:14px;border:1.5px solid #2F6B4F;background:color-mix(in srgb,#2F6B4F 7%,var(--surface));display:grid;gap:8px;text-decoration:none;color:var(--ink)}}
.spot-card:hover{{border-color:var(--primary)}}
.spot-card h3{{margin:0;font-size:1.08rem;color:#2F6B4F}}
.spot-card p{{margin:0;font-size:.86rem;line-height:1.85;color:var(--ink-2)}}
.story-hero{{padding:20px 22px;border-radius:18px;border:1px solid color-mix(in srgb,#2F6B4F 30%,var(--line));background:linear-gradient(135deg,color-mix(in srgb,#2F6B4F 8%,var(--surface)),var(--surface));margin:0 0 var(--s4);display:grid;gap:10px}}
</style>
</head><body data-ds-disc="econ">
<main class="wrap">
  <div class="story-hero">
    <span class="ds-act-kicker" style="--ac:#2F6B4F">همیاری و کمک عملیِ همین امروز</span>
    <h1>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم</h1>
    <p class="lead" style="margin:0">این بخش جدا از لایه‌های پژوهشی است و برای <b>سرویس‌های عملیِ زندگیِ همین امروزِ مردم ایران</b> ساخته شده: نجات غذای مازاد محله (هم‌الگوی Too Good To Go)، کمک فوری در بحران، سواد مالی و سپر دیجیتال و سرویس‌های بعدی که جایشان خالی است و با هم می‌سازیمشان.</p>
  </div>

  <nav class="ds-rail" aria-label="فصل‌های همیاری">
    <a href="#act-eco"><i>۱</i>از کجا شروع کنم؟</a>
    <a href="#sofreh-sec"><i>۲</i>سفرهٔ محله (Too Good To Go)</a>
    <a href="#urgent"><i>۳</i>کمک فوری و سپر امروز</a>
    <a href="#gaps-sec"><i>۴</i>۴ سرویسِ جای خالی</a>
    <a href="#intake"><i>۵</i>یادداشت مشکل و همکاری</a>
  </nav>

  <section class="ds-act" id="act-eco" style="--ac:#2F6B4F">
    <div class="ds-act-head">
      <span class="ds-act-kicker">فصل ۱ · انتخابِ سریعِ نیازِ همین الان</span>
      <h2>امروز دقیقاً به چه کمکی نیاز داری؟</h2>
      <p class="ds-act-lead">یکی از سه مسیر زیر را بزن تا مستقیم به ابزارِ درست برسی:</p>
    </div>
    <div class="ds-lab-btns" id="tri-btns">
      <button type="button" class="ds-lab-btn" data-tr="0" aria-pressed="true">🥖 دنبال صرفه‌جویی غذا و راه‌اندازی «سفرهٔ محله»ام</button>
      <button type="button" class="ds-lab-btn" data-tr="1" aria-pressed="false">🚨 فشار شدید، ترس یا خطر فوری هست (۱۱۵/۱۲۳)</button>
      <button type="button" class="ds-lab-btn" data-tr="2" aria-pressed="false">🤝 می‌خواهم مشکلی از ایران برسانم یا همکاری کنم</button>
    </div>
    <div class="ds-lab-out" id="tri-out"></div>
  </section>

  <section class="disc-sec" id="sofreh-sec" style="--dc:#2F6B4F">
    <div class="disc-h"><h2>۲ · سرویس‌های زندهٔ همیاریِ محله: «دیده‌بان مکانِ ایران» و «سفرهٔ محله»</h2><span class="badge">پایلوت‌های فعال · بی‌نام و امن</span></div>
    <p class="disc-sub">دو ابزارِ عملیِ مستقیم برای زندگیِ امروزِ محله‌ها: گزارشِ بی‌نامِ مشکلات مکانی روی نقشه (با پل گوگل‌مپ و پاک‌سازی EXIF) + نجاتِ غذای سالمِ آخر شب با ۶۵٪ تخفیف.</p>
    <div class="grid" style="margin-top:8px">
      <a class="spot-card" href="city-watch.html" style="border-color:#0A6B60;background:color-mix(in srgb,#0A6B60 7%,var(--surface))">
        <h3 style="color:#0A6B60">📍 جدید: دیده‌بان مکانِ ایران (نقشهٔ مردمیِ مشکلات محله) ←</h3>
        <p>مشکلِ یک نقطه را با لینک گوگل‌مپ و عکسِ پاک‌سازی‌شده از EXIF (و قلم‌موی تارکردن چهره و پلاک) بی‌نام ثبت کن: زبالهٔ مزمن، نقاط ناامن برای زنان و دختران، نقاط حادثه‌خیز و نیاز به مددکاری — با سپر ضدِسوءاستفاده.</p>
      </a>
      <a class="spot-card" href="sofreh.html">
        <h3>🥖 سفرهٔ محله (MVP زنده · الگوی Too Good To Go) ←</h3>
        <p>همین الان مثل کاربر واقعی یک بستهٔ غافلگیری ۶۵٪ ارزان‌تر یا «بستهٔ مهربانی» رزرو کن و کد تحویل ۴ رقمی بگیر، یا به‌عنوان نانوایی و کترینگ بستهٔ امشب را منتشر کن.</p>
      </a>
    </div>
  </section>

  <section class="disc-sec" id="urgent" style="--dc:#A8481A">
    <div class="disc-h"><h2>۳ · کمک فوری در بحران، دانستنی‌های بقا و همیاریِ محلی</h2><span class="badge">فعال و آماده</span></div>
    <p class="disc-sub">فشردهٔ ابزارهایی که جان، امنیت، معیشت و همبستگیِ روزمره را حفظ می‌کنند (پرونده‌های تخصصیِ روان‌شناسی مانند خودشیفتگی در لایهٔ ۱ ویکی روان‌شناسی قرار دارند).</p>
    <div class="grid">
      <a class="card" href="../psy/topics/crisis.html"><h3>کمک فوری در بحران روانی (۱۱۵ و ۱۲۳) ←</h3><p>راهنمای گام‌به‌گام و آرام برای لحظه‌های بحران، اضطراب شدید، افکار آسیب و خشونت.</p></a>
      <a class="card" href="literacy.html" style="border-color:#0f766e"><h3>سواد مالی، هوش مصنوعی و سپر دیجیتال (جدید) ←</h3><p>رادار تشخیص رویافروشی و قمارِ ترید، مهار پرونده‌سازی مجازی، آیندهٔ شغلی با AI و چک‌لیست امنیت دیجیتال.</p></a>
      <a class="card" href="../iran/tools/check.html"><h3>سنجش شایعه و پروپاگاندا پیش از بازنشر ←</h3><p>چطور ادعاهای وایرال‌شده و خبرهای بحران را سریع راستی‌آزمایی کنیم تا ابزار ترس نشویم.</p></a>
      <a class="card" href="../iran/tools/guess.html"><h3>تصویر واقعی ایران در عدد ←</h3><p>۲۳ عدد کلیدی با منبع که شکاف میان تصور و واقعیت را نشان می‌دهد.</p></a>
      <a class="card" href="../sakht/day.html"><h3>آمادگی خانگی و محلی برای روزهای بحران ←</h3><p>چک‌لیست عملی هر شهروند: شماره‌های ضروری، آب و دارو، خبرگیری از همسایهٔ سالمند.</p></a>
      <a class="card" href="contribute.html"><h3>تابلوی تصمیم‌ها، ممیزی منابع و مشارکت امن ←</h3><p>راه‌های کم‌خطر برای کمک به راستی‌آزمایی، ترجمه و تکمیل جاهای خالی.</p></a>
    </div>
  </section>

  <section class="disc-sec is-gap" id="gaps-sec" style="--dc:#B45309">
    <div class="disc-h"><h2>۴ · جای خالیِ سرویس‌های بعدیِ همیاری (در نوبت طراحی و راه‌اندازی)</h2><span class="badge gap">۴ جای خالیِ همیاری</span></div>
    <p class="disc-sub">کنار «سفرهٔ محله» و «سپر مالی و دیجیتال»، این ۴ سرویسِ عملیِ روزمره هنوز جای خالی دارند؛ هر کس ایده، تجربه یا توان اجرایی برای یکی از آن‌ها دارد می‌تواند پایین همین صفحه ثبت کند:</p>
    <div class="grid">
      <div class="card" style="border-style:dashed"><div class="meta"><span class="badge gap">جای خالی · سلامت محله</span></div><h3>بانک دارو و تجهیزات پزشکیِ محله</h3><p>اتصالِ امن و با نظارت داروسازِ داوطلب برای تجهیزات توانبخشی (ویلچر، عصا، اکسیژن‌ساز) و داروهای کمیاب.</p></div>
      <div class="card" style="border-style:dashed"><div class="meta"><span class="badge gap">جای خالی · صرفه‌جویی</span></div><h3>کتابخانهٔ اشیا و ابزارِ محله (Library of Things)</h3><p>قرض‌گرفتنِ ابزار فنی، لوازم کودک و وسایل کم‌مصرف میان همسایه‌ها به‌جای خرید پرهزینهٔ تکراری.</p></div>
      <div class="card" style="border-style:dashed"><div class="meta"><span class="badge gap">جای خالی · معیشت</span></div><h3>تعاونیِ خریدِ مستقیمِ محله‌ای</h3><p>خرید گروهیِ اقلام پایه مستقیم از کشاورز و تولیدکننده بدون دلال برای پایین آوردن هزینهٔ سبد خانوار.</p></div>
      <div class="card" style="border-style:dashed"><div class="meta"><span class="badge gap">جای خالی · کار و مسکن</span></div><h3>شبکهٔ همیاریِ اجاره، کارآموزی و مهارت‌آموزی</h3><p>معرفی بی‌واسطهٔ کارآموزی، آموزش مهارت درآمدزا و هم‌خانه‌شدن امن برای دانشجویان و جوانان.</p></div>
    </div>
  </section>

  <section class="disc-sec" id="intake" style="--dc:#0A6B60">
    <div class="disc-h"><h2>۵ · دفتر یادداشت مشکل‌ها و نیازهای مردم ایران</h2><span class="badge">فقط روی دستگاه خودت · فرستاده نمی‌شود</span></div>
    <p class="disc-sub">اولویتِ علم‌ها از دلِ دردهای واقعی مردم بیرون می‌آید. هر مشکل، نیاز روزمره، لینک یا ایده‌ای داری خیلی ساده همین‌جا بنویس (بدون نام واقعیِ افراد داخل ایران).</p>
    <p class="disc-sub" id="intake-truth" style="padding:10px 14px;border-radius:12px;border:1px solid var(--warn);background:var(--surface)"><b>پیش از نوشتن بدان:</b> این سایت هنوز راهی برای فرستادن ندارد. نوشته‌ات به دست دانش‌سرا نمی‌رسد؛ فقط در همین مرورگر ذخیره و در حافظهٔ کپی دستگاه گذاشته می‌شود، و هر کس این دستگاه را باز کند می‌تواند آن را بخواند. بعد از کارت «پاک کردن» را بزن. دکمهٔ «بگو» صدایت را در بعضی مرورگرها، مثل کروم، برای تبدیل به نوشته به سرور شرکت سازندهٔ مرورگر می‌فرستد؛ برای حرف حساس از آن استفاده نکن.</p>
    <div class="intake-box">
      <textarea id="inBody" placeholder="هر مشکل، نیاز، لینک یا پیشنهادی به ذهنت می‌رسد خیلی ساده بنویس یا دکمهٔ «بگو» را بزن…"></textarea>
      <div class="btn-row">
        <button type="button" class="btn-p" id="btnAddProb">ذخیره در این مرورگر و کپی</button>
        <button type="button" class="btn-g" id="btnMicProb" hidden>🎙️ بگو (صوتی)</button>
        <button type="button" class="btn-g" id="btnCopyAll">کپی کل فهرست</button>
        <button type="button" class="btn-g" id="btnClearAll">پاک کردن</button>
        <span id="inMsg" style="font-size:.82rem;color:var(--primary)"></span>
      </div>
      <div id="savedList" class="saved-list"></div>
    </div>
  </section>

  <section class="disc-sec" id="library" style="--dc:#6b4a2f">
    <div class="disc-h"><h2>۶ · کتابخانه، جاهای خالی و متخصصانِ همیاری و معیشت</h2><span class="badge">قفسهٔ یکپارچه</span></div>
    <div data-ds-shelf data-scope="econ" data-title="قفسهٔ منابع، جاهای خالی و متخصصانِ همیاری، اقتصاد محلی و معیشت"></div>
  </section>
</main>
<script>
(()=>{{
  const TRI = [
    "<p style='margin:0'><b>سفرهٔ محله (هم‌الگوی Too Good To Go):</b> <a href='sofreh.html'><b>ورود به شبیه‌ساز بستهٔ غافلگیری و نقشهٔ پایلوت ۴ هفته‌ای ←</b></a> — ببین چطور غذای سالمِ آخر شب با ۶۵٪ تخفیف هم به نفع خانوار است و هم به نفع نانوایی و کترینگ محله.</p>",
    "<p style='margin:0'><b>اول ایمنی و آرام‌کردنِ لحظه:</b> اگر در ایران هستی: <b>اورژانس ۱۱۵</b>، <b>اورژانس اجتماعی ۱۲۳</b>، <b>پلیس ۱۱۰</b>. اگر نفس‌تنگ یا وحشت‌زده‌ای، اول راهنمای آرام و گام‌به‌گامِ <a href='../psy/topics/crisis.html'><b>کمک فوری در بحران روانی ←</b></a> را باز کن و خودت را به یک آدمِ امن برسان.</p>",
    "<p style='margin:0'><b>مشکلی می‌بینی که اینجا نیست؟</b> پایین همین صفحه در <a href='#intake'><b>دفتر یادداشت</b></a> ساده بنویس چه گره‌ای در زندگی مردم هست (روی دستگاه خودت می‌ماند و فرستاده نمی‌شود)، یا برای یکی از <a href='#gaps-sec'><b>۴ سرویسِ جای خالی همیاری</b></a> همراه شو.</p>"
  ];
  const tb = document.getElementById("tri-btns"), to = document.getElementById("tri-out");
  if (tb && to) {{
    const sh = i => {{
      tb.querySelectorAll("[data-tr]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.tr) === i)));
      to.innerHTML = TRI[i] || TRI[0];
    }};
    tb.addEventListener("click", e => {{ const b = e.target.closest("[data-tr]"); if (b) sh(Number(b.dataset.tr)); }});
    sh(0);
  }}
}})();
</script>
<script>
(()=>{{
  const KEY="ds-hamyari-intake-v1";
  const $=id=>document.getElementById(id);
  const load=()=>{{try{{return JSON.parse(localStorage.getItem(KEY)||"[]");}}catch(_){{return [];}}}};
  const save=a=>{{try{{localStorage.setItem(KEY,JSON.stringify(a));}}catch(_){{}}}};
  const esc=s=>String(s||"").replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
  const fmt=a=>a.map((x,i)=>`${{i+1}}. ${{x.body || x.title}}`).join("\\n\\n");
  function render(){{
    const a=load();
    $("savedList").innerHTML=a.length?a.map((x,i)=>`<div class="saved-item"><b>${{i+1}}.</b> ${{esc(x.body || x.title)}}</div>`).join(""):'<p class="disc-sub" style="margin:0">هنوز چیزی روی این دستگاه ننوشته‌ای.</p>';
  }}
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const mb = $("btnMicProb");
  if (SR && mb) {{
    mb.hidden = false;
    mb.onclick = () => {{
      if (mb._r) {{ mb._r.stop(); return; }}
      const r = new SR(); r.lang = "fa-IR"; r.interimResults = false; mb._r = r;
      mb.textContent = "⏹ گوش می‌دهم…";
      r.onresult = e => {{ const t = Array.from(e.results).map(x=>x[0].transcript).join(" ").trim(); if (t) $("inBody").value = ($("inBody").value ? $("inBody").value + " " : "") + t; }};
      const done = () => {{ mb._r = null; mb.textContent = "🎙️ بگو (صوتی)"; }};
      r.onend = done; r.onerror = done; try {{ r.start(); }} catch(_) {{ done(); }}
    }};
  }}
  $("btnAddProb").onclick=async()=>{{
    const body=$("inBody").value.trim();
    if(!body){{$("inMsg").textContent="اول یک جمله بنویس یا با میکروفون بگو.";return;}}
    const a=load(); a.unshift({{title: body.slice(0, 70), body}}); save(a); render();
    $("inBody").value="";
    try{{await navigator.clipboard.writeText(fmt(a)); $("inMsg").textContent="✓ در همین مرورگر ذخیره و کپی شد. به جایی فرستاده نشد.";}}
    catch(_){{$("inMsg").textContent="✓ در همین مرورگر ذخیره شد. به جایی فرستاده نشد.";}}
  }};
  $("btnCopyAll").onclick=async()=>{{
    const a=load(); if(!a.length){{$("inMsg").textContent="فهرست خالی است.";return;}}
    try{{await navigator.clipboard.writeText(fmt(a)); $("inMsg").textContent="کل فهرست کپی شد. به جایی فرستاده نشد.";}}
    catch(_){{$("inMsg").textContent="کپی خودکار ممکن نبود.";}}
  }};
  $("btnClearAll").onclick=()=>{{save([]); render(); $("inMsg").textContent="فهرست این مرورگر پاک شد.";}};
  render();
}})();
</script>
</body></html>'''
    open(f'{R}/core/hamyari.html', 'w', encoding='utf-8').write(page)
    print('Built core/hamyari.html')

if __name__ == '__main__':
    build_iran_layer2()
    l3_counts = build_problems_layer3()
    l4_counts, sakht_src_cnt = build_sakht_layer4()
    build_hamyari_page()
    spine_stats = {
        'library_total': len(lib_items),
        'iran_library': len(iran_lib),
        'sakht_sources': sakht_src_cnt,
        'l2': {d['id']: {'notes': len(iran_notes_by_disc[d['id']]), 'concepts': len(iran_concepts_by_disc[d['id']])} for d in DISCIPLINES},
        'l3': l3_counts,
        'l4': l4_counts,
    }
    json.dump(spine_stats, open(f'{R}/data/spine-counts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Wrote data/spine-counts.json')
