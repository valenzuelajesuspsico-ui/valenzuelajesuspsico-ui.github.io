"""Dibujos chicos: abeja, horno, galletas que salieron mal y pinceladas."""
import math, numpy as np
from trazo import *
from galletas import chispa, TOSTADO, CARAMELO, CACAO, MIEL
SOMBRA = (150, 176, 184); R = math.radians

def abeja(S=6):
    h = Hoja(92, 72, S, 5, 1.25); x, y = 46, 42
    for (cx, cy, rot, a, b) in [(37, 21, 62, 17, 9.5), (52, 19, 112, 18, 10)]:  # alas
        p = elipse(cx, cy, a, b, rot=rot, irr=.02, rnd=h.rnd); h.lavado(p, (176, 206, 218), .55, .5, (.4, .4), .8); h.linea(p, 1.2, .15, (0, .02), crudo=True)
        h.linea([(cx + 5*math.cos(R(rot)), cy + 5*math.sin(R(rot))), (cx - 6*math.cos(R(rot)) + 1, cy - 6*math.sin(R(rot))), (cx - 11*math.cos(R(rot)), cy - 11*math.sin(R(rot)))], .7, .1)
    cuerpo = suave([(26, 44), (30, 33), (44, 29), (60, 32), (68, 43), (60, 54), (44, 57), (30, 53)], .8, True)
    h.tapar(cuerpo); h.lavado(cuerpo, MIEL, .95, .5, (.7, .6), 1.0, .2, luz=(46, 36, 16), nube=.3)
    for sx in (38.5, 48.5, 58):  # franjas
        f = suave([(sx - 2.6, 29), (sx + 2.6, 29), (sx + 4.4, 43), (sx + 2.2, 57), (sx - 2.8, 57), (sx - .6, 43)], .8, True)
        cam = skia.Op(h.camino(f), h.camino(cuerpo), skia.PathOp.kIntersect_PathOp)
        h.c.drawPath(cam, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 232)))
    h.linea(cuerpo, 1.7, .15, (0, .02), crudo=True)
    h.linea([(68, 43), (73, 44), (76, 43.500)], 1.6, .05, (0, .7))
    cab = elipse(24, 43, 9.4, 9, irr=.02, rnd=h.rnd); h.tapar(cab); h.lavado(cab, MIEL, .6, .5, (.4, .4), .7); h.linea(cab, 1.6, .12, (0, .02), crudo=True)
    h.punto(21, 42.500, 1.5); h.linea([(18.5, 46.5), (20.5, 48), (23, 47.6)], .9, 0, (0, .1))
    h.linea([(20, 35), (17, 28), (12, 26)], 1.1, .1); h.linea([(25, 34), (25, 27), (21, 22.500)], 1.1, .1); h.punto(11.8, 26, 1.3); h.punto(20.8, 22.300, 1.3)
    return h

def horno(S=5):
    h = Hoja(150, 104, S, 8, 1.2)
    h.lavado(elipse(77, 94, 66, 6), SOMBRA, .5, .1, (0, 0), 1.5)
    cj = caja(12, 13, 126, 73, 6)
    h.tapar(cj); h.lavado(cj, SOMBRA, .34, .5, (.8, .6), 1.2); h.linea(cj, 1.8, .25, (0, .01), crudo=True)
    vid = caja(21, 31, 78, 45, 5)
    h.tapar(vid); h.lavado(vid, (240, 178, 96), .72, .5, (.4, .4), 1.0, luz=(60, 40, 30)); h.linea(vid, 1.4, .2, (0, .01), crudo=True)
    for y in (43, 58): h.linea([(23, y), (60, y + .5), (97, y)], .9, .2)
    for x in range(28, 96, 8): h.linea([(x, 58), (x - .4, 60), (x, 62)], .7, 0, (0, 0))
    for x in (38, 52, 66, 80):  # galletas adentro
        q = elipse(x, 55, 5.6, 2.8, irr=.05, rnd=h.rnd); h.tapar(q); h.lavado(q, CARAMELO, .85, .4, (0, 0), .4); h.linea(q, .9, .08, (0, 0), crudo=True)
    h.linea([(18, 23), (58, 22.500), (102, 23)], 3.2, .15, (.02, .02)); h.linea([(106, 14), (106.4, 50), (106, 85)], 1.2, .2)
    lcd = caja(112, 21, 20, 15, 2.500); h.tapar(lcd); h.lavado(lcd, (140, 190, 214), .7, .4, (.2, .2), .5); h.linea(lcd, 1.1, .1, (0, 0), crudo=True)
    for x, y, r in [(117, 45, 3.6), (128, 45, 3.6), (122, 58, 6), (122, 74, 6)]:
        q = elipse(x, y, r, r, irr=.02, rnd=h.rnd); h.tapar(q); h.linea(q, 1.2, .08, (0, 0), crudo=True); h.linea([(x, y - r*.85), (x, y - r*.5), (x, y - r*.15)], 1.0, 0, (0, 0))
    for x in (24, 120): h.linea([(x, 86), (x + 1, 91), (x + 9, 91), (x + 10, 86)], 1.4, .1, (0, 0))
    return h

def _g(h, x, y, rx, ry, col=TOSTADO, f=.62, irr=.03, g=6, borde=.6, luz=None):
    b = np.vstack([elipse(x, y, rx, ry, 180, 360, 40, irr=0), elipse(x, y + g, rx*.99, ry, 0, 180, 40)]); h.tapar(b); h.lavado(b, CARAMELO, .6, .4, (.4, .4), 1)
    h.linea(elipse(x, y + g, rx*.99, ry, -4, 184, 50, irr=irr*.5, rnd=h.rnd), 1.6, .2, (.03, .03), crudo=True); h.linea([(x - rx, y), (x - rx - .3, y + g*.5), (x - rx*.99, y + g)], 1.4, .05, (0, 0)); h.linea([(x + rx, y), (x + rx + .3, y + g*.5), (x + rx*.99, y + g)], 1.4, .05, (0, 0))
    p = elipse(x, y, rx, ry, irr=irr, rnd=h.rnd); h.tapar(p); h.lavado(p, col, f, borde, (.6, .5), 1.2, luz=luz); h.linea(p, 1.6, .2, (0, .02), crudo=True); return p

def extendida(S=5):
    h = Hoja(150, 84, S, 3, 1.25); h.lavado(elipse(76, 60, 66, 9), SOMBRA, .4, .1, (0, 0), 1.5)
    p = suave([(12, 46), (18, 34), (38, 29), (56, 33), (74, 30), (96, 26), (122, 30), (138, 42), (134, 55), (112, 61), (88, 57), (70, 62), (44, 63), (22, 58)], .8, True)
    b = p + np.array([0, 2.6]); h.tapar(b); h.lavado(b, CARAMELO, .7, .4, (.2, .2), .8); h.linea(b, 1.2, .2, (0, .02), crudo=True)
    h.tapar(p); h.lavado(p, TOSTADO, .60, .9, (.6, .5), 1.6, luz=(76, 44, 44)); h.linea(p, 1.6, .25, (0, .02), crudo=True)
    h.linea([(72, 33), (74, 44), (71, 58)], .8, .4, alfa=.6)
    for x, y, t in [(34, 42, 4), (52, 50, 4.6), (92, 40, 4.4), (116, 46, 4), (104, 54, 3.4), (44, 36, 3)]: chispa(h, x, y, t, h.rnd.uniform(0, 6), .55)
    return h

def tostada(S=5):
    h = Hoja(150, 84, S, 6, 1.25); h.lavado(elipse(78, 66, 52, 7), SOMBRA, .4, .1, (0, 0), 1.5)
    p = _g(h, 76, 42, 48, 19, (150, 92, 52), .82, .03, 8, .9, (76, 38, 26))
    aro = np.vstack([p, elipse(76, 41, 36, 12.500, 360, 0, 90)]); h.lavado(aro, (96, 58, 40), .62, .4, (0, 0), 1.2)
    h.rayado(np.vstack([elipse(76, 42, 47, 18.500, 0, 130, 50), elipse(72, 38, 44, 16, 130, 0, 50)]), -50, 2.6, .8, .8)
    for x, y, t in [(58, 38, 4.4), (78, 46, 5), (92, 36, 4.4), (72, 33, 3.6)]: chispa(h, x, y, t, h.rnd.uniform(0, 6), .55)
    for x in (62, 78, 94): h.linea([(x, 18), (x + 3, 13), (x - 1, 8), (x + 2, 3)], .9, .2, alfa=.7)
    return h

def cruda(S=5):
    h = Hoja(150, 84, S, 9, 1.25); h.lavado(elipse(78, 66, 52, 7), SOMBRA, .4, .1, (0, 0), 1.5)
    _g(h, 76, 42, 48, 19, TOSTADO, .7, .025, 9, .8)
    c = suave([(50, 41), (58, 33), (76, 31), (95, 34), (101, 42), (92, 50), (75, 53), (58, 49)], .8, True); h.tapar(c); h.lavado(c, (250, 226, 170), .75, .3, (0, 0), .8, luz=(74, 40, 22)); h.linea(c, 1.1, .3, (0, .05), crudo=True)
    h.linea([(60, 42), (70, 45), (82, 43), (92, 44)], .8, .4, alfa=.7); h.linea([(66, 37), (74, 39), (84, 37)], .7, .3, alfa=.6)
    for x, y, t in [(38, 43, 3.6), (113, 41, 3.8), (76, 57, 3.4)]: chispa(h, x, y, t, h.rnd.uniform(0, 6), .55)
    return h

def dura(S=5):
    h = Hoja(150, 84, S, 12, 1.25); h.lavado(elipse(78, 66, 56, 7), SOMBRA, .4, .1, (0, 0), 1.5)
    iz = suave([(24, 44), (32, 30), (54, 24), (70, 24)], .8); gr = [(70, 24), (64, 31), (71, 37), (63, 44), (70, 51), (64, 59)]
    a = np.vstack([iz, gr, suave([(64, 59), (44, 60), (29, 54), (24, 44)], .8)]); b = np.vstack([suave([(82, 23), (104, 26), (122, 34), (129, 46), (120, 57), (98, 62), (76, 60)], .8), [(82, 52), (75, 45), (83, 38), (76, 31), (82, 23)]])
    for q in (a, b):
        g = q + np.array([0, 7]); h.tapar(g); h.lavado(g, CARAMELO, .75, .4, (.2, .2), .8); h.linea(np.vstack([g, g[:1]]), 1.4, .15, (0, 0), crudo=True)
        h.tapar(q); h.lavado(q, TOSTADO, .72, .7, (.5, .4), 1.0); h.linea(np.vstack([q, q[:1]]), 1.6, .15, (0, 0), crudo=True)
    for x, y, t in [(42, 40, 4.4), (56, 50, 3.8), (52, 32, 3.4), (100, 38, 4.4), (112, 48, 4), (94, 53, 3.6)]: chispa(h, x, y, t, h.rnd.uniform(0, 6), .6)
    for x, y in [(72, 72), (80, 76), (66, 78), (88, 73)]: q = elipse(x, y, 1.8, 1.4, irr=.15, rnd=h.rnd); h.lavado(q, TOSTADO, .8, .3, (0, 0), .3); h.linea(q, .8, .05, (0, 0), crudo=True)
    return h

def pincelada(w, hh, color, semilla=1, S=4, fuerza=.55, mar=6):
    h = Hoja(w, hh, S, semilla)
    n = 40; xs = np.linspace(mar, w - mar, n); r1, r2 = ruido1(n, 6, h.rnd), ruido1(n, 6, h.rnd)
    p = np.vstack([np.c_[xs, mar + 1.6 + r1*1.6], np.c_[xs[::-1], hh - mar - 1.6 + r2*1.6]])
    h.lavado(p, color, fuerza, .6, (0, 0), 1.8, .28, nube=.6); return h
