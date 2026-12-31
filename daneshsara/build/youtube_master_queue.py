# -*- coding: utf-8 -*-
"""Build unified Master YouTube Publishing Queue combining:
  - All 19 rendered Persian .mp4 films from daneshsara/film/ (Claude's interactive films)
  - All 7 Daneshsara Cinema episodes from core/cinema/youtube-queue.json
Applies Daneshsara's Zero-Yellow Constitution (clean scientific tags, exact Daneshsara links,
clinical/crisis boundary notes). Cadence: 2 Shorts/day in Weeks 1-2 while social vs personal videos are
compared (core/cinema/lenses.json, YOUTUBE_OS law 7); 3/day is tested from Week 3.
Run: python daneshsara/build/youtube_master_queue.py"""
import datetime, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(HERE + '/..')
BASE = 'https://maryamjaberi.github.io/daneshsara/'

ORDER_19 = [
    'gaslight', 'fade', 'memory', 'crowd', 'narcissism', 'loop',
    'step', 'cave', 'maybe', 'neighbours', 'echo', 'quarrel',
    'line', 'balloon', 'roles', 'slide', 'pedestal', 'glass', 'pause'
]

# Remove pop-psych buzzwords like "رابطه سمی" in favor of dignified, accurate scientific tags
BANNED_TAGS = {'رابطه سمی'}
CRISIS_SLUGS = {'gaslight', 'narcissism', 'maybe', 'quarrel', 'roles', 'glass', 'line', 'guilt-collage', 'body-alarm'}

REPLACED = {'cave': 'shadows', 'neighbours': 'lunch'}   # نسخهٔ تازهٔ همان مفهوم؛ نسخهٔ قدیمی فقط برای سابقهٔ انتشار در صف می‌ماند

PLAYLISTS = {
    'relations': 'روابط، کنترل و مرزبندیِ سالم',
    'brain': 'مغز، حافظه، عادت و سوگیری‌ها',
    'resilience': 'اضطراب، نشخوار، شفقت و تاب‌آوری',
    'society': 'جامعه، فلسفه و تفکر نقادانه',
}
PLAYLIST_IDS = {
    'relations': 'PLM16DBdUEF-U',
    'brain': 'PLAPNT3ZpekbI',
    'resilience': 'PLNT75ZpWrFP8',
    'society': 'PLKBWgCnsaoQs',
}
SLUG_PLAYLIST = {
    'gaslight': 'relations', 'narcissism': 'relations', 'maybe': 'relations',
    'quarrel': 'relations', 'roles': 'relations', 'pedestal': 'relations',
    'glass': 'relations', 'line': 'relations', 'guilt-collage': 'relations',
    'healthy-boundaries': 'relations',
    'fade': 'brain', 'memory': 'brain', 'balloon': 'brain', 'echo': 'brain',
    'slide': 'brain', 'pause': 'brain', 'addiction-craving': 'brain', 'body-alarm': 'brain',
    'pseudoscience-bullshit': 'brain',
    'loop': 'resilience', 'step': 'resilience', 'rumination-worry': 'resilience',
    'inner-critic-compassion': 'resilience', 'trauma-resilience': 'resilience',
    'solitude-choice': 'resilience', 'good-enough': 'resilience',
    'less': 'brain', 'middle': 'brain', 'fresh': 'brain', 'room': 'brain',
    'crowd': 'society', 'neighbours': 'society', 'cave': 'society', 'shadows': 'society', 'lunch': 'society', 'trade-dopamine': 'society',
    'social-trust-iran': 'society', 'clap': 'society', 'stair-lamp': 'society', 'ladder': 'society',
    'fair-cake': 'society', 'weak-ties': 'society', 'if-then': 'brain',
}

def clean_tags(tags, extra=()):
    out = []
    for t in list(tags) + list(extra):
        t = str(t).strip()
        if t and t not in BANNED_TAGS and t not in out:
            out.append(t)
    return out[:10]

def when(it):
    t = it.get('publishedAt') or it.get('scheduledFor')
    return datetime.datetime.fromisoformat(t.replace('Z', '+00:00')) if t else None

def by_lens(items, pairs):
    """ترتیب صف: اول منتشرشده و زمان‌بندی‌شده، بعد هر روز یک اجتماعی و یک فردی (جفتش، اگر آماده باشد). نوبت صبح و شب یک روز در میان جابه‌جا می‌شود."""
    fixed = sorted((i for i in items if when(i)), key=when)
    wait = [i for i in items if not when(i) and i['status'] == 'queued' and not i.get('awaitingReview')]
    rest = [i for i in items if not when(i) and (i['status'] != 'queued' or i.get('awaitingReview'))]
    mate = {p['social']: p['personal'] for p in pairs}
    rank = {p['social']: n for n, p in enumerate(pairs)}
    social = sorted((i for i in wait if i['lens'] == 'social'), key=lambda i: rank.get(i['slug'], 99))
    personal = [i for i in wait if i['lens'] == 'personal']
    held = {mate.get(i['slug']) for i in social}
    done = {mate.get(i['slug']) for i in fixed}            # جفتِ ویدیوهایی که منتشر شده‌اند زودتر بیاید
    have = {i['slug'] for i in items if i['readyMp4'] and not i.get('awaitingReview')}
    later = {p['personal'] for p in pairs if p['social'] not in have}   # جفتِ ویدیویی که هنوز ساخته نشده، دیرتر بیاید
    personal.sort(key=lambda i: 0 if i['slug'] in done else 2 if i['slug'] in later else 1)
    out = []
    for n, a in enumerate(social):
        b = next((i for i in personal if i['slug'] == mate.get(a['slug'])), None) or next((i for i in personal if i['slug'] not in held), None)
        if b: personal.remove(b)
        out += [x for x in ((a, b) if n % 2 == 0 else (b, a)) if x]
    out += personal
    for n in range(1, len(out) - 1):                       # دو سبک یکسان پشت سر هم نیاید (STYLE_BIBLE بخش ۱)
        if out[n].get('style') and out[n].get('style') == out[n - 1].get('style') and out[n]['lens'] == out[n + 1]['lens']:
            out[n], out[n + 1] = out[n + 1], out[n]
    return fixed, out, rest

def main():
    yt19 = json.load(open(os.path.join(HERE, 'films', 'youtube.json'), encoding='utf-8'))
    meta19 = json.load(open(os.path.join(HERE, 'films', 'meta.json'), encoding='utf-8'))['films']
    places19 = json.load(open(os.path.join(HERE, 'films', 'places.json'), encoding='utf-8'))
    cinema_q_path = os.path.join(R, 'core', 'cinema', 'youtube-queue.json')
    cinema_q = json.load(open(cinema_q_path, encoding='utf-8')) if os.path.exists(cinema_q_path) else {'items': []}

    # Map each of the 19 films to its primary Daneshsara page
    home = {v[0]: p for p, v in reversed(places19['entries'].items())} | {
        f[0]: p + ('' if '#' not in f[2] or ' ' in f[2] else f[2])
        for p, v in places19['pages'].items() for f in v
    }

    LENS = json.load(open(os.path.join(R, 'core', 'cinema', 'lenses.json'), encoding='utf-8'))

    # Preserve already-published status if master queue exists
    out_path = os.path.join(R, 'core', 'cinema', 'master-youtube-queue.json')
    prev_map = {}
    if os.path.exists(out_path):
        try:
            old = json.load(open(out_path, encoding='utf-8'))
            for it in old.get('items', []):
                prev_map[it['id']] = {
                    k: it[k] for k in ('status', 'youtubeVideoId', 'youtubeUrl', 'publishedAt', 'scheduledFor', 'layout', 'replacedVideoIds', 'replacementId', 'replacementAt',
                              'onYoutube', 'uploadedSha256', 'wasScheduledFor', 'oldPrivateIds', 'holdReason')
                    if k in it
                }
        except Exception:
            pass

    items = []
    # 1. All 19 ready HTTPS .mp4 films; the one-style-each craft films (Persian only) are appended after the cinema episodes
    PK = json.load(open(os.path.join(HERE, 'films', 'craft', 'packages.json'), encoding='utf-8'))
    craft = {k: {'T': v['T'], 'src': [v['src']], 'topic': home[k].split('/')[0], 'style': PK[v['style']]['bible']} for k, v in json.load(open(os.path.join(HERE, 'films', 'craft', 'films.json'), encoding='utf-8')).items() if k != '_'}
    meta19.update(craft); craft_items = []
    for slug in ORDER_19 + list(craft):
        y = yt19[slug]
        m = meta19[slug]
        title = y['fa'][0].strip()
        if '#Shorts' not in title and len(title) <= 91:
            title = f"{title} #Shorts"
        target_rel = home.get(REPLACED.get(slug, slug), 'psy/')
        target_url = BASE + target_rel
        dur = round(m['T'])
        src_fa = (m.get('src') or [''])[0].strip()
        desc_lines = [
            y['fa'][1].strip(),
            '',
            *( [f"📚 منبع علمی: {src_fa}", ''] if src_fa else [] ),
            f"🔗 درس‌نامه و ابزار رایگانِ همین موضوع در دانش‌سرا:\n{target_url}",
        ]
        if slug in CRISIS_SLUGS:
            desc_lines.append(f"\n🆘 اگر در رابطه‌ای احساس ترس، تهدید یا ناامنی داری، اول راهنمای کمک فوری را ببین:\n{BASE}psy/topics/crisis.html")
        if slug in LENS.get('simorghLink', []):
            desc_lines.append(f"\n🕊 ادامهٔ همین سؤال در سیمرغ (چرا هر کدام از ما خیال می‌کند تنهاست؟):\n{BASE}simorgh/")
        desc_lines.append("\n— رایگان، بی‌نام، بدون تبلیغ و بر پایهٔ شواهد علمی (آموزشی، نه تشخیص بالینی).")
        desc_lines.append("#دانشسرا #روانشناسی_علمی #علم_به_زبان_ساده #ایران #Shorts")

        item_id = f"film-{slug}"
        rec = {
            'id': item_id,
            'source': 'film-mp4',
            'slug': slug,
            'readyMp4': True,
            'durationSec': dur,
            'topic': m.get('topic', 'psy'),
            'playlistKey': SLUG_PLAYLIST.get(slug, 'brain'),
            'playlistId': PLAYLIST_IDS[SLUG_PLAYLIST.get(slug, 'brain')],
            'playlistTitle': PLAYLISTS[SLUG_PLAYLIST.get(slug, 'brain')],
            'title': title,
            'description': '\n'.join(desc_lines),
            'tags': clean_tags(y.get('tagsFa', []), ['دانشسرا', 'روانشناسی علمی', 'Shorts']),
            'categoryId': '27',
            'language': 'fa',
            'videoUrl': f"{BASE}film/{slug}-fa.mp4",
            'thumbnailUrl': f"{BASE}film/{slug}-fa.jpg",
            'daneshsaraUrl': target_url,
            'status': 'queued',
        }
        rec.update(prev_map.get(item_id, {}))
        if slug in REPLACED: rec['replacedBy'] = f'film-{REPLACED[slug]}'
        if slug in REPLACED and rec['status'] == 'queued': rec['status'] = 'replaced'   # دیگر منتشر نشود
        if slug in craft: rec['style'] = craft[slug]['style']
        (craft_items if slug in craft else items).append(rec)

    # 2. All Daneshsara Cinema episodes (auto-detect rendered film/<slug>-fa.mp4!)
    for ep in cinema_q.get('items', []):
        slug = ep['slug']
        item_id = f"cinema-{slug}"
        title = ep['youtubeTitle']
        if '#Shorts' not in title and len(title) <= 91:
            title = f"{title} #Shorts"
        mp4_path = os.path.join(R, 'film', f'{slug}-fa.mp4')
        jpg_path = os.path.join(R, 'film', f'{slug}-fa.jpg')
        has_mp4 = os.path.exists(mp4_path)
        rec = {
            'id': item_id,
            'source': 'cinema-mp4' if has_mp4 else 'cinema',
            'slug': slug,
            'readyMp4': has_mp4,
            'artReady': ep.get('artReady', False),
            'durationSec': ep.get('durationSec', 35),
            'topic': 'psy',
            'style': json.load(open(os.path.join(R, 'core', 'cinema', 'episodes', f'{slug}.json'), encoding='utf-8'))['style'],
            'playlistKey': SLUG_PLAYLIST.get(slug, 'brain'),
            'playlistId': PLAYLIST_IDS[SLUG_PLAYLIST.get(slug, 'brain')],
            'playlistTitle': PLAYLISTS[SLUG_PLAYLIST.get(slug, 'brain')],
            'title': title,
            'description': ep['youtubeDescription'],
            'tags': clean_tags(ep.get('tags', []), ['دانشسرا', 'روانشناسی علمی', 'Shorts']),
            'categoryId': '27',
            'language': 'fa',
            'videoUrl': f"{BASE}film/{slug}-fa.mp4" if has_mp4 else '',
            'studioExportUrl': ep.get('studioExportUrl', ''),
            'thumbnailUrl': f"{BASE}film/{slug}-fa.jpg" if os.path.exists(jpg_path) else (f"{BASE}core/media/cinema/{slug}/s1.jpg" if ep.get('artReady') else ''),
            'daneshsaraUrl': ep['liveTargetUrl'],
            'status': 'queued' if has_mp4 else 'needs_mp4_export',
        }
        imgs = [s.get('img') for s in json.load(open(os.path.join(R, 'core', 'cinema', 'episodes', f'{slug}.json'), encoding='utf-8'))['scenes']]
        prev = prev_map.get(item_id, {})
        if prev.get('status') == 'needs_mp4_export' and has_mp4:
            prev = {k: v for k, v in prev.items() if k != 'status'}
        rec.update(prev)
        if len(set(imgs)) < len(imgs):                    # STYLE_BIBLE «هر جمله، تصویر خودش»
            rec['repeatedArt'] = True
            if rec['status'] == 'queued': rec['awaitingReview'] = True
        items.append(rec)

    items += craft_items

    # 3. New uploads of already public videos: same corrected film, its own title and text (the first upload stays on YouTube)
    RE = json.load(open(os.path.join(R, 'core', 'cinema', 'rereleases.json'), encoding='utf-8'))
    base = {i['slug']: i for i in items}
    for r in RE['items']:
        b = base[r['of']]; slug = r['of'] + '-2'; item_id = 'again-' + slug
        rec = {k: v for k, v in b.items() if k not in ('publishedAt', 'scheduledFor', 'youtubeVideoId', 'youtubeUrl', 'layout', 'replacedVideoIds', 'replacementId', 'replacementAt', 'awaitingReview',
                                                 'onYoutube', 'uploadedSha256', 'wasScheduledFor', 'oldPrivateIds', 'holdReason')}
        title = r['title'] + (' #Shorts' if len(r['title']) <= 91 else '')
        rec.update({'id': item_id, 'slug': slug, 'file': r['of'], 'rereleaseOf': r['of'], 'title': title, 'status': 'queued',
                    'description': r['lead'] + '\n\n' + b['description'].split('\n\n', 1)[1]})
        rec.update(prev_map.get(item_id, {}))
        if r['of'] in RE['hold']: rec['awaitingReview'] = True
        items.append(rec)

    for it in items:
        if it['slug'] in LENS.get('awaitingReview', []): it['awaitingReview'] = True   # آپلود نشود تا مریم ببیند
    for it in items: it['lens'] = 'social' if it.get('rereleaseOf', it['slug']) in LENS['social'] else 'personal'
    again = [i for i in items if i.get('rereleaseOf') and i['status'] == 'queued' and not i.get('awaitingReview')]
    fixed, wait, rest = by_lens([i for i in items if i not in again], LENS['pairs'])
    for n, i in enumerate(again): wait.insert(min(len(wait), 3 + n * 4), i)   # بین ویدیوهای تازه پخش شوند، نه پشت سر هم

    # Weeks 1-2: 2/day (12:30 & 21:30 Tehran = 10:00 & 19:00 Europe/Amsterdam). From Week 3: test 3/day.
    # Day 0 = the day of the channel's first video; waiting videos start the day after the last scheduled one.
    two, three = [('12:30', '10:00'), ('21:30', '19:00')], [('11:00', '08:30'), ('17:00', '14:30'), ('21:30', '19:00')]
    day = (when(fixed[-1]).date() - when(fixed[0]).date()).days + 1 if fixed else 0
    slot = 0
    for it in fixed + rest:
        for k in ('plannedWeek', 'plannedDayOffset', 'plannedSlotTehran', 'plannedSlotCET'): it.pop(k, None)
    for it in wait:
        slots = two if day < 14 else three
        it['plannedWeek'], it['plannedDayOffset'] = day // 7 + 1, day
        it['plannedSlotTehran'], it['plannedSlotCET'] = slots[slot]
        slot += 1
        if slot == len(slots): day, slot = day + 1, 0
    items = fixed + wait + rest

    payload = {
        'version': 1,
        'channel': {'title': 'دانش‌سرا | علمِ ساده و همدلانه', 'handle': '@daneshsara_ir', 'id': 'UCdfaqofS4wpS-4w-7o5bfFw'},
        'playlists': {k: {'id': PLAYLIST_IDS[k], 'title': PLAYLISTS[k]} for k in PLAYLISTS},
        'strategy': {
            'week1Cadence': '2 Shorts/day (12:30 & 21:30 Tehran / 10:00 & 19:00 Europe/Amsterdam) — prevents seed-audience cannibalization on a fresh 0-sub channel',
            'week2Cadence': '2 Shorts/day: one social + one personal, swapping morning and night every other day (YOUTUBE_OS law 7)',
            'week3Cadence': 'A/B test 3 Shorts/day (11:00, 17:00, 21:30 Tehran) vs 2/day, only after the lens test has 6 videos per lens',
            'dailyReport': 'Every day at 21:00 Europe/Amsterdam (23:30 Tehran) — channel + playlist-level analytics and comment digest',
            'weeklyCritique': 'Every Sunday 20:00 CET (22:30 Tehran) — full analytics + playlist breakdown + content critique + meta-thinking critique'
        },
        'counts': {
            'total': len(items),
            'readyMp4': sum(1 for x in items if x['readyMp4']),
            'cinemaPendingExport': sum(1 for x in items if not x['readyMp4']),
            'published': sum(1 for x in items if x.get('status') == 'published'),
            'scheduled': sum(1 for x in items if x.get('status') == 'scheduled'),
            'queuedSocial': sum(1 for x in wait if x['lens'] == 'social'),
            'queuedPersonal': sum(1 for x in wait if x['lens'] == 'personal'),
        },
        'items': items,
    }
    json.dump(payload, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f"Master queue written: {payload['counts']['total']} total ({payload['counts']['readyMp4']} ready .mp4, {payload['counts']['cinemaPendingExport']} cinema) -> core/cinema/master-youtube-queue.json")

if __name__ == '__main__':
    main()
