# -*- coding: utf-8 -*-
"""صفحهٔ «پروندهٔ خودشیفتگی و کنترل» (نسخهٔ رواییِ تعاملی با ۶ آزمایشگاه زنده وسط داستان):
python build/narc_page.py → psy/narcissism.html"""
import os, json, glob, html, sys
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..')
E = html.escape
fa = lambda n: str(n).translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹'))
def cut(s, n=140):
    s = (s or '').strip()
    if len(s) <= n: return s
    k = s.rfind(' ', 0, n)
    return (s[:k] if k > n * 0.55 else s[:n]).rstrip('،؛:. ') + '…'

C = {}
for p in glob.glob(f'{R}/data/psy/concepts/*.json'):
    c = json.load(open(p, encoding='utf-8')); C[c['id'].split(':')[1]] = c
SRC = json.load(open(f'{R}/core/sources.json', encoding='utf-8'))

GROUPS = [
 ("خودِ پدیده", "خودشیفتگی آشکار و پنهان چه فرقی دارند، کِی به شکل سالم کمک‌کننده است و چرا برچسب‌زدن گره‌ای باز نمی‌کند.", "#4867a8",
  ["narcissism", "npd", "vulnerable-narcissism", "healthy-narcissism", "drive-not-control", "narcissism-culture", "collective-narcissism", "labels-harm"]),
 ("رفتارهای کنترل‌گرانه", "مثال‌های واقعی از کارهایی که می‌شود دید و شمرد: چک‌کردن گوشی، گازلایتینگ، وارونه‌کردن تقصیر (DARVO) و تحقیر.", "#8a4a6b",
  ["control-behaviors", "psychological-control", "coercive-control", "gaslighting", "darvo", "gottman-horsemen", "defensive-reactions", "public-private"]),
 ("نقش‌هایی که بازی می‌کنیم", "چطور در یک دعوای ۱۰ دقیقه‌ای، آدم‌ها مدام بین «ظالم، قربانی و ناجی» جا عوض می‌کنند و چطور از این چرخه بیرون بیاییم.", "#2f7f8a",
  ["karpman-triangle", "rescuing", "victim-mindset", "agency"]),
 ("ریشه‌ها: کودکی و خانواده", "چرا ستایشِ اغراق‌آمیز («تو از همه سرتری») و محبتِ شرطی («اگه گوش نکنی دوستت ندارم») این الگو را می‌سازند.", "#b0652a",
  ["narcissism-origins", "children-of-narcissists", "conditional-regard", "breaking-cycle"]),
 ("قوس رابطه", "از شروعِ رویایی («بمباران عشق») تا قمارِ محبت (یک هفته فرشته، دو هفته سرد) و چرا لحظهٔ جدایی پرخطرترین وقت است.", "#9a3b3b",
  ["relationship-arc", "love-bombing", "intermittent-bond", "leaving"]),
 ("در هر نقشی که زندگی می‌دهد", "کنترل فقط در رابطهٔ عاشقانه نیست؛ ببین در نقش پدر و مادر، محل کار، دوستی، مشاوره و شبکه‌های اجتماعی چه شکلی دارد.", "#7a5ea8",
  ["control-in-couple", "control-in-parenting", "control-at-work", "control-in-family", "control-in-helping", "control-online"]),
 ("اثر بر تن و روان، و بیرون آمدن", "چرا خواب و اعصابت به هم ریخته، چطور دوباره به حافظه و قضاوت خودت اعتماد کنی، و مرزگذاری واقعی چطور انجام می‌شود.", "#2f6b4f",
  ["victim-toll", "cptsd", "self-trust", "self-silencing", "boundaries", "assertiveness", "around-them", "recovery", "change-possible"]),
 ("جامعه و فرهنگ", "وقتی کنترل لباس «آبرو» و «به‌خاطر خودت می‌گم» می‌پوشد؛ و چرا آمار جهانی می‌گوید این نسل خودشیفته‌تر نشده است.", "#38756b",
  ["narcissism-epidemic", "social-media-narcissism", "honour-culture", "culture-and-self", "cross-culture-measure", "front-and-back", "authoritarian-character", "measuring-control"]),
 ("ژن، مغز و تغییر", "آیا ژنتیکی و غیرقابل‌تغییر است؟ (خیر!) — و کدام حرف‌های اینترنتی دربارهٔ «مغزِ آدم خودشیفته» پایهٔ علمی ندارند.", "#6b6b2f",
  ["genes-and-change", "gene-environment-myth", "neuroticism", "brain-claims"]),
 ("فلسفه به زبان ساده: دقیقاً کجای این کار غلط است؟", "مثلاً وقتی کسی می‌گوید «به‌خاطر خودت گفتم» یا «خودت که موندی پس تقصیر خودته»، دقیقاً کجای استدلالش خطاست؟", "#7a3b5e",
  ["means-and-ends", "recognition", "epistemic-injustice", "two-liberties", "freedom-of-will", "attention", "bad-faith", "analogies"]),
]
TOOLS = [
 ("control-check", "آیا در این رابطه کنترل هست؟", "۵ دقیقه · وقتی شک داری", "بیست‌وپنج جملهٔ روزمره از دو طرف: «با من چه می‌شود» و «من چه می‌کنم». خروجی نُه الگوی رفتاری قابل دیدن است، نه برچسب."),
 ("say", "چه بگویم؟ جمله‌های لحظهٔ سخت", "۱ دقیقه · وسط دعوا", "دوازده موقعیت واقعی (توهین، قهر، فضولی، تهدید): چرا جواب‌های معمولی دعوا را بدتر می‌کنند و چه جمله‌ای در ۳ شدت بگویم."),
 ("sentences", "جمله‌ساز: به‌جای این، آن را بگو", "۲ دقیقه · تمرین گفت‌وگو", "پنجاه‌وچند جملهٔ آشنای روزمره با ترجمهٔ اثرش و جایگزینِ سالم؛ جملهٔ واقعیِ خودت را هم می‌توانی امتحان کنی."),
 ("week", "هفت روز، هفت کار کوچک", "روزانه ۵ دقیقه · برای شروع", "پنج وضعیت واقعی (تازه بیرون آمده‌ای، فعلاً مجبوری بمانی، و…) و برای هر کدام ۷ کارِ کوچکِ یک‌شبه که واقعاً شدنی است."),
 ("triangle", "مثلث قربانی، ظالم، ناجی", "۳ دقیقه · دعواهای تکراری", "یک موقعیتِ واقعی خودت را وارد کن تا ببینی نقش‌ها چطور می‌چرخند و با ۶ گام ساده از چرخه بیرون بیایی."),
 ("arc", "قوس رابطه", "۳ دقیقه · فهمیدن مسیر", "هفت مرحله از شروعِ رویایی تا گیر افتادن و خروج در ۵ نقش (زوج، خانواده، کار، گروه و آنلاین) تا ببینی الان کجایی."),
 ("toll", "آنچه بر تن و روان می‌گذرد", "۳ دقیقه · وقتی خسته‌ای", "نقشهٔ اثر استرس طولانی بر خواب، بدن و حافظه — با درجهٔ اعتبار علمی و کارهایی که واقعاً به بدن آرامش می‌دهد."),
 ("roles", "آینهٔ نقش‌ها: چطور خودم آن آدم نباشم", "۳ دقیقه · خودارزیابی", "شش نقش زندگی (والد، شریک، رئیس، دوست، کمک‌کننده، فرزند بزرگسال) با تله‌های هر کدام و یک تمرین کوچک."),
 ("analogies", "این مثل چیست؟ شش مثالِ شبیه‌سازی‌شده", "۳ دقیقه · فهم عمیق", "شش مثال ملموس از دنیای واقعی (مثل هزینهٔ تعویض در اقتصاد) تا ساختار این الگو را یک‌بار برای همیشه ساده بفهمی."),
]

# روایتِ معرفی برای هر ۶ فصل داستان
STATION_INTROS = [
    "داستان معمولاً نه با فریاد و دعوای بزرگ، بلکه با یک حسِ گنگ شروع می‌شود: «چرا هر بار بعد از حرف‌زدن با این آدم، احساس کوچکی و تقصیر می‌کنم؟» قبل از هر برچسبی، همین‌جا در ۶۰ ثانیه رفتارهای قابلِ دیدن را بسنج:",
    "اگر این رابطه فقط بد بود، همان ماهِ اول تمام می‌شد. رازِ گیر افتادن در «بالا و پایینِ ناگهانی» و «چرخش نقش‌ها»ست. دو شبیه‌سازِ زندهٔ زیر دقیقاً نشان می‌دهند چطور مغز در این تله قفل می‌شود:",
    "در اینستاگرام و یوتیوب پر است از جمله‌های قطعی مثل «این نسل همه خودشیفته شده‌اند» یا «۸۰٪ ژنتیکی است و درست نمی‌شود». اینجا با نمودار و عددِ پژوهش‌های واقعی ببینیم ریشهٔ این رفتار کجاست و چه چیزی افسانه است:",
    "وقتی ماه‌ها زیر انکار و وارونه‌کردن تقصیر زندگی کنی، کم‌کم به چشم و گوشِ خودت هم شک می‌کنی. روی جمله‌های آشنای زیر بزن تا ببینی پشتِ هر جمله چه ترفندی قایم شده:",
    "شجاعانه‌ترین بخشِ داستان اینجاست: هیچ‌کس فقط یک طرفِ سکه نیست. گاهی ما زیر فشار، در نقش پدر و مادر، همسر یا مدیر ناخواسته همان ابزارهای کنترل را تکرار می‌کنیم. آینهٔ زیر را امتحان کن:",
    "دانستنِ مشکل بدون دانستنِ «جملهٔ فردا صبح» کافی نیست. کارگاه زندهٔ زیر را برای یک موقعیت واقعی تنظیم کن، جملهٔ آماده را بردار و بعد قدم‌به‌گام مسیرِ بیرون‌آمدن یا مرزگذاری را ببین:"
]

# ۶ آزمایشگاه و نمودارِ زنده که درست وسط هر فصل داستان می‌نشینند
STATION_LABS = {
    0: '''<div class="nlab" id="lab-pulse">
      <div class="nlab-h"><h3>🧪 آزمایشگاه زندهٔ فصل ۱ · نبض‌سنجِ ۶۰ ثانیه‌ایِ کنترل (دوطرفه)</h3><span class="nlab-tag">آفلاین و بی‌نام</span></div>
      <p class="nlab-sub">هر رفتاری که در ماه‌های اخیر بارها تکرار شده را تیک بزن — هم سمت «با من می‌شود» و هم صادقانه سمت «خودم گاهی می‌کنم»:</p>
      <div class="pulse-list">
        <div class="pulse-row"><span class="ptxt">۱ · وقتی «نه» می‌گویم، با قهر طولانی، داد، تحقیر یا عذاب‌وجدان تنبیه می‌شوم.</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
        <div class="pulse-row"><span class="ptxt">۲ · گوشی، رفت‌وآمد، لباس یا پولم با لحنِ «نگرانتم / بین ما راز نیست» کنترل می‌شود.</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
        <div class="pulse-row"><span class="ptxt">۳ · هر وقت از رفتارش گله می‌کنم، بحث می‌چرخد و آخرش من عذرخواهی می‌کنم.</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
        <div class="pulse-row"><span class="ptxt">۴ · کم‌کم از دوستان و خانواده‌ام فاصله گرفته‌ام تا دعوا یا دلخوری پیش نیاید.</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
        <div class="pulse-row"><span class="ptxt">۵ · همیشه قبل از حرف‌زدن حساب‌وکتاب می‌کنم («روی پوست تخم‌مرغ راه می‌روم»).</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
        <div class="pulse-row"><span class="ptxt">۶ · جلوی دیگران مهربان و بی‌نقص است، اما پشت درِ بسته سرد، طعنه‌زن یا تحقیرگر.</span><div class="pulse-btns"><button type="button" class="pbtn them" aria-pressed="false">با من می‌شود</button><button type="button" class="pbtn me" aria-pressed="false">خودم هم گاهی</button></div></div>
      </div>
      <div class="pulse-res"></div>
    </div>''',

    1: '''<div class="nlab" id="lab-wave">
      <div class="nlab-h"><h3>📈 شبیه‌سازِ زندهٔ فصل ۲ · چرا «قمارِ محبت» از رابطهٔ همیشه بد گیراندازتر است؟</h3><span class="nlab-tag">مقایسهٔ ۳ الگو</span></div>
      <p class="nlab-sub">روی هر الگو بزن و ببین نمودارِ «امنیت و محبت در طول زمان» چطور مغز را قفل می‌کند:</p>
      <div class="ds-lab-btns">
        <button type="button" class="ds-lab-btn" data-wmode="gamble" aria-pressed="true">قمار محبت (بمباران عشق + سردی)</button>
        <button type="button" class="ds-lab-btn" data-wmode="alwaysbad" aria-pressed="false">رابطهٔ همیشه بد (آسان برای ترک)</button>
        <button type="button" class="ds-lab-btn" data-wmode="healthy" aria-pressed="false">رابطهٔ امن و پایدار</button>
      </div>
      <svg class="wave-svg" viewBox="0 0 520 155" role="img" aria-label="نمودار نوسان محبت و امنیت در رابطه">
        <line x1="10" y1="30" x2="510" y2="30" stroke="var(--line,#e5e1d8)" stroke-dasharray="4 4"/>
        <line x1="10" y1="82" x2="510" y2="82" stroke="var(--line,#e5e1d8)" stroke-dasharray="4 4"/>
        <line x1="10" y1="132" x2="510" y2="132" stroke="var(--line,#e5e1d8)" stroke-dasharray="4 4"/>
        <text x="504" y="24" text-anchor="end" font-size="11" fill="var(--ink-3,#6b655b)">عالی / بمباران عشق ↑</text>
        <text x="504" y="148" text-anchor="end" font-size="11" fill="var(--ink-3,#6b655b)">سردی، قهر و تحقیر ↓</text>
        <path id="wpath" d="" fill="none" stroke="#9F1239" stroke-width="4" stroke-linecap="round"/>
      </svg>
      <div class="ds-lab-out" id="wout"></div>
    </div>
    <div class="nlab" id="lab-tri" style="margin-top:4px">
      <div class="nlab-h"><h3>🔺 مثلثِ چرخانِ نقش‌ها (کارپمن ↔ توانمندسازی)</h3><span class="nlab-tag">روی هر گوشه بزن</span></div>
      <div class="tri-wrap">
        <svg viewBox="0 0 260 210" style="width:100%;max-width:260px;margin:auto;display:block">
          <polygon id="tri-poly" points="130,36 46,168 214,168" fill="none" stroke="#8a4a6b" stroke-width="3" stroke-dasharray="6 4"/>
          <g data-tn="p" style="cursor:pointer"><circle cx="130" cy="36" r="30" fill="#8a4a6b" stroke="#8a4a6b" stroke-width="2"/><text x="130" y="40" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">ظالم</text></g>
          <g data-tn="v" style="cursor:pointer"><circle cx="46" cy="168" r="30" fill="#f5eaf0" stroke="#8a4a6b" stroke-width="2"/><text x="46" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1c1915">قربانی</text></g>
          <g data-tn="r" style="cursor:pointer"><circle cx="214" cy="168" r="30" fill="#f5eaf0" stroke="#8a4a6b" stroke-width="2"/><text x="214" y="172" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1c1915">ناجی</text></g>
        </svg>
        <div style="display:grid;gap:10px">
          <div class="ds-lab-out" id="tri-out"></div>
          <div><button type="button" class="ds-lab-btn" id="tri-sw" aria-pressed="false">شکستن مثلث ← مثلث توانمندسازی</button></div>
        </div>
      </div>
    </div>''',

    2: '''<div class="nlab" id="lab-ev">
      <div class="nlab-h"><h3>📊 شواهد علمی در برابر افسانه‌های اینستاگرامی (۳ نمودار واقعی)</h3><span class="nlab-tag">فراتحلیل و پژوهش فارسی</span></div>
      <div class="ev-grid">
        <div class="ev-card">
          <b>۱ · آیا «۸۰٪ ارثی و غیرقابل‌تغییر» است؟</b>
          <div class="ds-bars">
            <div class="ds-brow"><span>ادعای اینترنتی (نمونهٔ کوچک)</span><span class="ds-btrack"><i class="ds-bfill" style="width:80%;--bc:#9F1239"></i></span><span class="ds-bval">۷۹٪</span></div>
            <div class="ds-brow"><span>نمونهٔ بزرگ‌تر همان محققان</span><span class="ds-btrack"><i class="ds-bfill" style="width:24%;--bc:#2f6b4f"></i></span><span class="ds-bval">۲۴٪</span></div>
          </div>
          <p>حتی سهم ژنتیک به معنای تغییرناپذیری نیست (مثل قد که ژنتیکی است اما تغذیه عوضش می‌کند). محیط و یادگیری نقش اصلی را دارند.</p>
        </div>
        <div class="ev-card">
          <b>۲ · آیا این نسل «همه خودشیفته شده‌اند»؟</b>
          <div class="ds-dots" role="img" aria-label="در مطالعه ۴۰ ساله نیم میلیون نفر خودشیفتگی بالا نرفته بلکه کمی پایین آمده">
            ''' + ''.join(f'<i class="{"on" if i < 14 else ""}" style="--dc:#2f6b4f"></i>' for i in range(40)) + '''
          </div>
          <p>در بزرگ‌ترین فراتحلیل جهانی (نیم‌میلیون نفر در ۴۰ سال، Wetzel 2017)، نمرهٔ خودشیفتگی نسل جدید نه تنها بالا نرفته بلکه <b>کمی پایین هم آمده است</b>.</p>
        </div>
        <div class="ev-card">
          <b>۳ · پژوهش فارسی ملک‌پور (۲۰۲۳): دو چهرهٔ کنترل</b>
          <div class="ds-bars">
            <div class="ds-brow"><span>چهرهٔ ۱: پرخاش و فشارِ آشکار</span><span class="ds-btrack"><i class="ds-bfill" style="width:100%;--bc:#9F1239"></i></span><span class="ds-bval">داد / تحقیر</span></div>
            <div class="ds-brow"><span>چهرهٔ ۲: نظارتِ آرام و دلسوزنما</span><span class="ds-btrack"><i class="ds-bfill" style="width:100%;--bc:#b0652a"></i></span><span class="ds-bval">گوشی / پول / رفت‌وآمد</span></div>
          </div>
          <p>یک نفر می‌تواند سال‌ها یک بار هم داد نزند، اما آزادی و تصمیم‌های تو را با لبخند و بهانهٔ «آبرو و نگرانی» قفل کرده باشد.</p>
        </div>
      </div>
    </div>''',

    3: '''<div class="nlab" id="lab-decode">
      <div class="nlab-h"><h3>🔍 رمزگشای زندهٔ فصل ۴ · روی جملهٔ آشنا بزن تا ترفندِ پنهانش رو شود</h3><span class="nlab-tag">۵ صحنهٔ واقعی</span></div>
      <div class="dec-grid">
        <button type="button" class="dec-card" aria-expanded="false"><span class="dq">«تو زیادی حساسی و شلوغش می‌کنی!»</span><span class="da" hidden><b>ترفند: بی‌اعتبارسازی و گازلایتینگ.</b> به‌جای پاسخ به رفتار خودش، احساس و قضاوتِ تو را زیر سؤال می‌برد.<br><b>پاسخ آرام:</b> «این موضوع برای من مهم است؛ بیا به‌جای برچسبِ حساس‌بودن دربارهٔ خودِ رفتار حرف بزنیم.»</span></button>
        <button type="button" class="dec-card" aria-expanded="false"><span class="dq">«اصلاً همچین حرفی نزدم! حافظه‌ات قاطی کرده!»</span><span class="da" hidden><b>ترفند: انکارِ واقعیت.</b> تو را به حافظه و عقلت مشکوک می‌کند تا مرجع واقعیت فقط خودش باشد.<br><b>پاسخ آرام:</b> «من دقیق یادم هست چه شنیدم و یادداشتش کرده‌ام؛ سرِ حافظه‌ام چانه نمی‌زنم.»</span></button>
        <button type="button" class="dec-card" aria-expanded="false"><span class="dq">«ببین با من چیکار کردی که مجبور شدم داد بزنم!»</span><span class="da" hidden><b>ترفند: DARVO (وارونه‌کردن تقصیر).</b> آزارگر ناگهان لباس قربانی می‌پوشد و مسئولیت خشمش را گردن تو می‌اندازد.<br><b>پاسخ آرام:</b> «هر کس مسئول کنترل رفتار خودش است؛ داد زدن انتخاب تو بود، نه کار من.»</span></button>
        <button type="button" class="dec-card" aria-expanded="false"><span class="dq">«به‌خاطر خودت و آبروی خانواده می‌گم نرو!»</span><span class="da" hidden><b>ترفند: کنترل در لباسِ خیرخواهی و آبرو.</b> آزادی تو را با چماقِ گناه و آبرو محدود می‌کند.<br><b>پاسخ آرام:</b> «نگرانی‌ات را می‌شنوم، اما تصمیم رفت‌وآمدم را خودم می‌گیرم.»</span></button>
        <button type="button" class="dec-card" aria-expanded="false"><span class="dq">«بین ما نباید راز باشه؛ رمز گوشیت رو بده!»</span><span class="da" hidden><b>ترفند: قاطی‌کردنِ صمیمیت با نبودِ حریم.</b> اعتماد از احترام به حریم می‌آید، نه از بازرسی.<br><b>پاسخ آرام:</b> «صمیمیت یعنی اعتماد، نه تفتیش. حریم شخصی من قابل معامله نیست.»</span></button>
      </div>
    </div>''',

    4: '''<div class="nlab" id="lab-roles">
      <div class="nlab-h"><h3>🪞 آینهٔ زندهٔ فصل ۵ · در کدام نقش ممکن است خودم کنترل‌گر شوم؟</h3><span class="nlab-tag">خودارزیابی صادقانه</span></div>
      <div class="ds-lab-btns">
        <button type="button" class="ds-lab-btn" data-rk="parent" aria-pressed="true">والد</button>
        <button type="button" class="ds-lab-btn" data-rk="partner" aria-pressed="false">شریک عاطفی</button>
        <button type="button" class="ds-lab-btn" data-rk="boss" aria-pressed="false">مدیر / همکار</button>
        <button type="button" class="ds-lab-btn" data-rk="helper" aria-pressed="false">دوست و کمک‌کننده</button>
      </div>
      <div class="ds-lab-out" id="role-out"></div>
    </div>''',

    5: '''<div class="nlab" id="lab-script">
      <div class="nlab-h"><h3>💬 کارگاه زندهٔ فصل ۶ · همین امروز در لحظهٔ سخت دقیقاً چه بگویم؟</h3><span class="nlab-tag">آماده برای کپی</span></div>
      <p class="nlab-sub">۱) موقعیتِ واقعی را انتخاب کن و ۲) شدتِ جمله را تنظیم کن:</p>
      <div class="ds-lab-btns">
        <button type="button" class="ds-lab-btn" data-sc="silent" aria-pressed="true">قهر و سکوت تنبیهی</button>
        <button type="button" class="ds-lab-btn" data-sc="mock" aria-pressed="false">طعنه جلوی جمع</button>
        <button type="button" class="ds-lab-btn" data-sc="phone" aria-pressed="false">چک‌کردن گوشی و پول</button>
        <button type="button" class="ds-lab-btn" data-sc="darvo" aria-pressed="false">وارونه‌کردن تقصیر</button>
        <button type="button" class="ds-lab-btn" data-sc="honour" aria-pressed="false">فشار با چماقِ آبرو</button>
      </div>
      <div class="ds-lab-btns">
        <button type="button" class="ds-lab-btn" data-lv="0" aria-pressed="false">شدت ۱ · ملایم</button>
        <button type="button" class="ds-lab-btn" data-lv="1" aria-pressed="true">شدت ۲ · قاطع و روشن</button>
        <button type="button" class="ds-lab-btn" data-lv="2" aria-pressed="false">شدت ۳ · مرز و خروج امن</button>
      </div>
      <div class="script-box">
        <div class="script-quote" id="scr-q"></div>
        <div id="scr-why" style="font-size:.82rem;color:var(--ink-2)"></div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
          <button type="button" class="ds-lab-btn on" id="scr-copy">📋 کپی این جمله</button>
          <a class="tcta" href="tools/say.html">دیدن هر ۱۲ موقعیتِ کامل ←</a>
          <span id="scr-msg" style="font-size:.8rem;font-weight:700;color:var(--ok)"></span>
        </div>
      </div>
    </div>'''
}

gaps = []
for g in GROUPS:
    for s in g[3]:
        c = C.get(s)
        if not c: continue
        for pt in c.get('points', []):
            for f in pt.get('flags', []):
                if f in ('unreplicated', 'contested'):
                    gaps.append((c['title']['fa'], s, f, cut(pt['text']['fa'], 155)))
allsrc = sorted({x for g in GROUPS for s in g[3] if s in C for x in C[s].get('sources', [])})
tiers = {}
for s in allsrc:
    t = SRC.get(s, {}).get('tier', 0); tiers[t] = tiers.get(t, 0) + 1
n_entries = sum(1 for g in GROUPS for s in g[3] if s in C)

def card(slug):
    c = C.get(slug)
    if not c: return ''
    n = len(c.get('points', []))
    return (f'<a class="ent" href="entries.html#{slug}"><b>{E(c["title"]["fa"])}</b>'
            f'<span>{E(cut(c["summary"]["fa"], 145))}</span>'
            f'<i>{fa(n)} گزاره · {fa(len(c.get("sources", [])))} منبع</i></a>')

groups_html = ''.join(
 f'<section class="grp" style="--k:{g[2]}" id="g{i+1}"><header><h2>{E(g[0])}</h2><p>{E(g[1])}</p></header>'
 f'<div class="ents">{"".join(card(s) for s in g[3])}</div></section>' for i, g in enumerate(GROUPS))
tools_html = ''.join(
 f'<a class="tool" href="tools/{t[0]}.html"><em class="ttag">{E(t[2])}</em><b>{E(t[1])}</b><span>{E(t[3])}</span></a>'
 for t in TOOLS
)
tools_html += (
 '<a class="tool stories" href="stories/narcissism-control.html">'
 '<em class="ttag">۲۸ پروندهٔ واقعی و مستند</em>'
 '<b>بیست‌وهشت داستان واقعی</b><span>پرونده‌های دادگاهی، گزارش‌های رسمی و خاطرات واقعی از ایران، افغانستان، بریتانیا و آمریکا — تا ببینی این الگو در دنیای واقعی دقیقاً چه شکلی دارد.</span></a>'
)
map_html = ''.join(f'<a class="m" href="#g{i+1}" style="--k:{g[2]}"><b>{E(g[0])}</b><i>{fa(len(g[3]))} مدخل</i></a>' for i, g in enumerate(GROUPS))
gaps_html = ''.join(f'<li><a href="entries.html#{s}">{E(t)}</a> — {E(txt)}</li>' for t, s, f, txt in gaps[:14])

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narc_questions import STATIONS
nq = sum(len(st[3]) for st in STATIONS)

def qlinks(slugs):
    out = []
    for sl in slugs:
        c = C.get(sl)
        if c: out.append(f'<a href="entries.html#{sl}">{E(c["title"]["fa"])}</a>')
    return ''.join(out)

qi = 0
st_html = []
for si, st in enumerate(STATIONS):
    qs = []
    for q in st[3]:
        qi += 1
        ans = q["ans"]
        cite = f'<span class="qc" data-s="{",".join(q["srcs"])}"></span>'
        if ans.endswith('</p>'):
            ans = ans[:-4] + cite + '</p>'
        else:
            ans = f'<p>{ans}{cite}</p>'
        tool_cta = ''
        if q.get("tool"):
            tool_cta = f'<div style="margin-top:8px"><a class="tcta" href="{E(q["tool"][0])}">{E(q["tool"][1])}</a></div>'
        opened = ' open' if q.get('open') else ''
        qs.append(
         f'<details class="q"{opened}><summary><span class="n">{fa(qi)}</span><b>{E(q["q"])}</b></summary>'
         f'<div class="qb">'
         f'<div class="ans">{ans}</div>'
         f'<div class="story-ex"><b>📖 {E(q["story_tag"])}</b><div>{q["story"]}</div></div>'
         f'<div class="today"><b>قدمِ دقیق و عملیِ امروز</b><div>{q["today"]}</div>{tool_cta}</div>'
         f'<div class="qlinks">{qlinks(q["slugs"])}</div>'
         f'</div></details>'
        )
    intro_p = f'<p class="st-intro">{E(STATION_INTROS[si])}</p>' if si < len(STATION_INTROS) else ''
    lab_html = STATION_LABS.get(si, '')
    st_html.append(
     f'<section class="st" id="s{si+1}" style="--k:{st[2]}">'
     f'<header><span class="sn">فصل {fa(si+1)} از ۶ · {E(st[0])}</span><h2>{E(st[1])}</h2>{intro_p}</header>'
     f'{lab_html}'
     f'{"".join(qs)}</section>'
    )
questions_html = ''.join(st_html)
qkeys = []
for st in STATIONS:
    for q in st[3]:
        for k in q["srcs"]:
            if k not in qkeys: qkeys.append(k)

TPL = open(f'{os.path.dirname(os.path.abspath(__file__))}/narc_page.tpl.html', encoding='utf-8').read()
out = (TPL.replace('__MAP__', map_html).replace('__GROUPS__', groups_html)
          .replace('__TOOLS__', tools_html).replace('__GAPS__', gaps_html)
          .replace('__N__', fa(n_entries)).replace('__NSRC__', fa(len(allsrc)))
          .replace('__T1__', fa(tiers.get(1, 0))).replace('__T2__', fa(tiers.get(2, 0)))
          .replace('__T34__', fa(tiers.get(3, 0) + tiers.get(4, 0)))
          .replace('__QUESTIONS__', questions_html)
          .replace('__NQ__', fa(nq)).replace('__NTOOLS__', fa(len(TOOLS)))
          .replace('__QKEYS__', json.dumps(qkeys, ensure_ascii=False)))
open(f'{R}/psy/narcissism.html', 'w', encoding='utf-8').write(out)
print('narcissism.html (100x interactive story)', nq, 'questions,', n_entries, 'entries', len(allsrc), 'sources, 6 inline labs')
