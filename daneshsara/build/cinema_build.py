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

    ready = sum(1 for e in public_eps if e.get('artReady'))
    print(f'Cinema compiled: {len(public_eps)} episodes ({ready} art-ready, {len(public_eps)-ready} waiting-for-art) -> core/cinema-episodes.json')

if __name__ == '__main__':
    main()
