/* Setzt für die Spielseite zwei Kopfzeilen, die mehrere Rechenkerne freigeben. Gebraucht wird das nur dort, wo der Webserver sie nicht selbst schickt,
   zum Beispiel bei GitHub Pages. Gilt allein für diesen Ordner; der Rest von Blattwerk merkt davon nichts. Abgelegt wird hier nichts. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const q = e.request; if (q.method !== 'GET' || new URL(q.url).origin !== location.origin) return;
  e.respondWith(fetch(q).then(a => { if (!a.status || a.type === 'opaqueredirect') return a; const k = new Headers(a.headers); k.set('Cross-Origin-Opener-Policy', 'same-origin'); k.set('Cross-Origin-Embedder-Policy', 'require-corp'); k.set('Cross-Origin-Resource-Policy', 'same-origin'); return new Response(a.body, { status: a.status, statusText: a.statusText, headers: k }); }));
});
