// Nova Loot - service worker: jocul porneste din cache (rapid, merge si fara net).
// Update-ul il face pagina: citeste version.json, descarca index.html nou, il pune in cache 'nl', reporneste.
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  const p=u.pathname,isDoc=e.request.mode==='navigate'||p.endsWith('/')||p.endsWith('/index.html');
  if(!isDoc||u.search.indexOf('v=')>=0)return;
  e.respondWith(caches.open('nl').then(c=>c.match('./index.html').then(r=>r||fetch(e.request).then(n=>{if(n.ok)c.put('./index.html',n.clone());return n}))));
});
