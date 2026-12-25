// Arma la app en un solo archivo. Uso: node build.js → escribe index.html, sw.js y manifest.json en la carpeta de arriba.
// node build.js --vista <carpeta> → escribe solo la muestra para revisar, sin notificaciones ni instalación.
const fs = require('fs'), path = require('path'), crypto = require('crypto'), A = p => path.join(__dirname, p), L = p => fs.readFileSync(A(p), 'utf8');
const uri = (p, t) => `data:${t};base64,` + fs.readFileSync(A(p)).toString('base64');
const cara = (n, w, f) => `@font-face{font-family:"${n}";font-style:normal;font-weight:${w};font-display:swap;src:url(${uri('letras/' + f, 'font/woff2')}) format("woff2")}`;
const letras = [cara('Dancing Script', 700, 'dancing-script-latin-700-normal.woff2'), ...[600, 700, 800].map(w => cara('Nunito', w, `nunito-latin-${w}-normal.woff2`)), cara('Asap Condensed', 700, 'asap-condensed-latin-700-normal.woff2'), cara('Digitos', 700, 'DSEG7Classic-Bold.woff2')].join('\n');
const FON = ['boton', 'contorno', 'mancha', 'pincel', 'tiempo', 'pantalla', 'caliente'];
const fondos = FON.map(n => `--i-${n}:url("${uri('img/' + n + '.webp', 'image/webp')}");`).join('\n');
const img = {}; for (const f of fs.readdirSync(A('img')).sort()) { const n = f.replace(/\.(webp|png)$/, ''); if (!FON.includes(n)) img[n] = uri('img/' + f, f.endsWith('png') ? 'image/png' : 'image/webp'); }
const usa = L('app.js') + L('datos.js'); for (const n of Object.keys(img)) if (!new RegExp(`['"\\.]${n}\\b`).test(usa)) console.warn('imagen sin usar:', n);
const base = L('plantilla.html'), js = s => s.replace(/<\/script/gi, '<\\/script');
const arma = (cab, extra, v, vista) => { const p = { '<!--CABEZA-->': cab, '/*__LETRAS__*/': letras, '/*__FONDOS__*/': fondos, '/*__IMAGENES__*/': 'const IMG=' + JSON.stringify(img) + ',SONIDO="' + uri('sonido/campanilla.mp3', 'audio/mpeg') + '";', '/*__LOGICA__*/': js(L('logica.js')), '/*__DATOS__*/': js(L('datos.js')), '/*__APP__*/': js(L('app.js')).replace('__VERSION__', v).replace(/\bVISTA\b/g, String(!!vista)) + extra }; let h = base; for (const [k, x] of Object.entries(p)) { if (!h.includes(k)) throw Error('falta ' + k); h = h.replace(k, () => x); } return h; };
const v = new Date().toISOString().slice(0, 10).replace(/-/g, '.');
const cab = '<link rel="manifest" href="manifest.json">\n<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="icon-192.png">';
const BUSCA = '<meta name="claude:search" content="App para hornear postres con el Breville Smart Oven Pro. Se escribe la temperatura del recetario y convierte grados, ventilador y molde; guía paso a paso el panel del horno, lleva los tiempos con una abeja y ayuda cuando algo sale mal. Fondo blanco con dibujos de línea y acuarela. También: convertidor de °C a °F, temporizador de horno, guía de repostería.">';
const sitio = arma(cab, "\nif('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))navigator.serviceWorker.register('sw.js').catch(()=>{});", v);
const iv = process.argv.indexOf('--vista');
if (iv > 0) { const d = path.resolve(process.argv[iv + 1]); fs.mkdirSync(d, { recursive: true }); fs.writeFileSync(path.join(d, 'index.html'), arma('', '', v + ' (muestra)', true).replace('</title>', () => '</title>\n' + BUSCA)); console.log('muestra en', d); process.exit(0); }
fs.writeFileSync(A('../index.html'), sitio);
const h = crypto.createHash('sha1').update(sitio).digest('hex').slice(0, 10);
// La copia sin internet va en IndexedDB: la app de costeo comparte dirección y al actualizarse borra todo lo guardado en caches.
fs.writeFileSync(A('../sw.js'), `// Guarda la app para usarla sin internet. Con señal carga primero la versión nueva. Lo genera build.js. ${h}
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
`);
fs.writeFileSync(A('../manifest.json'), JSON.stringify({ id: '/horno/', name: 'El horno de Levasy', short_name: 'Horno', description: 'Guía para hornear: convierte la temperatura, lleva los tiempos y ayuda cuando algo sale mal.', start_url: './index.html', scope: './', display: 'standalone', background_color: '#ffffff', theme_color: '#ffffff', lang: 'es-MX', icons: [{ src: 'icon-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' }, { src: 'icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' }, { src: 'icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }] }));
console.log('listo', (sitio.length / 1048576).toFixed(2) + ' MB', h);
