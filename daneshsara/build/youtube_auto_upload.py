# -*- coding: utf-8 -*-
"""100% pure-Python (stdlib only) YouTube Data API v3 auto-uploader for Daneshsara Shorts.
Reads private OAuth credentials strictly from ~/.gemini/config/secrets/youtube/ (NEVER inside git).

Commands:
  python daneshsara/build/youtube_auto_upload.py --auth                            # One-time browser OAuth sign-in
  python daneshsara/build/youtube_auto_upload.py --dry-run                         # Verify token & preview next queued video
  python daneshsara/build/youtube_auto_upload.py --next                            # Upload next queued Persian Short + add to playlist
  python daneshsara/build/youtube_auto_upload.py --slug gaslight                   # Upload a specific queued slug
  python daneshsara/build/youtube_auto_upload.py --fill-buffer 7 --dry-run         # Preview 7-day rolling YouTube schedule
  python daneshsara/build/youtube_auto_upload.py --fill-buffer 7                   # Upload & schedule up to --max-uploads (default 5) into empty slots
  python daneshsara/build/youtube_auto_upload.py --sync-description crowd          # Show old/new description of a live video
  python daneshsara/build/youtube_auto_upload.py --sync-description crowd --apply  # Write it to YouTube
  python daneshsara/build/youtube_auto_upload.py --replace                         # List live videos whose text sits under YouTube's buttons
  python daneshsara/build/youtube_auto_upload.py --replace --apply                 # Upload the corrected file, check it, then delete the old video
"""
import argparse, datetime, http.server, json, os, socketserver, sys, time, urllib.error, urllib.parse, urllib.request, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_DS = os.path.abspath(os.path.join(HERE, ".."))
QUEUE_PATH = os.path.join(REPO_DS, "core", "cinema", "master-youtube-queue.json")
FILM_DIR = os.path.join(REPO_DS, "film")

SECRETS_DIR = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity", "scratch", "youtube-secrets")
CLIENT_SECRET_PATH = os.path.join(SECRETS_DIR, "client_secret.json")
TOKEN_PATH = os.path.join(SECRETS_DIR, "token.json")

LAYOUT = 2                         # 2 = text inside the Shorts safe zone (29 Dec 2026). Uploads without it still have the old layout.
SUCCESSOR = {"cave": "shadows"}    # an old video that is replaced by another film of the same concept

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]

def load_client_config():
    if not os.path.exists(CLIENT_SECRET_PATH):
        raise SystemExit(
            f"Missing OAuth client file: {CLIENT_SECRET_PATH}\n"
            "Download your Desktop OAuth client JSON from Google Cloud Console and save it there."
        )
    raw = json.load(open(CLIENT_SECRET_PATH, encoding="utf-8"))
    cfg = raw.get("installed") or raw.get("web")
    if not cfg:
        raise SystemExit("Invalid client_secret.json format (expected 'installed' or 'web' key).")
    return cfg

def http_json(url, data=None, headers=None, method=None):
    hdrs = dict(headers or {})
    body = None
    if data is not None:
        if isinstance(data, bytes):
            body = data
        elif isinstance(data, dict) and hdrs.get("Content-Type") == "application/x-www-form-urlencoded":
            body = urllib.parse.urlencode(data).encode("utf-8")
        else:
            body = json.dumps(data, ensure_ascii=False).encode("utf-8")
            hdrs.setdefault("Content-Type", "application/json; charset=utf-8")
    req = urllib.request.Request(url, data=body, headers=hdrs, method=method or ("POST" if body is not None else "GET"))
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            txt = resp.read().decode("utf-8", "replace")
            return resp.status, resp.headers, (json.loads(txt) if txt.strip() else {})
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", "replace")
        raise RuntimeError(f"HTTP {e.code} on {url}: {err_body}") from e

def run_oauth_login():
    os.makedirs(SECRETS_DIR, exist_ok=True)
    cfg = load_client_config()
    code_holder = {"code": None, "error": None}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if "code" in qs:
                code_holder["code"] = qs["code"][0]
                msg = "<html dir='rtl'><body style='font-family:Tahoma,sans-serif;padding:40px;text-align:center'><h2>اتصال کانال یوتیوب دانش‌سرا انجام شد!</h2><p>می‌توانید این تب را ببندید.</p></body></html>"
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(msg.encode("utf-8"))
            else:
                code_holder["error"] = qs.get("error", ["unknown"])[0]
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b"Authorization failed.")
        def log_message(self, *args):
            pass

    with socketserver.TCPServer(("127.0.0.1", 0), Handler) as httpd:
        port = httpd.server_address[1]
        redirect_uri = f"http://127.0.0.1:{port}"
        auth_params = {
            "client_id": cfg["client_id"],
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(SCOPES),
            "access_type": "offline",
            "prompt": "consent",
        }
        auth_url = cfg["auth_uri"] + "?" + urllib.parse.urlencode(auth_params)
        print("Opening Google OAuth authorization in browser...")
        print("AUTH_URL:", auth_url)
        webbrowser.open(auth_url)
        httpd.timeout = 300
        while code_holder["code"] is None and code_holder["error"] is None:
            httpd.handle_request()

    if code_holder["error"] or not code_holder["code"]:
        raise SystemExit(f"OAuth failed: {code_holder['error']}")

    _, _, tok = http_json(
        cfg["token_uri"],
        data={
            "code": code_holder["code"],
            "client_id": cfg["client_id"],
            "client_secret": cfg["client_secret"],
            "redirect_uri": redirect_uri,
            "grant_type": "authorization_code",
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    tok["obtained_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    json.dump(tok, open(TOKEN_PATH, "w", encoding="utf-8"), indent=2)
    print(f"Saved OAuth token to {TOKEN_PATH}")
    ch = verify_channel(tok["access_token"])
    print("Connected YouTube Channel:", ch)

def get_access_token():
    cfg = load_client_config()
    if not os.path.exists(TOKEN_PATH):
        raise SystemExit(f"Not authenticated yet. Run with --auth first ({TOKEN_PATH} missing).")
    tok = json.load(open(TOKEN_PATH, encoding="utf-8"))
    refresh_token = tok.get("refresh_token")
    if not refresh_token:
        raise SystemExit("No refresh_token stored. Re-run with --auth.")
    _, _, fresh = http_json(
        cfg["token_uri"],
        data={
            "client_id": cfg["client_id"],
            "client_secret": cfg["client_secret"],
            "refresh_token": refresh_token,
            "grant_type": "refresh_token",
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    tok["access_token"] = fresh["access_token"]
    tok["refreshed_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    json.dump(tok, open(TOKEN_PATH, "w", encoding="utf-8"), indent=2)
    return tok["access_token"]

def verify_channel(access_token):
    _, _, data = http_json(
        "https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    items = data.get("items") or []
    if not items:
        return "No channel found on this Google account"
    c = items[0]
    sn = c.get("snippet", {})
    return f"{sn.get('title')} ({sn.get('customUrl')}) [id={c.get('id')}]"

def upload_mp4(access_token, mp4_path, item, privacy="public", publish_at=""):
    file_size = os.path.getsize(mp4_path)
    status_obj = {
        "privacyStatus": "private" if publish_at else privacy,
        "embeddable": True,
        "publicStatsViewable": True,
        "selfDeclaredMadeForKids": False,
    }
    if publish_at:
        status_obj["publishAt"] = publish_at
    meta = {
        "snippet": {
            "title": item["title"][:100],
            "description": item["description"][:4950],
            "tags": item.get("tags", [])[:15],
            "categoryId": str(item.get("categoryId", "27")),
            "defaultLanguage": item.get("language", "fa"),
            "defaultAudioLanguage": item.get("language", "fa"),
        },
        "status": status_obj,
    }
    init_url = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"
    _, hdrs, _ = http_json(
        init_url,
        data=meta,
        headers={
            "Authorization": f"Bearer {access_token}",
            "X-Upload-Content-Length": str(file_size),
            "X-Upload-Content-Type": "video/mp4",
        },
    )
    upload_url = hdrs.get("Location") or hdrs.get("location")
    if not upload_url:
        raise RuntimeError("No resumable upload Location header returned by YouTube.")

    video_bytes = open(mp4_path, "rb").read()
    req = urllib.request.Request(
        upload_url,
        data=video_bytes,
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "video/mp4",
            "Content-Length": str(file_size),
        },
        method="PUT",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            result = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Upload PUT HTTP {e.code}: {e.read().decode('utf-8', 'replace')}") from e
    return result

def add_to_playlist(access_token, playlist_id, video_id):
    if not playlist_id or not video_id:
        return None
    _, _, res = http_json(
        "https://www.googleapis.com/youtube/v3/playlistItems?part=snippet",
        data={
            "snippet": {
                "playlistId": playlist_id,
                "resourceId": {"kind": "youtube#video", "videoId": video_id},
            }
        },
        headers={"Authorization": f"Bearer {access_token}"},
    )
    return res

def sync_description(access_token, item, apply=False):
    """Replace only the description of an already uploaded video with the queue's text. Everything else in the
    snippet is sent back as YouTube returned it, because videos.update clears snippet fields that are left out."""
    vid = item.get("youtubeVideoId")
    if not vid:
        raise SystemExit(f"{item['slug']} has no youtubeVideoId yet.")
    auth = {"Authorization": f"Bearer {access_token}"}
    url = "https://www.googleapis.com/youtube/v3/videos?part=snippet"
    _, _, got = http_json(f"{url}&id={vid}", headers=auth)
    if not got.get("items"):
        raise SystemExit(f"Video {vid} not found on this channel.")
    old = got["items"][0]["snippet"]
    new = {k: old[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in old}
    new["description"] = item["description"][:4950]
    print("OLD DESCRIPTION:\n" + old.get("description", "") + "\n\nNEW DESCRIPTION:\n" + new["description"])
    if old.get("description", "").strip() == new["description"].strip():
        print("ALREADY_UP_TO_DATE")
    elif not apply:
        print("DRY_RUN_OK (add --apply to write it to YouTube).")
    else:
        http_json(url, data={"id": vid, "snippet": new}, headers=auth, method="PUT")
        print(f"DESCRIPTION_UPDATED: https://youtube.com/shorts/{vid}")

def pick_next(queue_data, want_slug=None, exclude_slugs=None, lens=None):
    """First ready video in queue order. With lens, prefer that lens. Videos waiting for Maryam's review are never picked."""
    exclude = set(exclude_slugs or ())
    ready = []
    for it in queue_data.get("items", []):
        if want_slug:
            if it.get("slug") == want_slug:
                return it
        elif it.get("status") == "queued" and it.get("readyMp4") and not it.get("awaitingReview") and it.get("slug") not in exclude:
            if os.path.exists(os.path.join(FILM_DIR, f"{it['slug']}-fa.mp4")):
                ready.append(it)
    return next((it for it in ready if it.get("lens") == lens), ready[0] if ready else None)

def wanted_lens(slot, taken):
    """YOUTUBE_OS law 7: one social and one personal video a day; the morning lens swaps every other day.
    taken: list of (UTC datetime, lens) already published, scheduled or planned."""
    t = datetime.datetime.fromisoformat(slot.replace("Z", "+00:00"))
    other = {"social": "personal", "personal": "social"}
    today = [l for d, l in taken if d.date() == t.date()]
    if today:
        return "personal" if today.count("social") >= today.count("personal") else "social"
    before = sorted((d, l) for d, l in taken if d.date() < t.date())
    if not before:
        return "social"
    last_day = [l for d, l in before if d.date() == before[-1][0].date()]
    return other.get(last_day[0])

def compute_open_slots(queue_data, buffer_days=7, slots_per_day=2):
    """Return missing future UTC ISO slots (YYYY-MM-DDTHH:MM:SSZ) across the next buffer_days."""
    # CET (UTC+1): 10:00 & 19:00 CET => 09:00Z & 18:00Z (12:30 & 21:30 Tehran)
    # 3/day Week 2: 08:30, 14:30, 19:00 CET => 07:30Z, 13:30Z, 18:00Z (11:00, 17:00, 21:30 Tehran)
    utc_hours = [(9, 0), (18, 0)] if slots_per_day == 2 else [(7, 30), (13, 30), (18, 0)]
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    # Collect already-occupied UTC date+hour slots (within 2h window)
    occupied = []
    taken = []
    for it in queue_data.get("items", []):
        ts_str = it.get("scheduledFor") or it.get("publishedAt")
        if it.get("status") not in ("published", "scheduled") or not ts_str:
            continue
        try:
            dt = datetime.datetime.fromisoformat(ts_str.replace("Z", "+00:00")).astimezone(datetime.timezone.utc)
            occupied.append(dt)
            taken.append((dt, it.get("lens")))
        except Exception:
            pass

    open_slots = []
    for day_offset in range(0, buffer_days + 1):
        day = (now_utc + datetime.timedelta(days=day_offset)).date()
        for hh, mm in utc_hours:
            slot_dt = datetime.datetime(day.year, day.month, day.day, hh, mm, 0, tzinfo=datetime.timezone.utc)
            if slot_dt <= now_utc + datetime.timedelta(minutes=20):
                continue
            if any(abs((slot_dt - occ).total_seconds()) < 7200 for occ in occupied):
                continue
            open_slots.append(slot_dt.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return open_slots, taken

def save_queue(q):
    q["counts"]["published"] = sum(1 for x in q["items"] if x.get("status") == "published")
    q["counts"]["scheduled"] = sum(1 for x in q["items"] if x.get("status") == "scheduled")
    json.dump(q, open(QUEUE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

def run_fill_buffer(q, buffer_days, slots_per_day, max_uploads, dry_run):
    open_slots, taken = compute_open_slots(q, buffer_days=buffer_days, slots_per_day=slots_per_day)
    if not open_slots:
        print(f"BUFFER_FULL: All slots for the next {buffer_days} days ({slots_per_day}/day) are already scheduled!")
        return

    token = get_access_token()
    ch = verify_channel(token)
    print(f"Channel verified: {ch}")
    print(f"Open slots in next {buffer_days} days ({slots_per_day}/day): {len(open_slots)} | quota cap this run: {max_uploads}")

    planned = []
    used_slugs = set()
    for slot in open_slots[:max_uploads]:
        it = pick_next(q, exclude_slugs=used_slugs, lens=wanted_lens(slot, taken))
        if not it:
            break
        used_slugs.add(it["slug"])
        taken.append((datetime.datetime.fromisoformat(slot.replace("Z", "+00:00")), it.get("lens")))
        planned.append((slot, it))

    for slot, it in planned:
        mp4_path = os.path.join(FILM_DIR, f"{it['slug']}-fa.mp4")
        mb = round(os.path.getsize(mp4_path) / 1024 / 1024, 2)
        print(f"  -> {slot} | [{it.get('lens'):8s}] {it['slug']} ({mb} MB) | {it['title'][:60]}")

    if dry_run:
        remaining = max(0, len(open_slots) - len(planned))
        print(f"DRY_RUN_OK: Would schedule {len(planned)} video(s) now ({remaining} slot(s) remaining for next daily quota reset at 09:00 CET).")
        return

    uploaded = 0
    for slot, it in planned:
        mp4_path = os.path.join(FILM_DIR, f"{it['slug']}-fa.mp4")
        try:
            res = upload_mp4(token, mp4_path, it, privacy="private", publish_at=slot)
        except RuntimeError as e:
            msg = str(e)
            if "quotaExceeded" in msg or "uploadLimitExceeded" in msg or "HTTP 429" in msg:
                print(f"QUOTA_OR_RATE_LIMIT_STOP after {uploaded} upload(s): {msg}")
                break
            raise
        vid = res.get("id")
        if not vid:
            raise RuntimeError(f"Upload response missing video id: {res}")
        short_url = f"https://youtube.com/shorts/{vid}"
        print(f"SCHEDULED_OK: {it['slug']} -> {short_url} for {slot}")

        if it.get("playlistId"):
            try:
                add_to_playlist(token, it["playlistId"], vid)
                print(f"  PLAYLIST_ADDED: {it.get('playlistTitle')} ({it['playlistId']})")
            except Exception as ex:
                print(f"  WARN_PLAYLIST: {ex}")

        it["status"] = "scheduled"
        it["scheduledFor"] = slot
        it["youtubeVideoId"] = vid
        it["layout"] = LAYOUT
        it["youtubeUrl"] = short_url
        save_queue(q)
        uploaded += 1

    rem_slots = max(0, len(open_slots) - uploaded)
    print(f"BUFFER_DONE: uploaded_this_run={uploaded}, total_scheduled={q['counts']['scheduled']}, remaining_open_slots_in_{buffer_days}d={rem_slots}")

def video_state(token, vid):
    """The live video as YouTube reports it, or None if it does not exist on this channel."""
    _, _, got = http_json("https://www.googleapis.com/youtube/v3/videos?part=status,statistics,processingDetails&id=" + vid,
                          headers={"Authorization": f"Bearer {token}"})
    return (got.get("items") or [None])[0]

def run_replace(q, max_uploads, apply, want=""):
    """Swap every video uploaded with the old text layout for the corrected file: same title, text, playlist and time.
    The old video is deleted only after YouTube reports the new one as processed. Each step is saved in the queue
    at once, so a stopped run continues where it was and never uploads the same film twice."""
    by_slug = {i["slug"]: i for i in q["items"]}
    now = datetime.datetime.now(datetime.timezone.utc)
    when = lambda i: datetime.datetime.fromisoformat((i.get("scheduledFor") or i.get("publishedAt")).replace("Z", "+00:00"))
    todo = [i for i in q["items"] if i.get("youtubeVideoId") and i.get("status") in ("published", "scheduled")
            and i.get("layout") != LAYOUT and (not want or i["slug"] == want)]
    # videos that are not public yet come first, soonest first; then the newest public ones
    todo.sort(key=lambda i: (0, when(i).timestamp()) if when(i) > now else (1, -when(i).timestamp()))
    if not todo:
        print("REPLACE_DONE: no video with the old layout is left.")
        return
    if not apply:
        for i in todo:
            print(f"  {i['slug']:24s} old={i['youtubeVideoId']} -> film/{SUCCESSOR.get(i['slug'], i['slug'])}-fa.mp4  {'scheduled ' + when(i).isoformat() if when(i) > now else 'public'}"
                  + (f"  (new one already uploaded: {i['replacementId']})" if i.get("replacementId") else ""))
        print(f"DRY_RUN_OK: {len(todo)} video(s) to replace. Add --apply to do it, at most {max_uploads} upload(s) per run.")
        return
    token, uploads, done = get_access_token(), 0, 0
    print("Channel verified:", verify_channel(token))
    for i in todo:
        new = by_slug[SUCCESSOR.get(i["slug"], i["slug"])]
        old_id, old = i["youtubeVideoId"], video_state(token, i["youtubeVideoId"])
        try:
            if not i.get("replacementId"):
                if uploads >= max_uploads:
                    continue
                if new is not i and new.get("youtubeVideoId"):
                    i["replacementId"] = new["youtubeVideoId"]          # the successor is already on the channel
                else:
                    st = (old or {}).get("status", {})
                    at = st.get("publishAt") or ""
                    if at and datetime.datetime.fromisoformat(at.replace("Z", "+00:00")) < now + datetime.timedelta(minutes=30):
                        print(f"SKIP {i['slug']}: goes public within 30 minutes; run again after that.")
                        continue
                    if old and st.get("privacyStatus") != "public" and not at:
                        print(f"SKIP {i['slug']}: {old_id} was made {st.get('privacyStatus')} by hand; not touching it.")
                        continue
                    res = upload_mp4(token, os.path.join(FILM_DIR, f"{new['slug']}-fa.mp4"), new, privacy="public", publish_at=at)
                    if not res.get("id"):
                        raise RuntimeError(f"Upload response missing video id: {res}")
                    uploads += 1
                    i["replacementId"], i["replacementAt"] = res["id"], at
                save_queue(q)
                print(f"UPLOADED {new['slug']}: https://youtube.com/shorts/{i['replacementId']} ({'scheduled ' + i['replacementAt'] if i.get('replacementAt') else 'public'})")
                if new.get("playlistId") and new.get("youtubeVideoId") != i["replacementId"]:
                    try:
                        add_to_playlist(token, new["playlistId"], i["replacementId"])
                    except Exception as ex:
                        print(f"  WARN_PLAYLIST: {ex}")
            for _ in range(20):                                          # up to 5 minutes
                fresh = video_state(token, i["replacementId"])
                up = ((fresh or {}).get("status") or {}).get("uploadStatus")
                if up in ("processed", "failed", "rejected", "deleted"):
                    break
                time.sleep(15)
            if up != "processed":
                print(f"KEPT_OLD {i['slug']}: new video is '{up}', so {old_id} was NOT deleted. Run the same command again later.")
                continue
            fst = fresh["status"]
            if not i.get("replacementAt") and fst.get("privacyStatus") != "public" and not fst.get("publishAt"):
                print(f"KEPT_OLD {i['slug']}: YouTube kept the new video {fst.get('privacyStatus')}, so {old_id} was NOT deleted.")
                continue
            if old:
                http_json(f"https://www.googleapis.com/youtube/v3/videos?id={old_id}", headers={"Authorization": f"Bearer {token}"}, method="DELETE")
        except RuntimeError as e:
            if any(k in str(e) for k in ("quotaExceeded", "uploadLimitExceeded", "HTTP 429")):
                print(f"QUOTA_STOP: run the same command again tomorrow. {e}")
                break
            raise
        views = ((old or {}).get("statistics") or {}).get("viewCount", "0")
        nid = i.pop("replacementId"); i.pop("replacementAt", None)
        new.setdefault("replacedVideoIds", []).append(old_id)
        if new is not i:
            i["status"], i["layout"] = "replaced", LAYOUT
        if new.get("youtubeVideoId") != nid:
            new["youtubeVideoId"], new["youtubeUrl"], new["layout"] = nid, f"https://youtube.com/shorts/{nid}", LAYOUT
            if new is not i:
                new["status"], new["publishedAt"] = "published", now.isoformat()
        save_queue(q)
        done += 1
        print(f"REPLACED {i['slug']}: deleted {old_id} ({views} views), now https://youtube.com/shorts/{nid}")
    left = sum(1 for i in q["items"] if i.get("youtubeVideoId") and i.get("status") in ("published", "scheduled") and i.get("layout") != LAYOUT)
    print(f"REPLACE_RUN: replaced={done}, uploads={uploads}, still_old={left}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auth", action="store_true", help="Run one-time OAuth browser login")
    ap.add_argument("--dry-run", action="store_true", help="Verify channel auth and preview planned uploads")
    ap.add_argument("--next", action="store_true", help="Upload next queued video and add to playlist")
    ap.add_argument("--slug", default="", help="Upload a specific slug from master-youtube-queue.json")
    ap.add_argument("--privacy", default="public", choices=["public", "unlisted", "private"])
    ap.add_argument("--publish-at", default="", help="Optional ISO-8601 UTC schedule time (e.g. 2026-12-27T18:00:00Z)")
    ap.add_argument("--fill-buffer", type=int, default=0, help="Fill open scheduled slots for the next N days (e.g. 7)")
    ap.add_argument("--slots-per-day", type=int, default=2, choices=[2, 3], help="Daily Shorts cadence (2 for Weeks 1-2, 3 from Week 3)")
    ap.add_argument("--max-uploads", type=int, default=5, help="Max uploads per run (default 5)")
    ap.add_argument("--sync-description", default="", metavar="SLUG", help="Show (or with --apply, write) the queue description for a live video")
    ap.add_argument("--apply", action="store_true", help="With --sync-description or --replace: write the change to YouTube")
    ap.add_argument("--replace", action="store_true", help="List (or with --apply, swap) live videos that still have the old text layout; --slug limits it to one")
    args = ap.parse_args()

    if args.auth:
        run_oauth_login()
        return

    q = json.load(open(QUEUE_PATH, encoding="utf-8"))
    if args.replace:
        run_replace(q, args.max_uploads, args.apply, args.slug)
        return
    if args.sync_description:
        item = pick_next(q, args.sync_description)
        if not item:
            raise SystemExit(f"No such slug in the queue: {args.sync_description}")
        sync_description(get_access_token(), item, args.apply)
        return
    if args.fill_buffer > 0:
        run_fill_buffer(q, args.fill_buffer, args.slots_per_day, args.max_uploads, args.dry_run)
        return
    item = pick_next(q, args.slug or None)
    if not item:
        print("NO_QUEUED_VIDEO: All ready Persian MP4s in master-youtube-queue.json are already published or scheduled.")
        return

    if item.get("awaitingReview"):
        raise SystemExit(f"WAITING_FOR_MARYAM: {item['slug']} is listed in awaitingReview (core/cinema/lenses.json). Remove it there only after Maryam has watched it and said yes, then run youtube_master_queue.py.")

    mp4_path = os.path.join(FILM_DIR, f"{item['slug']}-fa.mp4")
    if not os.path.exists(mp4_path):
        raise SystemExit(f"Missing MP4 file: {mp4_path}")

    token = get_access_token()
    ch = verify_channel(token)
    print(f"Channel verified: {ch}")
    print(f"Selected: {item['id']} ({item['slug']}-fa.mp4, {round(os.path.getsize(mp4_path)/1024/1024, 2)} MB)")
    print(f"Title: {item['title']}")
    print(f"Playlist: {item.get('playlistTitle')} ({item.get('playlistId')})")

    if args.dry_run or (not args.next and not args.slug):
        print("DRY_RUN_OK (pass --next to upload live).")
        return

    res = upload_mp4(token, mp4_path, item, privacy=args.privacy, publish_at=args.publish_at)
    vid = res.get("id")
    if not vid:
        raise RuntimeError(f"Upload response missing video id: {res}")
    short_url = f"https://youtube.com/shorts/{vid}"
    actual_priv = (res.get("status") or {}).get("privacyStatus", args.privacy)
    print(f"UPLOADED_OK: {short_url} (privacy={actual_priv}, publishAt={args.publish_at or 'NOW'})")

    if item.get("playlistId"):
        try:
            add_to_playlist(token, item["playlistId"], vid)
            print(f"PLAYLIST_ADDED: {item.get('playlistTitle')} ({item['playlistId']})")
        except Exception as ex:
            print(f"WARN_PLAYLIST: {ex}")

    if args.publish_at:
        item["status"] = "scheduled"
        item["scheduledFor"] = args.publish_at
    else:
        item["status"] = "published"
        item["publishedAt"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    item["youtubeVideoId"] = vid
    item["layout"] = LAYOUT
    item["youtubeUrl"] = short_url
    save_queue(q)
    print(f"QUEUE_UPDATED: published={q['counts']['published']}, scheduled={q['counts']['scheduled']}, remaining_queued={sum(1 for x in q['items'] if x.get('status')=='queued')}")

if __name__ == "__main__":
    main()
