"""Piezas del horno: perillas, botones, rejilla y espacios."""
import math, numpy as np
from trazo import *
from pasteles2 import degrade, DORADO, CARAMELO, SOMBRA, METAL
AMBAR, ROJO, CALOR = (188, 104, 40), (214, 78, 62), (240, 150, 84); R = math.radians

def _perilla(t, aro=None, S=5, sem=401):
    h = Hoja(t, t, S, sem, 1.1); c = t/2; r = c - 5; h.lavado(elipse(c + 1, c + 2.4, r, r), SOMBRA, .55, .1, (0, 0), 1)
    a = elipse(c, c, r, r); h.tapar(a); h.lavado(a, aro or METAL, .86 if aro else .62, .5, (0, 0), .8); h.linea(a, 1.9, .15, (0, .01), crudo=True)
    k = .80 if not aro else .74; b = elipse(c, c, r*k, r*k); h.tapar(b); h.lavado(b, METAL, .46, .4, (0, 0), 1)
    for ini, fin in ((20, 62), (200, 242)): h.lavado(np.vstack([[(c, c)], elipse(c, c, r*k, r*k, ini, fin, 20)]), SOMBRA, .62, .1, (0, 0), 1.2)
    for ini in range(0, 360, 9): u = h.rnd.uniform(.25, .5); h.linea([(c + r*k*f*math.cos(R(ini)), c + r*k*f*math.sin(R(ini))) for f in (u, (u + .9)/2, .92)], .55, .1, (.2, .2), alfa=.38)
    h.linea(b, 1.6, .15, (0, .01), crudo=True); return h, c, r*k
def perilla(S=5):
    h, c, r = _perilla(132, S=S); h.linea([(c, c - r*.96), (c + .3, c - r*.80), (c, c - r*.62)], 3.4, .05, (0, .05)); return h
def perillita(S=5):
    h, c, r = _perilla(92, S=S, sem=403); h.linea([(c, c - r*.96), (c + .3, c - r*.78), (c, c - r*.58)], 3.0, .05, (0, .05)); return h
def inicio_no(S=5): return _perilla(92, None, S, 405)[0]
def inicio_si(S=5): return _perilla(92, ROJO, S, 405)[0]
def _boton(sem=407, S=5):
    h = Hoja(56, 56, S, sem, 1.1); a = elipse(28, 28, 23, 23); h.lavado(elipse(28.6, 29.4, 23, 23), SOMBRA, .5, .1, (0, 0), .7); h.tapar(a); h.lavado(a, METAL, .40, .5, (0, 0), .8); h.linea(a, 1.7, .15, (0, .01), crudo=True); h.linea(elipse(28, 28, 19.4, 19.4), .9, .1, (0, .02), alfa=.6, crudo=True); return h
def b_vacio(S=5): return _boton(407, S)
def b_vent(S=5):
    h = _boton(409, S)
    for k in range(4):
        a = 90*k + 20; T = lambda x, y: (28 + x*math.cos(R(a)) - y*math.sin(R(a)), 28 + x*math.sin(R(a)) + y*math.cos(R(a))); q = suave([T(2, 0), T(7, -5.4), T(13, -4.6), T(14.500, 1), T(11, 3.4), T(6, 2.6)], .5, True); h.relleno(q)
    h.punto(28, 28, 2.6); return h
def b_luz(S=5):
    h = _boton(411, S); q = suave([(24.5, 33), (22, 28.5), (22, 24), (25, 20.5), (28, 19.6), (31, 20.5), (34, 24), (34, 28.5), (31.5, 33)], .5); h.linea(q, 1.9, .05, (0, 0), crudo=True); h.linea([(24.5, 33.6), (28, 34), (31.5, 33.6)], 1.8, .05, (0, 0)); h.linea([(25.5, 37), (28, 37.4), (30.5, 37)], 1.8, .05, (0, 0))
    for a in (180, 215, 270, 325, 0): h.linea([(28 + f*math.cos(R(a)), 26 + f*math.sin(R(a))) for f in (9.6, 11.4, 13.4)], 1.6, 0, (0, 0))
    return h
def b_hielo(S=5):
    h = _boton(413, S)
    for a in (30, 90, 150):
        u = (math.cos(R(a)), math.sin(R(a))); h.linea([(28 - 13*u[0], 28 - 13*u[1]), (28, 28), (28 + 13*u[0], 28 + 13*u[1])], 1.8, .05, (0, 0))
        for s_ in (1, -1):
            for d in (35, -35): b = (28 + s_*8*u[0], 28 + s_*8*u[1]); v = a + (0 if s_ == 1 else 180) + d; h.linea([b, (b[0] + 2.4*math.cos(R(v)), b[1] + 2.4*math.sin(R(v))), (b[0] + 4.8*math.cos(R(v)), b[1] + 4.8*math.sin(R(v)))], 1.5, 0, (0, 0))
    return h

def _frente(h):
    """Horno de frente, con la puerta de vidrio."""
    h.lavado(elipse(164, 199, 140, 8), SOMBRA, .5, .1, (0, 0), 1.8); cj = caja(12, 16, 296, 172, 10); h.tapar(cj); h.lavado(cj, SOMBRA, .30, .5, (.8, .6), 1.6); h.linea(cj, 2.1, .3, (0, .01), crudo=True)
    h.linea([(28, 34), (120, 33), (220, 34)], 5.2, .2, (.01, .01)); v = caja(26, 50, 206, 122, 8); h.tapar(v); h.lavado(v, (246, 200, 130), .62, .5, (0, 0), 1.8, luz=(126, 112, 90))
    h.linea([(240, 18), (240.5, 100), (240, 186)], 1.4, .3); l = caja(252, 32, 44, 40, 4); h.tapar(l); h.lavado(l, (140, 190, 214), .66, .4, (0, 0), .8); h.linea(l, 1.5, .15, (0, 0), crudo=True)
    for x, y, r in ((262, 90, 7), (286, 90, 7), (274, 118, 13), (274, 156, 13)): q = elipse(x, y, r, r); h.tapar(q); h.lavado(q, METAL, .5, .4, (0, 0), .6); h.linea(q, 1.5, .1, (0, 0), crudo=True); h.linea([(x, y - r*.9), (x, y - r*.6), (x, y - r*.3)], 1.4, 0, (0, 0))
    for x in (34, 262): h.linea([(x, 188), (x + 2, 196), (x + 20, 196), (x + 22, 188)], 1.8, .15, (0, 0))
    for y, xs in ((60, (62, 128, 194)), (164, (50, 104, 154, 208))):
        a, b = min(xs) - 24, max(xs) + 10; h.linea([(a, y), ((a+b)/2, y + .6), (b, y)], 3.2, .1, (.01, .01)); h.lavado(caja(a, y - 4, b - a, 8, 3), (236, 104, 60), .62, .2, (0, 0), 1.8)
    return v
def _parrilla(h, y):
    h.linea([(30, y), (128, y + .8), (228, y)], 2.2, .2, (.01, .01)); [h.linea([(x, y), (x - .3, y + 4), (x, y + 7)], 1.3, 0, (0, 0)) for x in range(42, 222, 14)]
def _rej(niv, S):
    h = Hoja(320, 210, S, 421 + niv, 1.25); v = _frente(h); y = (146, 116, 84)[niv]; _parrilla(h, y)
    if niv == 0:
        p = np.array([(76, y - 30), (182, y - 30), (176, y - 2), (82, y - 2)], float); t = suave([(80, y - 29), (90, y - 41), (129, y - 47), (168, y - 41), (178, y - 29)], .9, False); q = np.vstack([t, [(178, y - 26), (80, y - 26)]]); h.tapar(q); h.lavado(q, DORADO, .88, .6, (0, 0), 1.2); h.linea(t, 1.9, .2, (0, 0), crudo=True); h.tapar(p); h.lavado(p, METAL, .66, .5, (0, 0), 1); h.linea(np.vstack([np.linspace(p[i], p[(i+1) % 4], 20) for i in range(4)]), 1.9, .2, (0, 0), crudo=True)
    elif niv == 1:
        c = caja(58, y - 7, 142, 6, 2.5); h.tapar(c); h.lavado(c, METAL, .7, .4, (0, 0), .6); h.linea(c, 1.6, .15, (0, 0), crudo=True)
        for x in (76, 102, 129, 156, 182): q = np.vstack([elipse(x, y - 7, 11, 9, 180, 360, 24), [(x + 11, y - 7), (x - 11, y - 7)]]); h.tapar(q); h.lavado(q, CARAMELO, .84, .5, (0, 0), .7); h.linea(q, 1.6, .15, (0, 0), crudo=True)
    else:
        for x in (84, 129, 174): q = np.array([(x - 17, y - 17), (x + 17, y - 17), (x + 13, y - 1), (x - 13, y - 1)], float); h.tapar(q); h.lavado(q, (196, 112, 78), .8, .5, (0, 0), .8); h.linea(np.vstack([np.linspace(q[i], q[(i+1) % 4], 14) for i in range(4)]), 1.7, .15, (0, 0), crudo=True); h.linea([(x - 12, y - 18.5), (x, y - 20), (x + 12, y - 18.5)], 2.6, .1, (.1, .1))
    h.linea(v, 1.8, .2, (0, .01), crudo=True); return h
def rej_abajo(S=4): return _rej(0, S)
def rej_medio(S=4): return _rej(1, S)
def rej_arriba(S=4): return _rej(2, S)
def espacios(S=4):
    """Horno con las flechas de aire a los lados y arriba."""
    h = Hoja(320, 232, S, 431, 1.25); h.linea([(8, 218), (160, 218.6), (312, 218)], 2.2, .3, (.01, .01)); cj = caja(74, 84, 172, 122, 8); h.lavado(elipse(162, 215, 92, 5), SOMBRA, .5, .1, (0, 0), 1.4); h.tapar(cj); h.lavado(cj, SOMBRA, .34, .5, (.8, .6), 1.4); h.linea(cj, 2.0, .3, (0, .01), crudo=True)
    v = caja(84, 112, 104, 74, 6); h.tapar(v); h.lavado(v, (246, 200, 130), .66, .5, (0, 0), 1.4, luz=(134, 144, 50)); h.linea(v, 1.6, .2, (0, .01), crudo=True); h.linea([(86, 98), (136, 97.5), (184, 98)], 4.2, .15, (.01, .01)); h.linea([(196, 86), (196.4, 144), (196, 204)], 1.3, .2); l = caja(203, 96, 34, 26, 3); h.tapar(l); h.lavado(l, (140, 190, 214), .66, .4, (0, 0), .6); h.linea(l, 1.4, .1, (0, 0), crudo=True)
    for x, y, r in ((211, 134, 5.5), (229, 134, 5.5), (220, 156, 10), (220, 184, 10)): q = elipse(x, y, r, r); h.tapar(q); h.lavado(q, METAL, .5, .4, (0, 0), .5); h.linea(q, 1.4, .1, (0, 0), crudo=True)
    for x in (88, 212): h.linea([(x, 206), (x + 2, 216), (x + 18, 216), (x + 20, 206)], 1.7, .1, (0, 0))
    h.linea([(16, 60), (16.5, 140), (16, 218)], 1.8, .3, (.02, .02)); h.linea([(304, 60), (303.5, 140), (304, 218)], 1.8, .3, (.02, .02)); h.linea([(74, 22), (160, 21.6), (246, 22)], 1.8, .3, (.02, .02))
    def fl(a, b):
        L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); h.linea([a, ((a[0]+b[0])/2, (a[1]+b[1])/2), b], 2.0, .1, (0, 0))
        for p, s_ in ((a, 1), (b, -1)): [h.linea([(p[0] + s_*(7*u[0] - k*4.5*u[1]), p[1] + s_*(7*u[1] + k*4.5*u[0])), (p[0] + s_*(3.5*u[0] - k*2.2*u[1]), p[1] + s_*(3.5*u[1] + k*2.2*u[0])), p], 2.0, .05, (0, 0)) for k in (1, -1)]
    fl((20, 150), (70, 150)); fl((250, 150), (300, 150)); fl((160, 26), (160, 80)); return h
