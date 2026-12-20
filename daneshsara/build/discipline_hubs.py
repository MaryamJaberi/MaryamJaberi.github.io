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

# Classify the 41 iran/*.json statistical notes into the 11 disciplines
iran_notes_by_disc = {d['id']: [] for d in DISCIPLINES}
for n in iran_notes:
    q = (n.get('question') or {}).get('fa', '')
    fnd = (n.get('finding') or {}).get('fa', '')
    dom = n.get('domain', 'soc')
    blob = q + ' ' + fnd
    if dom == 'psy':
        disc = 'psy'
    elif dom == 'tabar':
        disc = 'tabar'
    elif any(k in blob for k in ('تورم', 'فقر', 'جینی', 'نابرابری درآمد', 'بیکار', 'مسکن', 'اقتصاد', 'مزد')):
        disc = 'econ'
    elif any(k in blob for k in ('آب', 'فرونشست', 'آلودگی', 'محیط‌زیست', 'برق', 'انرژی')):
        disc = 'env'
    elif any(k in blob for k in ('اعدام', 'زندانی', 'بازداشت', 'قانون', 'حقوق', 'قضایی', 'کودک‌همسری')):
        disc = 'law'
    elif any(k in blob for k in ('تحریم', 'دیپلماسی', 'سیاست خارجی', 'امنیت ملی')):
        disc = 'intl'
    elif any(k in blob for k in ('آموزش', 'مدرسه', 'بی‌سوادی', 'دانشجو', 'دانشگاه')):
        disc = 'edu'
    elif any(k in blob for k in ('پزشک', 'درمان', 'سلامت', 'بیمارستان', 'دارو')):
        disc = 'health'
    elif any(k in blob for k in ('اینترنت', 'فیلتر', 'شنود', 'دیجیتال')):
        disc = 'tech'
    elif any(k in blob for k in ('زبان', 'رسانه')):
        disc = 'zaban'
    else:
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
        for n in notes:
            slug = n['id'].split(':')[1]
            g = n.get('grade', 'C')
            cards_html.append(
                f'<a class="card" href="entries.html#{E(slug)}">'
                f'<div class="meta"><span class="grade g{E(g)}">کیفیت {E(g)}</span>'
                f'<span class="tag">آمار ایران · {E(str(n.get("year") or ""))}</span></div>'
                f'<h3>{E((n.get("question") or {}).get("fa", ""))}</h3>'
                f'<p>{E(((n.get("finding") or {}).get("fa", ""))[:175])}…</p></a>'
            )

        shown_concepts = concepts[:6]
        more_concepts = concepts[6:]
        for c in shown_concepts:
            cards_html.append(
                f'<a class="card" href="{E(c["u"])}">'
                f'<div class="meta"><span class="tag">مدخل علمی دربارهٔ ایران</span></div>'
                f'<h3>{E(c["t"])}</h3>'
                f'<p>{E(c["s"])}{"…" if len(c["s"]) >= 158 else ""}</p></a>'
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
                + ' <a href="../core/hamyari.html#intake">ثبت داده یا منبع برای این جای خالی ←</a>'
            )
            body += f'<div class="gap-box" style="margin-top:10px">{need_msg}</div>'

        body += (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../core/library.html?disc={did}#needs">📥 قفسه، جاهای خالی و آپلود منبع ({E(d["name"])}) ←</a>'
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
    lib_sec = f'''
<section class="disc-sec" id="d-library" style="--dc:#6b4a2f">
  <div class="disc-h"><h2>کتابخانهٔ ایران (قفسهٔ یکپارچهٔ کتاب‌ها و سخنرانی‌ها)</h2><span class="badge">{fa(len(iran_lib))} اثر دربارهٔ ایران</span></div>
  <p class="disc-sub">دقیقاً با همان الگوی کتابخانهٔ علم دانش‌سرا: هر عطف کتاب بر اساس ردهٔ اعتبار رنگ‌آمیزی شده و با کلیک روی هر کتاب، نمرهٔ اعتبار، سنجش و پیوندهایش باز می‌شود.</p>
  <div data-ds-shelf data-scope="iran" data-title="قفسهٔ کتاب‌ها و سخنرانی‌های ایران"></div>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>علم دربارهٔ ایران (به تفکیک رشته‌های علمی) | دانش‌سرا</title>
<meta name="description" content="همهٔ آمارها، پژوهش‌ها، داده‌های ایران و کتابخانهٔ ایران دسته‌بندی‌شده بر اساس همان رشته‌های علمی لایهٔ یکم همراه با نمایش جاهای خالی.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}</style>
</head><body>
<main class="wrap">
  <h1>لایهٔ ۲ · علم دربارهٔ ایران</h1>
  <p class="lead">هر آنچه دربارهٔ ایران داریم — از آمارهای کیفی‌سنجی‌شده (A تا D) تا مدخل‌های علمی، کتاب‌ها و سخنرانی‌ها — دقیقاً بر پایهٔ <b>همان رشته‌های علمیِ لایهٔ اول</b> چیده شده تا هم تصویر ایران در هر علم روشن باشد و هم دقیقاً ببینیم کجاها هنوز خالی است و به داده نیاز داریم.</p>
  <nav class="pill-bar" aria-label="رشته‌های علمی در ایران">
    {"".join(pills)}
    <a href="#d-links">ارتباط علم‌ها در ایران</a>
    <a href="#d-library">کتابخانهٔ ایران<b>{fa(len(iran_lib))}</b></a>
  </nav>
  <div class="tool-strip">
    <span>ابزارهای سنجش و آزمون:</span>
    <a href="entries.html">فهرست همهٔ {fa(len(iran_notes))} پروندهٔ آماری</a>
    <a href="tools/guess.html">اول حدس بزن: ایران در عدد</a>
    <a href="tools/check.html">راستی‌آزمای ادعا</a>
    <a href="tools/media-mirror.html">آینهٔ رسانه‌ها</a>
    <a href="../core/seen.html">دیده‌ها در شبکه‌ها</a>
    <span style="margin-inline-start:auto;font-weight:400;color:var(--ink-3)">کیفیت شواهد: A عالی · B خوب · C متوسط · D ضعیف</span>
  </div>
  {"".join(secs)}
  {links_sec}
  {lib_sec}
</main>
</body></html>'''
    open(f'{R}/iran/index.html', 'w', encoding='utf-8').write(page)
    print(f'Built iran/index.html: {len(iran_notes)} notes, {sum(len(v) for v in iran_concepts_by_disc.values())} iran concepts, {len(iran_lib)} iran library items')

# ══════════════════════════════════════════════════════════════════════════════
# 2. BUILD LAYER 3: iran/problems.html
# ══════════════════════════════════════════════════════════════════════════════
PROB_DOMAIN_TO_DISC = {
    'econ': 'econ',
    'city': 'env',
    'water': 'env',
    'env': 'env',
    'energy': 'env',
    'health': 'health',
    'edu': 'edu',
    'sec': 'intl',
    'intl': 'intl',
    'law': 'law',
    'rights': 'law',
    'psy': 'psy',
    'soc': 'soc',
    'trust': 'soc',
    'pol': 'phil',
    'media': 'zaban',
    'hist': 'tarikh',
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
        if any(k in t for k in ('اعتیاد', 'روان', 'اضطراب', 'افسردگی', 'خشونت خانگی', 'تروما')):
            disc = 'psy'
        elif any(k in t for k in ('مسکن', 'تورم', 'بیکاری', 'بدهی', 'فقر', 'فساد', 'معیشت')):
            disc = 'econ'
        elif any(k in t for k in ('آب', 'آلودگی', 'فرونشست', 'برق', 'گاز', 'انرژی', 'محیط')):
            disc = 'env'
        elif any(k in t for k in ('تحریم', 'سیاست خارجی', 'انزوای بین‌المللی', 'جنگ', 'امنیت')):
            disc = 'intl'
        elif any(k in t for k in ('آموزش', 'مدرسه', 'دانشگاه', 'مهاجرت نخبگان')):
            disc = 'edu'
        elif any(k in t for k in ('درمان', 'بیمارستان', 'دارو', 'بهداشت')):
            disc = 'health'
        elif any(k in t for k in ('قانون', 'قضا', 'زندانی', 'زنان', 'آزادی', 'دادگاه', 'حجاب')):
            disc = 'law'
        elif any(k in t for k in ('فیلتر', 'اینترنت', 'شنود', 'دیجیتال')):
            disc = 'tech'
        elif any(k in t for k in ('سانسور', 'رسانه')):
            disc = 'zaban'
        probs_by_disc[disc].append(pr)

    flows_by_disc = {d['id']: [] for d in DISCIPLINES}
    for fl in flows:
        fid = fl.get('id', '')
        flows_by_disc[FLOW_TO_DISC.get(fid, 'soc')].append(fl)

    # Extra key historical/structural dossiers mapped into disciplines
    extra_dossiers = {
        'tarikh': [
            ('آبان ۱۳۹۸ و موج‌های اعتراضی (۱۳۸۸–۱۴۰۱)', 'بررسی مستند و چندمنبعیِ خیزش‌ها و تغییر الگوی سرکوب.', '../tarikh/entries.html#aban-1398-november-2019'),
            ('همهٔ جنگ‌های ایران و جهان', 'اثر جنگ‌ها بر جمعیت، اقتصاد، مرزها و ساختار قدرت ایران.', '../tarikh/entries.html#iran-wars-overview'),
            ('جنگ ایران و عراق (۱۳۵۹–۱۳۶۷)', 'چطور هشت سال جنگ ساختار امنیتی و اقتصادی کشور را دگرگون کرد.', '../tarikh/entries.html#iran-iraq-war'),
        ],
        'phil': [
            ('بحران مشروعیت، اعتماد و کارآمدی دولت', 'وقتی حکومت از کارآمدی و اعتماد عمومی تهی می‌شود و تنها به اجبار تکیه می‌کند.', '../soc/entries.html#legitimacy-trust-function'),
        ],
        'zaban': [
            ('سانسور، سانسور نامرئی در رسانه و دست‌کاری زبان', 'چطور ساختار انحصاری رسانه و واژه‌های مبهم، واقعیت و گفت‌وگوی عمومی را مخدوش می‌کنند.', '../soc/entries.html#bourdieu-on-television-invisible-censorship'),
        ],
        'myth': [
            ('تلهٔ منجی‌گرایی و دوگانه‌سازیِ اسطوره‌ای', 'چطور روایت‌های اسطوره‌ای ترس، دشمن‌تراشی و انتظار منجی را بازتولید می‌کنند.', '../soc/entries.html#mythic-power-symbols-iran'),
        ],
        'tech': [
            ('فیلترینگ سراسری، قطع اینترنت و شنود بی‌ضابطه', 'آسیب معیشتی، روانی و امنیتی قطع اینترنت و نبود حریم خصوصی دیجیتال در ایران.', '../sakht/constitution.html#L5'),
        ],
        'intl': [
            ('تحریم، انزوای بین‌المللی و کنترل مدنیِ نیروهای مسلح', 'چطور تنش خارجی، تحریم‌های پایدار و نبود نظارت مدنی بر نیروهای نظامی اقتصاد و امنیت ایران را فرسوده است.', '../sakht/constitution.html#L4'),
        ],
        'policy': [
            ('قانون‌گذاریِ بدون سنجش علمیِ عواقب', 'تصویب قوانین شتاب‌زده و پر از واژه‌های مبهم بدون سنجش اثر اقتصادی و اجتماعی پیش از اجرا.', '../sakht/constitution.html#committee'),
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
            cards.append(
                f'<a class="card" href="../simorgh/par/problems.html#{E(pr["id"])}">'
                f'<div class="meta"><span class="tag">گرهٔ ساختاری ایران</span></div>'
                f'<h3>{E(pr["t"])}</h3>'
                f'<p>{E(pr.get("d") or pr.get("sum") or "مشاهدهٔ جزئیات، ریشه‌ها و شواهد این گره در پروندهٔ ۲۴ مشکل اصلی ایران.")}</p></a>'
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
                f'<p>{E(fs_s[:165])}</p></a>'
            )
        for t, desc, u in exs:
            cards.append(
                f'<a class="card" href="{E(u)}">'
                f'<div class="meta"><span class="tag">پروندهٔ مستند</span></div>'
                f'<h3>{E(t)}</h3><p>{E(desc)}</p></a>'
            )

        gap_html = ''
        if not d['has_l1']:
            gap_html = (
                f'<div class="gap-box" style="margin-top:10px">'
                f'<b>اولویتِ جای خالی علمی:</b> این آسیب‌ها مستقیماً به رشتهٔ <b>{E(d["name"])}</b> تعلق دارند، اما هنوز ویکیِ پایهٔ این رشته در لایهٔ ۱ و پروندهٔ کاملش در لایهٔ ۲ ساخته نشده است. '
                f'با توجه به شدت این گره‌ها، ساختن ویکی و داده‌های <b>{E(d["name"])}</b> در اولویت بعدی است. '
                f'<a href="../core/hamyari.html#intake">پیشنهاد یا منبع برای این رشته ثبت کن ←</a></div>'
            )
        elif not cards:
            gap_html = (
                f'<div class="gap-box">هنوز آسیبِ مستقلی در این دسته ثبت نشده است. '
                f'<a href="../core/hamyari.html#intake">ثبت مشکل یا آسیب واقعی مردم در {E(d["name"])} ←</a></div>'
            )

        disc_actions = (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../core/library.html?disc={did}#needs">📥 جاهای خالی و آپلود منابعِ {E(d["name"])} ←</a>'
            f'<a href="../core/library.html?disc={did}#talent">👥 متخصصان مورد نیاز و معرفیِ {E(d["name"])} ←</a>'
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

    lib_sec = f'''
<section class="disc-sec" id="d-library" style="--dc:#6b4a2f">
  <div class="disc-h"><h2>کتابخانه و منابعِ آسیب‌ها و مشکل‌های ایران</h2><span class="badge">قفسهٔ یکپارچه · کتاب، گزارش و سخنرانی</span></div>
  <p class="disc-sub">همهٔ منابع مستند، کتاب‌ها و سخنرانی‌های مرتبط با بحران‌ها، اقتصاد، حقوق، محیط‌زیست و تاریخ معاصر ایران — با همان قفسهٔ کتابخانهٔ علم:</p>
  <div data-ds-shelf data-scope="problems" data-title="قفسهٔ منابع آسیب‌ها و بحران‌های ایران"></div>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>مشکل‌ها و آسیب‌های امروز ایران (به تفکیک رشته‌های علمی) | دانش‌سرا</title>
<meta name="description" content="دسته‌بندی ۲۴ گرهٔ اصلی، زنجیره‌های علّی آسیب، موج‌های اعتراضی و جنگ‌های ایران بر اساس رشته‌های علمی همراه با نمایش علم‌های غایب در اولویت ساخت.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}</style>
</head><body>
<main class="wrap">
  <h1>لایهٔ ۳ · مشکل‌ها و آسیب‌های امروز ما</h1>
  <p class="lead">همهٔ آسیب‌ها، ۲۴ گرهٔ اصلی، زنجیره‌های علّی و پرونده‌های بحران ایران اینجا بر اساس <b>{fa(len(DISCIPLINES))} رشتهٔ علمیِ مشترک</b> چیده شده‌اند. هرجا مشکلی داریم که هنوز علمِ پایه‌اش در لایهٔ ۱ و ۲ کامل نیست ({'، '.join(f'<b>{E(d["name"])}</b>' for d in DISCIPLINES if not d['has_l1'])})، جای خالی‌اش مشخص شده تا دقیقاً همین آسیب‌ها اولویتِ ساخت علم را تعیین کنند.</p>
  <nav class="pill-bar" aria-label="رشته‌های علمی آسیب‌ها">
    {"".join(pills)}
    <a href="#d-library">کتابخانهٔ آسیب‌ها</a>
  </nav>
  <div class="tool-strip">
    <span>ابزارهای کلان:</span>
    <a href="../naghshe.html">نقشهٔ مسئلهٔ ایران</a>
    <a href="../miyan/roots.html">ریشه‌یابی آسیب‌ها</a>
    <a href="../simorgh/par/problems.html">۲۴ مشکل اصلی کشور</a>
    <a href="../core/hamyari.html#intake">ثبت مشکل جدید از مردم ایران ←</a>
  </div>
  {"".join(secs)}
  {lib_sec}
</main>
</body></html>'''
    open(f'{R}/iran/problems.html', 'w', encoding='utf-8').write(page)
    print(f'Built iran/problems.html: {len(problems_data)} problems, {len(flows)} causal flows')
    return {d['id']: {'probs': len(probs_by_disc[d['id']]), 'flows': len(flows_by_disc[d['id']]), 'dossiers': len(extra_dossiers.get(d['id'], []))} for d in DISCIPLINES}

# ══════════════════════════════════════════════════════════════════════════════
# 3. BUILD LAYER 4: sakht/fields.html
# ══════════════════════════════════════════════════════════════════════════════
SEAT_TO_DISC = {
    'law': 'law',
    'econ': 'econ',
    'water': 'env',
    'energy': 'env',
    'env': 'env',
    'health': 'health',
    'edu': 'edu',
    'psy': 'psy',
    'soc': 'soc',
    'media': 'zaban',
    'tech': 'tech',
    'policy': 'policy',
    'sec': 'intl',
    'intl': 'intl',
    'hist': 'tarikh',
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
                f'<p>{E((s.get("who") or s.get("why") or "")[:165])}</p></a>'
            )
        for org in orgs:
            t = org.get('t') or org.get('k') or org.get('name') or ''
            desc = org.get('d') or org.get('what') or org.get('why') or ''
            cards.append(
                f'<a class="card" href="index.html">'
                f'<div class="meta"><span class="tag">نهاد ضروری ساخت ایران</span></div>'
                f'<h3>{E(t)}</h3><p>{E(desc[:165])}</p></a>'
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
                f'<p>{E((ln.get("d") or "") + (" — " + first_step if first_step else ""))}</p></a>'
            )

        if did == 'phil':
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
        body = f'<div class="grid">{"".join(cards)}</div>' if cards else (
            f'<div class="gap-box">هنوز صندلی تخصصی یا نهادِ مشخصی برای <b>{E(d["name"])}</b> در نقشهٔ فردا ثبت نشده است. '
            f'<a href="../core/contribute.html">پیشنهاد یا همکاری تخصصی ←</a></div>'
        )
        disc_actions = (
            f'<div class="chip-links" style="margin-top:10px">'
            f'<a href="../core/library.html?disc={did}#needs">📥 قفسه و آپلود منابعِ {E(d["name"])} ←</a>'
            f'<a href="../core/library.html?disc={did}#talent">👥 متخصصان و رزومه‌های لازمِ {E(d["name"])} ←</a>'
            f'</div>'
        )
        secs.append(
            f'<section class="disc-sec{" is-gap" if not cards else ""}" id="d-{did}" style="--dc:{d["color"]}">'
            f'<div class="disc-h"><h2>{E(d["name"])} <span class="badge">{fa(len(seats))} صندلی · {fa(len(orgs))} نهاد · {fa(len(lanes))} مسیر روز بعد</span></h2>'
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
    lib_sec = f'''
<section class="disc-sec" id="d-library" style="--dc:#6b4a2f">
  <div class="disc-h"><h2>کتابخانه و منابعِ راه‌حل، قانون اساسی و ساختِ فردا</h2><span class="badge">{fa(len(sakht_srcs))} سند گذار + قفسهٔ کتابخانه</span></div>
  <p class="disc-sub">گزارش‌های بین‌المللی تثبیت و بازسازی (بانک جهانی، USIP، RAND) در کنار قفسهٔ یکپارچهٔ کتاب‌ها و سخنرانی‌های گذار، اقتصاد و حقوق اساسی:</p>
  <div data-ds-shelf data-scope="sakht" data-title="قفسهٔ کتاب‌ها و سخنرانی‌های ساخت فردا و گذار"></div>
  <details class="more" style="margin-top:12px"><summary>نمایش {fa(len(sakht_srcs))} سند و گزارش فنیِ ساخت ایران ▾</summary><div class="lib-list" style="margin-top:8px">{lib_cards}</div></details>
  <div class="chip-links" style="margin-top:12px">
    <a href="index.html">نمای کامل ساخت ایران ←</a>
    <a href="day.html">جدول زمانی روزِ بعد ←</a>
    <a href="work.html">همهٔ صندلی‌های تخصصی ←</a>
  </div>
</section>'''

    page = f'''<!doctype html>
<html lang="fa" dir="rtl"><head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>راه‌حل، متخصصان و ساختِ فردا (به تفکیک رشته‌های علمی) | دانش‌سرا</title>
<meta name="description" content="نهادهای ضروری ساخت ایران، نقشهٔ روزِ بعد و صندلی‌های تخصصی چیده‌شده بر اساس رشته‌های علمی همراه با کتابخانهٔ منابع گذار.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>{SHARED_CSS}</style>
</head><body>
<main class="wrap">
  <h1>لایهٔ ۴ · راه‌حل، قانون اساسی و ساختِ فردا</h1>
  <p class="lead">به‌جای پراکندگی میان «قانون اساسی»، «ساخت ایران»، «روزِ بعد» و «صندلی‌های تخصصی»، همه‌چیز اینجا دقیقاً روی <b>همان {fa(len(DISCIPLINES))} رشتهٔ علمیِ لایه‌های ۱ تا ۳</b> چیده شده است تا برای هر مشکل در لایهٔ ۳، دقیقاً ببینیم چه اصل قانونی، چه نهاد و چه تخصصی در لایهٔ ۴ پاسخ آن است.</p>
  <section class="disc-sec" id="constitution-box" style="--dc:#0A6B60">
    <div class="disc-h"><h2>کارگاه نوشتن قانون اساسی ایران به زبان ساده</h2><span class="badge">مشارکت شهروندی · رأی و کمیتهٔ علمی</span></div>
    <p class="disc-sub">همهٔ لایه‌ها، اصل‌ها و تبصره‌های قانون اساسی با داستان‌های واقعی، تلهٔ واژه‌های مبهم، نقشهٔ ۱۲ علم لازم، رأی ۴گانه (موافق/مخالف/ممتنع/کمیتهٔ علمی) و پیشنهاد اصل جدید.</p>
    <div class="grid">
      <a class="card" href="constitution.html"><h3>ورود به کارگاه قانون اساسی (۶ لایه + ۱۲ اصل) ←</h3><p>خواندن هر اصل به زبان ساده و داستان، رأی دادن و دیدن شواهد علمی.</p></a>
      <a class="card" href="constitution.html#committee"><h3>کمیتهٔ بررسی علمی و سنجش عواقب ←</h3><p>پرونده‌هایی که شهروندان برای جمع‌آوری علم و سنجش عواقب ارجاع داده‌اند.</p></a>
      <a class="card" href="constitution.html#propose"><h3>پیشنهاد اصل یا تبصرهٔ جدید ←</h3><p>ثبت اصل تازه با داستان واقعی زندگی روزمره روی دستگاه خودت.</p></a>
    </div>
  </section>
  <nav class="pill-bar" aria-label="رشته‌های علمی ساخت فردا">
    {"".join(pills)}
    <a href="#d-library">کتابخانهٔ ساخت فردا<b>{fa(len(sakht_srcs))}</b></a>
  </nav>
  <div class="tool-strip">
    <span>نماهای تخصصی:</span>
    <a href="constitution.html"><b>کارگاه نوشتن قانون اساسی به زبان ساده ←</b></a>
    <a href="index.html">نهادهای ساخت ایران</a>
    <a href="day.html">نقشهٔ زمانی روزِ بعد</a>
    <a href="work.html">صندلی‌های تخصصی و کارها</a>
    <a href="../core/contribute.html">اعلام آمادگی تخصصی (بی‌نام)</a>
  </div>
  {"".join(secs)}
  {lib_sec}
</main>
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
<meta name="description" content="کمک فوری در بحران، راهنماهای روزمره، داده‌هایی که همه باید بدانند، همیاریِ مردمی و ثبت مستقیم مشکلات مردم ایران برای اولویت‌بندی دانش‌سرا.">
<link rel="stylesheet" href="design/tokens.css">
<style>
{SHARED_CSS}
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
</style>
</head><body>
<main class="wrap">
  <h1>همیاری و کمک عملیِ امروز — دستِ هم را بگیریم</h1>
  <p class="lead">این بخش جدا از لایه‌های پژوهشی است و برای <b>زندگی همین امروزِ مردم ایران</b> ساخته شده: کمک فوری در بحران، راهنماهای کاربردی که همه باید بدانند، تصمیم‌ها و برنامه‌های همیاریِ بی‌واسطه، و مسیر مستقیم برای رساندن مشکل‌های واقعی مردم به اولویت‌های دانش‌سرا.</p>

  <nav class="pill-bar" aria-label="بخش‌های همیاری">
    <a href="#urgent">کمک فوری و تاب‌آوری</a>
    <a href="#must-know">داده‌هایی که همه باید بدانند</a>
    <a href="#mutual-aid">دستِ هم را بگیریم و تصمیم‌های مهم</a>
    <a href="#intake">ثبت مشکل یا نیاز مردم ایران</a>
    <a href="#library">کتابخانهٔ راهنماهای عملی</a>
  </nav>

  <section class="disc-sec" id="urgent" style="--dc:#2F6B4F">
    <div class="disc-h"><h2>۱ · کمک فوری در بحران و سلامت روزمره</h2><span class="badge">دسترسی فوری</span></div>
    <p class="disc-sub">وقتی فشار روانی، خشونت خانگی یا کنترل‌گری به اوج می‌رسد، اولین نیاز راهنمای آرام، روشن و قابل اجراست.</p>
    <div class="grid">
      <a class="card" href="../psy/topics/crisis.html"><h3>کمک فوری در بحران روانی (۱۱۵ و ۱۲۳) ←</h3><p>راهنمای گام‌به‌گام و آرام برای لحظه‌های بحران، اضطراب شدید، افکار آسیب و خشونت.</p></a>
      <a class="card" href="../psy/narcissism.html"><h3>پروندهٔ خودشیفتگی و روابط کنترل‌گرانه ←</h3><p>راهنمای داستانی و عملی در ۲۰ پرسش + ۱۰ ابزار برای شناخت و شکستن چرخهٔ کنترل.</p></a>
      <a class="card" href="../psy/tools/"><h3>جعبهٔ ابزارهای روان‌شناسی روزمره ←</h3><p>ابزارهای تعاملی تنظیم هیجان، سوگیری‌ها، عادت‌ها و ارتباط سالم.</p></a>
    </div>
  </section>

  <section class="disc-sec" id="must-know" style="--dc:#A8481A">
    <div class="disc-h"><h2>۲ · داده‌ها و راهنماهایی که همه باید بدانند</h2><span class="badge">سواد عمومی و بقا</span></div>
    <p class="disc-sub">فشردهٔ حیاتی‌ترین دانستنی‌هایی که دانستنشان جان، مال، روان و امنیت خانواده‌ها را حفظ می‌کند.</p>
    <div class="grid">
      <a class="card" href="../iran/tools/check.html"><h3>سنجش شایعه و پروپاگاندا پیش از بازنشر ←</h3><p>چطور ادعاهای وایرال‌شده و خبرهای بحران را سریع راستی‌آزمایی کنیم تا ابزار ترس نشویم.</p></a>
      <a class="card" href="../iran/tools/guess.html"><h3>تصویر واقعی ایران در عدد ←</h3><p>۲۳ عدد کلیدی با منبع که شکاف میان تصور و واقعیت را نشان می‌دهد.</p></a>
      <a class="card" href="../sakht/day.html"><h3>آمادگی خانگی و محلی برای روزهای بحران ←</h3><p>چک‌لیست عملی هر شهروند: شماره‌های ضروری، آب و دارو، خبرگیری از همسایهٔ سالمند و پرهیز از خشونت.</p></a>
      <div class="card" style="border-style:dashed"><div class="meta"><span class="badge gap">در نوبت تکمیل</span></div><h3>امنیت دیجیتال و حقوق شهروندی در بحران</h3><p>راهنمای سادهٔ حفاظت از گوشی و حریم خصوصی + حقوق قانونی در بازداشت و اضطرار (به‌زودی تکمیل می‌شود).</p></div>
    </div>
  </section>

  <section class="disc-sec" id="mutual-aid" style="--dc:#5B4B8A">
    <div class="disc-h"><h2>۳ · دستِ هم را بگیریم: همیاریِ محلی و تصمیم‌های مهم</h2><span class="badge">شبکهٔ حمایتی</span></div>
    <p class="disc-sub">چطور از تنهایی دربیاییم و بی‌نیاز از ساختارهای پرخطر، در مقیاس خانواده، محله و صنف پشت هم بایستیم؟</p>
    <div class="grid">
      <a class="card" href="../simorgh/birds.html"><h3>الگوی هسته‌های ۵ نفرهٔ همیاری ←</h3><p>ساخت حلقه‌های کوچک، افقی و امن برای حمایت عاطفی، مالیِ خرد و هم‌فکری.</p></a>
      <a class="card" href="contribute.html"><h3>تابلوی تصمیم‌ها، ممیزی منابع و مشارکت امن ←</h3><p>راه‌های بی‌نام برای کمک به راستی‌آزمایی، ترجمه، تکمیل جاهای خالی و همکاری تخصصی.</p></a>
      <a class="card" href="../call.html"><h3>فراخوان باز همکاری ←</h3><p>کدام صندلی‌ها خالی است و چطور می‌توانی با تخصص یا وقت کم سهم مشخصی برداری.</p></a>
    </div>
  </section>

  <section class="disc-sec" id="intake" style="--dc:#0A6B60">
    <div class="disc-h"><h2>۴ · رساندن مشکل‌ها و نیازهای مردم ایران به دانش‌سرا</h2><span class="badge">بی‌ردیابی · فقط روی دستگاه خودت</span></div>
    <p class="disc-sub">اولویتِ علم‌ها در لایهٔ ۱ و ۲ از دلِ مشکل‌های واقعی مردم در لایهٔ ۳ بیرون می‌آید. هر مشکل، نیاز روزمره یا دادهٔ مهمی را که از زندگی مردم می‌بینی اینجا بنویس (بدون نام و اطلاعات شخصیِ افراد داخل ایران)، بعد با یک کلیک کپی کن و برای ویراستار بفرست تا مستقیم در لایهٔ ۳ و برنامهٔ ساخت علم‌ها ثبت شود.</p>
    <div class="intake-box">
      <div class="intake-grid">
        <label>رشتهٔ علمیِ مرتبط
          <select id="inDisc">{disc_opts}</select>
        </label>
        <label>سطح فوریت
          <select id="inPrio">
            <option value="فوری (زندگی روزمره و بقا)">فوری (زندگی روزمره و بقا)</option>
            <option value="مهم (ساختاری و تکرارشونده)">مهم (ساختاری و تکرارشونده)</option>
            <option value="بلندمدت (زیرساخت و آینده)">بلندمدت (زیرساخت و آینده)</option>
          </select>
        </label>
      </div>
      <label>عنوان کوتاه مشکل یا نیاز مردم
        <input id="inTitle" type="text" placeholder="مثلاً: نبود راهنمای ساده برای خانواده‌های دارای عضو مبتلا به افسردگی یا فشار اجاره‌خانه در شهرهای کوچک">
      </label>
      <label>توضیح، عدد، شاهد یا منبع (بدون نام افراد داخل ایران)
        <textarea id="inBody" placeholder="چه اتفاقی می‌افتد؟ چه کسانی بیشتر آسیب می‌بینند؟ چه داده‌ای یا چه راهنمای عملی‌ای الان کم است؟"></textarea>
      </label>
      <div class="btn-row">
        <button type="button" class="btn-p" id="btnAddProb">افزودن به فهرست من + کپی متن</button>
        <button type="button" class="btn-g" id="btnCopyAll">کپی کل فهرست ثبت‌شده</button>
        <button type="button" class="btn-g" id="btnClearAll">پاک کردن فهرست این مرورگر</button>
        <span id="inMsg" style="font-size:.82rem;color:var(--primary)"></span>
      </div>
      <div id="savedList" class="saved-list"></div>
    </div>
  </section>

  <section class="disc-sec" id="library" style="--dc:#8A5A2B">
    <div class="disc-h"><h2>۵ · کتابخانه و منابعِ همیاری و راهنماهای عملی</h2><span class="badge">کتاب، جزوه و درس‌نامه</span></div>
    <div class="chip-links">
      <a href="../psy/tools/library.html">کتابخانهٔ روان‌شناسی و تاب‌آوری ←</a>
      <a href="../atlas/library-plan.html#hall-psy">جزوه‌های ۸۵ جلسه‌ای مهارت‌های زندگی ←</a>
      <a href="library.html">کتابخانهٔ کامل دانش‌سرا ←</a>
    </div>
  </section>
</main>
<script>
(()=>{{
  const KEY="ds-hamyari-intake-v1";
  const $=id=>document.getElementById(id);
  const load=()=>{{try{{return JSON.parse(localStorage.getItem(KEY)||"[]");}}catch(_){{return [];}}}};
  const save=a=>{{try{{localStorage.setItem(KEY,JSON.stringify(a));}}catch(_){{}}}};
  const esc=s=>String(s||"").replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
  const fmt=a=>a.map((x,i)=>`${{i+1}}. [${{x.discName}} | ${{x.prio}}] ${{x.title}}\\n   ${{x.body}}`).join("\\n\\n");
  function render(){{
    const a=load();
    $("savedList").innerHTML=a.length?a.map((x,i)=>`<div class="saved-item"><b>${{i+1}}. ${{esc(x.title)}}</b> <span class="tag">${{esc(x.discName)}}</span> <span class="tag">${{esc(x.prio)}}</span><div style="margin-top:4px;color:var(--ink-2)">${{esc(x.body)}}</div></div>`).join(""):'<p class="disc-sub" style="margin:0">هنوز موردی روی این دستگاه ثبت نکرده‌ای.</p>';
  }}
  $("btnAddProb").onclick=async()=>{{
    const title=$("inTitle").value.trim(), body=$("inBody").value.trim();
    if(!title){{$("inMsg").textContent="اول یک عنوان کوتاه بنویس.";return;}}
    const sel=$("inDisc");
    const item={{disc:sel.value, discName:sel.options[sel.selectedIndex].text, prio:$("inPrio").value, title, body}};
    const a=load(); a.unshift(item); save(a); render();
    $("inTitle").value=""; $("inBody").value="";
    try{{await navigator.clipboard.writeText(fmt(a)); $("inMsg").textContent="ذخیره شد و متن آماده در کلیپ‌بورد کپی شد.";}}
    catch(_){{$("inMsg").textContent="در فهرست ذخیره شد (دکمهٔ کپی را بزن).";}}
  }};
  $("btnCopyAll").onclick=async()=>{{
    const a=load(); if(!a.length){{$("inMsg").textContent="فهرست خالی است.";return;}}
    try{{await navigator.clipboard.writeText(fmt(a)); $("inMsg").textContent="کل فهرست کپی شد؛ می‌توانی همین‌جا در چت بفرستی.";}}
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
