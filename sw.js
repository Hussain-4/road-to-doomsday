const C = 'doom-v6';
self.addEventListener('install', e => {
  e.waitUntil(caches.open(C).then(c => c.addAll(['./','./index.html','./manifest.json','./icon.svg'])).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('doom-') && k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request).then(async response => {
      if (response.ok) { const c = await caches.open(C); await c.put('./index.html', response.clone()); }
      return response;
    }).catch(() => caches.match('./index.html')));
  }
});
