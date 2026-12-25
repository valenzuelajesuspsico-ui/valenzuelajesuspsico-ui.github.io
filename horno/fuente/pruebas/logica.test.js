const L = require('../logica.js'), assert = require('assert'); let n = 0;
const c = (o, num, txt) => { const r = L.convertir(o); n++; if (num === null) { assert(!r.ok, JSON.stringify([o, r])); if (txt) assert(r.m.includes(txt), r.m); } else { assert(r.ok, JSON.stringify([o, r])); assert.strictEqual(r.num, num, JSON.stringify([o, r])); if (txt) assert(r.m.includes(txt), r.m); } return r; };
// horno en °F, sin ventilador
for (const [a, b] of [[160, 320], [170, 340], [175, 345], [180, 355], [190, 375], [200, 390], [215, 420], [220, 430], [100, 210], [90, 195]]) c({ v: a, u: 'C', fan: false }, b);
// con ventilador
for (const [a, b] of [[150, 275], [160, 295], [175, 320], [180, 330], [190, 350], [200, 365], [215, 395]]) c({ v: a, u: 'C', fan: true }, b);
c({ v: 350, u: 'F', fan: true }, 325, 'ya está en °F'); c({ v: 350, u: 'F', fan: false }, 350, 'Queda igual');
c({ v: 250, u: 'C', fan: false }, 450, 'llega hasta 450'); c({ v: 240, u: 'C', fan: false }, 450, 'llega hasta'); c({ v: 235, u: 'C', fan: false }, 450); c({ v: 500, u: 'F', fan: false }, 450, '450');
c({ v: 350, u: 'C', fan: false }, null, 'parece °F'); c({ v: 180, u: 'F', fan: false }, null, 'parece °C'); c({ v: 0, u: 'C' }, null, 'Escribe'); c({ v: NaN, u: 'C' }, null); c({ v: 20, u: 'C' }, null, 'empieza en 120');
c({ v: 175, u: 'F', fan: false, bajo: true }, 175); c({ v: 100, u: 'F', fan: false, bajo: true }, null, 'parece °C');
// horno en °C
c({ v: 180, u: 'C', fan: false, horno: 'C' }, 180, 'ya está en °C'); c({ v: 180, u: 'C', fan: true, horno: 'C' }, 165, 'unos 15'); c({ v: 350, u: 'F', fan: false, horno: 'C' }, 175, '350 °F son 177 °C'); c({ v: 350, u: 'F', fan: true, horno: 'C' }, 165); c({ v: 250, u: 'C', fan: false, horno: 'C' }, 230, '230 °C'); c({ v: 100, u: 'C', fan: false, horno: 'C' }, 100);
// horno que calienta de más y ajuste guardado
c({ v: 180, u: 'C', fan: false, dif: 15 }, 340, 'calienta de más'); c({ v: 180, u: 'C', fan: false, dif: -10 }, 365, 'calienta de menos'); c({ v: 180, u: 'C', fan: false, aj: -25 }, 330, 'la vez pasada'); c({ v: 180, u: 'C', fan: true, dif: 10, aj: -15 }, 305);
// reloj y tiempos
assert.deepStrictEqual(L.reloj(30), [':30', 'MINS']); assert.deepStrictEqual(L.reloj(5), [':05', 'MINS']); assert.deepStrictEqual(L.reloj(100), ['1:40', 'HRS']); assert.deepStrictEqual(L.reloj(60), ['1:00', 'HRS']);
assert.strictEqual(L.mmss(299.6), '5:00'); assert.strictEqual(L.mmss(-3), '0:00'); assert.strictEqual(L.mmss(6000), '1:40:00'); assert.strictEqual(L.mmss(3599), '59:59');
assert.deepStrictEqual([12, 30, 60, 100, 5].map(L.revisar), [9, 25, 53, 88, 2]);
// regla: suma exacta, orden y altura mínima
for (const p of [{ cal: 5, esp: 5, pon: 15, rev: 12, enf: 10 }, { cal: 5, esp: 5, pon: 100, rev: 95, enf: 30, marcas: [{ m: 80, t: 'x' }] }, { cal: 5, esp: 5, pon: 30, rev: 25, enf: 0, marcas: [{ m: 10 }, { m: 20 }] }]) {
  const s = L.tramos(p), r = L.regla(s, 420, 50); assert(Math.abs(r[r.length - 1].y1 - 420) < 1e-6); r.forEach((x, i) => { assert(x.y1 - x.y0 >= 49.9, JSON.stringify(r)); if (i) assert.strictEqual(x.y0, r[i - 1].y1); });
  assert.strictEqual(s.filter(x => x.id === 'hornea').reduce((a, x) => a + x.m, 0), p.pon);
}
// moldes
assert.strictEqual(L.cabe({ f: 'p', l: 33, w: 23, h: 5 }).r, 'justo'); assert.strictEqual(L.cabe({ f: 'r', d: 20, h: 5 }).r, 'si'); assert.strictEqual(L.cabe({ f: 'r', d: 25, h: 5 }).r, 'si'); assert.strictEqual(L.cabe({ f: 'r', d: 30, h: 5 }).r, 'no'); assert.strictEqual(L.cabe({ f: 'p', l: 40, w: 30, h: 5 }).r, 'no'); assert.strictEqual(L.cabe({ f: 'p', l: 23, w: 33, h: 5 }).r, 'justo'); assert.strictEqual(L.cabe({ f: 'r', d: 25, h: 10 }).r, 'no'); assert.strictEqual(L.cabe({ f: 'r', d: 23, h: 7.5 }).r, 'justo');
for (const [m, r] of [[{ f: 'r', d: 26 }, 'si'], [{ f: 'r', d: 28 }, 'justo'], [{ f: 'r', d: 29.5 }, 'no'], [{ f: 'p', l: 25, w: 25 }, 'si'], [{ f: 'p', l: 28, w: 28 }, 'justo'], [{ f: 'p', l: 28, w: 18 }, 'si'], [{ f: 'p', l: 30, w: 20 }, 'si'], [{ f: 'p', l: 23, w: 33 }, 'justo'], [{ f: 'p', l: 34, w: 24 }, 'no'], [{ f: 'p', l: 35, w: 25 }, 'no'], [{ f: 'p', l: 46, w: 30 }, 'no'], [{ f: 'r', d: 20, h: 7 }, 'si'], [{ f: 'r', d: 20, h: 9 }, 'justo'], [{ f: 'r', d: 20, h: 10 }, 'no']]) assert.strictEqual(L.cabe({ h: 5, ...m }).r, r, JSON.stringify(m));
// centímetros, pulgadas y planchas
for (const [c, p] of [[15, '6'], [16, '6½'], [18, '7'], [20, '8'], [22, '8½'], [23, '9'], [24, '9½'], [25, '10'], [26, '10'], [28, '11'], [30, '12'], [33, '13'], [46, '18'], [51, '20'], [61, '24'], [1.2, '½'], [0, '0']]) assert.strictEqual(L.pulg(c), p, c + ' cm');
for (const [l, w, f] of [[33, 23, '¼ de plancha'], [23, 33, '¼ de plancha'], [33.02, 22.86, '¼ de plancha'], [46, 30, '½ plancha'], [51, 33, '¾ de plancha'], [61, 46, 'una plancha completa'], [30, 20, 'poco menos de ¼ de plancha'], [35, 25, 'poco más de ¼ de plancha'], [40, 30, 'poco menos de ½ plancha'], [40, 25, 'entre ¼ y ½ plancha'], [60, 40, 'poco menos de una plancha completa'], [66, 46, 'poco más de una plancha completa'], [28, 18, 'dos terceras partes de ¼ de plancha'], [20, 20, 'la mitad de ¼ de plancha'], [80, 60, 'más de una plancha completa']]) assert.strictEqual(L.fraccion({ f: 'p', l, w }), f, l + '×' + w);
for (const [d, f] of [[15, 'una cuarta parte de ¼ de plancha'], [18, 'una tercera parte de ¼ de plancha'], [20, 'poco menos de la mitad de ¼ de plancha'], [22, 'la mitad de ¼ de plancha'], [23, 'poco más de la mitad de ¼ de plancha'], [25, 'dos terceras partes de ¼ de plancha'], [28, 'cuatro quintas partes de ¼ de plancha'], [30, 'casi lo mismo que ¼ de plancha'], [35, 'más que ¼ de plancha']]) assert.strictEqual(L.fraccion({ f: 'r', d }), f, 'redondo ' + d);
const k = L.otroMolde({ f: 'p', l: 40, w: 30 }, { f: 'p', l: 33, w: 23 }); assert(Math.abs(k.k - .6325) < .001); assert.strictEqual(k.tandas, 2); assert.strictEqual(L.otroMolde({ f: 'r', d: 20 }, { f: 'r', d: 23 }).tandas, 1);
console.log('bien:', n, 'conversiones y el resto de las reglas'); console.log(L.tabla('F').map(x => x.join(' ')).join(' | '));
