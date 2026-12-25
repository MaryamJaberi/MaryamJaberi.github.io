/* دانش‌سرا — لایهٔ ضدِ قطعی اینترنت (Offline-First Service Worker)
   صفحه‌های حیاتی (کمک فوری، سواد دیجیتال، روزِ بعد، قانون اساسی، همیاری، صفحهٔ اول و فونت) را
   روی خودِ دستگاه ذخیره می‌کند تا در زمان اختلال یا قطعی اینترنت همچنان باز شوند. بدون ردیابی. */
const CACHE = "ds-offline-v10";
const PRECACHE = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./core/design/tokens.css",
  "./core/design/unified.css",
  "./core/design/fonts/Vazirmatn-wght.woff2",
  "./core/vendor/leaflet.css",
  "./core/vendor/leaflet.js",
  "./core/nav.js",
  "./core/plus.js",
  "./core/ux.js",
  "./core/story-kit.js",
  "./core/share-card.js",
  "./psy/topics/crisis.html",
  "./psy/collage-guilt.html",
  "./core/literacy.html",
  "./core/hamyari.html",
  "./core/cinema.html",
  "./core/cinema-player.js",
  "./core/cinema-episodes.json",
  "./core/city-watch.html",
  "./core/city-watch-data.json",
  "./core/sofreh.html",
  "./sakht/day.html",
  "./sakht/constitution.html",
  "./sakht/transitional-justice.html",
  "./iran/problems.html",
  "./iran/economy-banks.html",
  "./iran/energy-grid.html",
  "./simorgh/index.html"
];

self.addEventListener("install", ev => {
  ev.waitUntil(
    caches.open(CACHE)
      .then(c => Promise.allSettled(PRECACHE.map(u => c.add(new Request(u, { cache: "reload" })))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", ev => {
  ev.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", ev => {
  const req = ev.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  /* Network-First with graceful offline cache fallback (fresh when online, works when cut off!) */
  ev.respondWith(
    fetch(req)
      .then(res => {
        if (res && res.status === 200 && res.type === "basic") {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(req).then(hit => hit || (req.mode === "navigate" ? caches.match("./index.html") : Response.error())))
  );
});
