/* Recetas, fallas y lecciones. Las cantidades salen de su recetario (app de costeo); lo propio se dice. */
(function (G) {
const FU = {
  man: ['Manual del Smart Oven Pro BOV845', 'https://assets.breville.com/Instruction-Booklets/USCM/BOV845_USCM_IB_2020.pdf'],
  man8: ['Manual del Smart Oven BOV800, el modelo anterior', 'https://assets.breville.com/BOV800/BOV800XL_USC_IB_M23_LR.pdf'],
  vid: ['Breville, video para estrenarlo', 'https://www.youtube.com/watch?v=5enmvTX0c-E'],
  vidG: ['Breville, video de galletas', 'https://www.youtube.com/watch?v=2O8NrPOTZds'],
  res: ['Reseña en video de este horno', 'https://www.youtube.com/watch?v=0LnMZd5UvNs'],
  fd: ['Fat Daddio’s, fallas de los pasteles', 'https://fatdaddios.com/cake-troubleshooting-guide/'],
  fdp: ['Fat Daddio’s, choux y bases de tarta', 'https://fatdaddios.com/troubleshooting-pastries/'],
  kaG: ['King Arthur Baking, galletas que se extienden', 'https://www.kingarthurbaking.com/blog/2023/12/19/why-are-my-cookies-spreading'],
  kaL: ['King Arthur Baking, cuánto puede esperar la mezcla', 'https://www.kingarthurbaking.com/blog/2025/11/20/rest-cake-batter'],
  kaD: ['King Arthur Baking, cómo saber si un pastel está listo', 'https://www.kingarthurbaking.com/blog/2019/07/01/how-to-tell-when-cake-is-done'],
  kaP: ['King Arthur Baking, guía de pays', 'https://www.kingarthurbaking.com/learn/guides/pie-baking'],
  kaB: ['King Arthur Baking, que el fondo del pay dore', 'https://www.kingarthurbaking.com/blog/2017/11/13/how-to-get-pie-crust-to-brown-on-the-bottom'],
  kaM: ['King Arthur Baking, moldes oscuros', 'https://www.threads.com/@kingarthurbaking/post/DVMcTRgD6SH/girl-been-there-this-is-a-very-common-occurrence-the-middle-of-a-cake-will'],
  atkM: ['America’s Test Kitchen, merengues', 'https://www.americastestkitchen.com/cooksillustrated/recipes/4144-classic-meringue-cookies'],
  atkF: ['America’s Test Kitchen, flan', 'https://www.americastestkitchen.com/recipes/4257-flan'],
  wil: ['Wilton, tiempos y porciones por molde', 'https://wilton.com/baking-inspiration/cake-baking-serving-guide/'],
  wil2: ['Wilton, guía para pasteles de boda', 'https://wilton.com/baking-inspiration/wedding-cake-guide/'],
  rec: ['Tu app de costeo', 'https://valenzuelajesuspsico-ui.github.io/costeo-recetas/'],
  bre: ['La ciencia de la pastelería, Dario Bressanini', ''], rip: ['Vegetable Simple, Eric Ripert', ''],
  lar: ['Larousse Cocina', 'https://laroussecocina.mx/'], mxd: ['México Desconocido', 'https://www.mexicodesconocido.com.mx/calabaza-en-piloncillo.html'],
  kaV: ['King Arthur Baking, cuándo apagar el ventilador', 'https://www.kingarthurbaking.com/blog/2015/02/15/convection-conundrum'],
  atkV: ['America’s Test Kitchen, cuándo usar el ventilador', 'https://www.americastestkitchen.com/how-tos/13972-should-you-be-using-your-oven-s-convection-setting'],
  brM: ['Breville, medidas del interior del BOV845', 'https://www.bestbuy.com/site/questions/breville-the-smart-oven-pro-convection-toaster-pizza-oven-brushed-stainless-steel/4951000/question/b192d061-9840-3db7-8a3f-549359bddfc4'],
  acsa: ['Moldes ACSA, catálogo de moldes hechos en México', 'https://moldesacsa.mx/assets/files/info-10037-CATALOGO_2018.pdf'],
  conf: ['Confita, por qué no hay una medida oficial de plancha', 'https://confita.app/es/blog/medidas-de-plancha-de-pastel/'],
  bak: ['INMEZA, molde de 25 cm que con orilla mide 27', 'https://www.inmeza.com/collections/moldes-para-hornear-cuadrados'],
  bus: ['Busby’s Bakery, cuánto se recupera el horno entre tandas', 'https://www.busbysbakery.com/how-many-loaves-of-bread-can-you-bake-at-once/'],
  gar: ['Garmin, notificaciones del Venu 3', 'https://www8.garmin.com/manuals/webhelp/GUID-9CC4A873-E034-4A06-B2E0-636DCFE760EE/ES-XM/GUID-5A95D297-7177-4745-ADAF-AC4855E0B7FA.html'],
  son: ['Campanilla: grabación de dominio público, VCSL', 'https://github.com/sgossner/VCSL'],
  pro: ['Ajuste propio, sin probar todavía en tu horno', '']
};

/* f: r redondo, p plancha. t: minutos a 180 °C sin ventilador (de Wilton, 350 °F). */
const MOLDES = {
  r15: { f: 'r', d: 15, h: 5, n: '15 cm', t: [25, 40] }, r20: { f: 'r', d: 20, h: 5, n: '20 cm', t: [30, 42] }, r23: { f: 'r', d: 23, h: 5, n: '23 cm', t: [30, 45] }, r25: { f: 'r', d: 25, h: 5, n: '25 cm', t: [35, 45] },
  p20: { f: 'p', l: 20, w: 20, h: 5, n: '20 × 20', t: [35, 50] }, p28: { f: 'p', l: 28, w: 18, h: 5, n: '28 × 18', t: [30, 50] }, p33: { f: 'p', l: 33, w: 23, h: 5, n: '¼ plancha', t: [35, 45] }
};

/* Con qué empieza cada función en la pantalla (manual, tabla de ajustes). */
const FUN = {
  TOAST: { a: '4', b: '4', bt: 'SLICES' }, BAGEL: { a: '4', b: '4', bt: 'SLICES' }, BAKE: { t: 325, m: 30, fan: 1 }, ROAST: { t: 350, m: 60, fan: 1 }, BROIL: { t: 500, m: 10, fan: 0 },
  PIZZA: { t: 450, b: '12', bt: 'INCH', fan: 1, hielo: 1 }, COOKIES: { t: 350, m: 11, fan: 1 }, REHEAT: { t: 325, m: 15, fan: 1 }, WARM: { t: 160, m: 60, fan: 0 }, 'SLOW COOK': { a: 'HI', m: 240, fan: 1 }
};

const LISTO_PASTEL = 'Las orillas se separan del molde, el centro regresa al presionarlo y el palillo sale con migajas, no con mezcla.';
const REC = {
  tuyo: { n: 'Pastel con tu receta', c: 'pasteles', tipo: 'pastel', img: 'molde_redondo', d: 'Redondo o plancha', tC: 180, fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', moldes: ['r20', 'r23', 'r25', 'r15', 'p33', 'p28', 'p20'], libre: 1,
    listo: LISTO_PASTEL, enf: 12, enfT: 'Déjalo en el molde, sobre una rejilla. Si lo volteas muy caliente se rompe.', enfF: 'Pasa una espátula por la orilla y voltéalo.',
    ojo: 'Llena el molde a la mitad, no más de dos terceras partes.', dos: 'La mezcla con polvo para hornear aguanta una hora afuera, o hasta 3 en el refrigerador. Si lleva solo bicarbonato, métela al refrigerador de inmediato.', fu: ['wil', 'wil2', 'fd', 'kaL', 'kaD'] },
  tresleches: { n: 'Pastel de tres leches', fri: '4 horas', c: 'pasteles', tipo: 'pastel', img: 'tresleches', tC: 180, min: [25, 30], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', moldes: ['p33', 'p28', 'r23', 'r25'], base: 'p33',
    listo: 'Un palillo en el centro sale limpio y el pan regresa al presionarlo.', enf: 10, enfT: 'Déjalo en el molde. Se baña cuando esté tibio.', enfF: 'Pícalo con un tenedor y báñalo poco a poco con las leches frías.', rinde: '8 porciones',
    ing: [[240, 'g', 'harina de trigo'], [320, 'g', 'huevo', 50], [320, 'g', 'azúcar'], [16, 'g', 'polvo para hornear'], [400, 'g', 'leche condensada', 'lata'], [400, 'g', 'leche evaporada', 'lata'], [400, 'ml', 'crema para batir'], [1.5, 'cdita', 'extracto de vainilla'], [240, 'g', 'fresas']],
    pasos: ['Engrasa y enharina el molde.', '*', 'Bate los huevos con el azúcar a velocidad alta de 8 a 10 minutos, hasta que tripliquen su volumen y la mezcla caiga en listón.', 'Cierne la harina con el polvo para hornear e incorpórala en tres partes, con movimientos envolventes.', 'Vierte en el molde y métela al horno.', 'Mezcla la leche condensada, la evaporada y parte de la crema. Pica el pan tibio con un tenedor y báñalo poco a poco.', 'Refrigera al menos 4 horas. Cubre con el resto de la crema batida y las fresas.'],
    ojo: 'La mezcla lleva huevo batido: hornéala en cuanto esté lista.', dos: 'Esta mezcla no aguanta esperando: bate la siguiente mientras se hornea la anterior.', fu: ['rec', 'pro'] },
  bizcocho: { n: 'Bizcocho', c: 'pasteles', tipo: 'pastel', img: 'bizcocho', d: 'Pan de esponja', tC: 180, min: [25, 30], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', moldes: ['r23', 'r25', 'r20', 'p33', 'p28'], base: 'p33',
    listo: 'Un palillo sale limpio y el centro regresa al presionarlo.', enf: 10, enfT: 'Déjalo en el molde unos minutos.', enfF: 'Desmóldalo tibio sobre una rejilla.', rinde: '',
    ing: [[275, 'g', 'huevo', 50], [50, 'g', 'yema', 18], [175, 'g', 'azúcar'], [175, 'g', 'harina de trigo'], [100, 'g', 'fécula de maíz']],
    pasos: ['Engrasa y enharina el molde. Cierne juntas la harina y la fécula.', '*', 'Entibia los huevos, las yemas y el azúcar sobre baño María, sin dejar de mover, a unos 40 °C.', 'Bate a velocidad alta de 8 a 10 minutos, hasta que triplique el volumen y caiga en listón.', 'Incorpora la harina en tres partes, envolviendo desde el fondo.', 'Vierte en el molde y métela al horno.'],
    ojo: 'No abras la puerta los primeros 25 minutos.', dos: 'Esta mezcla no aguanta esperando: bate la siguiente mientras se hornea la anterior.', fu: ['bre', 'rec', 'pro'], pag: 'p. 257' },
  angel: { n: 'Pastel ángel', c: 'pasteles', tipo: 'pastel', img: 'angel', d: 'Media receta', tC: 190, min: [25, 35], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', medida: 'Rosca de 20 cm, máximo 7 cm de alto',
    listo: 'Está dorado y elástico al tacto.', enf: 60, enfT: 'Voltea el molde y déjalo boca abajo hasta que enfríe por completo. Así no se hunde.', enfF: 'Pasa un cuchillo por la orilla y desmóldalo.', rinde: '6 porciones',
    ing: [[150, 'g', 'claras (de 4 a 5)'], [150, 'g', 'azúcar'], [50, 'g', 'harina de trigo'], [.5, 'cdita', 'crémor tártaro']],
    pasos: ['No engrases el molde: la masa necesita trepar. Cierne la harina con la mitad del azúcar.', '*', 'Bate las claras tibias con el crémor hasta que espumen. Agrega el resto del azúcar poco a poco, hasta picos suaves y brillantes.', 'Incorpora la harina en tres o cuatro partes, envolviendo con suavidad.', 'Vierte en el molde y métela al horno.'],
    ojo: 'Va media receta en molde bajo: el clásico, de 10 cm, quedaría pegado a la resistencia de arriba.', dos: 'Esta mezcla no aguanta esperando: bate la siguiente mientras se hornea la anterior.', fu: ['bre', 'rec', 'pro'], pag: 'p. 297' },

  mantequilla: { n: 'Galletas de mantequilla', c: 'galletas', tipo: 'galleta', img: 'mantequilla', tC: 180, min: [12, 15], fun: 'COOKIES', fan: 1, rej: 1, que: 'la charola', tanda: 'charola',
    listo: 'Las orillas apenas empiezan a dorar.', enf: 10, enfT: 'Déjalas en la charola: calientes están blandas y se rompen.', enfF: 'Pásalas a una rejilla.', rinde: 'Unas 45 galletas, en 3 o 4 charolas',
    ing: [[300, 'g', 'mantequilla'], [200, 'g', 'azúcar glas'], [2, 'pza', 'huevos'], [3, 'pza', 'yemas'], [420, 'g', 'harina de trigo'], [75, 'g', 'fécula de maíz']],
    pasos: ['Saca la mantequilla una hora antes: debe ceder al dedo sin estar blanda. Cierne la harina con la fécula.', 'Bate la mantequilla con el azúcar glas hasta que esté pálida y esponjosa.', 'Agrega los huevos y las yemas poco a poco, batiendo.', 'Añade la harina y mezcla lo mínimo, solo hasta integrar.', '*', 'Forma las galletas con manga y duya rizada sobre papel, separadas.'],
    dos: 'Usa una charola fría cada vez. En una caliente la masa se extiende antes de cocerse.', fu: ['bre', 'rec', 'kaG'], pag: 'p. 293' },
  crujiente: { n: 'Crujiente de almendras', c: 'galletas', tipo: 'fruta', img: 'crujiente', tC: 150, min: [10, 12], fun: 'COOKIES', fan: 1, rej: 1, que: 'la charola',
    listo: 'La almendra tiene un dorado claro.', enf: 0, enfT: '', fin: 'Mantén la almendra caliente y mézclala enseguida con el caramelo.', rinde: 'Unas 8 porciones',
    ing: [[120, 'g', 'almendra'], [100, 'g', 'azúcar']],
    pasos: ['*', 'Extiende la almendra en la charola, en una sola capa, y tuéstala.', 'Derrite el azúcar en un sartén a fuego medio hasta tener un caramelo claro.', 'Agrega las almendras calientes y mezcla rápido.', 'Vierte sobre papel y aplana. Deja endurecer y trocea.'],
    ojo: 'El caramelo quema mucho: no lo toques ni lo pruebes hasta que enfríe.', fu: ['bre', 'rec', 'pro'], pag: 'p. 72' },

  quebrada: { n: 'Base de pay', c: 'tartas', tipo: 'tarta', img: 'quebrada', d: 'Para pay o quiche', tC: 180, min: [20, 25], fun: 'BAKE', fan: 1, rej: 0, que: 'el molde', medida: 'Molde de 23 cm', marcas: [{ m: 15, n: 'Quita el frijol', t: 'Levanta el papel con el frijol y regresa la base al horno, para que el fondo se seque.' }],
    listo: 'El fondo se ve seco y las orillas están doradas.', enf: 15, enfT: 'Deja enfriar la base antes de rellenarla.', enfF: 'Cuando esté fría al tacto, rellénala.', rinde: '1 base de 23 cm',
    ing: [[175, 'g', 'harina de trigo'], [12, 'g', 'azúcar'], [1, 'pizca', 'sal'], [100, 'g', 'mantequilla fría'], [60, 'ml', 'agua fría']],
    pasos: ['Mezcla la harina, el azúcar y la sal. Para quiche, no pongas azúcar.', 'Agrega la mantequilla en cubitos y frótala con los dedos hasta que parezca arena gruesa.', 'Añade el agua poco a poco, solo hasta que se forme la masa.', 'Haz un disco, envuélvelo y refrigera 30 minutos.', 'Extiéndela, ponla en el molde, pica el fondo con un tenedor y regrésala al refrigerador 20 minutos.', '*', 'Cúbrela con papel, llénala de frijol seco hasta el borde y hornéala.'],
    fu: ['lar', 'rec', 'fdp', 'pro'] },
  sablee: { n: 'Base de tarta', c: 'tartas', tipo: 'tarta', img: 'tarta', d: 'Para tarta de fruta', tC: 175, min: [12, 18], fun: 'BAKE', fan: 1, rej: 0, que: 'el molde', medida: 'Molde de 23 cm',
    listo: 'Las orillas están doradas.', enf: 15, enfT: 'Deja enfriar la base antes de poner la crema y la fruta.', enfF: 'Cuando esté fría al tacto, ponle la crema y la fruta.', rinde: 'Unos 440 g de masa',
    ing: [[100, 'g', 'mantequilla suave'], [25, 'g', 'azúcar'], [50, 'g', 'azúcar glas'], [25, 'g', 'almendra molida'], [1, 'pizca', 'sal'], [1, 'pza', 'huevo'], [185, 'g', 'harina de trigo']],
    pasos: ['Bate la mantequilla con el azúcar.', 'Agrega el azúcar glas, la almendra, la sal y el huevo.', 'Integra la harina solo hasta que se una.', 'Envuélvela y refrigera al menos 15 minutos.', 'Extiéndela delgada, ponla en el molde y pica el fondo con un tenedor. Si se rompe, déjala 5 minutos fuera del refrigerador.', '*', 'Enfríala en el molde mientras calienta el horno, y hornéala.'],
    fu: ['lar', 'rec', 'pro'] },
  flan: { n: 'Flan napolitano', fri: '6 horas', c: 'tartas', tipo: 'flan', img: 'flan', tC: 160, min: [50, 60], fun: 'BAKE', fan: 0, rej: 0, que: 'el flan', medida: 'Molde de 20 cm dentro de uno de ¼ de plancha (33\u00a0×\u00a023\u00a0cm)',
    listo: 'La orilla está firme y el centro todavía tiembla. Con termómetro, entre 77 y 79 °C.', enf: 60, enfT: 'Sácalo del agua y déjalo enfriar.', enfF: 'Mételo al refrigerador mínimo 6 horas, antes de voltearlo.', rinde: '6 porciones',
    ing: [[6, 'pza', 'huevos'], [360, 'g', 'leche condensada (1 lata)'], [360, 'g', 'leche evaporada (1 lata)'], [180, 'ml', 'leche entera'], [1, 'cdita', 'extracto de vainilla'], [180, 'g', 'azúcar, para el caramelo']],
    pasos: ['Derrite el azúcar a fuego medio hasta un ámbar claro. Viértelo en el molde y gíralo para cubrir el fondo. Quema mucho.', '*', 'Licúa los huevos con las leches y la vainilla, solo hasta integrar.', 'Cuela sobre el caramelo y tapa el molde con aluminio, bien ajustado.', 'Pon el molde grande en la rejilla, el flan adentro y al final el agua caliente, hasta la mitad de su altura.'],
    ojo: 'Usa guantes: el agua del baño María sale muy caliente. Saca primero el flan y deja que el agua enfríe dentro del horno.', fu: ['rec', 'atkF', 'pro'] },
  jericalla: { n: 'Jericalla', c: 'tartas', tipo: 'flan', q: 'las jericallas', img: 'jericalla', tC: 160, min: [27, 32], fun: 'BAKE', fan: 0, rej: 0, que: 'los moldes', medida: '6 moldes chicos dentro de uno de ¼ de plancha (33\u00a0×\u00a023\u00a0cm)',
    listo: 'Están cuajadas y el centro todavía tiembla.', enf: 30, enfT: 'Deja que enfríen fuera del agua.', enfF: 'Mételas al refrigerador antes de servir.', rinde: '6 porciones',
    extra: { n: 'Dora la superficie', m: 5, t: 'Con guantes, saca los moldes del agua y sube la rejilla a la posición de arriba. Si START/CANCEL sigue en rojo, presiónalo. Gira FUNCTION hasta BROIL y presiona START. No te separes.' },
    ing: [[720, 'ml', 'leche entera'], [1, 'raja', 'canela'], [1, 'cda', 'extracto de vainilla'], [6, 'pza', 'yemas'], [150, 'g', 'azúcar'], [24, 'g', 'fécula de maíz']],
    pasos: ['Calienta la leche con la canela hasta que esté por hervir. Agrega la vainilla y deja entibiar.', '*', 'Bate ligeramente las yemas con el azúcar, sin que espumen. Disuelve la fécula en un poco de leche fría.', 'Une todo poco a poco, sin dejar de mover, y cuela.', 'Reparte en moldes que aguanten el horno. Ponlos en el molde grande y agrega agua caliente hasta la mitad de su altura.'],
    ojo: 'Usa moldes de barro o cerámica que aguanten el calor directo.', fu: ['lar', 'rec', 'pro'] },

  choux: { n: 'Profiteroles', c: 'choux', tipo: 'choux', img: 'choux_solo', tC: 215, min: [25, 30], fun: 'BAKE', fan: 0, rej: 0, que: 'la charola', tanda: 'charola',
    listo: 'Están inflados, firmes y dorados, también en las grietas.', enf: 10, enfN: ['Que se sequen', 'Ya se secaron'], enfT: 'Pínchalos por un lado con un cuchillo. Si ya no falta otra charola, apaga el horno y regrésalos 10 minutos con la puerta entreabierta. Así no se bajan.', enfF: 'Sácalos y rellénalos cuando estén fríos.', rinde: 'Unas 30 piezas, en 2 charolas',
    ing: [[250, 'ml', 'agua'], [100, 'g', 'mantequilla'], [3, 'g', 'sal'], [5, 'g', 'azúcar'], [160, 'g', 'harina de trigo'], [4, 'pza', 'huevos']],
    pasos: ['Hierve el agua con la mantequilla, la sal y el azúcar.', 'Añade la harina de golpe y mueve sobre el fuego de 3 a 5 minutos, hasta que se despegue de la olla.', '*', 'Pasa la masa a un tazón y deja que baje de temperatura.', 'Agrega los huevos uno por uno. Está lista cuando cae de la cuchara formando una V.', 'Forma bolitas con manga sobre papel, a 5 cm una de otra.'],
    ojo: 'No abras la puerta: el vapor es lo que los infla.', dos: 'Pincha los de la primera charola y déjalos en una rejilla. Al final regrésalos todos 10 minutos al horno apagado, con la puerta entreabierta.', fu: ['bre', 'rec', 'fdp', 'pro'], pag: 'p. 303' },
  merengues: { n: 'Merengues', c: 'choux', tipo: 'merengue', img: 'merengues', tC: 100, min: [60, 75], bajo: 1, fun: 'BAKE', fan: 0, rej: 0, que: 'la charola',
    listo: 'Se despegan del papel sin esfuerzo y siguen blancos.', enf: 60, enfN: ['Déjalos adentro', 'Ya puedes sacarlos'], enfT: 'Apaga el horno y déjalos adentro una hora, sin abrir.', enfF: 'Si el día está húmedo, déjalos otra hora.', rinde: 'Unos 10 medianos',
    ing: [[100, 'g', 'claras (unas 3)'], [150, 'g', 'azúcar'], [1, 'chorrito', 'jugo de limón']],
    pasos: ['Usa tazón y batidor limpios, sin grasa. Que no caiga nada de yema.', 'Bate las claras con el limón hasta que espumen.', '*', 'Agrega el azúcar una cucharada a la vez, hasta que brille y forme picos firmes.', 'Forma los merengues sobre una charola con papel.'],
    ojo: 'Tu recetario pide la puerta entreabierta. En este horno va cerrada: el manual pide no dejarla abierta mucho tiempo.', fu: ['bre', 'rec', 'atkM', 'man', 'pro'], pag: 'p. 122' },

  manzanas: { n: 'Manzanas confitadas', c: 'fruta', tipo: 'fruta', img: 'manzanas', tC: 200, min: [95, 100], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', medida: 'Molde de 20 cm, tapado con aluminio', marcas: [{ m: 80, n: 'Voltéalas', t: 'Voltea las manzanas y vuelve a taparlas.' }],
    listo: 'Están suaves y brillantes.', enf: 30, enfT: 'Déjalas reposar en el molde.', enfF: 'Sírvelas con el caramelo del molde.', rinde: '4 porciones',
    ing: [[4, 'pza', 'manzanas'], [100, 'g', 'azúcar'], [30, 'g', 'mantequilla'], [1, 'vaina', 'vainilla, o 1 cucharadita de extracto']],
    pasos: ['Derrite el azúcar sin mover, de 8 a 10 minutos, hasta que esté ámbar. Fuera del fuego agrega la mantequilla y la vainilla.', '*', 'Vierte el caramelo en el molde.', 'Pela las manzanas, quítales el corazón y acomódalas enteras. Tapa con aluminio, bien ajustado.'],
    ojo: 'El caramelo quema mucho: no lo toques hasta que enfríe.', fu: ['rip', 'rec'], pag: 'p. 275' },
  pina: { n: 'Piña caramelizada', c: 'fruta', tipo: 'fruta', img: 'pina', tC: 190, min: [27, 30], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', marcas: [{ m: 10, n: 'Báñala', t: 'Baña la piña con su jugo.' }, { m: 20, n: 'Báñala', t: 'Baña la piña otra vez.' }],
    listo: 'Está suave y caramelizada.', enf: 10, enfT: 'Déjala reposar en el molde.', enfF: 'Ponle una pizca de sal y sírvela tibia.', rinde: '4 porciones', d: 'Lleva ron',
    ing: [[1, 'pza', 'piña'], [150, 'g', 'azúcar'], [240, 'ml', 'ron'], [2, 'cda', 'extracto de vainilla'], [1, 'pizca', 'sal en escamas']],
    pasos: ['Pela la piña, córtala en cuartos a lo largo, quítale el corazón y pártela en trozos de 10 cm.', 'Derrite el azúcar de 10 a 12 minutos, hasta un ámbar oscuro.', '*', 'Retira la olla del fuego y vierte con cuidado el ron y la vainilla, porque salpica. Regresa al fuego y reduce a la mitad.', 'Acomoda la piña en un molde y báñala con el caramelo.'],
    ojo: 'Agrega el ron siempre lejos de la flama: sus vapores pueden encenderse.', fu: ['rip', 'rec'], pag: 'p. 286' },
  calabaza: { n: 'Calabaza en tacha', c: 'fruta', tipo: 'fruta', img: 'calabaza', tC: 180, min: [55, 60], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', medida: 'En trozos: adentro hay 14 cm de alto',
    listo: 'Está oscura y brillante.', enf: 15, enfT: 'Déjala entibiar en el molde.', enfF: 'Sírvela tibia o fría, bañada con su miel.', rinde: 'De 6 a 8 porciones',
    ing: [[1, 'pza', 'calabaza de Castilla, de 2 a 2½\u00a0kg'], [1, 'kg', 'piloncillo'], [1.5, 'l', 'agua'], [1, 'raja', 'canela'], [2, 'cda', 'cal, para el remojo']],
    pasos: ['Córtala en trozos grandes, con cáscara, para que quepa en el horno. Remójalos 2 horas en agua con la cal y enjuágalos muy bien.', 'Hierve el piloncillo con el agua y la canela, hasta que se disuelva.', 'Cuece ahí la calabaza, tapada y a fuego bajo, unas 2 horas.', '*', 'Envuélvela en aluminio con parte de la miel, ponla en un molde y métela al horno.'],
    ojo: 'Pon el paquete en un molde con orilla: la miel que escurre se quema en el fondo del horno.', fu: ['mxd', 'rec', 'pro'] },
  capirotada: { n: 'Capirotada', c: 'fruta', tipo: 'fruta', img: 'capirotada', tC: 180, min: [55, 60], fun: 'BAKE', fan: 0, rej: 0, que: 'el molde', medida: 'Molde de 20 cm, tapado con aluminio', marcas: [{ m: 30, n: 'Más jarabe', t: 'Agrega más jarabe para que el pan no se seque, y vuelve a tapar.' }],
    listo: 'El pan absorbió el jarabe y el queso está suave.', enf: 15, enfT: 'Déjala entibiar en el molde.', enfF: 'Sírvela tibia o fría.', rinde: '9 porciones',
    ing: [[16, 'pza', 'rebanadas de bolillo del día anterior'], [450, 'g', 'piloncillo'], [9, 'g', 'canela en raja'], [145, 'g', 'pasas'], [45, 'g', 'cacahuate'], [55, 'g', 'queso cotija'], [0, '', 'Aceite para freír'], [0, '', 'Agua para el jarabe (tu recetario no dice cuánta)']],
    pasos: ['Hierve el agua con el piloncillo y la canela unos 25 minutos, hasta que espese un poco. Agrega las pasas y guarda un poco de jarabe para media cocción.', 'Corta el bolillo en rebanadas de 1 cm, dóralas en el aceite y escúrrelas.', '*', 'Acomoda capas de pan, jarabe y cacahuate. Termina con el queso.', 'Tapa con aluminio, bien ajustado, y métela al horno.'],
    fu: ['lar', 'rec'] }
};

const CATS = [
  { id: 'pasteles', n: 'Pasteles', img: 'pastel' },
  { id: 'galletas', n: 'Galletas', img: 'mantequilla' },
  { id: 'tartas', n: 'Tartas y flanes', img: 'tarta' },
  { id: 'choux', n: 'Choux y merengues', img: 'choux' },
  { id: 'fruta', n: 'Fruta y capirotada', img: 'manzanas' }
];

/* cambio.aj: °F; cambio.dm: minutos */
const TIPOS = {
  pastel: { n: 'Pasteles', img: 'pastel', q: 'el pastel', f: [
    { id: 'hundido', img: 'p_hundido', n: 'Se hundió', por: 'El centro no alcanzó a cocerse, o se abrió la puerta cuando todavía estaba blando. También se cae si lleva polvo para hornear de más.', px: [['No abras', 'hasta que pasen dos terceras partes del tiempo.'], ['Déjalo', '5 minutos más y sácalo cuando el centro regrese al presionarlo.']], c: { dm: 5 }, fu: ['fd'] },
    { id: 'volcan', img: 'p_volcan', n: 'Se abombó y se partió', por: 'El horno estaba muy caliente para ese molde, o iba muy lleno. La orilla cuajó primero y el centro siguió subiendo.', px: [['Baja', '15 °F y revísalo en el mismo minuto.'], ['Llena', 'el molde a la mitad, no más de dos terceras partes.']], c: { aj: -15 }, fu: ['fd', 'wil'] },
    { id: 'crudo', img: 'p_crudo', n: 'Crudo en medio', por: 'La orilla se cocinó mucho antes que el centro: horno muy caliente, molde oscuro o demasiada mezcla.', px: [['Baja', '25 °F y déjalo 5 minutos más.'], ['Pon', 'menos mezcla: en un molde de 5 cm de alto, llénalo a la mitad.']], c: { aj: -25, dm: 5 }, fu: ['fd'] },
    { id: 'tostado', img: 'p_tostado', n: 'Muy tostado', por: 'Le sobró calor. Pasa más con moldes oscuros y cuando el molde queda cerca de la resistencia de arriba.', px: [['Baja', '25 °F.'], ['Deja', 'la rejilla abajo y unos 5 cm libres arriba del molde.']], c: { aj: -25 }, fu: ['fd', 'kaM'] },
    { id: 'pegado', img: 'p_pegado', n: 'Se pegó al molde', por: 'Faltó engrasar bien, se volteó muy caliente o se quedó mucho tiempo en el molde.', px: [['Unta', 'una capa delgada de mantequilla suave y enharina, o pon papel en el fondo.'], ['Espera', 'de 10 a 15 minutos, pasa una espátula por la orilla y voltéalo.']], fu: ['fd'] },
    { id: 'apretado', img: 'p_apretado', n: 'Bajo y apretado', por: 'Ingredientes fríos, mantequilla y azúcar poco batidas, o harina batida de más.', px: [['Saca', 'los ingredientes fríos de 30 a 60 minutos antes.'], ['Bate', 'la mantequilla con el azúcar de 3 a 5 minutos, y la harina solo hasta que desaparezca.']], fu: ['fd'] }] },
  galleta: { n: 'Galletas', img: 'mantequilla', q: 'las galletas', f: [
    { id: 'extendida', img: 'm_extendida', n: 'Se extendieron', por: 'El horno avisa antes de estar bien caliente, y con poco calor la mantequilla se derrite antes de que la galleta cuaje. También pasa si la mantequilla estaba tibia.', px: [['Espera', 'los 5 minutos después del aviso.'], ['Enfría', 'la masa de 30 a 60 minutos y ponla sobre papel, en una charola fría.']], fu: ['kaG'] },
    { id: 'dorada', img: 'm_tostada', n: 'Muy doradas', por: 'Les sobró calor o tiempo.', px: [['Baja', '10 °F.'], ['Revísalas', 'dos minutos antes.']], c: { aj: -10, dm: -2 }, fu: ['pro'] },
    { id: 'cruda', img: 'm_cruda', n: 'Crudas en medio', por: 'Salieron antes de tiempo, o quedaron de distinto grosor.', px: [['Déjalas', 'dos minutos más.'], ['Fórmalas', 'todas del mismo tamaño.']], c: { dm: 2 }, fu: ['pro'] },
    { id: 'dura', img: 'm_dura', n: 'Duras', por: 'Se hornearon de más, o la masa se trabajó mucho.', px: [['Sácalas', 'un minuto antes, cuando las orillas apenas doren.'], ['Mezcla', 'la harina solo hasta que se integre.']], c: { dm: -1 }, fu: ['bre'] }] },
  tarta: { n: 'Pays y tartas', img: 'tarta', q: 'la base', f: [
    { id: 'encogida', img: 't_encogida', n: 'Se encogió', por: 'La masa se trabajó de más, no reposó o se estiró al ponerla en el molde.', px: [['Enfríala', 'ya puesta en el molde, de 20 a 30 minutos.'], ['Cúbrela', 'con papel y llénala de frijol seco hasta el borde.']], fu: ['fdp'] },
    { id: 'aguada', img: 't_aguada', n: 'Fondo aguado', por: 'Al fondo le faltó horno antes de poner el relleno.', px: [['Hornea', 'la base sola 5 minutos más.'], ['Ponla', 'en la rejilla de abajo, cerca del calor.']], c: { dm: 5 }, fu: ['kaB', 'kaP'] },
    { id: 'quemada', img: 't_tostada', n: 'Orilla quemada', por: 'La orilla es delgada y se dora antes que el fondo.', px: [['Cubre', 'solo la orilla con tiras de aluminio cuando ya tenga buen color.'], ['Cuida', 'que el aluminio no toque las resistencias.']], fu: ['kaP'] }] },
  flan: { n: 'Flanes', img: 'flan', q: 'el flan', f: [
    { id: 'hoyitos', img: 'f_hoyitos', n: 'Con hoyitos', por: 'Se coció de más, o la mezcla llevaba mucho aire.', px: [['Sácalo', '5 minutos antes, cuando el centro todavía tiemble. Con termómetro, entre 77 y 79 °C.'], ['Licúa', 'lo mínimo, cuela y quita la espuma.']], c: { dm: -5 }, fu: ['atkF', 'rec'] },
    { id: 'liquido', img: 'f_liquido', n: 'No cuajó', por: 'Le faltó horno, o se volteó antes de enfriar.', px: [['Déjalo', '10 minutos más.'], ['Refrigéralo', 'mínimo 6 horas antes de voltearlo.']], c: { dm: 10 }, fu: ['rec', 'pro'] },
    { id: 'roto', img: 'f_roto', n: 'Se rompió', por: 'Se volteó tibio, o la orilla seguía pegada.', px: [['Refrigéralo', 'mínimo 6 horas.'], ['Pasa', 'un cuchillo por toda la orilla antes de voltearlo.']], fu: ['rec'] }] },
  choux: { n: 'Profiteroles', img: 'choux_solo', q: 'los profiteroles', f: [
    { id: 'bajado', img: 'c_bajado', n: 'Se bajaron', por: 'Salieron antes de estar firmes, o se abrió la puerta y se escapó el vapor que los infla.', px: [['No abras', 'hasta que pasen dos terceras partes del tiempo.'], ['Hornéalos', '5 minutos más, hasta que también las grietas estén doradas.']], c: { dm: 5 }, fu: ['fdp'] },
    { id: 'humedo', img: 'c_crudo', n: 'Húmedos por dentro', por: 'El vapor se quedó adentro.', px: [['Pínchalos', 'por un lado al salir y regrésalos 10 minutos al horno apagado, con la puerta entreabierta.'], ['Rellénalos', 'cuando estén fríos.']], fu: ['fdp'] }] },
  merengue: { n: 'Merengues', img: 'merengues', q: 'los merengues', f: [
    { id: 'pegajoso', img: 'e_pegajoso', n: 'Pegajosos', por: 'No terminaron de secarse, o había mucha humedad en el ambiente.', px: [['Déjalos', '15 minutos más de horno y dos horas adentro, ya apagado.'], ['Guárdalos', 'fríos, en un recipiente bien cerrado.']], c: { dm: 15 }, fu: ['atkM', 'pro'] },
    { id: 'partido', img: 'e_dorado', n: 'Dorados o partidos', por: 'El horno estaba muy caliente para secarlos.', px: [['Baja', '15 °F.'], ['Deja', 'que se enfríen adentro, con la puerta cerrada.']], c: { aj: -15 }, fu: ['bre', 'pro'] }] },
  fruta: { n: 'Fruta y capirotada', img: 'manzanas', q: 'el postre', f: [
    { id: 'falto', n: 'Le faltó', por: 'Quedó duro, pálido o poco caramelizado.', px: [['Déjalo', '10 minutos más.']], c: { dm: 10 }, fu: ['pro'] },
    { id: 'seco', n: 'Se secó', por: 'Se pasó de tiempo, o iba destapado.', px: [['Quítale', '10 minutos.'], ['Ajusta', 'bien el aluminio, si la receta va tapada.']], c: { dm: -10 }, fu: ['pro'] }] }
};

const ESTRENA = [
  { t: 'Dale aire', x: 'Ponlo en una superficie plana, firme y seca, con 10 cm libres a cada lado y 15 cm arriba.', img: 'espacios' },
  { t: 'Que tenga su propio contacto', x: 'Gasta 1800 W. No lo conectes junto con el microondas o la freidora.' },
  { t: 'Quita todo el empaque', x: 'Cartón, bolsas, cinta y etiquetas. Revisa también adentro y bajo la charola de migajas.' },
  { t: 'Lava las piezas a mano', x: 'Charola, parrilla, molde de pizza y rejilla, con agua tibia y jabón. Sécalas bien. No van a la lavavajillas.' },
  { t: 'Limpia por dentro', x: 'Pasa una esponja suave y húmeda, seca y vuelve a meter la charola de migajas.' },
  { t: 'Conéctalo', x: 'Desenrolla todo el cable. Al conectarlo suena y la pantalla se enciende en azul.' },
  { t: 'Enciéndelo vacío', x: 'Con una ventana abierta, gira FUNCTION hasta PIZZA y presiona START. El manual pide 15 minutos y el video de Breville, 20: déjalo hasta que termine solo. Puede oler o soltar vapor, es normal.' },
  { t: 'Listo', x: 'Cuando la pantalla vuelva a azul, ya puedes hornear.' }
];
const AVISOS = [
  ['E01, E02 o E05', 'Desconéctalo y llama a Breville.'], ['E03', 'Se calentó de más. Desconéctalo, espera 15 minutos y vuelve a conectarlo.'], ['E04', 'Hace mucho frío en el cuarto. Desconéctalo y llévalo a un lugar más cálido.']
];
G.DAT = { FU, MOLDES, FUN, REC, CATS, TIPOS, ESTRENA, AVISOS };
if (typeof module !== 'undefined') module.exports = G.DAT;
})(typeof window !== 'undefined' ? window : globalThis);
