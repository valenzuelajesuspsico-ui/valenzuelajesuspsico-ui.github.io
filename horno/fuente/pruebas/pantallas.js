// foto de cada pantalla al tamaño del celular de Levasy. Uso: node pantallas.js ruta ruta@abre ...
const { sirve, abre, revisa, SITIO } = require('./base.js');
(async () => { const s = await sirve(SITIO, 8137), { b, p, err } = await abre({ dpr: 1.5, ctx: { viewport: { width: 384, height: 780 } } }); let i = 0;
  for (const x of process.argv.slice(2)) { const [r, a] = x.split('@'); await p.goto('http://localhost:8137/index.html#/' + r); await p.waitForTimeout(250); if (a) for (const q of a.split('+')) await p.click(q); await p.waitForTimeout(250); await p.evaluate(() => window.scrollTo(0, 0)); const m = await revisa(p); await p.screenshot({ path: `/tmp/s${i}.png`, fullPage: true }); console.log(i++, r || 'inicio', m.length ? m : 'bien'); }
  console.log('errores:', err); await b.close(); s.close(); process.exit(0); })().catch(e => { console.log('FALLO', e.message.slice(0, 500)); process.exit(1); });
