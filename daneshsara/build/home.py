# -*- coding: utf-8 -*-
"""صفحهٔ اول دانش‌سرا (index.html): ساختار تمیز و متمرکز بر پنج لایهٔ بازشونده تا سیمرغ.
python3 build/home.py"""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
E = html.escape
fa = lambda n: f'{n:,}'.replace(',', '٬').translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))

reg = json.load(open(f'{R}/core/registry.json', encoding='utf-8'))['entries']
cnt = {}
for v in reg.values():
    cnt[v['wiki']] = cnt.get(v['wiki'], 0) + 1

def ex(p):
    clean = p.split('#')[0]
    return os.path.exists(f'{R}/' + (clean + 'index.html' if clean.endswith('/') else clean))

# پنج لایهٔ واحدِ دانش‌سرا؛ هر لایه توضیح کامل دارد و زیرمجموعه‌ها و ابزارهایش همین‌جا به‌شکل بازشونده نمایش داده می‌شوند.
LAYERS = [
    {
        'num': '۱',
        'id': 'layer-1',
        'color': '#0A6B60',
        'title': 'علم به زبان ساده',
        'subtitle': 'ابزارهای شناخت انسان، ذهن، جامعه، تاریخ و زبان',
        'desc': (
            'پیش از آنکه دربارهٔ ایران قضاوت کنیم، باید خودِ سازوکارهای انسان و جامعه را بشناسیم: '
            'ذهن و هیجان ما چطور خطا می‌کند؟ اعتماد اجتماعی چطور می‌سازد و می‌شکند؟ آزادی، اخلاق و قدرت در فلسفه چه معنایی دارند؟ '
            'و تاریخ، ژنتیک، زبان و اسطوره‌ها چه الگوهایی را آشکار می‌کنند؟ در این لایه، هفت ویکیِ علمی، اطلس‌ها، ارتباط رشته‌ها و کتابخانه با مثال‌های روشن و منبعِ درجه‌بندی‌شده کنار هم آمده‌اند.'
        ),
        'open': True,
        'groups': [
            (
                'هفت ویکیِ علم',
                [
                    ('psy/', 'روان‌شناسی', 'ذهن، هیجان، عادت، تروما و پروندهٔ کامل خودشیفتگی و کنترل (با ۲۱ ابزار تعاملی)', f'{fa(cnt.get("psy", 0))} مدخل + ۸۵ درس‌نامه'),
                    ('soc/', 'جامعه', 'اعتماد، سرمایهٔ اجتماعی، کنش جمعی، نابرابری، نهادها و نظریهٔ بازی', f'{fa(cnt.get("soc", 0))} مدخل'),
                    ('phil/', 'فلسفه', 'حقیقت، آزادی، اخلاق، عدالت، فلسفهٔ سیاسی و نقد ایدئولوژی', f'{fa(cnt.get("phil", 0))} مدخل'),
                    ('tarikh/', 'تاریخ و ایران‌شناسی', 'از ایران باستان و مشروطه تا آبان ۱۳۹۸، جنگ‌های ایران و جهان و تبارشناسی قدرت', f'{fa(cnt.get("tarikh", 0))} مدخل'),
                    ('tabar/', 'تبار و ژنتیک', 'وراثت، تکامل انسان، کوچ‌های تاریخی و نسبت زیست و فرهنگ', f'{fa(cnt.get("tabar", 0))} مدخل'),
                    ('zaban/', 'زبان و نشانه', 'نشانه‌شناسی، قدرت واژه، رسانه و چگونگی ساخته‌شدن معنا', 'ویکی و یادداشت‌ها'),
                    ('soc/entries.html#myth-patterns', 'اسطوره‌ها و الگوهای کهن', 'اسطوره‌ها چطور ذهن جمعی، ترس‌ها و روایت قدرت را شکل می‌دهند', 'مدخل و الگوها'),
                ],
            ),
            (
                'اطلس‌ها، ارتباط رشته‌ها و کتابخانه',
                [
                    ('miyan/', 'ارتباط رشته‌ها', '۲۵ پل میان‌رشته‌ای که نشان می‌دهد روان، زیست، جامعه و فلسفه کجا به هم می‌رسند', '۲۵ پل علمی'),
                    ('atlas/world.html', 'نقشهٔ جهان دانش', 'نقشهٔ زوم‌پذیر همهٔ سرزمین‌ها و شهرهای علم در یک نگاه', 'نقشهٔ تعاملی'),
                    ('atlas/lands.html', 'سرزمین دانش و پل‌سازان', 'شبکهٔ پیوند میان رشته‌ها و دانشمندانی که این پل‌ها را ساختند', 'اطلس پیوندها'),
                    ('core/library.html', 'کتابخانهٔ دانش‌سرا', 'قفسهٔ کتاب‌ها و منابع کلیدی همراه با اعتبارسنجی و نقد', 'منابع و کتاب‌ها'),
                ],
            ),
        ],
    },
    {
        'num': '۲',
        'id': 'layer-2',
        'color': '#A8481A',
        'title': 'علم دربارهٔ ایران',
        'subtitle': 'آمار واقعی و سنجش ادعاها در برابر شایعه و پروپاگاندا',
        'desc': (
            'در این لایه همان ابزارهای علمیِ لایهٔ اول را مستقیم روی واقعیتِ امروز ایران می‌گذاریم: '
            'نرخ فقر، اعتماد عمومی، مهاجرت، بحران آب، وضعیت آموزش و تغییر ارزش‌ها واقعاً چه عددی دارد؟ '
            'هر رقم با سال، روش اندازه‌گیری، ردهٔ کیفیت داده (A تا D) و منبع اصلی آمده تا میان شایعهٔ شبکه‌ها و تبلیغات رسمی گیر نیفتی.'
        ),
        'open': False,
        'groups': [
            (
                'داده‌ها و ابزارهای راستی‌آزمایی ایران',
                [
                    ('iran/', 'ویکی عددهای ایران', 'پرونده‌های آماری ایران در حوزه‌های روان، جامعه و تبار همراه با کیفیت شواهد', 'پرونده‌های داده'),
                    ('iran/tools/guess.html', 'اول حدس بزن: ایران در عدد', '۲۳ پرسش واقعی دربارهٔ ایران: اول حدس خودت را بزن، بعد عدد واقعی و منبعش را ببین', 'آزمون تعاملی'),
                    ('iran/tools/check.html', 'راستی‌آزمای ادعا', 'سنجش ادعاهای پرمخاطب دربارهٔ ایران با منبع اصلی و شاهد نقض', 'راستی‌آزمایی'),
                    ('iran/tools/media-mirror.html', 'آینهٔ رسانه‌ها', 'یک خبر واحد در رسانه‌های مختلف چطور قاب‌بندی و روایت می‌شود؟', 'مقایسهٔ رسانه'),
                    ('core/seen.html', 'دیده‌ها در شبکه‌های اجتماعی', 'بررسی دقیق ادعاها و عددهای وایرال‌شده در شبکه‌های اجتماعی', 'پایش ادعاها'),
                    ('iran/tools/', 'همهٔ ابزارهای ایران', 'ماتریس، خط زمانی و لنزهای تحلیلی برای بررسی داده‌های ایران', 'جعبهٔ ابزار'),
                ],
            ),
        ],
    },
    {
        'num': '۳',
        'id': 'layer-3',
        'color': '#2A6F7A',
        'title': 'مشکل‌های امروز ما',
        'subtitle': 'ریشه‌یابی قفل‌ها، آسیب‌های انباشته و چرخه‌های تکراری',
        'desc': (
            'چرا با وجود ثروت طبیعی، نیروی انسانی و موج‌های پیاپی اعتراض، بحران‌های ایران مدام بازتولید می‌شوند؟ '
            'این لایه به‌جای شعار یا مقصریابیِ سطحی، زنجیره‌های علّیِ آسیب‌ها، ۲۴ گرهٔ اصلی کشور، موج‌های اعتراضی و اثر جنگ‌ها را کنار هم می‌گذارد تا روشن شود قفلِ اصلی دقیقاً کجاست.'
        ),
        'open': False,
        'groups': [
            (
                'نقشهٔ گره‌ها، ریشه‌یابی و پرونده‌های تاریخی',
                [
                    ('naghshe.html', 'نقشهٔ مسئلهٔ ایران', 'تصویر به‌هم‌پیوستهٔ بحران‌های امروز و روابط علّی میان آن‌ها', 'نقشهٔ کلان'),
                    ('miyan/roots.html', 'ریشه‌یابی آسیب‌ها', 'زنجیره‌های علّی از زخم‌های فردی و اجتماعی تا پیامدهای بلندمدت در ایران', 'تحلیل علّی'),
                    ('simorgh/par/problems.html', '۲۴ مشکل اصلی کشور', 'فهرست مستند و دسته‌بندی‌شدهٔ گره‌های ساختاری امروز ایران', '۲۴ گره'),
                    ('tarikh/entries.html#aban-1398-november-2019', 'آبان ۱۳۹۸ و موج‌های اعتراضی', 'بررسی مستند و چندمنبعیِ خیزش‌ها از ۱۳۸۸ تا ۱۴۰۱ و تغییر الگوی سرکوب', 'پروندهٔ مستند'),
                    ('tarikh/entries.html#iran-wars-overview', 'همهٔ جنگ‌های ایران و جهان', 'جنگ‌های ایران و جهان چطور مرزها، جمعیت، اقتصاد و ساختار قدرت را عوض کردند', 'اطلس تاریخ'),
                ],
            ),
        ],
    },
    {
        'num': '۴',
        'id': 'layer-4',
        'color': '#2F6B4F',
        'title': 'راه‌حل و ساختِ فردا',
        'subtitle': 'کشور چطور سر پا می‌ماند و در زندگی امروز چه کنیم؟',
        'desc': (
            'دانستنِ مشکل بدون نقشهٔ ساختن کافی نیست. این لایه دو بالِ عملی دارد: '
            'بالِ نخست نشان می‌دهد برای «روزِ بعد» چه نهادها، صندلی‌های تخصصی و سازوکارهایی لازم است تا کشور بدون فروپاشی و بدون بازتولید استبداد سر پا بماند؛ '
            'و بالِ دوم راهنماهای ملموس و فوری برای سلامت روان، عبور از بحران و شکستن چرخهٔ کنترل در زندگی روزمرهٔ همین امروز است.'
        ),
        'open': False,
        'groups': [
            (
                'نهادسازی و نقشهٔ روزِ بعد',
                [
                    ('sakht/', 'ساخت ایران', 'کدام نهادها برای کشورداریِ پایدار ضروری‌اند و چه خطرهایی در راه گذار هست؟', 'نقشهٔ نهادها'),
                    ('sakht/day.html', 'نقشهٔ روزِ بعد', 'گام‌های کلیدی برای جلوگیری از خلأ قدرت، فروپاشی زیرساخت یا بازگشت اقتدارگرایی', 'برنامهٔ گذار'),
                    ('sakht/work.html', 'صندلی‌های تخصصی', 'کدام تخصص‌ها و ظرفیت‌ها برای سرپا نگه‌داشتن و بازسازی کشور ضروری‌اند', 'گراف ظرفیت'),
                ],
            ),
            (
                'تاب‌آوری و کمک عملیِ همین امروز',
                [
                    ('psy/narcissism.html', 'پروندهٔ خودشیفتگی و کنترل', 'راهنمای داستانی و عملی در ۲۰ پرسش برای شناخت و شکستن روابط کنترل‌گرانه', '۲۰ پرسش + ۱۰ ابزار'),
                    ('psy/topics/crisis.html', 'کمک فوری در بحران روانی (۱۱۵ و ۱۲۳)', 'راهنمای آرام، گام‌به‌گام و عملی برای لحظه‌های فشار شدید، اضطراب یا خطر', 'کمک فوری'),
                ],
            ),
        ],
    },
    {
        'num': '۵',
        'id': 'layer-5',
        'color': '#5B4B8A',
        'title': 'سیمرغ و بازی مافیای وارونه',
        'subtitle': 'از تنهایی و تلهٔ سکوت تا همبستگی و کنشِ جمعیِ بی‌چهره',
        'desc': (
            'در قلهٔ پنج لایه به پرسشِ اصلی می‌رسیم: وقتی اکثریتِ جامعه خواهان تغییر است، چرا هنوز در تلهٔ سکوت و پراکندگی گیر کرده‌ایم و چطور بدون فردمحوری و خشونت می‌توانیم قواعد بازی را عوض کنیم؟ '
            'در این لایه تبارشناسی مافیای پیوستهٔ ایران (از صفویه و مشروطه تا آبان ۹۸، جنگ‌ها و ۱۴۰۵)، ۵ آیندهٔ احتمالی، بازی سه‌حالتهٔ شهر و الگوی هسته‌های ۵ نفرهٔ «سی مرغ» را می‌بینی و تجربه می‌کنی.'
        ),
        'open': False,
        'groups': [
            (
                'اطلس مافیا، بازی‌ها و مسیرِ شروعِ جمعی',
                [
                    ('simorgh/', 'دروازه و ویکی سیمرغ', 'تصویر کلانِ داستان مافیای وارونه، منطق بازی و مسیر همگرایی', 'نقطهٔ ورود'),
                    ('simorgh/par/evolution.html', 'اطلس تحول میز مافیا و جنگ‌ها', '۲۰ ایستگاه تاریخی (از جمله آبان ۹۸)، تب جنگ‌های ایران و جهان، شبیه‌ساز ۲۰۰ عامل و ۵ میز آینده', '۲۰ ایستگاه + ۲۸ جنگ'),
                    ('simorgh/sim.html', 'بازی سه‌حالتهٔ شهر', 'تجربهٔ تعاملی مافیای در سایه، میز امروز ۱۴۰۵ و آزمون فریدون', 'بازی تعاملی'),
                    ('simorgh/birds.html', 'سی مرغ و هستهٔ ۵ نفره', 'شناخت نقش‌های مکمل و شکل‌دهیِ هسته‌های افقیِ بدون فردمحوری', 'الگوی سازماندهی'),
                    ('simorgh/transitions.html', 'گذارها و آزمون فریدون', 'مقایسهٔ مسیرهای گذار و شرط‌های جلوگیری از «بهار دروغین»', 'تحلیل گذار'),
                    ('simorgh/par/roles.html', 'دفترچهٔ ۴۷ نقشِ میز مافیا', 'شمار، قدرت، نقطه‌ضعف و جایگاه هر گروه اجتماعی و حکومتی روی میز امروز', '۴۷ نقش مستند'),
                    ('core/contribute.html', 'از کجا کمک کنم و ممیزی منابع', 'راه‌های بی‌نام و امن برای مشارکت در راستی‌آزمایی و تکمیل دانش‌سرا', 'مشارکت امن'),
                ],
            ),
        ],
    },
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
            f'<a class="subcard" href="{E(u)}">'
            f'<div class="sc-top"><b>{E(t)}</b>'
            + (f'<span class="sc-tag">{E(tag)}</span>' if tag else '')
            + f'</div><p>{E(d)}</p></a>'
            for u, t, d, tag in valid
        )
        groups_html.append(
            f'<div class="lgrp">'
            + (f'<div class="lgrp-h">{E(g_title)}</div>' if len(layer['groups']) > 1 or g_title else '')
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

PAGE = '''<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>دانش‌سرا — از علم ساده تا ساختن سیمرغ</title>
<meta name="description" content="دانش‌سرا: پنج لایهٔ پیوسته از علم ساده و آمار ایران تا ریشه‌یابی مشکل‌ها، ساخت فردا و سیمرغ؛ کاملاً بی‌نام و بدون ردیاب.">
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
.ldesc{margin:0;font-size:.92rem;line-height:1.9;color:var(--ink-2);max-width:74ch}
.ltog{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;border:1px solid color-mix(in srgb,var(--lc) 35%,var(--line));background:color-mix(in srgb,var(--lc) 7%,var(--paper));color:var(--lc);font-size:.78rem;font-weight:700;white-space:nowrap;margin-top:4px}
.ltog .chev{font-style:normal;font-size:.9rem;transition:transform .2s;display:inline-block}
details.layer[open] .ltog .chev{transform:rotate(180deg)}

.lbody{padding:4px 20px 20px;border-top:1px solid var(--line);background:color-mix(in srgb,var(--lc) 2.5%,var(--paper));display:grid;gap:16px}
.lgrp{display:grid;gap:10px;padding-top:12px}
.lgrp-h{font-size:.8rem;font-weight:700;color:var(--ink-3);letter-spacing:.01em}
.subgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:10px}
.subcard{display:grid;gap:6px;align-content:start;padding:13px 15px;border-radius:12px;border:1px solid var(--line);background:var(--surface,#fff);text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s,box-shadow .15s}
.subcard:hover,.subcard:focus-visible{border-color:var(--lc);transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.06);outline:none;text-decoration:none}
.subcard:hover *,.subcard:focus-visible *{text-decoration:none}
.subcard:hover .sc-top b{color:var(--lc)}
.sc-top{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.sc-top b{font-size:.96rem;line-height:1.45;color:var(--ink)}
.sc-top b::after{content:" ←";color:var(--lc);font-weight:700;opacity:.75}
.sc-tag{font-size:.7rem;font-weight:600;padding:1px 8px;border-radius:999px;background:color-mix(in srgb,var(--lc) 10%,var(--paper));color:var(--lc);white-space:nowrap;flex:none}
.subcard p{margin:0;font-size:.82rem;line-height:1.75;color:var(--ink-2)}

/* Bottom section: subtle crisis note + 3 trust promises at the very bottom */
.bottom-meta{margin-top:var(--s10);padding-top:var(--s6);border-top:1px solid var(--line);display:grid;gap:14px}
.crisis-bar{padding:11px 16px;border-radius:12px;border:1px solid color-mix(in srgb,#2F6B4F 35%,var(--line));background:color-mix(in srgb,#2F6B4F 6%,var(--surface));font-size:.86rem;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px}
.crisis-bar a{color:#2F6B4F;font-weight:700;text-decoration:none}
@media (prefers-color-scheme:dark){.crisis-bar a{color:#78c89e}}
.promise{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}
.promise li{padding:13px 15px;border-radius:12px;background:var(--surface,#fff);border:1px solid var(--line);font-size:.84rem;line-height:1.8;color:var(--ink-2)}
.promise b{display:block;color:var(--ink);margin-bottom:2px;font-size:.9rem}

@media (max-width:720px){
  summary.lhead{grid-template-columns:34px minmax(0,1fr);padding:14px 14px;gap:10px}
  .lnum{width:34px;height:34px;font-size:1rem}
  .ltog{grid-column:1/-1;justify-self:start;margin-top:2px}
  .lbody{padding:4px 14px 16px}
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
 <div class="page-top" id="rings">
  <h1>پنج لایهٔ دانش‌سرا</h1>
  <div class="layer-ctrls">
   <button type="button" id="btnExpandAll">باز کردن همهٔ لایه‌ها</button>
   <button type="button" id="btnCollapseAll">بستن همه</button>
  </div>
 </div>

 <div class="layers-list">
__LAYERS__
 </div>

 <section class="bottom-meta" aria-label="کمک فوری و اصول دانش‌سرا">
  <div class="crisis-bar">
   <span>اگر همین الان در فشار شدید روانی یا بحران هستی، لازم نیست مقاله بخوانی:</span>
   <a href="psy/topics/crisis.html">راهنمای گام‌به‌گام کمک فوری (۱۱۵ و ۱۲۳) ←</a>
  </div>
  <ul class="promise">
   <li><b>کاملاً بی‌نام و امن</b>نه حساب کاربری، نه ایمیل، نه ردیاب؛ همه‌چیز روی دستگاه خودت کار می‌کند.</li>
   <li><b>هر حرف با منبع و اعتبار</b>کنار هر ادعا منبع و درجهٔ اطمینانش هست تا مجبور نباشی حرف کسی را چشم‌بسته باور کنی.</li>
   <li><b>روراست با نادانسته‌ها</b>هرجا داده نداریم یا میان پژوهشگران اختلاف هست، صریح نوشته‌ایم.</li>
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
  // Open matching layer when navigated via hash (#layer-1 .. #layer-5)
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

out = PAGE.replace('__LAYERS__', '\n'.join(render_layer(l) for l in LAYERS))
open(f'{R}/index.html', 'w', encoding='utf-8').write(out)
print('index.html rebuilt:', len(out) // 1024, 'KB;', len(LAYERS), 'expandable layers')
