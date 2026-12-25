/* Conversión, tiempos y moldes. No toca la pantalla: se prueba sola con node. */
(function (G) {
  const cf = c => c * 9 / 5 + 32, fc = f => (f - 32) * 5 / 9, r5 = x => Math.round(x / 5) * 5, r0 = Math.round;
  const TOPE_F = 450, PISO_F = 120, TOPE_C = 230, PISO_C = 50, VENT = 25;

  /** v: número del recetario; u: 'C' o 'F'; fan: lleva ventilador; horno: unidad que muestra el horno;
      dif: °F que el horno calienta de más; aj: °F guardados en la receta; bajo: recetas de horno muy suave. */
  function convertir({ v, u, fan, horno = 'F', dif = 0, aj = 0, bajo = false }) {
    if (!v) return { ok: false, m: 'Escribe el número tal como está en tu recetario.' };
    if (u === 'C' && v > 260) return { ok: false, m: v + ' parece °F, no °C. Revisa tu receta y toca °F.' };
    if (u === 'F' && v < (bajo ? 150 : 200)) return { ok: false, m: v + ' parece °C, no °F. Revisa tu receta y toca °C.' };
    const base = u === 'C' ? cf(v) : v, f = base - (fan ? VENT : 0) - dif + aj;
    if (r5(f) < PISO_F) return { ok: false, m: 'Tu horno empieza en 120 °F (50 °C). Revisa el número.' };
    const tope = horno === 'F' ? r5(f) > TOPE_F : r5(fc(f)) > TOPE_C;
    const num = horno === 'F' ? Math.min(TOPE_F, r5(f)) : Math.min(TOPE_C, Math.max(PISO_C, r5(fc(f))));
    return { ok: true, num, u: horno, tope, base, m: porque({ v, u, fan, horno, dif, aj, base, num, tope }) };
  }
  function porque({ v, u, fan, horno, dif, aj, base, num, tope }) {
    const O = '°' + horno, t = [], G_ = x => horno === 'F' ? Math.abs(x) : r0(Math.abs(x) * 5 / 9);
    const enO = horno === 'F' ? r0(base) : r0(fc(base));
    if (u !== horno) t.push(v + ' °' + u + ' son ' + enO + ' ' + O + '.');
    else t.push('Tu receta ya está en ' + O + '.');
    const resta = [];
    if (fan) resta.push(horno === 'F' ? 'Con ventilador se bajan 25' : 'Con ventilador se bajan unos 15');
    if (dif) resta.push((dif > 0 ? 'se restan ' : 'se suman ') + G_(dif) + ' porque tu horno calienta de ' + (dif > 0 ? 'más' : 'menos'));
    if (aj) resta.push((aj < 0 ? 'se bajan ' : 'se suben ') + G_(aj) + ' por lo que guardaste la vez pasada');
    if (tope) return t[0] + ' Tu horno llega hasta ' + (horno === 'F' ? '450 °F' : '230 °C') + ': ponlo ahí y dale unos minutos más.';
    if (resta.length) { let s = resta.join(' y '); s = s[0].toUpperCase() + s.slice(1); t.push(s + ': queda en ' + num + '.'); }
    else if (num !== enO) t.push('La perilla avanza de 5 en 5: queda en ' + num + '.');
    else if (u === horno) t.push('Queda igual.');
    return t.join(' ');
  }
  /** Tabla rápida: sin y con ventilador. */
  const tabla = horno => [150, 160, 170, 180, 190, 200, 220].map(c => [c, convertir({ v: c, u: 'C', fan: false, horno }).num, convertir({ v: c, u: 'C', fan: true, horno }).num]);

  /** Minuto en que conviene revisar cuando la receta solo da un tiempo. */
  const revisar = m => Math.max(1, m - Math.max(m < 20 ? 3 : 5, r0(m * .12)));

  /** Cuánto tiempo muestra el horno: ':30 MINS' o '1:40 HRS'. */
  const reloj = m => m < 60 ? [':' + String(m).padStart(2, '0'), 'MINS'] : [Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0'), 'HRS'];
  const mmss = s => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = String(s % 60).padStart(2, '0'); return h ? h + ':' + String(m).padStart(2, '0') + ':' + x : m + ':' + x; };

  /** Regla del indicador: cada tramo a escala, pero nunca tan corto que los letreros se encimen. */
  function regla(segs, alto, minimo) {
    const n = segs.length, tot = segs.reduce((a, s) => a + s.m, 0); let libres = segs.map((s, i) => i), alt = Array(n).fill(0), resto = alto, suma = tot;
    for (let v = true; v;) { v = false; for (const i of libres) if (segs[i].m / suma * resto < minimo) { alt[i] = minimo; resto -= minimo; suma -= segs[i].m; libres = libres.filter(k => k !== i); v = true; break; } }
    for (const i of libres) alt[i] = segs[i].m / suma * resto;
    let y = 0; return segs.map((s, i) => { const o = { ...s, y0: y, y1: y + alt[i] }; y += alt[i]; return o; });
  }
  /** Tramos de una receta: el horneado se parte en el aviso de revisar y en los avisos propios de la receta. */
  function tramos(p) {
    const s = [{ id: 'calienta', m: p.cal }, { id: 'espera', m: p.esp }], cortes = [...(p.marcas || []).map(k => ({ ...k })), { m: p.rev, rev: true }].filter(k => k.m > 0 && k.m < p.pon).sort((a, b) => a.m - b.m);
    let a = 0, k0 = { ini: true };
    for (const c of cortes) { s.push({ id: 'hornea', m: c.m - a, desde: a, ...k0 }); a = c.m; k0 = { ini: false, marca: c }; }
    s.push({ id: 'hornea', m: p.pon - a, desde: a, ...k0 }); if (p.enf) s.push({ id: 'enfria', m: p.enf }); return s;
  }

  /* --- moldes (por dentro el horno mide 34.3 cm de ancho, 29.2 de fondo y 14 de alto; dato de Breville) --- */
  const area = m => m.f === 'r' ? Math.PI * m.d * m.d / 4 : m.l * m.w;
  function cabe(m) {
    let [a, b] = m.f === 'r' ? [m.d, m.d] : [Math.max(m.l, m.w), Math.min(m.l, m.w)]; const h = m.h || 5;
    if (h > 9.5) return { r: 'no', t: 'Es muy alto: adentro hay 14 cm y arriba quedaría pegado a la resistencia.' };
    if (a > 33.6 || b > 29) return { r: 'no', t: 'No entra. Adentro hay 34 cm de ancho y 29 de fondo, contando asas y orillas.' };
    if (b > 27.4) return { r: 'justo', t: 'Queda a medio centímetro de la puerta y del fondo, y el aire casi no pasa. Úsalo solo si no tienes otro.' };
    if (a > 31 || b > 26.5) return { r: 'justo', t: 'Que no tenga asas ni orillas anchas. Céntralo: el aire necesita pasar por los lados.' };
    if (h > 7) return { r: 'justo', t: 'Entra, pero es alto. Llénalo solo a la mitad y vigila que no se tueste arriba.' };
    return { r: 'si', t: 'Cabe bien y el aire circula alrededor.' };
  }
  /* Planchas como se venden en México: 13 × 9, 18 × 12, 20 × 13 y 24 × 18 pulgadas (catálogo de Moldes ACSA). */
  const FRAC = [['¼ de plancha', 33, 23], ['½ plancha', 46, 30], ['¾ de plancha', 51, 33], ['una plancha completa', 61, 46]];
  /** Centímetros a pulgadas, a la media más cercana: 24 → 9½. */
  const pulg = cm => { const x = Math.round(cm / 1.27) / 2, e = Math.floor(x); return (e || !x ? String(e) : '') + (x > e ? '½' : ''); };
  /** Un molde dicho en planchas: exacto, parecido, entre dos tamaños, o la parte de la mezcla de ¼ que lleva. */
  function fraccion(m) {
    const A = area(m), Q = FRAC[0][1] * FRAC[0][2], r = A / Q;
    if (m.f !== 'r') {
      const a = Math.max(m.l, m.w), b = Math.min(m.l, m.w); for (const [n, L, W] of FRAC) if (Math.abs(a - L) <= 1 && Math.abs(b - W) <= 1) return n;
      const [n, k] = FRAC.map(([n, L, W]) => [n, A / (L * W)]).sort((x, y) => Math.abs(Math.log(x[1])) - Math.abs(Math.log(y[1])))[0];
      if (k >= .78 && k <= 1.22) return (k < .97 ? 'poco menos de ' : k > 1.03 ? 'poco más de ' : 'lo mismo que ') + n;
      if (r > 1) { const s = FRAC.findIndex(([, L, W]) => L * W > A); return s < 0 ? 'más de una plancha completa' : 'entre ' + ['¼', '½', '¾'][s - 1] + ' y ' + ['', '½ plancha', '¾ de plancha', 'una plancha completa'][s]; }
    }
    if (r > 1.05) return 'más que ¼ de plancha'; if (r > .88) return 'casi lo mismo que ¼ de plancha';
    return [[.2, 'menos de una cuarta parte'], [.29, 'una cuarta parte'], [.38, 'una tercera parte'], [.46, 'poco menos de la mitad'], [.54, 'la mitad'], [.61, 'poco más de la mitad'], [.71, 'dos terceras partes'], [.785, 'tres cuartas partes'], [9, 'cuatro quintas partes']].find(x => r <= x[0])[1] + ' de ¼ de plancha';
  }
  function otroMolde(a, b) { const k = area(b) / area(a); return { k, r: Math.round(k * 20) / 20, tandas: k >= .98 ? 1 : Math.ceil(1 / k - .04) }; }

  G.LOG = { cf, fc, r5, convertir, tabla, revisar, reloj, mmss, regla, tramos, area, cabe, FRAC, pulg, fraccion, otroMolde };
  if (typeof module !== 'undefined') module.exports = G.LOG;
})(typeof window !== 'undefined' ? window : globalThis);
