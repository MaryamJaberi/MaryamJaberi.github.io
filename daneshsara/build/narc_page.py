# -*- coding: utf-8 -*-
"""صفحهٔ «پروندهٔ خودشیفتگی و کنترل»: python3 build/narc_page.py → psy/narcissism.html"""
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
    st_html.append(
     f'<section class="st" id="s{si+1}" style="--k:{st[2]}">'
     f'<header><span class="sn">{E(st[0])}</span><h2>{E(st[1])}</h2></header>'
     f'{"".join(qs)}</section>'
    )
questions_html = ''.join(st_html)
qkeys = []
for st in STATIONS:
    for q in st[3]:
        for k in q["srcs"]:
            if k not in qkeys: qkeys.append(k)
spine_html = ''.join(
 f'<a class="sp" href="#s{i+1}" style="--k:{st[2]}"><i>{E(st[0])}</i><b>{E(st[1])}</b>'
 f'<span>{fa(len(st[3]))} پرسش با داستان و مثال</span></a>' for i, st in enumerate(STATIONS))

TPL = open(f'{os.path.dirname(os.path.abspath(__file__))}/narc_page.tpl.html', encoding='utf-8').read()
out = (TPL.replace('__MAP__', map_html).replace('__GROUPS__', groups_html)
          .replace('__TOOLS__', tools_html).replace('__GAPS__', gaps_html)
          .replace('__N__', fa(n_entries)).replace('__NSRC__', fa(len(allsrc)))
          .replace('__T1__', fa(tiers.get(1, 0))).replace('__T2__', fa(tiers.get(2, 0)))
          .replace('__T34__', fa(tiers.get(3, 0) + tiers.get(4, 0)))
          .replace('__QUESTIONS__', questions_html).replace('__SPINE__', spine_html)
          .replace('__NQ__', fa(nq)).replace('__NTOOLS__', fa(len(TOOLS)))
          .replace('__QKEYS__', json.dumps(qkeys, ensure_ascii=False)))
open(f'{R}/psy/narcissism.html', 'w', encoding='utf-8').write(out)
print('narcissism.html', nq, 'questions,', n_entries, 'entries', len(allsrc), 'sources', len(gaps), 'flagged points')
