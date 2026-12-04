importScripts('widget/pick.js');
const CACHE='blindo-v37';
const FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png','knight-open.png','knight-blind.png','sounds/cat.mp3','sounds/dog.mp3','sounds/cow.mp3','sounds/chick.mp3','sounds/duck.mp3','sounds/sheep.mp3','sounds/frog.mp3','sounds/horse.mp3','fonts/dmsans-latin.woff2','fonts/dmsans-latin-ext.woff2','fonts/inter-latin.woff2','fonts/inter-latin-ext.woff2','widget/pick.js','widget/data.json','widget/card.json'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
  e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))))});

// Windows 11 Widget panosu (PWA widget): saate göre rastgele göz bağlı taş + meydan okuma
const WTAG='blindo-gunluk';
async function wGet(u){const r=await caches.match(u,{ignoreSearch:true}).then(c=>fetch(u).catch(()=>c));return r}
async function widgetUpdate(){
  if(!self.widgets)return;const w=await self.widgets.getByTag(WTAG);if(!w)return;
  const base=self.registration.scope,data=await (await wGet('widget/data.json')).json(),p=BlindoWidget.pick(data);
  const template=await (await wGet('widget/card.json')).text();
  await self.widgets.updateByTag(WTAG,{template,data:JSON.stringify({bg:base+p.card,msg:p.msg,url:base})});
}
self.addEventListener('widgetinstall',e=>e.waitUntil((async()=>{
  try{const t=e.widget&&e.widget.definition&&e.widget.definition.update;if(t&&self.registration.periodicSync)await self.registration.periodicSync.register(WTAG,{minInterval:t*1000})}catch(_){}
  await widgetUpdate()})()));
self.addEventListener('widgetresume',e=>e.waitUntil(widgetUpdate()));
self.addEventListener('widgetuninstall',e=>e.waitUntil((async()=>{try{const w=await self.widgets.getByTag(WTAG);if((!w||w.instances.length<=1)&&self.registration.periodicSync)await self.registration.periodicSync.unregister(WTAG)}catch(_){}})()));
self.addEventListener('periodicsync',e=>{if(e.tag===WTAG)e.waitUntil(widgetUpdate())});
