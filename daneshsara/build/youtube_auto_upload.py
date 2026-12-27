# -*- coding: utf-8 -*-
"""100% pure-Python (stdlib only) YouTube Data API v3 auto-uploader for Daneshsara Shorts.
Reads private OAuth credentials strictly from ~/.gemini/config/secrets/youtube/ (NEVER inside git).

Commands:
  python daneshsara/build/youtube_auto_upload.py --auth          # One-time browser OAuth sign-in
  python daneshsara/build/youtube_auto_upload.py --dry-run       # Verify token & preview next queued video
  python daneshsara/build/youtube_auto_upload.py --next          # Upload next queued Persian Short + add to playlist
  python daneshsara/build/youtube_auto_upload.py --slug gaslight # Upload a specific queued slug
  python daneshsara/build/youtube_auto_upload.py --sync-description crowd           # Show old/new description of a live video
  python daneshsara/build/youtube_auto_upload.py --sync-description crowd --apply   # Write it to YouTube
"""
import argparse, datetime, http.server, json, os, socketserver, sys, urllib.error, urllib.parse, urllib.request, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_DS = os.path.abspath(os.path.join(HERE, ".."))
QUEUE_PATH = os.path.join(REPO_DS, "core", "cinema", "master-youtube-queue.json")
FILM_DIR = os.path.join(REPO_DS, "film")

SECRETS_DIR = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity", "scratch", "youtube-secrets")
CLIENT_SECRET_PATH = os.path.join(SECRETS_DIR, "client_secret.json")
TOKEN_PATH = os.path.join(SECRETS_DIR, "token.json")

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

def pick_next(queue_data, want_slug=None):
    for it in queue_data.get("items", []):
        if want_slug:
            if it.get("slug") == want_slug:
                return it
        elif it.get("status") == "queued" and it.get("readyMp4"):
            mp4 = os.path.join(FILM_DIR, f"{it['slug']}-fa.mp4")
            if os.path.exists(mp4):
                return it
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--auth", action="store_true", help="Run one-time OAuth browser login")
    ap.add_argument("--dry-run", action="store_true", help="Verify channel auth and print next queued video")
    ap.add_argument("--next", action="store_true", help="Upload next queued video and add to playlist")
    ap.add_argument("--slug", default="", help="Upload a specific slug from master-youtube-queue.json")
    ap.add_argument("--privacy", default="public", choices=["public", "unlisted", "private"])
    ap.add_argument("--publish-at", default="", help="Optional ISO-8601 UTC schedule time (e.g. 2026-12-27T18:00:00Z)")
    ap.add_argument("--sync-description", default="", metavar="SLUG", help="Show (or with --apply, write) the queue description for a live video")
    ap.add_argument("--apply", action="store_true", help="With --sync-description: write the change to YouTube")
    args = ap.parse_args()

    if args.auth:
        run_oauth_login()
        return

    q = json.load(open(QUEUE_PATH, encoding="utf-8"))
    if args.sync_description:
        item = pick_next(q, args.sync_description)
        if not item:
            raise SystemExit(f"No such slug in the queue: {args.sync_description}")
        sync_description(get_access_token(), item, args.apply)
        return
    item = pick_next(q, args.slug or None)
    if not item:
        print("NO_QUEUED_VIDEO: All ready Persian MP4s in master-youtube-queue.json are already published or scheduled.")
        return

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
    item["youtubeUrl"] = short_url
    q["counts"]["published"] = sum(1 for x in q["items"] if x.get("status") == "published")
    q["counts"]["scheduled"] = sum(1 for x in q["items"] if x.get("status") == "scheduled")
    json.dump(q, open(QUEUE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"QUEUE_UPDATED: published={q['counts']['published']}, remaining_queued={sum(1 for x in q['items'] if x.get('status')=='queued')}")

if __name__ == "__main__":
    main()
