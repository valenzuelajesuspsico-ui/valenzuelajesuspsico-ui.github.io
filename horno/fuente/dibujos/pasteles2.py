"""Pasteles: moldes, recetas y lo que puede salir mal."""
import math, numpy as np
from trazo import *
from postres import fresa, frambuesa, arandano, menta
DORADO, CARAMELO, QUEMADO, CRUDO = (226, 174, 104), (190, 122, 60), (104, 62, 40), (250, 230, 182)
SOMBRA, MIEL, METAL, MIGA, LECHE = (150, 176, 184), (246, 190, 84), (176, 194, 202), (246, 214, 150), (238, 226, 206)
R = math.radians

def lados(cx, yt, yb, rx, rxb, ry, ryb):
    return np.vstack([elipse(cx, yt, rx, ry, 180, 0, 60), elipse(cx, yb, rxb, ryb, 0, 180, 60)])
def degrade(h, region, color, f, x0, x1):
    """Sombra que entra poco a poco, sin orilla marcada."""
    m = h.mascara(h.camino(region)); g = np.clip((h.X/h.S - x0)/(x1 - x0), 0, 1); h.sem += 1
    a = f*m*g*g*(3 - 2*g)*(1 - .5*ruido2(h.H, h.W, 26*h.S, h.sem)); h.lav *= 1 - a[..., None]*(1 - np.array(color, np.float32)/255)
def poros(h, x0, x1, y0, y1, n, k=1.0):
    for _ in range(n):
        x, y = h.rnd.uniform(x0, x1), h.rnd.uniform(y0, y1)
        h.linea(elipse(x, y, h.rnd.uniform(.9, 2.0)*k, h.rnd.uniform(.6, 1.2)*k, 0, 300, 9), .65, 0, (0, 0), alfa=.75, crudo=True)

def molde_redondo(S=4):
    """Molde redondo con su pastel, visto un poco desde arriba."""
    h = Hoja(190, 130, S, 101, 1.15); cx, yt, yb, rx, ry = 95, 52, 98, 78, 25
    h.lavado(elipse(cx + 5, yb + 14, 72, 13), SOMBRA, .46, .1, (0, 0), 2.4)
    p = lados(cx, yt, yb, rx, 70, ry, 20); h.tapar(p); h.lavado(p, METAL, .50, .6, (.6, .6), 1.4)
    degrade(h, p, SOMBRA, .75, cx - 10, cx + 80)
    h.linea(elipse(cx, yb, 70, 20, 178, 2, 80), 1.8, .3, (.02, .02), crudo=True)
    h.linea([(cx - rx, yt), (cx - 74, 76), (cx - 70, yb)], 1.7, .15); h.linea([(cx + rx, yt), (cx + 74, 76), (cx + 70, yb)], 1.7, .15)
    aro = elipse(cx, yt, rx, ry); h.tapar(aro); h.lavado(aro, METAL, .34, .5, (0, 0), .8); h.linea(elipse(cx, yt, rx, ry, 0, 360, 140, irr=.004, rnd=h.rnd), 1.9, .2, (0, .01), crudo=True)
    top = np.vstack([elipse(cx, yt + 1, rx - 6, ry - 4, 180, 0, 60), elipse(cx, yt - 1, rx - 6, 32, 0, -180, 60)])
    h.tapar(top); h.lavado(top, DORADO, .80, .7, (.6, .5), 1.5, .3, luz=(cx - 26, yt - 14, 46)); h.lavado(np.vstack([elipse(cx, yt + 1, rx - 6, ry - 4, 180, 0, 60), elipse(cx, yt - 4, rx - 10, ry - 5, 0, 180, 60)]), CARAMELO, .40, .2, (0, 0), 1)
    h.linea(top, 1.6, .25, (0, .02), crudo=True)
    for x, y, a in [(66, 40, 12), (100, 33, -6), (124, 48, 8), (88, 58, 4), (112, 60, -8)]: h.linea([(x - 7, y + a*.1), (x, y - 1.5), (x + 7, y - a*.1)], .75, .4, alfa=.6)
    return h

def molde_plancha(S=4):
    h = Hoja(190, 130, S, 103, 1.15)
    A, B, C, D = (44, 30), (166, 30), (182, 72), (10, 72)  # boca del molde
    a, b = (20, 104), (172, 104)
    h.lavado([(18, 104), (176, 104), (184, 116), (26, 118)], SOMBRA, .46, .1, (0, 0), 2.2)
    fr = [D, C, b, a]; h.tapar(np.array(fr, float)); h.lavado(fr, METAL, .50, .6, (.6, .6), 1.4); degrade(h, fr, SOMBRA, .65, 70, 184)
    h.linea([D, (14.6, 88), a], 1.8, .15); h.linea([C, (177.4, 88), b], 1.8, .15); h.linea([a, (96, 104.8), b], 1.8, .2, (.01, .01))
    boca = np.vstack([np.linspace(A, B, 30), np.linspace(B, C, 14), np.linspace(C, D, 40), np.linspace(D, A, 14)]); h.tapar(boca); h.lavado(boca, METAL, .34, .5, (0, 0), .8)
    pas = suave([(50, 34), (104, 27), (161, 34), (168, 46), (174, 64), (150, 67), (96, 68), (40, 67), (18, 64), (30, 50)], .9, True)
    h.tapar(pas); h.lavado(pas, DORADO, .80, .7, (.6, .5), 1.5, .3, luz=(74, 44, 48)); h.lavado(np.vstack([np.linspace((18, 64), (174, 64), 40), np.linspace((170, 56), (24, 57), 40)]), CARAMELO, .34, .2, (0, 0), 1.2); h.linea(pas, 1.5, .3, (0, .02), crudo=True)
    h.linea(boca, 1.9, .2, (0, .01), crudo=True)
    for x, y in [(62, 44), (96, 38), (130, 44), (78, 56), (118, 57), (150, 54)]: h.linea([(x - 8, y + .8), (x, y - 1.2), (x + 8, y + .4)], .75, .4, alfa=.6)
    return h

def tresleches(S=4):
    h = Hoja(320, 214, S, 107, 1.4)
    h.lavado(elipse(166, 184, 140, 17), SOMBRA, .44, .2, (0, 0), 3, .2)
    pl = elipse(160, 164, 144, 33); h.tapar(pl); h.lavado(pl, SOMBRA, .16, .5, (1, 1), 1.6); h.linea(elipse(160, 164, 144, 33, 0, 360, 150, irr=.004, rnd=h.rnd), 1.7, .3, (0, .01), crudo=True); h.linea(elipse(160, 169, 143, 34, 6, 174, 90), 1.4, .3, crudo=True)
    ch = suave([(48, 162), (84, 146), (150, 142), (226, 146), (272, 160), (244, 180), (170, 187), (92, 182)], 1, True); h.lavado(ch, LECHE, .80, .5, (0, 0), 2.4); h.linea(ch, 1.0, .5, (.02, .06), alfa=.7, crudo=True)
    # bloque: frente y costado
    f = np.array([(70, 84), (196, 96), (196, 172), (70, 158)], float); c = np.array([(196, 96), (254, 70), (254, 140), (196, 172)], float); t = np.array([(70, 84), (130, 60), (254, 70), (196, 96)], float)
    for q in (f, c, t): h.tapar(q)
    h.lavado(f, MIGA, .74, .4, (.4, .4), 1.2, .5, nube=.4); h.lavado(c, DORADO, .62, .4, (.4, .4), 1.2, .5, nube=.4)
    h.lavado([(70, 138), (196, 151), (196, 172), (70, 158)], (236, 196, 132), .55, .1, (0, 0), 2)  # humedad de las leches
    poros(h, 78, 190, 108, 158, 46, 1.15); poros(h, 202, 248, 96, 148, 20, 1.1)
    h.linea([(70, 96), (70.4, 126), (70, 158)], 1.8, .2); h.linea([(196, 106), (196.4, 140), (196, 172)], 1.6, .2); h.linea([(254, 84), (254, 112), (254, 140)], 1.7, .2)
    h.linea([(70, 158), (132, 165.5), (196, 172)], 1.8, .3, (.01, .01)); h.linea([(196, 172), (226, 157), (254, 140)], 1.7, .3, (.01, .01))
    # crema batida
    cr = np.array([(66, 82), (72, 98), (86, 102), (100, 97), (116, 107), (134, 101), (150, 110), (168, 104), (184, 113), (199, 108), (212, 104), (226, 94), (242, 90), (257, 78), (258, 66), (238, 56), (206, 48), (170, 45), (132, 48), (98, 58), (76, 70)], float)
    q = suave(cr, 1, True); h.tapar(q); h.lavado(np.vstack([suave(cr[:14], 1), suave([(250, 66), (200, 86), (130, 82), (72, 82)], 1)]), (216, 222, 220), .55, .3, (0, 0), 1.6); h.linea(q, 1.7, .3, (0, .01), crudo=True)
    for p in ([(96, 72), (120, 62), (150, 64), (166, 76)], [(150, 84), (184, 78), (214, 80), (232, 70)], [(180, 56), (206, 58), (226, 66)], [(84, 86), (104, 84), (124, 90)]): h.linea(p, .95, .4, alfa=.7)
    fresa(h, 168, 44, 25, 10); menta(h, 146, 58, 26, 200)
    return h

def bizcocho(S=4):
    """Pan de esponja con una rebanada cortada."""
    h = Hoja(320, 214, S, 109, 1.4); cx, yt, yb, rx, ry, t1, t2 = 160, 82, 158, 122, 34, 12, 74
    E = lambda y, a, k=1: (cx + rx*k*math.cos(R(a)), y + ry*k*math.sin(R(a))); arco = lambda y, a, b, n=60, k=1: np.array([E(y, x, k) for x in np.linspace(a, b, n)])
    h.lavado(elipse(cx + 5, 184, 128, 18), SOMBRA, .46, .2, (0, 0), 3, .2)
    pap = elipse(cx, 172, 142, 34, irr=.015, rnd=h.rnd, n=120); h.tapar(pap); h.lavado(pap, (240, 232, 214), .30, .4, (0, 0), 1.6); h.linea(pap, 1.2, .4, (0, .02), crudo=True)
    izq = np.vstack([arco(yt, 180, t2, 60), arco(yb, t2, 180, 60)]); der = np.vstack([arco(yt, t1, 0, 10), arco(yb, 0, t1, 10)])
    top = np.vstack([arco(yt, t1, t2 - 360, 130), [(cx, yt)]]); cA = np.array([(cx, yt), E(yt, t1), E(yb, t1), (cx, yb)]); cB = np.array([(cx, yt), E(yt, t2), E(yb, t2), (cx, yb)])
    for q in (top, izq, der, cA, cB): h.tapar(q)
    h.lavado(izq, CARAMELO, .62, .5, (.5, .5), 1.6, .35); h.lavado(der, CARAMELO, .74, .4, (0, 0), 1)
    h.rayado(np.vstack([arco(yt + 6, 180, 150, 14), arco(yb, 150, 180, 14)]), -70, 4.4, .8, .5)
    for q, f in ((cA, .62), (cB, .84)): h.lavado(q, MIGA, f, .4, (0, 0), 1.2, .5, nube=.35)
    for P, n in ((t1, 30), (t2, 34)):
        for _ in range(n):
            k, v = h.rnd.uniform(.06, .94), h.rnd.uniform(.10, .92); p1 = E(yt, P); X, Y = cx + (p1[0]-cx)*k, yt + (p1[1]-yt)*k + (yb-yt)*v
            h.linea(elipse(X, Y, h.rnd.uniform(1, 2.6), h.rnd.uniform(.7, 1.5), 0, 300, 9), .7, 0, (0, 0), alfa=.75, crudo=True)
    h.linea([(cx, yt), (cx + .4, 120), (cx, yb)], 1.5)
    for P in (t1, t2): h.linea([E(yt, P), (E(yt, P)[0] + .4, (E(yt, P)[1]+E(yb, P)[1])/2), E(yb, P)], 1.8); h.linea([(cx, yb), ((cx+E(yb, P)[0])/2, (yb+E(yb, P)[1])/2), E(yb, P)], 1.5)
    h.linea([(cx - rx, yt), (cx - rx - .5, 120), (cx - rx, yb)], 1.9); h.linea([(cx + rx, yt), (cx + rx + .5, 120), (cx + rx, yb)], 1.8)
    h.linea(arco(yb, 180, t2, 60), 1.9, .3, crudo=True); h.linea(arco(yb, t1, 0, 12), 1.7, .1, (0, 0), crudo=True)
    h.lavado(top, DORADO, .86, .6, (.8, .6), 1.8, .3, luz=(cx - 44, yt - 8, 70)); h.linea(arco(yt, t1, t2 - 360, 150), 1.9, .3, (.01, .01), crudo=True)
    for P in (t1, t2): h.linea([(cx, yt), ((cx+E(yt, P)[0])/2, (yt+E(yt, P)[1])/2), E(yt, P)], 1.5)
    for _ in range(60):  # azúcar glas
        a, u = h.rnd.uniform(95, 360), h.rnd.uniform(.1, .92); X, Y = E(yt, a, u); h.punto(X, Y, h.rnd.uniform(.5, 1.0), .40)
    # rebanada servida
    return h

def angel(S=4):
    """Pastel ángel, de rosca."""
    h = Hoja(320, 220, S, 113, 1.4); cx = 160
    h.lavado(elipse(cx + 4, 194, 122, 16), SOMBRA, .46, .2, (0, 0), 3, .2)
    pared = np.vstack([elipse(cx, 78, 116, 34, 180, 0, 90), elipse(cx, 172, 100, 27, 0, 180, 90)]); h.tapar(pared); h.lavado(pared, (240, 206, 150), .72, .6, (.8, .8), 1.8, .4)
    degrade(h, pared, CARAMELO, .55, cx, cx + 118)
    for a in range(12, 180, 14):
        x0, y0 = cx + 116*math.cos(R(a)), 78 + 34*math.sin(R(a)); x1, y1 = cx + 100*math.cos(R(a)), 172 + 27*math.sin(R(a))
        h.linea([(x0 + (x1-x0)*k, y0 + (y1-y0)*k) for k in (.10, .5, .92)], .9, .5, (.1, .3), alfa=.7)
    h.linea([(cx - 116, 78), (cx - 109, 126), (cx - 100, 172)], 1.9, .3); h.linea([(cx + 116, 78), (cx + 109, 126), (cx + 100, 172)], 1.9, .3); h.linea(elipse(cx, 172, 100, 27, 178, 2, 90), 1.9, .4, (.02, .02), crudo=True)
    bor = elipse(cx, 72, 117, 40, irr=.012, rnd=h.rnd, n=150); h.tapar(bor); h.lavado(bor, (246, 220, 168), .70, .6, (.6, .5), 1.8, .4, luz=(cx - 40, 58, 74)); h.linea(bor, 1.9, .3, (0, .01), crudo=True)
    hu = elipse(cx, 74, 33, 12); h.tapar(hu); h.lavado(hu, CARAMELO, .80, .3, (0, 0), 1); h.rayado(hu, -60, 3, .9, .7); h.linea(hu, 1.7, .2, (0, .02), crudo=True)
    for x, y, a in [(82, 62, 10), (116, 48, -4), (206, 50, 8), (236, 70, -6), (196, 96, 6), (120, 98, -8), (74, 80, 4)]: h.linea([(x - 11, y + a*.12), (x, y - 2), (x + 11, y - a*.12)], .9, .5, alfa=.6)
    for _ in range(46): a, u = h.rnd.uniform(0, 360), h.rnd.uniform(.38, .95); h.punto(cx + 114*u*math.cos(R(a)), 70 + 37*u*math.sin(R(a)), h.rnd.uniform(.5, 1), .35)
    frambuesa(h, 104, 178, 12.5); frambuesa(h, 84, 186, 12); arandano(h, 126, 190, 9.500); menta(h, 98, 192, 20, 150)
    return h

# ---------- lo que sale mal (150 x 92, como las galletas) ----------
def _perfil(h, techo, xi=20, xd=130, yb=74, col=DORADO, f=.78, lado=CARAMELO, sombra=True):
    """Pastel visto de frente: 'techo' son los puntos de arriba, de izquierda a derecha."""
    if sombra: h.lavado(elipse(78, yb + 3, 62, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    t = suave(techo, .8); p = np.vstack([t, [(xd - 1, yb - 3), (xd - 4, yb)], [(xi + 4, yb), (xi + 1, yb - 3)]])
    h.tapar(p); h.lavado(p, col, f, .6, (.5, .4), 1.2, .35); return t, p
def _borde(h, t, p, xi=20, xd=130, yb=74):
    h.linea(np.vstack([t[-1:], [(xd - .5, yb - 14), (xd - 1, yb - 3), (xd - 5, yb), (75, yb + .6), (xi + 5, yb), (xi + 1, yb - 3), (xi + .5, yb - 14)], t[:1]]), 1.6, .12, (.01, .01)); h.linea(t, 1.8, .2, (.01, .01), crudo=True)

def p_hundido(S=5):
    h = Hoja(150, 92, S, 121, 1.15); t, p = _perfil(h, [(20, 40), (24, 32), (36, 29), (48, 34), (60, 46), (75, 51), (90, 46), (102, 34), (114, 29), (126, 32), (130, 40)])
    fondo = suave([(36, 29), (52, 24), (75, 22), (98, 24), (114, 29), (102, 34), (90, 46), (75, 51), (60, 46), (48, 34)], .8, True); h.tapar(fondo); h.lavado(fondo, CARAMELO, .72, .4, (0, 0), 1); h.rayado(np.vstack([suave([(52, 36), (62, 46), (75, 50), (90, 45), (100, 34)], .8), [(75, 32)]]), -50, 3, .8, .7)
    h.linea(suave([(36, 29), (52, 24), (75, 22), (98, 24), (114, 29)], .8), 1.5, .2, (.02, .02), crudo=True); poros(h, 28, 122, 56, 70, 18); _borde(h, t, p)
    h.linea([(75, 4), (75.4, 10), (75, 17)], 1.4, .1, (0, 0)); h.linea([(70.5, 12.5), (75, 18), (79.5, 12.5)], 1.4, .1, (0, 0)); return h
def p_volcan(S=5):
    h = Hoja(150, 92, S, 123, 1.15); t, p = _perfil(h, [(20, 46), (26, 38), (42, 31), (58, 20), (75, 11), (92, 20), (108, 31), (124, 38), (130, 46)])
    h.lavado(np.vstack([suave([(42, 31), (58, 20), (75, 11), (92, 20), (108, 31)], .8), suave([(104, 36), (75, 26), (46, 36)], .8)]), CARAMELO, .55, .3, (0, 0), 1.2)
    g = suave([(66, 14), (71, 24), (67, 33), (74, 42), (78, 32), (75, 24), (80, 15), (75, 11)], .7, True); h.tapar(g); h.lavado(g, CRUDO, .85, .3, (0, 0), .7); h.linea(g, 1.3, .2, (0, .02), crudo=True)
    h.linea([(52, 24), (56, 31), (53, 38)], 1.0, .2); h.linea([(97, 23), (93, 31), (97, 39)], 1.0, .2); poros(h, 28, 122, 54, 70, 18); _borde(h, t, p); return h
def p_crudo(S=5):
    h = Hoja(150, 92, S, 125, 1.15); t, p = _perfil(h, [(20, 36), (26, 28), (46, 25), (75, 27), (104, 25), (124, 28), (130, 36)], col=MIGA, f=.86)
    h.lavado(np.vstack([t, suave([(130, 42), (122, 33), (104, 31), (75, 33), (46, 31), (28, 33), (20, 42)], .8)]), CARAMELO, .72, .2, (0, 0), .8); poros(h, 25, 46, 40, 70, 13, 1.1); poros(h, 104, 126, 40, 70, 13, 1.1)
    c = suave([(50, 46), (60, 37), (75, 35), (91, 37), (101, 47), (98, 60), (88, 70), (75, 72), (61, 70), (52, 60)], .8, True); h.tapar(c); h.lavado(c, (236, 190, 112), .80, .7, (0, 0), 1, .2, luz=(68, 46, 20)); h.linea(c, 1.2, .3, (0, .03), crudo=True)
    h.linea([(60, 50), (72, 53), (88, 50)], .9, .3, alfa=.8); h.linea([(62, 60), (76, 63), (90, 59)], .9, .3, alfa=.8); _borde(h, t, p)
    q = suave([(70, 73), (68, 80), (72, 85), (77, 84), (79, 78), (78, 73)], .7, True); h.tapar(q); h.lavado(q, (236, 190, 112), .8, .5, (0, 0), .5); h.linea(q, 1.2, .1, (0, .02), crudo=True); return h
def p_tostado(S=5):
    h = Hoja(150, 92, S, 127, 1.15); t, p = _perfil(h, [(20, 40), (26, 33), (46, 30), (75, 29), (104, 30), (124, 33), (130, 40)], col=(196, 132, 74), f=.86)
    h.lavado(np.vstack([t, suave([(130, 52), (120, 43), (100, 40), (75, 40), (50, 40), (30, 43), (20, 52)], .8)]), QUEMADO, .82, .3, (0, 0), 1); h.lavado([(20, 40), (30, 40), (30, 74), (21, 74)], QUEMADO, .60, .2, (0, 0), 1); h.lavado([(130, 40), (120, 40), (120, 74), (129, 74)], QUEMADO, .60, .2, (0, 0), 1)
    h.rayado(np.vstack([t, suave([(130, 46), (100, 38), (50, 38), (20, 46)], .8)]), -50, 2.8, .8, .6); poros(h, 34, 116, 50, 70, 18); _borde(h, t, p)
    for x in (56, 75, 94): h.linea([(x, 24), (x + 3, 18), (x - 1, 12), (x + 2, 5)], 1.0, .2, alfa=.7)
    return h
def p_pegado(S=5):
    h = Hoja(150, 92, S, 129, 1.15); h.lavado(elipse(78, 80, 64, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    m = np.vstack([elipse(48, 44, 40, 13, 180, 0, 50), elipse(48, 68, 35, 10.500, 0, 180, 50)]); h.tapar(m); h.lavado(m, METAL, .52, .6, (.5, .5), 1.2); h.linea(elipse(48, 68, 35, 10.500, 178, 2, 50), 1.7, .2, (.02, .02), crudo=True); h.linea([(8, 44), (10.500, 56), (13, 68)], 1.6, .1); h.linea([(88, 44), (85.500, 56), (83, 68)], 1.6, .1)
    b = elipse(48, 44, 40, 13); h.tapar(b); h.lavado(b, METAL, .44, .4, (0, 0), .8); i_ = elipse(48, 47, 35, 9.500); h.lavado(i_, SOMBRA, .40, .2, (0, 0), .8)
    for pts in ([(24, 46), (32, 42), (44, 44), (50, 49), (40, 53), (28, 51)], [(54, 42), (66, 41), (74, 46), (66, 51), (57, 48)]): q = suave(pts, .7, True); h.tapar(q); h.lavado(q, DORADO, .85, .5, (0, 0), .8); h.linea(q, 1.2, .3, (0, .02), crudo=True); poros(h, min(a for a, _ in pts) + 4, max(a for a, _ in pts) - 4, 44, 49, 4)
    h.linea(b, 1.7, .15, (0, .01), crudo=True)
    c = suave([(98, 74), (97, 56), (102, 48), (112, 50), (117, 44), (126, 47), (133, 42), (141, 48), (142, 62), (140, 75), (120, 77)], .8, True); h.tapar(c); h.lavado(c, MIGA, .88, .5, (.4, .4), 1, .4); h.lavado([(98, 66), (142, 66), (141, 76), (98, 75)], CARAMELO, .5, .2, (0, 0), .8); poros(h, 103, 137, 52, 64, 12); h.linea(c, 1.6, .2, (0, .02), crudo=True)
    for x, y in [(92, 80), (88, 85), (98, 84)]: e = elipse(x, y, 1.9, 1.5, irr=.15, rnd=h.rnd); h.tapar(e); h.lavado(e, DORADO, .8, .3, (0, 0), .3); h.linea(e, .8, .05, (0, 0), crudo=True)
    return h
def p_apretado(S=5):
    h = Hoja(150, 92, S, 131, 1.15); t, p = _perfil(h, [(20, 56), (25, 51), (46, 49), (75, 50), (104, 49), (125, 51), (130, 56)], col=(222, 178, 112), f=.92)
    h.lavado(np.vstack([t, suave([(130, 60), (104, 54), (75, 55), (46, 54), (20, 60)], .8)]), CARAMELO, .6, .2, (0, 0), .8)
    for _ in range(70): h.punto(h.rnd.uniform(25, 125), h.rnd.uniform(58, 71), h.rnd.uniform(.4, .8), .6)
    _borde(h, t, p)
    s = suave([(20, 46), (20, 34), (27, 26), (46, 23), (75, 22), (104, 23), (123, 26), (130, 34), (130, 46)], .8); n = len(s); k = 0
    while k < n - 6: h.linea(s[k:k+7], 1.1, .05, (0, 0), alfa=.75, crudo=True); k += 12
    return h
