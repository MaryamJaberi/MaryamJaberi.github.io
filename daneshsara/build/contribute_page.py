# -*- coding: utf-8 -*-
"""core/contribute.html — «از کجا شروع کنم و کمک کنم» + شیوه‌نامهٔ ممیزی و پذیرش منابع.
python3 build/contribute_page.py"""
import os, re, html
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(HERE + '/..')
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
w = open(f'{R}/sakht/work.html', encoding='utf-8').read() if os.path.exists(f'{R}/sakht/work.html') else ''
t = html.unescape(re.sub('<[^>]+>', '\n', re.sub(r'<script.*?</script>|<style.*?</style>', '', w, flags=re.S)))
m = re.search(r'(\d+)\s*\n\s*صندلی تخصصی\s*\n\s*(\d+)\s*\n\s*جای خالی', t.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')))
seats = f'{fa(m.group(1))} صندلی تخصصی، {fa(m.group(2))} تا هنوز خالی' if m else 'صندلی‌های تخصصی'

PAGE = '''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>از کجا شروع کنم و ممیزی منابع | دانش‌سرا</title>
<meta name="description" content="چهار راه ساده و کم‌خطر برای همراهی با دانش‌سرا و سیمرغ، همراه با نردبان سه‌فازهٔ پذیرش و ممیزی ۶ مرحله‌ای منابع.">
<link rel="stylesheet" href="../core/design/tokens.css">
<style>
main{padding-block:var(--s6) var(--s16)}h1{margin:0 0 var(--s2)}.lead{color:var(--ink-2);max-width:64ch;line-height:1.95}
h2{margin:var(--s8) 0 var(--s2)}.card{padding:var(--s4) var(--s5);border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface);margin-block:12px;line-height:1.9}
.way{border-inline-start:5px solid var(--c,var(--primary))}.way h2{margin:0 0 6px;font-size:1.15rem}.way .n{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--c,var(--primary));color:#fff;font-weight:700;margin-inline-end:8px}
.go{display:inline-block;margin-top:8px;padding:8px 16px;border-radius:999px;background:var(--c,var(--primary));color:#fff;text-decoration:none;font-weight:700;font-size:var(--small)}
.safe{border-inline-start:5px solid #B45309;background:color-mix(in srgb,#B45309 9%,var(--surface))}.safe ul{margin:4px 0;padding-inline-start:1.2em}
.phases{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:10px;margin-top:10px}
.ph{padding:12px 14px;border-radius:12px;border:1px solid var(--line-strong);background:var(--paper)}
.ph b{display:block;margin-bottom:4px}.ph small{display:inline-block;font-size:var(--chip);padding:1px 9px;border-radius:999px;margin-bottom:6px;font-weight:700}
.ph.now small{background:#dcefe6;color:#1d5a3f}.ph.next small{background:#fbeed2;color:#7a4b06}.ph.pub small{background:#ece9e3;color:#5c574f}
.gates{display:grid;gap:8px;margin-top:10px;padding:0;list-style:none}
.gates li{padding:10px 13px;border-radius:10px;border:1px solid var(--line);background:var(--paper);font-size:var(--small);line-height:1.85}
.gates b{color:var(--primary)}
textarea{width:100%;box-sizing:border-box;min-height:140px;font:inherit;font-size:var(--small);line-height:1.8;padding:10px;border:1px solid var(--line-strong);border-radius:var(--r-md);background:var(--paper);color:var(--ink)}
button.cp{font:inherit;font-size:var(--small);padding:6px 14px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface);color:var(--ink);cursor:pointer;margin-top:6px}
details{border:1px solid var(--line);border-radius:var(--r-md);background:var(--surface);margin-block:8px}details summary{padding:10px 14px;cursor:pointer;font-weight:600}details>div{padding:0 14px 12px;line-height:1.9;font-size:var(--small)}
</style></head><body>
<main class="wrap">
<h1>از کجا شروع کنم و چطور منبع اضافه می‌شود؟</h1>
<p class="lead">هیچ‌کس قرار نیست تنهایی بارِ کار بزرگی را به دوش بکشد. اینجا نه حساب کاربری می‌خواهد، نه پول، و نه تعهد بلندمدت. دانش‌سرا یک پایگاه دانش بزرگ و رو‌به‌رشد است، اما برای حفظ اعتبار، ورود هر منبع تازه از <strong>نردبان سه‌فازه و ممیزی ۶ مرحله‌ای</strong> می‌گذرد.</p>

<div class="card safe" id="safe"><b>پیش از هر چیز: ۴ قاعدهٔ ایمنی</b><ul>
<li>نام، عکس، نشانی یا محل کار آدم‌های داخل ایران را هرگز نفرست.</li>
<li>اگر داخل ایران هستی، فقط کارهای کم‌خطر بردار (مثل چک کردن منبع، گفت‌وگوی علمی یا بازی در جمعِ امنِ دوستان خودت).</li>
<li>از گوشی یا رایانهٔ محل کار چیزی نفرست و دربارهٔ خودت فقط آنچه لازم است بگو.</li>
<li>هیچ‌کس از طرف دانش‌سرا از تو پول، رمز یا اطلاعات شخصی نمی‌خواهد.</li></ul></div>

<div class="card" id="governance">
  <h2 style="margin-top:0">نردبان سه‌فازهٔ ورود منبع به پایگاه دانش</h2>
  <p style="margin:0;color:var(--ink-2);font-size:var(--small)">هر منبعی که به دانش‌سرا پیشنهاد می‌شود، بی‌واسطه منتشر نمی‌شود؛ ترتیب دسترسی و تأیید این‌گونه است:</p>
  <div class="phases">
    <div class="ph now"><small>فاز ۱ · وضعیت فعلی</small><b>فقط بنیان‌گذار</b><span style="font-size:var(--small);color:var(--ink-2)">در حال حاضر تنها مدیر و بنیان‌گذار پس از ممیزی، منبع جدید را به پایگاه منابع اضافه می‌کند.</span></div>
    <div class="ph next"><small>فاز ۲ · پس از تشکیل حلقه</small><b>یاران حلقه + تأیید</b><span style="font-size:var(--small);color:var(--ink-2)">یاران حلقه منبع پیشنهاد می‌دهند؛ هر پیشنهاد اول وارد صف ممیزی می‌شود و فقط پس از بررسی و تأیید نهایی به سایت اضافه می‌شود.</span></div>
    <div class="ph pub"><small>فاز ۳ · آینده</small><b>پیشنهاد عمومی با صف ممیزی</b><span style="font-size:var(--small);color:var(--ink-2)">عموم کاربران بدون حساب کاربری می‌توانند منبع یا شاهد پیشنهاد دهند که از همان چک‌لیست ۶ مرحله‌ای و تأیید دوگانه می‌گذرد.</span></div>
  </div>
</div>

<div class="card way" style="--c:#5B4B8A" id="night"><h2><span class="n">۱</span>با دوستانت یک شبِ ۹۰ دقیقه‌ای بازی کن (آسان‌ترین شروع!)</h2>
<p>قانع کردن آدم‌ها با سخنرانی جواب نمی‌دهد، اما یک دست بازی «مافیای وارونه» روی گوگل میت همه چیز را روشن می‌کند. در پایان بازی می‌توانید ۲ ساعت کارِ کوچکِ ۱۴ روزه (همیشه دوتایی، بدون تنهایی) بردارید — یا فقط از بازی لذت ببرید.</p>
<a class="go" href="../simorgh/meet.html">باز کردن میز آنلاین گوگل میت ←</a></div>

<div class="card way" style="--c:#2F6B4F" id="expert"><h2><span class="n">۲</span>تخصص داری؟ یک صندلی در «ساخت ایران» ببین</h2>
<p>در میز کار تخصصی (__SEATS__) برای هر رشته یک مسئلهٔ مشخص نوشته شده تا بدانی دقیقاً چه گره‌ای باز می‌شود. اگر وقتت کم است، حتی بررسیِ یک صفحه هم اثر دارد.</p>
<a class="go" href="../sakht/work.html">دیدن صندلی‌های تخصصی ←</a></div>

<div class="card way" style="--c:#A8481A" id="media"><h2><span class="n">۳</span>شاهدِ پوشش رسانه‌ای یادداشت کن (آینهٔ رسانه‌ها)</h2>
<p>اگر دیدی رسانه‌ای یک رویداد مهم را سانسور یا کم‌رنگ کرد یا با واژگانی متفاوت قاب‌بندی کرد، می‌توانی با لینک مستقیم خبر و آرشیو در ابزار «آینهٔ رسانه‌ها» شاهد یادداشت کنی. فعلاً فقط روی دستگاه خودت می‌ماند.</p>
<a class="go" href="../iran/tools/media-mirror.html">باز کردن آینهٔ رسانه‌ها ←</a></div>

<div class="card way" style="--c:#0A6B60" id="report"><h2><span class="n">۴</span>اشتباه دیدی یا منبع تازه‌ای پیشنهاد می‌دهی؟</h2>
<p>خیلی ساده هر اسم، لینک، کتاب، متخصص یا اشتباهی به ذهنت می‌رسد همین‌جا بنویس و کپی بزن. این صفحه متن را به جایی نمی‌فرستد. (اگر حساب داری، می‌توانی در <a href="https://github.com/maryamjaberi/maryamjaberi.github.io/issues/new" target="_blank" rel="noopener">گیت‌هاب ↗</a> ثبت کنی؛ آنجا عمومی است و نام حسابت دیده می‌شود، پس اگر داخل ایران هستی این کار را نکن). دکمهٔ «بگو» در بعضی مرورگرها، مثل کروم، صدایت را برای تبدیل به نوشته به سرور شرکت سازندهٔ مرورگر می‌فرستد.</p>
<textarea id="t1" aria-label="پیشنهاد یا گزارش ساده" placeholder="لینک، اسم کتاب، نام متخصص عمومی یا هر توضیحی دوست داری خیلی ساده اینجا بنویس یا دکمهٔ «بگو» را بزن…"></textarea>
<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
  <button class="cp" data-c="t1" type="button">کپی متن 📋</button>
  <button class="cp" id="btnMicT1" type="button" hidden>🎙️ بگو (صوتی)</button>
</div></div>

<h2 id="audit">ممیزی ۶ مرحله‌ای منابع (پیش از ورود به پایگاه دانش)</h2>
<p style="color:var(--ink-2);font-size:var(--small);max-width:66ch;line-height:1.9">منابع علمی و داده‌ای با معیار روش‌شناسی و ردهٔ اعتبار (`۱ تا ۴` و `A تا D`) سنجیده می‌شوند؛ منابع رسانه‌ای، تحلیلی و شبکه‌های اجتماعی علاوه بر آن، از ۶ گیت زیر می‌گذرند:</p>
<ul class="gates">
  <li><b>گیت ۱ · استقلال از ساختار قدرت و تبلیغات رسمی:</b> هر رسانه یا منبعِ وابسته به ساختارهای تبلیغاتی، مالی یا امنیتی جمهوری اسلامی برای استناد تحلیلی رد می‌شود. (آمارهای رسمی دولتی فقط در صورت نبود دادهٔ جایگزین و آن هم با برچسب صریحِ «آمار رسمی نیازمند راستی‌آزمایی متقاطع» کنار داده‌های مستقل می‌آیند.)</li>
  <li><b>گیت ۲ · شفافیت هویت، بودجه و خط‌قرمزهای سردبیری:</b> سابقهٔ علنی، منبع مالی و وابستگی تشکیلاتی/ایدئولوژیک منبع (از جمله جریان‌های خارج از خط سردبیری پروژه) بررسی می‌شود؛ با <strong>تفکیک دقیقِ شاهدِ مستند از شایعهٔ مجازی</strong> (در صورت نبود شاهد قطعی، منبع در وضعیت «در انتظار بررسی» می‌ماند و وارد سایت نمی‌شود).</li>
  <li><b>گیت ۳ · تعهد به بی‌خشونتی و حقوق شهروندی:</b> هر منبعی که مروج خشونت، تهدید، انتقام کور یا نفرت‌پراکنی قومی و مذهبی باشد بلافاصله رد می‌شود.</li>
  <li><b>گیت ۴ · داده و استدلال به‌جای شعار حزبی:</b> منبع باید شاهد، سند، پیمایش یا استدلال قابل بررسی ارائه دهد، نه صرفاً هیاهو و برچسب‌زنی روزمره.</li>
  <li><b>گیت ۵ · قانون دو شاهد (تک‌منبعی نبودن):</b> هیچ ادعای مهمی در دانش‌سرا فقط به یک اکانت شبکهٔ اجتماعی یا یک رسانهٔ تنها وصل نمی‌شود.</li>
  <li><b>گیت ۶ · بی‌برچسب بودن صفحهٔ عمومی:</b> دلیل ردشدن یا توقف یک منبع فقط در دفتر ممیزی داخلی ثبت می‌شود؛ دانش‌سرا هیچ برچسب یا پرونده‌ای علیه اشخاص حقیقی در صفحهٔ عمومی منتشر نمی‌کند.</li>
</ul>

<h2>برای کارشناسان و پژوهشگران</h2>
<details><summary>پنج پرسش کوتاه برای سنجش یک صفحه</summary><div><ol>
<li><b>منبع درست است؟</b> آیا کتاب یا مقاله واقعاً همان عدد و نتیجه را می‌گوید؟</li>
<li><b>قطعیت درست است؟</b> جایی که اختلاف علمی هست، آیا برچسب «محل بحث» یا «تکرارنشده» خورده؟</li>
<li><b>برای مردم عادی قابل‌فهم است؟</b> بدون اصطلاحات سنگین و بدون نسخهٔ درمانی فردی؟</li>
<li><b>دادهٔ ایران به‌روز است؟</b> سال و روش پیمایش نوشته شده؟</li>
<li><b>پیوندها سالم‌اند؟</b> آیا خواننده به لایهٔ بعدی هدایت می‌شود؟</li></ol></div></details>
<details><summary>ردهٔ منبع‌ها و ردهٔ داده‌های ایران</summary><div>
<p><b>ردهٔ منبع علمی:</b> ۱ فراتحلیل یا یافتهٔ تکرارشده؛ ۲ مقالهٔ داوری‌شده یا پیمایش معتبر؛ ۳ کتاب، متن کهن یا تحلیل کارشناس؛ ۴ فقط سرنخ.</p>
<p><b>ردهٔ دادهٔ ایران:</b> A پیمایش ملی یا مطالعهٔ داوری‌شدهٔ قوی؛ B دادهٔ خوب با محدودیت نمونه یا زمان؛ C برآورد یا منبع ثانویه؛ D گمانه یا دادهٔ قدیمی.</p></div></details>
<details><summary>اصول شفافیت و مجوز انتشار</summary><div><ul>
<li>در موضوع‌های علمیِ محل بحث، دیدگاه‌های مستند با منبع کنار هم می‌آیند و داوری با خواننده است.</li>
<li>دانش‌سرا آموزشی است، نه درمانی؛ در بحران روانی به <a href="../psy/topics/crisis.html">صفحهٔ کمک فوری (۱۱۵ و ۱۲۳)</a> مراجعه کن.</li>
<li>هیچ برچسب، فهرست یا پرونده‌ای علیه آدم‌های واقعی در بخش عمومی منتشر نمی‌شود.</li>
<li>متن‌ها با مجوز آزاد CC BY-SA 4.0 و کدها با MIT منتشر می‌شوند.</li></ul></div></details>
</main>
<script>
document.addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (!b) return; const t = document.getElementById(b.dataset.c); t.select(); (navigator.clipboard ? navigator.clipboard.writeText(t.value) : Promise.reject()).then(() => { b.textContent = "کپی شد ✓"; }).catch(() => { document.execCommand && document.execCommand("copy"); b.textContent = "کپی شد ✓"; }); });
(() => {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const mb = document.getElementById("btnMicT1");
  if (!SR || !mb) return;
  mb.hidden = false;
  mb.addEventListener("click", () => {
    if (mb._r) { mb._r.stop(); return; }
    const r = new SR(); r.lang = "fa-IR"; r.interimResults = false; mb._r = r;
    mb.textContent = "⏹ گوش می‌دهم…";
    r.onresult = e => { const s = Array.from(e.results).map(x => x[0].transcript).join(" ").trim(); const ta = document.getElementById("t1"); if (s && ta) ta.value = (ta.value ? ta.value + " " : "") + s; };
    const done = () => { mb._r = null; mb.textContent = "🎙️ بگو (صوتی)"; };
    r.onend = done; r.onerror = done; try { r.start(); } catch (_) { done(); }
  });
})();
</script>
</body></html>'''
open(f'{R}/core/contribute.html', 'w', encoding='utf-8').write(PAGE.replace('__SEATS__', seats))
print('core/contribute.html:', seats)
