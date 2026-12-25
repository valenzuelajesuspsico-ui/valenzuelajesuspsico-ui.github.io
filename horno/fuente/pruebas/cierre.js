const { sirve, abre, revisa, SITIO } = require('./base.js');
(async () => { const s = await sirve(SITIO, 8129), { b, p, err } = await abre({ dpr: 1.5 }); let i = 0; const foto = async (n, full) => { await p.waitForTimeout(300); const m = await revisa(p); await p.screenshot({ path: `/tmp/s${i}.png`, fullPage: !!full }); console.log(i++, n, '|', (await p.textContent('h1')).trim(), '|', ((await p.$('#mx')) ? await p.textContent('#mx') : ''), m.length ? m : 'bien'); }; const U = 'http://localhost:8129/index.html#/', pasa = async m => p.clock.runFor(m * 60000);
  await p.clock.install({ time: new Date('2026-12-26T10:00:00-08:00') });
  const arr = async r => { await p.goto(U + 'poner/' + r + '/1'); await p.click('text=Ya sé ponerlo'); await p.click('[data-a=sono]'); await p.click('[data-a=meti]'); };
  await p.goto(U + 'r/quebrada'); await p.click('#ding summary'); await foto('base de pay', 1);
  await arr('quebrada'); await pasa(1); await foto('un minuto'); await pasa(14.1); await foto('frijol'); await p.click('text=Listo'); await pasa(5); await foto('revisar'); await p.click('[data-a=saque]'); await foto('enfría'); await p.click('text=Cancelar'); await p.click('text=Sí, quitarlo');
  await arr('mantequilla'); await pasa(12.1); await p.click('[data-a=saque]'); await foto('una charola lista'); await p.click('text=Meter otra charola'); await foto('segunda charola'); await p.click('[data-a=meti]'); await pasa(1); await foto('segunda horneando'); await p.click('text=Cancelar'); await p.click('text=Sí, quitarlo');
  await p.goto(U + 'c/pasteles'); await foto('lista');
  console.log('errores:', err); await b.close(); s.close(); process.exit(0); })().catch(e => { console.log('FALLO', e.message.slice(0, 500)); process.exit(1); });
