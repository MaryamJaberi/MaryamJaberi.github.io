# -*- coding: utf-8 -*-
"""One breadcrumb bar on every page: python3 build/crumbs.py
Rewrites the <nav class="ds-crumbs"> block (idempotent) just after <body> so a reader
always sees where they are and what they can click back to."""
import os, re, html, glob
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..')
E = html.escape
PSY_TOOLS = {'graph','land','body','emotions','timeline','heat','river','lineage','prism','path','effect','evidence',
             'debate','guess','lab','scales','learn','library','atlas2','explore','compare-theories'}
WIKI = {'psy':'ویکی روان‌شناسی','soc':'ویکی جامعه','phil':'ویکی فلسفه','tabar':'ویکی تبار و ژنتیک',
        'tarikh':'ویکی تاریخ و ایران‌شناسی','zaban':'ویکی زبان و نشانه','miyan':'ویکی ارتباط رشته‌ها','iran':'ویکی ایران','simorgh':'ویکی سیمرغ','sakht':'ساخت ایران'}
LAYER = {'psy':('لایهٔ علم','index.html#rings'),'soc':('لایهٔ علم','index.html#rings'),
         'phil':('لایهٔ علم','index.html#rings'),'tabar':('لایهٔ علم','index.html#rings'),
         'tarikh':('لایهٔ علم','index.html#rings'),'zaban':('لایهٔ علم','index.html#rings'),
         'miyan':('لایهٔ علم','index.html#rings'),'atlas':('لایهٔ علم','index.html#rings'),
         'iran':('لایهٔ ایران','index.html#rings'),'simorgh':('لایهٔ سیمرغ','index.html#rings'),'sakht':('لایهٔ ساخت','index.html#rings'),
         'core':('هستهٔ مشترک','core/map.html')}

CSS = (
 '<style id="ds-crumbs-css">'
 '.ds-crumbs{position:sticky;top:0;z-index:50;font:400 .82rem/1.5 var(--font,"Vazirmatn",Tahoma,sans-serif);'
 'padding:5px max(12px,env(safe-area-inset-right,0px)) 5px max(12px,env(safe-area-inset-left,0px));'
 'min-height:48px;border-bottom:1px solid var(--line,var(--rule,#e5e1d8));'
 'background:color-mix(in srgb,var(--paper,var(--bg,#faf8f3)) 95%,transparent);'
 'backdrop-filter:blur(8px);color:var(--ink-3,var(--muted,#6b655b));'
 'display:flex;flex-wrap:nowrap;gap:6px;align-items:center}'
 '.ds-trail{flex:1 1 auto;min-width:0;display:flex;align-items:center;gap:5px;overflow:hidden;white-space:nowrap}'
 '.ds-crumbs a{color:var(--ink-2,var(--muted,#5c574c));text-decoration:none;display:inline-flex;align-items:center;min-height:34px;padding:0 2px;flex:none}'
 '.ds-crumbs a:hover{color:var(--primary,#0a6b60);text-decoration:underline}'
 '.ds-crumbs i{font-style:normal;opacity:.45;flex:none}'
 '.ds-crumbs b{font-weight:600;color:var(--ink,#2b2922);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}'
 '@media (max-width:720px){.ds-trail .ds-mid{display:none}}'
 ':root[data-theme="dark"] .ds-crumbs{border-color:var(--line,#2e2a24);background:color-mix(in srgb,var(--paper,#141210) 95%,transparent);color:var(--ink-3,#a39d92)}'
 ':root[data-theme="dark"] .ds-crumbs a{color:var(--ink-2,#c9c3b8)}'
 ':root[data-theme="dark"] .ds-crumbs b{color:var(--ink,#f7f4ef)}'
 '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .ds-crumbs{border-color:var(--line,var(--rule,#33312c));background:color-mix(in srgb,var(--paper,var(--bg,#1b1a17)) 95%,transparent);color:var(--ink-3,#a39d92)}:root:not([data-theme="light"]) .ds-crumbs a{color:var(--ink-2,#c9c3b8)}:root:not([data-theme="light"]) .ds-crumbs b{color:var(--ink,#f0ebe2)}}'
 '</style>'
)

def title_of(s, fallback):
    m = re.search(r'<title[^>]*>(.*?)</title>', s, re.S)
    t = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', m.group(1))).strip()) if m else ''
    if not t:
        m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        t = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', m.group(1))).strip()) if m else fallback
    t = re.split(r'\s*[|]\s*', t)[0].strip()
    t = re.sub(r'^ویکی\s[^—–|]{0,40}[—–]\s*', '', t).strip()
    t = re.sub(r'\s*[—–]\s*دانش‌سرا\s*$', '', t).strip()
    return t[:70] or fallback

def trail(rel, s):
    parts = rel.split('/'); d = parts[0] if len(parts) > 1 else ''
    sub = parts[1] if len(parts) > 2 else ''
    f = os.path.splitext(parts[-1])[0]
    depth = len(parts) - 1
    pre = '../' * depth
    out = [('دانش‌سرا', pre + 'index.html')]
    if rel == 'index.html': return [('دانش‌سرا', None)]
    if rel == 'iran/problems.html':
        out.append(('لایهٔ مشکل‌ها', pre + 'index.html#layer-3'))
    elif d in LAYER:
        ln, lu = LAYER[d]; out.append((ln, pre + lu))
    if d in WIKI:
        if f == 'index' and depth == 1: out.append((WIKI[d], None)); return out
        out.append((WIKI[d], pre + d + '/'))
    elif d == 'atlas':
        if f == 'index' and depth == 1: out.append(('اطلس‌ها', None)); return out
        out.append(('اطلس‌ها', pre + 'atlas/'))
    elif d == 'core':
        pass
    if sub == 'tools':
        if f == 'index': out.append(('ابزارها', None)); return out
        out.append(('ابزارها', pre + d + '/tools/'))
    elif d == 'psy' and depth == 1 and f != 'index':
        # a psy content page carries its own domain/topic trail; reuse it instead of a coarse guess
        m = re.search(r'<nav class="crumb"[^>]*>(.*?)</nav>', s, re.S)
        own = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', m.group(1), re.S) if m else []
        own = [(re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', t)).strip(), u) for u, t in own]
        own = [(t, pre + 'psy/' + u) for t, u in own if t and not t.startswith('⌂')]
        if own: out.extend(own)
        elif f in PSY_TOOLS: out.append(('ابزارها', pre + 'psy/tools/'))
        elif f in ('orgsvc', 'orgpsych'): out.append(('سنجش سازمان', pre + 'psy/#subs'))
        else: out.append(('کتاب‌ها و موضوع‌ها', pre + 'psy/#subs'))
    elif d in WIKI and f == 'entries': out.append(('همهٔ مدخل‌ها', None)); return out
    out.append((title_of(s, f), None))
    return out

n = 0
for p in sorted(glob.glob(f'{R}/**/*.html', recursive=True)):
    rel = os.path.relpath(p, R).replace(os.sep, '/')
    if rel.startswith('build/') or rel == 'index.html': continue
    s = open(p, encoding='utf-8').read()
    if 'http-equiv="refresh"' in s or 'name="robots" content="noindex"' in s: continue   # redirect/private stub needs no breadcrumb
    s = re.sub(r'<nav class="ds-crumbs".*?</nav>\s*', '', s, flags=re.S)
    s = re.sub(r'<style id="ds-crumbs-css">.*?</style>\s*', '', s, flags=re.S)
    s = re.sub(r'<link id="ds-unified-css"[^>]*>\s*', '', s)
    s = re.sub(r'<script src="[^"]*(?:core/)?nav\.js" defer></script>\s*', '', s)
    # تزریق لایهٔ یکپارچه‌سازی UX روی همهٔ صفحه‌های فعال
    pre_root = '../' * rel.count('/')
    uni_link = f'<link id="ds-unified-css" rel="stylesheet" href="{pre_root}core/design/unified.css">'
    if '</head>' in s:
        s = s.replace('</head>', uni_link + '\n</head>', 1)
    elif '<head>' in s:
        s = s.replace('<head>', '<head>\n' + uni_link, 1)
    # drop the older, inconsistent breadcrumb bars so there is only one
    s = re.sub(r'<div class="crumbs"[^>]*>.*?</div>\s*', '', s, count=1, flags=re.S)
    tr = trail(rel, s)
    s = re.sub(r'<nav class="crumb"[^>]*>.*?</nav>\s*', '', s, count=1, flags=re.S)
    s = re.sub(r'<div class="crumb"[^>]*>.*?</div>\s*', '', s, count=1, flags=re.S)
    # an older static bar near the top of the page only; never one built inside a script
    mb = re.search(r'<body[^>]*>', s)
    head_end = (mb.end() + 3000) if mb else 0
    mo = re.search(r'<nav class="crumbs"[^>]*>.*?</nav>\s*', s, re.S)
    if mo and mo.start() < head_end: s = s[:mo.start()] + s[mo.end():]
    # در موبایل، هم «دانش‌سرا» و هم والدِ مستقیم صفحه (لینک ماقبل آخر) حفظ می‌شوند؛ فقط لایه‌های میانیِ اضافی پنهان می‌شوند
    parts_html = []
    n_tr = len(tr)
    for i, (t, u) in enumerate(tr):
        last = i == n_tr - 1
        is_mid = (n_tr >= 4) and (0 < i < n_tr - 2)
        cls = ' class="ds-mid"' if is_mid else ''
        if i > 0:
            parts_html.append(f'<i{cls}>›</i>')
        if last or not u:
            parts_html.append(f'<b>{E(t)}</b>')
        else:
            parts_html.append(f'<a{cls} href="{E(u)}">{E(t)}</a>')
    bar = CSS + '<nav class="ds-crumbs" aria-label="مسیر صفحه"><span class="ds-trail">' + ''.join(parts_html) + '</span></nav>'
    bar += '<script src="' + pre_root + 'core/nav.js" defer></script>'
    # one title convention everywhere:  <page> | <wiki> | دانش‌سرا
    names = [t for t, _ in tr[1:]]
    mid = [n for n in names[:-1] if n.startswith('ویکی') or n in ('اطلس‌ها', 'هستهٔ مشترک')]
    want = ' | '.join(dict.fromkeys([names[-1]] + mid[:1] + ['دانش‌سرا'])) if names else 'دانش‌سرا'
    s = re.sub(r'<title[^>]*>.*?</title>', lambda _: '<title>' + E(want) + '</title>', s, count=1, flags=re.S)
    # a missing meta description, taken from the page's own opening paragraph (never invented)
    md = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not md or len(md.group(1).strip()) < 20:
        body = s[s.find('<body'):]
        lead = ''
        for pat in (r'<p class="(?:lede|lead|sub|what)"[^>]*>(.*?)</p>', r'<p[^>]*>(.*?)</p>'):
            for mm in re.finditer(pat, body, re.S):
                txt = re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', mm.group(1))).strip()
                if len(txt) >= 40 and '{' not in txt and '$' not in txt: lead = txt; break
            if lead: break
        if lead:
            if len(lead) > 155: lead = lead[:152].rsplit(' ', 1)[0] + '…'
            tag = '<meta name="description" content="' + E(lead) + '">'
            if md: s = s[:md.start()] + tag + s[md.end():]
            else:
                hm = re.search(r'<meta charset[^>]*>|<head[^>]*>', s)
                if hm: s = s[:hm.end()] + '\n' + tag + s[hm.end():]
    m = re.search(r'<body[^>]*>', s)
    if not m: continue
    s = s[:m.end()] + '\n' + bar + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s); n += 1
print('breadcrumbs on', n, 'pages')
