# El horno de Levasy

Guía para hornear postres con el Breville Smart Oven Pro (BOV845): convierte la temperatura del recetario, lleva los tiempos, avisa con una campanilla y ayuda cuando algo sale mal.

App: https://valenzuelajesuspsico-ui.github.io/horno/

`index.html`, `sw.js` y `manifest.json` se generan; no se editan a mano. Lo que se cambia está en `fuente/`:

- `datos.js`: recetas, moldes, fallas y fuentes.
- `logica.js`: conversiones, regla de tiempos y qué molde cabe.
- `app.js` y `plantilla.html`: pantallas y diseño.
- `img/`: dibujos. `dibujos/`: los programas con que se hicieron.
- `dibujos/icono.py`: el ícono, un horno con una abeja.
- `sonido/`: la campanilla (grabación de dominio público, VCSL, CC0).

Después de un cambio: `node fuente/build.js`, y las pruebas de `fuente/pruebas/`.
