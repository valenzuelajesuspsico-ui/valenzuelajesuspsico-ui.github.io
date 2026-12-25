// Guarda la app para usarla sin internet. Con señal carga primero la versión nueva. Lo genera build.js. b7dbd4ddbb
const FILES=["index.html","manifest.json","icon-192.png","icon-512.png"],BASE=self.registration.scope;
const con=(modo,f)=>new Promise((ok,mal)=>{const q=indexedDB.open("horno-copia",1);q.onupgradeneeded=()=>q.result.createObjectStore("a");q.onerror=()=>mal(q.error);q.onsuccess=()=>{const d=q.result,t=d.transaction("a",modo),r=f(t.objectStore("a"));t.oncomplete=()=>{d.close();ok(r&&r.result)};t.onerror=t.onabort=()=>{d.close();mal(t.error)}}});
const guarda=async(n,r)=>{const v={b:await r.arrayBuffer(),t:r.headers.get("content-type")||""};await con("readwrite",s=>{s.put(v,n)})};
const copia=async n=>{const v=await con("readonly",s=>s.get(n)).catch(()=>null);return v?new Response(v.b,{headers:{"content-type":v.t}}):null};
self.addEventListener("install",e=>{e.waitUntil(Promise.all(FILES.map(async n=>{const r=await fetch(BASE+n,{cache:"reload"});if(!r.ok)throw Error(n);await guarda(n,r)})).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(self.clients.claim())});
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET"||!q.url.startsWith(BASE))return;const n=new URL(q.url).pathname.slice(new URL(BASE).pathname.length)||"index.html";
if(q.mode!=="navigate"&&!FILES.includes(n))return;
if(q.mode==="navigate"||n==="index.html"){e.respondWith((async()=>{const red=fetch(BASE+"index.html",{cache:"no-store"}).then(r=>{if(r.ok)e.waitUntil(guarda("index.html",r.clone()).catch(()=>{}));return r}),g=await copia("index.html");if(!g)return red;try{const r=await Promise.race([red,new Promise(s=>setTimeout(()=>s(null),4000))]);if(r&&r.ok)return r}catch{}red.catch(()=>{});return g})());return}
e.respondWith(copia(n).then(g=>g||fetch(q)))});
self.addEventListener("notificationclick",e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:"window",includeUncontrolled:true}).then(l=>{const c=l.find(x=>x.url.startsWith(BASE));return c?c.focus():self.clients.openWindow(BASE+"index.html#/tiempos")}))});
