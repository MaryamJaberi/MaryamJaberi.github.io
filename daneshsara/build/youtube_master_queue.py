# -*- coding: utf-8 -*-
"""Build unified Master YouTube Publishing Queue combining:
  - All 19 rendered Persian .mp4 films from daneshsara/film/ (Claude's interactive films)
  - All 7 Daneshsara Cinema episodes from core/cinema/youtube-queue.json
Applies Daneshsara's Zero-Yellow Constitution (clean scientific tags, exact Daneshsara links,
clinical/crisis boundary notes, and Week 1–2 scientific A/B cadence: 2 Shorts/day in Week 1,
testing 2 vs 3 Shorts/day in Week 2).
Run: python daneshsara/build/youtube_master_queue.py"""
import json, os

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
    'less': 'brain', 'middle': 'brain', 'fresh': 'brain', 'room': 'brain',
    'crowd': 'society', 'neighbours': 'society', 'cave': 'society', 'trade-dopamine': 'society',
    'social-trust-iran': 'society',
}

def clean_tags(tags, extra=()):
    out = []
    for t in list(tags) + list(extra):
        t = str(t).strip()
        if t and t not in BANNED_TAGS and t not in out:
            out.append(t)
    return out[:10]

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

    # Preserve already-published status if master queue exists
    out_path = os.path.join(R, 'core', 'cinema', 'master-youtube-queue.json')
    prev_map = {}
    if os.path.exists(out_path):
        try:
            old = json.load(open(out_path, encoding='utf-8'))
            for it in old.get('items', []):
                prev_map[it['id']] = {
                    k: it[k] for k in ('status', 'youtubeVideoId', 'youtubeUrl', 'publishedAt', 'scheduledFor')
                    if k in it
                }
        except Exception:
            pass

    items = []
    # 1. All 19 ready HTTPS .mp4 films; the one-style-each craft films (Persian only) are appended after the cinema episodes
    PK = json.load(open(os.path.join(HERE, 'films', 'craft', 'packages.json'), encoding='utf-8'))
    craft = {k: {'T': v['T'], 'src': [v['src']], 'topic': 'psy', 'style': PK[v['style']]['bible']} for k, v in json.load(open(os.path.join(HERE, 'films', 'craft', 'films.json'), encoding='utf-8')).items() if k != '_'}
    meta19.update(craft); craft_items = []
    for slug in ORDER_19 + list(craft):
        y = yt19[slug]
        m = meta19[slug]
        title = y['fa'][0].strip()
        if '#Shorts' not in title and len(title) <= 91:
            title = f"{title} #Shorts"
        target_rel = home.get(slug, 'psy/')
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
        if slug in craft: rec['style'] = craft[slug]['style']
        (craft_items if slug in craft else items).append(rec)

    # 1b. Claude's new Persian-only Craft films (build/films/craft/films.json) — deduplicated against items above
    seen_slugs = {it['slug'] for it in items}
    craft_path = os.path.join(HERE, 'films', 'craft', 'films.json')
    if os.path.exists(craft_path):
        craft = {k: v for k, v in json.load(open(craft_path, encoding='utf-8')).items() if k != '_'}
        for slug, cf in craft.items():
            mp4_path = os.path.join(R, 'film', f'{slug}-fa.mp4')
            if slug in seen_slugs or not os.path.exists(mp4_path) or slug not in yt19:
                continue
            seen_slugs.add(slug)
            y = yt19[slug]
            title = y['fa'][0].strip()
            if '#Shorts' not in title and len(title) <= 91:
                title = f"{title} #Shorts"
            target_rel = home.get(slug, 'psy/')
            target_url = BASE + target_rel
            src_fa = (cf.get('src') or '').strip()
            desc_lines = [
                y['fa'][1].strip(),
                '',
                *([f"📚 منبع علمی: {src_fa}", ''] if src_fa else []),
                f"🔗 درس‌نامه و ابزار رایگانِ همین موضوع در دانش‌سرا:\n{target_url}",
                "\n— رایگان، بی‌نام، بدون تبلیغ و بر پایهٔ شواهد علمی (آموزشی، نه تشخیص بالینی).",
                "#دانشسرا #روانشناسی_علمی #علم_به_زبان_ساده #ایران #Shorts",
            ]
            item_id = f"craft-{slug}"
            pk = SLUG_PLAYLIST.get(slug, 'resilience')
            rec = {
                'id': item_id,
                'source': 'craft-mp4',
                'slug': slug,
                'readyMp4': True,
                'durationSec': round(cf.get('T', 40)),
                'topic': cf.get('topic', 'psy'),
                'playlistKey': pk,
                'playlistId': PLAYLIST_IDS[pk],
                'playlistTitle': PLAYLISTS[pk],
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
            items.append(rec)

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
        prev = prev_map.get(item_id, {})
        if prev.get('status') == 'needs_mp4_export' and has_mp4:
            prev = {k: v for k, v in prev.items() if k != 'status'}
        rec.update(prev)
        items.append(rec)

    items += craft_items

    # Assign Week 1 (2/day: 12:30 & 21:30 Tehran = 10:00 & 19:00 Europe/Amsterdam) & Week 2 (A/B 2 vs 3/day)
    w1_slots_ir = ['12:30', '21:30']
    w1_slots_cet = ['10:00', '19:00']
    w2_slots_ir = ['11:00', '17:00', '21:30']
    w2_slots_cet = ['08:30', '14:30', '19:00']

    for i, it in enumerate(items):
        if i < 14:
            it['plannedWeek'] = 1
            it['plannedDayOffset'] = i // 2
            it['plannedSlotTehran'] = w1_slots_ir[i % 2]
            it['plannedSlotCET'] = w1_slots_cet[i % 2]
        else:
            j = i - 14
            it['plannedWeek'] = 2
            it['plannedDayOffset'] = 7 + (j // 3)
            it['plannedSlotTehran'] = w2_slots_ir[j % 3]
            it['plannedSlotCET'] = w2_slots_cet[j % 3]

    payload = {
        'version': 1,
        'channel': {'title': 'دانش‌سرا | علمِ ساده و همدلانه', 'handle': '@daneshsara_ir', 'id': 'UCdfaqofS4wpS-4w-7o5bfFw'},
        'playlists': {k: {'id': PLAYLIST_IDS[k], 'title': PLAYLISTS[k]} for k in PLAYLISTS},
        'strategy': {
            'week1Cadence': '2 Shorts/day (12:30 & 21:30 Tehran / 10:00 & 19:00 Europe/Amsterdam) — prevents seed-audience cannibalization on a fresh 0-sub channel',
            'week2Cadence': 'A/B test 3 Shorts/day (11:00, 17:00, 21:30 Tehran) vs Week 1 retention-weighted reach',
            'dailyReport': 'Every day at 21:00 Europe/Amsterdam (23:30 Tehran) — channel + playlist-level analytics and comment digest',
            'weeklyCritique': 'Every Sunday 20:00 CET (22:30 Tehran) — full analytics + playlist breakdown + content critique + meta-thinking critique'
        },
        'counts': {
            'total': len(items),
            'readyMp4': sum(1 for x in items if x['readyMp4']),
            'cinemaPendingExport': sum(1 for x in items if not x['readyMp4']),
            'published': sum(1 for x in items if x.get('status') == 'published'),
        },
        'items': items,
    }
    json.dump(payload, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f"Master queue written: {payload['counts']['total']} total ({payload['counts']['readyMp4']} ready .mp4, {payload['counts']['cinemaPendingExport']} cinema) -> core/cinema/master-youtube-queue.json")

if __name__ == '__main__':
    main()
