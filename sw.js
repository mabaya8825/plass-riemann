const CACHE='plass-riemann-v3';
const FILES=['./','index.html','style.css?v=3','app.js?v=3','engine.js','catalog.json','manifest.webmanifest','icon-192.png','icon-512.png','app-qr.png','manager-qr.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(new URL(f,self.location.href),{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('plass-riemann-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
e.respondWith(caches.open(CACHE).then(async c=>{if(e.request.mode==='navigate'){try{const r=await fetch(e.request,{cache:'no-cache'});if(r.ok){await c.put(e.request,r.clone());return r}return r}catch(err){const hit=await c.match(e.request)||await c.match('./');if(hit)return hit;throw err}}
const hit=await c.match(e.request);if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}))});
