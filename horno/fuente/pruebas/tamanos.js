const { sirve, abre, revisa, SITIO } = require('./base.js');
(async () => { const s = await sirve(SITIO, 8128); let i = 0; const errs = [];
  const R = ['', 'c/pasteles', 'r/tuyo', 'poner/tuyo/2', 'horno/panel', 'convertir/moldes', 'convertir/cantidades', 'horno/rejilla', 'ajustes', 'mal/pastel', 'r/flan'];
  for (const [w, h, rm] of [[360, 640, 'reduce'], [1280, 800, 'no-preference']]) { const { b, p, err } = await abre({ dpr: 1, ctx: { viewport: { width: w, height: h }, reducedMotion: rm } });
    for (const r of R) { await p.goto('http://localhost:8128/index.html#/' + r); await p.waitForTimeout(700); const m = await revisa(p); await p.screenshot({ path: `/tmp/s${i}.png` }); console.log(i++, w + '×' + h, r || 'inicio', m.length ? m : 'bien'); }
    errs.push(...err); await b.close(); }
  console.log('errores:', errs); s.close(); process.exit(0); })().catch(e => { console.log('FALLO', e.message.slice(0, 500)); process.exit(1); });
