// Dour offline support. offlinePlugin.ts fills in the version and the file list at build time.
const PREFIX = 'dour-turn-';
const CACHE = PREFIX + '29a777f72830';
const FILES = [
  "./assets/firebase-CG7Yl5RX.js",
  "./assets/icons-v3lKckQs.js",
  "./assets/index-B9UlgCqp.css",
  "./assets/index-PLq7Clla.js",
  "./assets/press-start-2p-cyrillic-400-normal-DBn7fddJ.woff2",
  "./assets/press-start-2p-cyrillic-ext-400-normal-CIYZrvmP.woff2",
  "./assets/press-start-2p-greek-400-normal-DQfalijU.woff2",
  "./assets/press-start-2p-latin-400-normal-_wFEWmAB.woff2",
  "./assets/press-start-2p-latin-ext-400-normal-DpfYvR5A.woff2",
  "./assets/space-grotesk-latin-500-normal-lFbtlQH6.woff2",
  "./assets/space-grotesk-latin-700-normal-RjhwGPKo.woff2",
  "./assets/space-grotesk-latin-ext-500-normal-DUe3BAxM.woff2",
  "./assets/space-grotesk-latin-ext-700-normal-BQnZhY3m.woff2",
  "./assets/space-grotesk-vietnamese-500-normal-BmEvtly_.woff2",
  "./assets/space-grotesk-vietnamese-700-normal-DMty7AZE.woff2",
  "./assets/vazirmatn-arabic-400-normal-DMZFCm7K.woff2",
  "./assets/vazirmatn-arabic-600-normal-CPKvAnd1.woff2",
  "./assets/vazirmatn-arabic-700-normal-Dge_DOjm.woff2",
  "./assets/vazirmatn-arabic-800-normal-Bwnt96zj.woff2",
  "./assets/vazirmatn-arabic-900-normal-BVDx3pOU.woff2",
  "./assets/vazirmatn-latin-400-normal-BT_DHTc7.woff2",
  "./assets/vazirmatn-latin-600-normal-D-zF-Oec.woff2",
  "./assets/vazirmatn-latin-700-normal-9BlbvDRV.woff2",
  "./assets/vazirmatn-latin-800-normal-e0EQwLmk.woff2",
  "./assets/vazirmatn-latin-900-normal-DUUbkNfs.woff2",
  "./assets/vazirmatn-latin-ext-400-normal-BdGhO0lm.woff2",
  "./assets/vazirmatn-latin-ext-600-normal-CyxCUfFz.woff2",
  "./assets/vazirmatn-latin-ext-700-normal-BfoXmNMx.woff2",
  "./assets/vazirmatn-latin-ext-800-normal-BzH3Tiwu.woff2",
  "./assets/vazirmatn-latin-ext-900-normal-DFoB6cWj.woff2",
  "./icon-192.png",
  "./icon-512.png",
  "./index.html",
  "./manifest.json",
  "./privacy-policy.html"
];
const NETWORK_TIMEOUT_MS = 3000;

const fillCache = async () => {
  const cache = await caches.open(CACHE);
  const missing = [];
  for (const file of FILES) {
    if (!(await cache.match(file))) missing.push(new Request(file, { cache: 'reload' }));
  }
  if (missing.length > 0) await cache.addAll(missing);
};

self.addEventListener('install', event => {
  event.waitUntil(fillCache().then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  // The other games on this site keep their own caches: remove only old ones of this game
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith(PREFIX) && k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

const cachedPage = async request => {
  const cache = await caches.open(CACHE);
  return (await cache.match(request, { ignoreSearch: true })) || cache.match('./index.html');
};

// Pages come from the network first, so an update shows on the next visit
const pageResponse = async request => {
  let timer;
  const timeout = new Promise((_, reject) => { timer = setTimeout(() => reject(new Error('timeout')), NETWORK_TIMEOUT_MS); });
  const network = fetch(request);
  try {
    const response = await Promise.race([network, timeout]);
    if (response.status >= 500) throw new Error('server error');
    return response;
  } catch {
    return (await cachedPage(request)) || network;
  } finally {
    clearTimeout(timer);
  }
};

self.addEventListener('fetch', event => {
  const { request } = event;
  if (request.method !== 'GET' || !request.url.startsWith(self.registration.scope)) return;

  if (request.mode === 'navigate') {
    event.respondWith(pageResponse(request));
    // Another game on this site may have cleared the storage: fill it again
    event.waitUntil(fillCache().catch(() => {}));
    return;
  }

  event.respondWith(
    caches.open(CACHE).then(cache => cache.match(request, { ignoreSearch: true })).then(hit => hit || fetch(request))
  );
});
