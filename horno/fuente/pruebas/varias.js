const { sirve, abre, revisa, SITIO } = require('./base.js');
(async () => { const s = await sirve(SITIO, 8125), { b, p, err } = await abre({ dpr: 1.5 }); let i = 0; const foto = async (n, full) => { await p.waitForTimeout(300); const m = await revisa(p); await p.screenshot({ path: `/tmp/s${i}.png`, fullPage: !!full }); console.log(i++, n, (await p.textContent('h1')).trim(), '|', ((await p.$('#mx')) ? await p.textContent('#mx') : ''), m.length ? m : 'bien'); }; const U = 'http://localhost:8125/index.html#/', pasa = async m => p.clock.runFor(m * 60000);
  await p.clock.install({ time: new Date('2026-12-26T10:00:00-08:00') });
  await p.goto(U + 'r/tresleches'); await p.click('#ding summary'); await foto('tres leches abierta', 1); await p.click('text=Redondo'); await foto('en redondo', 1);
  await p.goto(U + 'r/jericalla'); await p.click('#ding summary'); await foto('jericalla', 1);
  const arr = async r => { await p.goto(U + 'poner/' + r + '/1'); await p.click('text=Ya sé ponerlo'); await p.click('[data-a=sono]'); await p.click('[data-a=meti]'); };
  await arr('jericalla'); await pasa(27.1); await p.click('[data-a=saque]'); await pasa(1); await foto('dora'); await p.click('text=Ya se doró'); await p.click('text=¿Cómo quedó?'); await p.click('[data-a=bien]'); await foto('volvió a la receta');
  await arr('manzanas'); await pasa(80.1); await foto('voltea'); await p.click('text=Listo'); await pasa(5); await foto('sigue'); await p.click('text=Cancelar'); await foto('cancelar'); await p.click('text=Sí, quitarlo');
  await arr('crujiente'); await pasa(10.1); await p.click('[data-a=saque]'); await foto('crujiente fin'); console.log('errores:', err); await b.close(); s.close(); process.exit(0); })().catch(e => { console.log('FALLO', e.message.slice(0, 500)); process.exit(1); });
