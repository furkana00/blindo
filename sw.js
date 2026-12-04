const CACHE='blindo-v40';
const FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png','knight-open.png','knight-blind.png','sounds/cat.mp3','sounds/dog.mp3','sounds/cow.mp3','sounds/chick.mp3','sounds/duck.mp3','sounds/sheep.mp3','sounds/frog.mp3','sounds/horse.mp3','fonts/dmsans-latin.woff2','fonts/dmsans-latin-ext.woff2','fonts/inter-latin.woff2','fonts/inter-latin-ext.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
  e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))))});
