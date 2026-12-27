# -*- coding: utf-8 -*-
"""Compile Daneshsara Cinema episodes (core/cinema/episodes/*.json) -> core/cinema-episodes.json.
Also auto-optimizes any raw images in core/media/cinema/<slug>/ to crisp 720x1280 9:16 JPEGs.
Run: python daneshsara/build/cinema_build.py"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
EP_DIR = os.path.join(R, 'core', 'cinema', 'episodes')
MEDIA_ROOT = os.path.join(R, 'core', 'media', 'cinema')
OUT_PATH = os.path.join(R, 'core', 'cinema-episodes.json')
YT_QUEUE_PATH = os.path.join(R, 'core', 'cinema', 'youtube-queue.json')
BASE_LIVE_URL = 'https://maryamjaberi.github.io/daneshsara/'

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

def optimize_media_dir(slug):
    d = os.path.join(MEDIA_ROOT, slug)
    if not os.path.isdir(d) or not HAS_PIL:
        return
    for p in sorted(glob.glob(os.path.join(d, '*'))):
        ext = os.path.splitext(p)[1].lower()
        if ext not in ('.png', '.jpg', '.jpeg', '.webp'):
            continue
        try:
            im = Image.open(p)
            w, h = im.size
            if ext == '.jpg' and w == 720 and h == 1280 and os.path.getsize(p) < 260_000:
                continue
            im = im.convert('RGB')
            # Center-crop to exact 9:16 then resize to 720x1280
            target_ratio = 9 / 16
            cur_ratio = w / h
            if cur_ratio > target_ratio:
                nw = int(h * target_ratio)
                x0 = (w - nw) // 2
                im = im.crop((x0, 0, x0 + nw, h))
            elif cur_ratio < target_ratio:
                nh = int(w / target_ratio)
                y0 = (h - nh) // 2
                im = im.crop((0, y0, w, y0 + nh))
            im = im.resize((720, 1280), Image.Resampling.LANCZOS)
            out_jpg = os.path.splitext(p)[0] + '.jpg'
            im.save(out_jpg, 'JPEG', quality=83, optimize=True, progressive=True)
            if out_jpg != p and os.path.exists(p):
                os.remove(p)
        except Exception as ex:
            print(f'WARN optimize {p}: {ex}')

def main():
    os.makedirs(EP_DIR, exist_ok=True)
    files = sorted(glob.glob(os.path.join(EP_DIR, '*.json')))
    eps = []
    for fp in files:
        data = json.load(open(fp, encoding='utf-8'))
        slug = data['slug']
        optimize_media_dir(slug)
        # Resolve relative media paths & verify art presence
        has_all = True
        for sc in data.get('scenes', []):
            img = sc.get('img') or ''
            if img and not img.startswith('../') and not img.startswith('media/'):
                rel_img = f'media/cinema/{slug}/{img}'
                abs_img = os.path.join(R, 'core', rel_img)
                if os.path.exists(abs_img):
                    sc['img'] = rel_img
                else:
                    sc['img'] = ''
                    has_all = False
            elif img:
                abs_img = os.path.normpath(os.path.join(R, 'core', img))
                if not os.path.exists(abs_img):
                    sc['img'] = ''
                    has_all = False
        data['artReady'] = bool(has_all and len(data.get('scenes', [])) > 0)
        mp4_rel = f'film/{slug}-fa.mp4'
        data['mp4'] = mp4_rel if os.path.exists(os.path.join(R, mp4_rel)) else ''
        eps.append(data)

    eps.sort(key=lambda x: (x.get('order', 999), x.get('slug', '')))
    # Strip imagePrompt from public runtime bundle to keep payload ultra-light
    public_eps = []
    for e in eps:
        pe = {k: v for k, v in e.items() if k != 'notes'}
        pe['scenes'] = [{k: v for k, v in sc.items() if k != 'imagePrompt'} for sc in e.get('scenes', [])]
        public_eps.append(pe)

    json.dump({'version': 1, 'count': len(public_eps), 'episodes': public_eps},
              open(OUT_PATH, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    # Build ready-to-publish YouTube Shorts queue (title, description with live links, pinned comment, 3/day slots)
    daily_slots = ['10:00', '16:00', '21:00']
    yt_items = []
    for idx, e in enumerate(public_eps):
        target_rel = (e.get('targetPage') or '../index.html').replace('../', '')
        sec_rel = (e.get('secondaryPage') or '').replace('../', '')
        live_target = BASE_LIVE_URL + target_rel
        live_watch = BASE_LIVE_URL + ('psy/collage-guilt.html' if e['slug'] == 'guilt-collage' else f"core/cinema.html?ep={e['slug']}")
        dur = sum(sc.get('dur', 10) for sc in e.get('scenes', []))
        yt_title = e['title']
        if len(yt_title) > 92:
            yt_title = yt_title[:89].rstrip(' ،؛:-') + '…'
        lines_preview = '\n'.join(f"• {sc.get('line','')}" for sc in e.get('scenes', []) if sc.get('line'))
        if e.get('source'):   # متنِ بیت‌بیت: خط اول و دوم یک جمله‌اند و کارت آخر فقط منبع است
            lines_preview = '\n'.join(f"• {sc['line']} {sc.get('sub', '')}".rstrip() for sc in e['scenes'][:-1])
        desc_parts = [
            e.get('subtitle', ''),
            '',
            *( [f"📚 منبع و محدودیت: {e['source']}", ''] if e.get('source') else [] ),
            f"🔗 درس‌نامه و ابزارِ رایگانِ همین موضوع در دانش‌سرا:\n{live_target}",
            f"🎬 {'نسخهٔ تعاملی + آینهٔ ۳۰ ثانیه‌ای' if e.get('mirror') else 'تماشا در دانش‌سرا'}:\n{live_watch}",
        ]
        if sec_rel:
            desc_parts.append(f"📚 مطالعهٔ تکمیلی:\n{BASE_LIVE_URL + sec_rel}")
        desc_parts += [
            '',
            'خلاصهٔ پرده‌ها:',
            lines_preview,
            '',
            '— بدون تبلیغ، بدون ثبت‌نام، رایگان و مبتنی بر شواهد علمی (آموزشی، نه تشخیص بالینی).',
            '#دانشسرا #روانشناسی_علمی #سلامت_روان #ایران #Shorts',
        ]
        yt_items.append({
            'slug': e['slug'],
            'order': e.get('order', idx + 1),
            'artReady': e.get('artReady', False),
            'durationSec': dur,
            'suggestedDayOffset': idx // 3,
            'suggestedTimeSlot': daily_slots[idx % 3],
            'youtubeTitle': yt_title,
            'youtubeDescription': '\n'.join(desc_parts).strip(),
            'pinnedComment': f"{e['commentQuestion']}\n\nدرس‌نامهٔ همین موضوع، بی‌نام و رایگان 👇\n{live_target}" if e.get('commentQuestion') else f"آینهٔ ۳۰ ثانیه‌ای و ابزارِ علمیِ همین موضوع را بی‌نام و رایگان اینجا ببینید 👇\n{live_target}",
            'tags': ['دانشسرا', 'روانشناسی علمی', 'سلامت روان', 'آموزش علمی', 'ایران', 'Shorts'],
            'liveTargetUrl': live_target,
            'liveWatchUrl': live_watch,
            'studioExportUrl': f"{live_watch}{'&' if '?' in live_watch else '?'}studio=1",
        })
    json.dump({
        'version': 1,
        'cadence': '3 videos/day',
        'defaultSlots': daily_slots,
        'count': len(yt_items),
        'items': yt_items,
    }, open(YT_QUEUE_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    ready = sum(1 for e in public_eps if e.get('artReady'))
    print(f'Cinema compiled: {len(public_eps)} episodes ({ready} art-ready, {len(public_eps)-ready} waiting-for-art) -> core/cinema-episodes.json & core/cinema/youtube-queue.json')
    # Auto-sync unified film/index.html gallery & master-youtube-queue.json so every video appears everywhere automatically
    import subprocess
    for script in ('films_page.py', 'youtube_master_queue.py'):
        sp = os.path.join(HERE, script)
        if os.path.exists(sp):
            subprocess.run([sys.executable, sp], check=False)

if __name__ == '__main__':
    main()
