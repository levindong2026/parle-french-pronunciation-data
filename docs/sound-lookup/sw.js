// Increment the version when the precached lookup files change.
const cachePrefix = 'parle-french-sound-lookup-';
const cacheName = cachePrefix + 'v2';
const scope = self.registration.scope;
const appFiles = new Set([
  './',
  './index.html',
  './lookup.css',
  './lookup.mjs',
  './sounds.mjs',
  './offline.mjs',
  './manifest.webmanifest',
  './icon-192.png',
  './icon-512.png',
  '../style.css',
  '../inventory.mjs',
].map((path) => new URL(path, scope).href));

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(cacheName);
    await cache.addAll([...appFiles].map((url) => new Request(url, { cache: 'reload' })));
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const versions = await caches.keys();
    await Promise.all(versions
      .filter((name) => name.startsWith(cachePrefix) && name !== cacheName)
      .map((name) => caches.delete(name)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET' || !appFiles.has(event.request.url)) return;

  event.respondWith((async () => {
    const cache = await caches.open(cacheName);
    return await cache.match(event.request) ?? fetch(event.request);
  })());
});
