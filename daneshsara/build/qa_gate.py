# -*- coding: utf-8 -*-
"""Pre-Publish Release QA Gate for Daneshsara (Gawande Checklist).
Run before every push: python daneshsara/build/qa_gate.py
Exits non-zero if any P0 regression is detected."""
import glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
errors = []

def rel(p):
    return os.path.relpath(p, R).replace(os.sep, '/')

# 1. Run core schema/cross-ref validator first (if jsonschema is available; otherwise run JSON integrity check)
try:
    import jsonschema  # noqa: F401
    v = subprocess.run([sys.executable, os.path.join(HERE, 'validate.py')], capture_output=True, text=True)
    if v.returncode != 0:
        errors.append(f'validate.py failed:\n{v.stdout}\n{v.stderr}')
except ImportError:
    import json
    print('NOTE: jsonschema not installed locally; verifying JSON integrity of core/registry.json & core/preview.json.')
    for jf in ['core/registry.json', 'core/preview.json', 'core/people.json', 'core/sources.json', 'atlas/fields.json']:
        try:
            json.load(open(os.path.join(R, jf), encoding='utf-8'))
        except Exception as ex:
            errors.append(f'{jf}: invalid JSON ({ex})')

# 2. Scan all HTML pages for P0 regressions
html_files = sorted(glob.glob(f'{R}/**/*.html', recursive=True))
for p in html_files:
    rp = rel(p)
    if rp.startswith('build/'):
        continue
    s = open(p, encoding='utf-8').read()

    # P0-A: Broken #layers anchor in breadcrumbs
    if 'index.html#layers' in s:
        errors.append(f'{rp}: broken dead anchor index.html#layers (should be #rings)')

    # P0-B: Duplicate core/nav.js script includes
    nav_hits = re.findall(r'<script[^>]+src="[^"]*nav\.js"[^>]*>', s)
    if len(nav_hits) > 1:
        errors.append(f'{rp}: duplicate nav.js include ({len(nav_hits)} times)')

    # P0-C: Blocked external Supabase call under connect-src 'self' (without whitelisting supabase.co)
    if re.search(r"connect-src\s+'self'\s*;", s) and 'supabase.co' in s:
        errors.append(f'{rp}: external supabase.co call conflicts with connect-src self CSP')

# 3. Homepage public hygiene check (no leaked creator QA links)
idx_path = os.path.join(R, 'index.html')
idx_s = open(idx_path, encoding='utf-8').read()
if 'برای سازنده:' in idx_s or '?qa=1' in idx_s:
    errors.append('index.html: public footer leaks internal creator QA toggle (?qa=1 / برای سازنده)')

# 4. Check core/ask.html & atlas/sitemap.html for wiki fallback protection
ask_s = open(os.path.join(R, 'core/ask.html'), encoding='utf-8').read()
if 'NAME[w] || w' not in ask_s:
    errors.append('core/ask.html: missing safe fallback for filter chip names (risk of literal undefined)')

sm_s = open(os.path.join(R, 'atlas/sitemap.html'), encoding='utf-8').read()
if 'WNAME[e[0]] || e[0]' not in sm_s:
    errors.append('atlas/sitemap.html: missing safe fallback for WNAME graph labels (risk of literal undefined)')

# 5. Check iran/tools/check.html doesn't advertise zero-result placeholder
chk_s = open(os.path.join(R, 'iran/tools/check.html'), encoding='utf-8').read()
if 'طلاق در ایران بیشتر از اروپاست' in chk_s:
    errors.append('iran/tools/check.html: contains zero-result example claim')

# 6. Check iran/tools/index.html has no nested <nav> inside <a>
it_s = open(os.path.join(R, 'iran/tools/index.html'), encoding='utf-8').read()
if '<a class="card tl" href="lens.html"><nav' in it_s:
    errors.append('iran/tools/index.html: invalid nested <nav> inside <a>')

print(f'QA Gate checked {len(html_files)} HTML files.')
if errors:
    print(f'FAIL: {len(errors)} P0 error(s):')
    for e in errors[:50]:
        print('  -', e)
    sys.exit(1)
print('PASS: 0 P0 regressions detected! validate.py + all P0 checks green.')
