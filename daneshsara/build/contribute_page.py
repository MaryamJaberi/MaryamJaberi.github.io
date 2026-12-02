# -*- coding: utf-8 -*-
"""core/contribute.html — «از کجا کمک کنم» (حلقهٔ ۶: کار من). python3 build/contribute_page.py
بر پایهٔ استوری‌های N2، N4، B4 در build/ux_data.py: سه راه کمک، متن آمادهٔ فرستادن، و قاعده‌های ایمنی."""
import os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
w = open(f'{R}/sakht/work.html', encoding='utf-8').read() if os.path.exists(f'{R}/sakht/work.html') else ''
t = html.unescape(re.sub('<[^>]+>', '\n', re.sub(r'<script.*?</script>|<style.*?</style>', '', w, flags=re.S)))
m = re.search(r'(\d+)\s*\n\s*صندلی تخصصی\s*\n\s*(\d+)\s*\n\s*جای خالی', t.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')))
seats = f'{fa(m.group(1))} صندلی تخصصی، {fa(m.group(2))} تا هنوز خالی' if m else 'صندلی‌های تخصصی'

PAGE = '''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>از کجا کمک کنم | دانش‌سرا</title><meta name="description" content="سه راه کمک به دانش‌سرا و ساخت ایران، بی‌حساب کاربری: صندلی تخصصی، گزارش ایراد یا منبع، و پیشنهاد مدخل؛ با قاعده‌های ایمنی.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
main{padding-block:var(--s6) var(--s16)}h1{margin:0 0 var(--s2)}.lead{color:var(--ink-2);max-width:62ch;line-height:1.9}
h2{margin:var(--s8) 0 var(--s2)}.card{padding:var(--s4) var(--s5);border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface);margin-block:10px;line-height:1.9}
.way{border-inline-start:5px solid var(--primary)}.way h2{margin:0 0 4px;font-size:1.15rem}.way .n{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--primary);color:#fff;font-weight:700;margin-inline-end:8px}
.go{display:inline-block;margin-top:6px;padding:7px 16px;border-radius:999px;background:var(--primary);color:#fff;text-decoration:none;font-weight:600}
.safe{border-inline-start:5px solid #B45309;background:#fff8ec}.safe ul{margin:4px 0;padding-inline-start:1.2em}
textarea{width:100%;box-sizing:border-box;min-height:150px;font:inherit;font-size:var(--small);line-height:1.8;padding:10px;border:1px solid var(--line-strong);border-radius:var(--r-md);background:var(--paper);color:var(--ink)}
button.cp{font:inherit;font-size:var(--small);padding:6px 14px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);cursor:pointer;margin-top:6px}
details{border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface);margin-block:8px}details summary{padding:10px 14px;cursor:pointer;font-weight:600}details>div{padding:0 14px 12px;line-height:1.9;font-size:var(--small)}
.where{font-size:var(--small);color:var(--ink-2)}
</style></head><body>
<main class="wrap">
<h1>از کجا کمک کنم</h1>
<p class="lead">حلقهٔ ششم، «کار من»: هر کس کاری پیدا می‌کند که از او برمی‌آید، اولویت دارد و بهترین کار اوست. کسی کار به تو نمی‌سپارد؛ خودت برمی‌داری. هیچ‌کدام حساب کاربری نمی‌خواهد، پولی ندارد و تعهد دائمی نیست.</p>

<div class="card safe" id="safe"><b>پیش از هر چیز: ایمنی</b><ul>
<li>نام، عکس، نشانی، محل کار یا هر جزئیات آدم‌های داخل ایران را هرگز نفرست، حتی اگر به نظرت بی‌خطر است.</li>
<li>اگر در ایران هستی، فقط کار کم‌خطر بردار (مثل پیدا کردن منبع یا گزارش ایراد) و حساب کاربری نساز.</li>
<li>از گوشی یا رایانهٔ محل کارت نفرست. دربارهٔ خودت هم فقط آنچه برای کار لازم است بگو.</li>
<li>هیچ‌کس، با هیچ نامی، از طرف دانش‌سرا از تو پول یا رمز نمی‌خواهد.</li></ul></div>

<p class="where"><b>نتیجه را کجا بفرستم؟</b> برای کسی که تو را دعوت کرده. اگر کسی دعوتت نکرده، راه عمومی فرستادن هنوز باز نشده؛ وقتی باز شد همین‌جا نوشته می‌شود.</p>

<div class="card way" id="expert"><h2><span class="n">۱</span>تخصص داری؟ صندلی‌ات را پیدا کن</h2>
<p>در «میز کار» هر تخصص یک صندلی دارد (__SEATS__). هر صندلی می‌گوید مسئله دقیقاً چیست، از تو چه می‌خواهیم و نتیجه‌اش چه می‌شود. یک مسئله بردار، متن آمادهٔ همان صندلی را پر کن و بفرست. اگر صندلی‌ات نبود، همین را بگو تا ساخته شود.</p>
<a class="go" href="../sakht/work.html">میز کار: صندلی‌ها ←</a></div>

<div class="card way" id="report"><h2><span class="n">۲</span>ایراد دیدی یا منبعی داری؟</h2>
<p>یک جملهٔ اشتباه، منبعی که چیز دیگری می‌گوید، عددی که منبع تازه‌تری دارد، یا کتابی که در <a href="need.html">فهرست چیزهایی که باید پیدا کنیم</a> هست و تو داری. این متن را پر کن و بفرست:</p>
<textarea id="t1" aria-label="متن آمادهٔ گزارش ایراد">نشانی صفحه:
جمله‌ای که درست نیست:
چرا درست نیست (یک جمله):
منبع درست (نام، سال، نشانی):
</textarea><button class="cp" data-c="t1" type="button">کپی متن</button></div>

<div class="card way" id="suggest"><h2><span class="n">۳</span>مفهوم، داستان یا ابزار تازه پیشنهاد کن</h2>
<p>اگر مفهومی کم است، داستان واقعی‌ای مفهومی را روشن می‌کند، یا ابزاری آموزشی سراغ داری، همین‌قدر کافی است؛ بقیه را ما به قالب سایت درمی‌آوریم:</p>
<textarea id="t2" aria-label="متن آمادهٔ پیشنهاد">عنوان:
در دو تا چهار جمله، برای خوانندهٔ عادی: چیست و چرا مهم است:
یک تا پنج ادعای مشخص، هر کدام با منبع:
محل بحث است؟ دیدگاه‌های دیگر با منبعشان:
به کدام مدخل‌های موجود ربط دارد:
اگر داستان واقعی است: منبع و زبان اصلی:
</textarea><button class="cp" data-c="t2" type="button">کپی متن</button></div>

<h2>برای کارشناس‌ها</h2>
<details><summary>پنج پرسش برای سنجیدن یک مدخل</summary><div><ol>
<li><b>منبع درست است؟</b> یکی از منبع‌ها را باز کن و ببین واقعاً همان را می‌گوید (عدد، سال، نمونه).</li>
<li><b>قطعیت درست است؟</b> یافتهٔ تکرارنشده یا محل بحث باید پرچم «تکرارنشده» یا «محل بحث» داشته باشد، نه لحن قطعی.</li>
<li><b>زبان ساده و دقیق است؟</b> برای خوانندهٔ غیرمتخصص فهمیدنی، بی‌هیچ تشخیص یا توصیهٔ فردی.</li>
<li><b>پیوندها معنادارند؟</b> هر پیوند یک نوع رابطه دارد (بخشی از، توضیح می‌دهد، در برابر، شاهدِ…).</li>
<li><b>اگر دربارهٔ ایران است:</b> سال، روش و ردهٔ داده درست است؟</li></ol>
<p>نتیجه را با یکی از این‌ها بفرست: «درست است»، «درست است با این اصلاح: …»، یا «نادرست، چون …»، و شناسهٔ مدخل را بنویس (آخر نشانی صفحه، بعد از #).</p></div></details>
<details><summary>ردهٔ منبع‌ها و ردهٔ داده‌های ایران</summary><div>
<p><b>ردهٔ منبع:</b> ۱ فراتحلیل یا یافتهٔ تکرارشده؛ ۲ مقالهٔ داوری‌شده یا آمار رسمی؛ ۳ کتاب، متن کهن یا سخنرانی کارشناس؛ ۴ فقط سرنخ.</p>
<p><b>ردهٔ دادهٔ ایران:</b> A پیمایش ملی یا مطالعهٔ داوری‌شدهٔ قوی؛ B دادهٔ خوب با محدودیت نمونه یا زمان؛ C برآورد یا منبع ثانویه؛ D گمانه یا دادهٔ قدیمی. یک یادداشت ردهٔ C با نقد صادقانه بهتر از عددی قطعی بی‌منبع است.</p></div></details>
<details><summary>اصول سردبیری و مجوز</summary><div><ul>
<li>در موضوع‌های محل بحث، همهٔ دیدگاه‌ها کنار هم و هر کدام با منبع خودش؛ داوری با خواننده.</li>
<li>هیچ توصیهٔ درمانی یا دوز دارو؛ دانش‌سرا آموزشی است، نه بالینی.</li>
<li>هیچ برچسب، فهرست یا پرونده‌ای از آدم‌های واقعی.</li>
<li>متن‌ها CC BY-SA 4.0 و کد MIT؛ با فرستادن، می‌پذیری که متن با همین مجوز منتشر شود.</li></ul></div></details>
</main>
<script>document.addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (!b) return; const t = document.getElementById(b.dataset.c); t.select(); (navigator.clipboard ? navigator.clipboard.writeText(t.value) : Promise.reject()).then(() => { b.textContent = "کپی شد"; }).catch(() => { document.execCommand && document.execCommand("copy"); b.textContent = "کپی شد"; }); });</script>
</body></html>'''
open(f'{R}/core/contribute.html', 'w', encoding='utf-8').write(PAGE.replace('__SEATS__', seats))
print('core/contribute.html:', seats)
