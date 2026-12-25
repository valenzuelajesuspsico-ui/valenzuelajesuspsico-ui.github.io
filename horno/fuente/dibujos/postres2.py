"""Los otros postres de horno de su recetario."""
import math, numpy as np
from trazo import *
from postres import fresa, frambuesa, arandano, menta, merengue
from pasteles2 import degrade, poros, lados, DORADO, CARAMELO, QUEMADO, CRUDO, SOMBRA, MIEL, METAL, MIGA
AMBAR, CREMA, BARRO, NARANJA, MANZANA, PINA, PILON = (188, 104, 40), (250, 226, 170), (196, 112, 78), (232, 142, 62), (212, 84, 72), (250, 208, 92), (140, 82, 44)
R = math.radians

def plato(h, cx, cy, rx, ry, col=SOMBRA, f=.16):
    p = elipse(cx, cy, rx, ry); h.tapar(p); h.lavado(p, col, f, .5, (1, 1), 1.6); h.linea(elipse(cx, cy, rx, ry, 0, 360, 150, irr=.004, rnd=h.rnd), 1.7, .3, (0, .01), crudo=True); h.linea(elipse(cx, cy + 5, rx - 1, ry + 1, 6, 174, 90), 1.4, .3, crudo=True)

def flan(S=4):
    h = Hoja(320, 206, S, 201, 1.4); cx = 160; h.lavado(elipse(cx + 6, 178, 140, 16), SOMBRA, .44, .2, (0, 0), 3, .2); plato(h, cx, 156, 144, 34)
    ch = suave([(48, 154), (70, 138), (120, 132), (200, 132), (256, 140), (274, 156), (250, 172), (196, 180), (120, 179), (66, 170)], 1, True); h.lavado(ch, AMBAR, .72, .6, (0, 0), 2.2); h.linea(ch, 1.1, .4, (.02, .05), alfa=.8, crudo=True)
    p = lados(cx, 62, 150, 74, 92, 20, 24); h.tapar(p); h.lavado(p, CREMA, .92, .5, (.6, .6), 1.6, .25, nube=.3); degrade(h, p, (214, 158, 92), .55, cx - 20, cx + 94)
    h.linea([(cx - 74, 62), (cx - 85, 106), (cx - 92, 150)], 1.9, .25); h.linea([(cx + 74, 62), (cx + 85, 106), (cx + 92, 150)], 1.9, .25); h.linea(elipse(cx, 150, 92, 24, 178, 2, 90), 1.9, .3, (.02, .02), crudo=True)
    gotas = [(168, 9, 34), (140, 8, 58), (112, 8, 30), (82, 9, 66), (52, 8, 28), (24, 8, 46)]
    u = np.linspace(180, 0, 180); f = np.array([(cx + (74 + 4*k)*math.cos(R(a)), 62 + 20*math.sin(R(a)) + b) for a in u for b in [6 + sum(l*max(0, 1 - abs((a - c)/w)**3) for c, w, l in gotas)] for k in [b/20]])
    q = np.vstack([f, elipse(cx, 62, 74, 20, 0, -180, 90)]); h.tapar(q); h.lavado(q, AMBAR, .92, .6, (.6, .6), 1.4, .2, luz=(cx - 26, 54, 40), nube=.3); h.linea(f, 1.6, .25, (.02, .02), crudo=True); h.linea(elipse(cx, 62, 74, 20, 180, 360, 90), 1.9, .3, (.01, .01), crudo=True)
    b = suave([(118, 60), (132, 50), (156, 47), (160, 51), (138, 56), (126, 64)], .8, True); h.tapar(b); h.lavado(b, AMBAR, .25, .1, (0, 0), .5)
    return h

def jericalla(S=4):
    h = Hoja(320, 190, S, 203, 1.4); h.lavado(elipse(162, 164, 140, 15), SOMBRA, .46, .2, (0, 0), 3, .2)
    for cx, cy, k in ((92, 58, 1.0), (222, 72, 1.10)):
        rx, ry, al = 66*k, 21*k, 66*k; p = lados(cx, cy, cy + al, rx, 50*k, ry, 15*k); h.tapar(p); h.lavado(p, BARRO, .74, .6, (.7, .7), 1.6, .3); degrade(h, p, (120, 60, 44), .55, cx - 10, cx + rx)
        h.linea([(cx - rx, cy), (cx - 60*k, cy + al*.5), (cx - 50*k, cy + al)], 1.8, .2); h.linea([(cx + rx, cy), (cx + 60*k, cy + al*.5), (cx + 50*k, cy + al)], 1.8, .2); h.linea(elipse(cx, cy + al, 50*k, 15*k, 178, 2, 60), 1.9, .3, (.02, .02), crudo=True)
        h.linea(elipse(cx, cy + 12*k, rx*.97, ry, 14, 166, 60), 1.0, .3, alfa=.7, crudo=True)
        b = elipse(cx, cy, rx, ry); h.tapar(b); h.lavado(b, BARRO, .62, .5, (0, 0), 1); h.linea(b, 1.9, .2, (0, .01), crudo=True)
        d = elipse(cx, cy + 1, rx - 7*k, ry - 4.5*k); h.tapar(d); h.lavado(d, CREMA, .94, .4, (0, 0), 1, nube=.25)
        for (x, y, a, c, r) in [(-18, -3, 24, 7, -8), (20, 2, 20, 6, 6), (0, 8, 15, 4, 0), (-36, 4, 10, 4, 10), (38, -4, 9, 3.6, -8)]:
            m = elipse(cx + x*k, cy + y*k, a*k, c*k, rot=r, irr=.10, rnd=h.rnd); h.lavado(m, QUEMADO, .78, .5, (0, 0), 1.6, .3)
        h.linea(d, 1.3, .25, (0, .02), crudo=True)
    for x0, y0, ro in ((268, 168, -14), (264, 176, -9)):  # canela
        c, s_ = math.cos(R(ro)), math.sin(R(ro)); T = lambda a, b: (x0 + a*c - b*s_, y0 + a*s_ + b*c); q = np.array([T(-46, -4), T(0, -4.6), T(40, -4), T(40, 4), T(0, 4.4), T(-46, 4)]); h.tapar(q); h.lavado(q, PILON, .82, .5, (0, 0), .8); h.linea(np.vstack([q, q[:1]]), 1.4, .2, (0, 0)); h.linea([T(-42, 0), T(0, .4), T(36, 0)], .8, .2, alfa=.7)
    return h

def crujiente(S=4):
    h = Hoja(320, 196, S, 207, 1.4); h.lavado(elipse(160, 172, 134, 15), SOMBRA, .44, .2, (0, 0), 3, .2)
    def alm(x, y, t, ro):
        c, s_ = math.cos(R(ro)), math.sin(R(ro)); T = lambda a, b: (x + t*(a*c - b*s_), y + t*(a*s_ + b*c)); q = suave([T(-1.25, 0), T(-.5, -.52), T(.35, -.5), T(1.05, 0), T(.35, .5), T(-.5, .52)], .8, True)
        h.tapar(q); h.lavado(q, (176, 108, 62), .88, .5, (.4, .3), .8, .3, luz=(T(-.2, -.2)[0], T(-.2, -.2)[1], t*.7)); h.linea(q, 1.4, .15, (0, .01), crudo=True)
        for b in (-.24, 0, .24): h.linea([T(-.8, b*.6), T(0, b*1.2), T(.7, b*.6)], .65, .1, alfa=.7)
    def pieza(pts, als, g=9):
        v = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0)/L, (x1 - x0)/L; v.append((x0, y0))
            for k in sorted(h.rnd.uniform(.2, .8) for _ in range(2 if L > 50 else 1)): d = h.rnd.uniform(-5.5, 5.5); v.append((x0 + (x1-x0)*k + nx*d, y0 + (y1-y0)*k + ny*d))
        p = np.array(v, float); b = p + np.array([0, g]); h.tapar(b); h.lavado(b, AMBAR, .85, .4, (0, 0), .8); h.linea(np.vstack([b, b[:1]]), 1.5, .2, (0, 0), crudo=False) if False else None
        for a0, a1 in zip(b, np.roll(b, -1, 0)): h.linea([a0, (a0 + a1)/2 + .4, a1], 1.5, .2, (0, 0))
        for a0 in p: h.linea([a0, a0 + [0, g*.5], a0 + [0, g]], 1.3, .1, (0, 0))
        h.tapar(p); h.lavado(p, MIEL, .90, .6, (.4, .4), 1.6, .25, luz=(p[:, 0].mean() - 16, p[:, 1].mean() - 10, 40), nube=.35)
        for x, y, t, r in als: alm(x, y, t, r)
        for a0, a1 in zip(p, np.roll(p, -1, 0)): h.linea([a0, (a0 + a1)/2 + .5, a1], 1.8, .25, (0, 0))
    pieza([(36, 70), (112, 34), (176, 60), (150, 112), (70, 124)], [(80, 78, 17, -20), (122, 62, 16, 30), (112, 96, 16, 4), (66, 104, 13, 62)])
    pieza([(170, 40), (238, 26), (290, 70), (258, 116), (186, 106)], [(214, 58, 17, 14), (254, 70, 16, -40), (212, 90, 15, -8)])
    pieza([(94, 122), (160, 100), (232, 122), (214, 160), (126, 164)], [(136, 130, 17, 8), (182, 128, 17, -24), (166, 150, 13, 16)])
    return h

def quebrada(S=4):
    """Base de pay vacía, picada con tenedor."""
    h = Hoja(320, 188, S, 211, 1.4); cx, cy = 160, 82; N = 30
    on = lambda a, k=.022: 1 + k*math.cos(R(a*N)); base = lambda a: (cx + 108*math.cos(R(a)), cy + 40 + 38*math.sin(R(a)))
    h.lavado(elipse(cx + 4, 158, 122, 17), SOMBRA, .44, .2, (0, 0), 3, .2)
    pared = np.vstack([[(cx + 136*on(a)*math.cos(R(a)), cy + 50*on(a)*math.sin(R(a))) for a in np.linspace(0, 180, 120)], [base(a) for a in np.linspace(180, 0, 90)]]); h.tapar(pared); h.lavado(pared, DORADO, .78, .6, (.8, 1), 1.6, .3); degrade(h, pared, CARAMELO, .6, cx - 10, cx + 134)
    for i in range(N + 1):
        a = 360/N*(i + .5)
        if 2 < a < 178: x0, y0 = cx + 136*on(a)*math.cos(R(a)), cy + 50*on(a)*math.sin(R(a)); x1, y1 = base(a); h.linea([(x0, y0), (x0*.6 + x1*.4 + (1.6 if x0 > cx else -1.6), y0*.55 + y1*.45), (x1, y1)], 1.25, .2, (.02, .2))
    h.linea([base(a) for a in np.linspace(181, -1, 90)], 1.9, .4, crudo=True); h.linea([(cx - 137, cy), (cx - 128, cy + 20), (cx - 108, cy + 40)], 1.8, .3); h.linea([(cx + 137, cy), (cx + 128, cy + 20), (cx + 108, cy + 40)], 1.8, .3)
    aro = np.array([(cx + 136*on(a)*math.cos(R(a)), cy + 50*on(a)*math.sin(R(a))) for a in np.linspace(0, 360, 361)]); h.tapar(aro); h.lavado(aro, MIEL, .70, .55, (1, .8), 1.4, .3); h.linea(aro, 1.8, .25, (.01, .01), crudo=True)
    d = elipse(cx, cy, 116, 38, irr=.006, rnd=h.rnd, n=160); h.tapar(d); h.lavado(d, DORADO, .66, .5, (0, 0), 1.6, .4); h.lavado(np.vstack([elipse(cx, cy, 116, 38, 180, 360, 80), elipse(cx, cy + 12, 104, 32, 360, 180, 80)]), CARAMELO, .55, .2, (0, 0), 1.6); h.linea(d, 1.3, .3, (.02, .03), crudo=True)
    h.linea(elipse(cx, cy + 12, 104, 30, 186, 354, 80), 1.0, .4, alfa=.7, crudo=True)
    for f, n, o in ((.30, 5, 10), (.60, 9, 0), (.84, 12, 14)):
        for i in range(n):
            a = 360/n*i + o; X, Y = cx + 100*f*math.cos(R(a)), cy + 9 + 27*f*math.sin(R(a))
            if Y > cy - 12: [h.punto(X + k*3.4 - 3.4, Y, 1.05, .8) for k in range(3)]
    return h

def merengues(S=4):
    h = Hoja(320, 196, S, 213, 1.4); h.lavado(elipse(160, 172, 134, 13), SOMBRA, .42, .2, (0, 0), 3, .2)
    for x, y, t in ((160, 108, 40), (72, 142, 52), (166, 152, 54), (258, 144, 50)): merengue(h, x, y, t)
    return h

def capirotada(S=4):
    h = Hoja(320, 196, S, 217, 1.4); cx = 160; h.lavado(elipse(cx + 4, 172, 128, 16), SOMBRA, .46, .2, (0, 0), 3, .2)
    p = lados(cx, 84, 150, 136, 104, 40, 26); h.tapar(p); h.lavado(p, BARRO, .78, .6, (.7, .7), 1.8, .3); degrade(h, p, (120, 60, 44), .55, cx - 20, cx + 134)
    h.linea([(cx - 136, 84), (cx - 121, 118), (cx - 104, 150)], 1.9, .25); h.linea([(cx + 136, 84), (cx + 121, 118), (cx + 104, 150)], 1.9, .25); h.linea(elipse(cx, 150, 104, 26, 178, 2, 90), 1.9, .3, (.02, .02), crudo=True)
    for i in range(9): x = cx - 96 + i*24; y = 128 + 14*math.sqrt(max(0, 1 - ((x - cx)/128)**2)); h.linea([(x - 6, y), (x, y - 5), (x + 6, y)], 1.0, .1, alfa=.75)
    b = elipse(cx, 84, 136, 40); h.tapar(b); h.lavado(b, BARRO, .66, .5, (0, 0), 1); h.linea(b, 1.9, .2, (0, .01), crudo=True); d = elipse(cx, 85, 124, 33); h.tapar(d); h.lavado(d, PILON, .82, .4, (0, 0), 1.2); h.linea(d, 1.2, .3, (0, .02), crudo=True)
    for x, y, a, c, r in [(92, 74, 34, 14, -14), (150, 66, 35, 13.5, 6), (210, 70, 34, 14, 12), (72, 92, 31, 12.5, 8), (126, 90, 36, 14.500, -8), (188, 90, 36, 14.500, 5), (244, 88, 29, 12, -12), (156, 107, 38, 11.500, 0), (100, 107, 27, 9, 6), (212, 107, 29, 9.500, -6)]:
        g = elipse(x, y + 4, a, c, rot=r); h.tapar(g); h.lavado(g, CARAMELO, .85, .4, (0, 0), .8); h.linea(elipse(x, y + 4, a, c, 0, 180, 40, rot=r), 1.3, .2, (0, 0), crudo=True)
        q = elipse(x, y, a, c, rot=r, irr=.025, rnd=h.rnd); h.tapar(q); h.lavado(q, DORADO, .88, .7, (.4, .4), 1.2, .4, luz=(x - 6, y - 3, a*.6)); h.linea(q, 1.5, .2, (0, .01), crudo=True); poros(h, x - a*.5, x + a*.5, y - c*.4, y + c*.4, 5, 1.2)
    for x, y in [(112, 80), (170, 80), (226, 84), (140, 100), (86, 100), (196, 102), (170, 58), (112, 62)]:  # pasas
        q = elipse(x, y, 4.6, 3.4, rot=h.rnd.uniform(0, 90), irr=.08, rnd=h.rnd); h.tapar(q); h.lavado(q, (92, 56, 66), .92, .4, (0, 0), .4); h.linea(q, 1.0, .1, (0, 0), crudo=True)
    for _ in range(24):  # queso
        x, y = h.rnd.uniform(74, 246), h.rnd.uniform(60, 110)
        if ((x - cx)/118)**2 + ((y - 85)/28)**2 < 1: q = caja(x, y, h.rnd.uniform(5, 8), h.rnd.uniform(3.5, 5), 1.2, 3); h.tapar(q); h.lavado(q, CREMA, .30, .3, (0, 0), .3); h.linea(q, .9, .15, (0, 0), crudo=True)
    return h

def calabaza(S=4):
    h = Hoja(320, 200, S, 219, 1.4); h.lavado(elipse(164, 176, 138, 15), SOMBRA, .44, .2, (0, 0), 3, .2); plato(h, 160, 154, 146, 34)
    ch = suave([(44, 154), (80, 138), (160, 132), (240, 138), (276, 154), (240, 172), (160, 180), (80, 172)], 1, True); h.lavado(ch, PILON, .78, .6, (0, 0), 2.2); h.linea(ch, 1.1, .4, (.02, .05), alfa=.8, crudo=True)
    cx, cy = 160, 96
    sil = suave([(cx - 6, 40), (cx - 44, 30), (cx - 88, 40), (cx - 112, 76), (cx - 108, 120), (cx - 78, 152), (cx - 34, 162), (cx, 160), (cx + 34, 162), (cx + 78, 152), (cx + 108, 120), (cx + 112, 76), (cx + 88, 40), (cx + 44, 30), (cx + 6, 40)], 1, True)
    h.tapar(sil); h.lavado(sil, NARANJA, .92, .6, (.7, .7), 2, .3, luz=(cx - 46, 74, 60), nube=.35); degrade(h, sil, PILON, .42, cx - 10, cx + 112)
    for k, w in ((-.80, 1.3), (-.46, 1.4), (0, 1.5), (.46, 1.4), (.80, 1.3)):
        X = [cx + 112*k*f for f in (.42, .92, 1.0, .88, .50)]; h.linea(list(zip(X, (42, 66, 98, 132, 160))), w, .3, (.05, .1), alfa=.9)
    h.linea(sil, 2.0, .25, (0, .01), crudo=True)
    got = [(-86, 8, 20), (-62, 9, 52), (-36, 8, 28), (-10, 9, 64), (18, 8, 30), (44, 9, 48), (70, 8, 22), (90, 7, 34)]
    us = np.linspace(-98, 98, 160); inf = [(cx + u, 56 + 8*math.cos(u/98*1.5) - 8 + sum(l*max(0, 1 - abs((u - c)/w)**3) for c, w, l in got)) for u in us]
    q = np.vstack([inf, suave([(cx + 98, 50), (cx + 84, 38), (cx + 44, 31), (cx + 8, 40), (cx - 8, 40), (cx - 44, 31), (cx - 84, 38), (cx - 98, 50)], 1)]); h.tapar(q); h.lavado(q, PILON, .94, .5, (.4, .4), 1.2, .2, luz=(cx - 50, 44, 34), nube=.3); h.linea(np.array(inf), 1.6, .25, (.02, .02), crudo=True); h.linea(suave([(cx + 98, 50), (cx + 84, 38), (cx + 44, 31), (cx + 8, 40), (cx - 8, 40), (cx - 44, 31), (cx - 84, 38), (cx - 98, 50)], 1), 1.9, .2, (0, 0), crudo=True)
    t = suave([(cx - 10, 42), (cx - 8, 26), (cx - 14, 12), (cx + 2, 8), (cx + 10, 14), (cx + 8, 28), (cx + 12, 42)], .8, True); h.tapar(t); h.lavado(t, (128, 134, 92), .85, .5, (.3, .3), .8); h.linea(t, 1.7, .2, (0, .01), crudo=True); h.linea([(cx - 2, 14), (cx, 26), (cx + 1, 38)], 1.0, .2)
    return h

def manzanas(S=4):
    h = Hoja(320, 196, S, 223, 1.4); cx = 160; h.lavado(elipse(cx + 4, 174, 130, 15), SOMBRA, .46, .2, (0, 0), 3, .2)
    p = lados(cx, 116, 158, 138, 118, 34, 24); h.tapar(p); h.lavado(p, METAL, .42, .6, (.7, .7), 1.6); degrade(h, p, SOMBRA, .7, cx - 20, cx + 136)
    b = elipse(cx, 116, 138, 34); h.tapar(b); h.lavado(b, METAL, .30, .4, (0, 0), 1); d = elipse(cx, 118, 126, 27); h.tapar(d); h.lavado(d, AMBAR, .86, .5, (0, 0), 1.4); h.linea(d, 1.1, .3, (0, .02), alfa=.8, crudo=True); h.linea(elipse(cx, 116, 138, 34, 180, 360, 90), 1.9, .2, (.01, .01), crudo=True)
    for x, y, r in ((106, 74, 36), (214, 74, 36), (160, 92, 41)):
        q = suave([(x - r*.12, y - r*.72), (x - r*.55, y - r*.92), (x - r*1.02, y - r*.30), (x - r*.92, y + r*.42), (x - r*.44, y + r*.86), (x, y + r*.78), (x + r*.44, y + r*.86), (x + r*.92, y + r*.42), (x + r*1.02, y - r*.30), (x + r*.55, y - r*.92), (x + r*.12, y - r*.72)], .9, True)
        h.tapar(q); h.lavado(q, (214, 82, 70), .90, .6, (.6, .6), 1.8, .3, luz=(x - r*.38, y - r*.25, r*.85), nube=.35); degrade(h, q, (150, 40, 44), .5, x - r*.2, x + r)
        c_ = suave([(x - r*.52, y - r*.74), (x - r*.5, y - r*.30), (x - r*.36, y - r*.12), (x - r*.24, y - r*.42), (x - r*.06, y + r*.16), (x + r*.10, y - r*.36), (x + r*.30, y - r*.08), (x + r*.46, y - r*.42), (x + r*.52, y - r*.74), (x, y - r*.60)], .8, True); h.lavado(c_, AMBAR, .92, .6, (0, 0), 1); h.linea(q, 1.9, .25, (0, .01), crudo=True)
        o = elipse(x, y - r*.72, r*.30, r*.13); h.tapar(o); h.lavado(o, PILON, .92, .4, (0, 0), .5); h.linea(o, 1.4, .1, (0, .01), crudo=True); h.linea([(x, y - r*.70), (x + r*.05, y - r*.98), (x + r*.16, y - r*1.22)], 3.0, .1, (.02, .1)); menta(h, x + r*.10, y - r*1.02, r*.46, -24)
        h.linea([(x - r*.70, y - r*.2), (x - r*.74, y + r*.1), (x - r*.62, y + r*.4)], 1.0, .2, alfa=.6); h.linea([(x + r*.30, y - r*.5), (x + r*.55, y - r*.1), (x + r*.5, y + r*.4)], .9, .2, alfa=.6)
    fr = np.vstack([elipse(cx, 118, 126, 27, 180, 0, 90), elipse(cx, 116, 138, 34, 0, 180, 90)]); h.tapar(fr); h.lavado(fr, METAL, .30, .4, (0, 0), 1); fr2 = np.vstack([elipse(cx, 116, 138, 34, 180, 0, 90), elipse(cx, 158, 118, 24, 0, 180, 90)]); h.tapar(fr2); h.lavado(fr2, METAL, .42, .6, (.7, .7), 1.6); degrade(h, fr2, SOMBRA, .7, cx - 20, cx + 136)
    h.linea(elipse(cx, 118, 126, 27, 178, 2, 90), 1.2, .2, (.01, .01), crudo=True); h.linea(elipse(cx, 116, 138, 34, 180, 0, 90), 1.9, .2, (.01, .01), crudo=True); h.linea([(cx - 138, 116), (cx - 131, 140), (cx - 118, 158)], 1.9, .2); h.linea([(cx + 138, 116), (cx + 131, 140), (cx + 118, 158)], 1.9, .2); h.linea(elipse(cx, 158, 118, 24, 178, 2, 90), 1.9, .3, (.02, .02), crudo=True)
    return h

def pina(S=4):
    h = Hoja(320, 200, S, 227, 1.4); h.lavado(elipse(164, 176, 138, 15), SOMBRA, .44, .2, (0, 0), 3, .2); plato(h, 160, 154, 146, 34)
    ch = suave([(50, 154), (90, 140), (160, 136), (236, 142), (268, 156), (230, 172), (160, 178), (84, 170)], 1, True); h.lavado(ch, AMBAR, .66, .6, (0, 0), 2.2); h.linea(ch, 1.1, .4, (.02, .05), alfa=.8, crudo=True)
    def trozo(x, y, L, w, al, ro):
        c, s_ = math.cos(R(ro)), math.sin(R(ro)); T = lambda a, b: (x + a*c - b*s_, y + a*s_*.6 + b); fr = np.array([T(-L, 0), T(L, 0), T(L, al), T(-L, al)]); tp = np.array([T(-L, 0), (T(-L, 0)[0] + w, T(-L, 0)[1] - w*.62), (T(L, 0)[0] + w, T(L, 0)[1] - w*.62), T(L, 0)]); ld = np.array([T(L, 0), (T(L, 0)[0] + w, T(L, 0)[1] - w*.62), (T(L, al)[0] + w, T(L, al)[1] - w*.62), T(L, al)])
        for q, co, f in ((tp, PINA, .90), (fr, PINA, .96), (ld, MIEL, .96)): h.tapar(q); h.lavado(q, co, f, .5, (.4, .4), 1.4, .35, nube=.35)
        h.lavado(np.array([T(-L, 0), T(L, 0), T(L, al*.22), T(-L, al*.22)]), AMBAR, .70, .2, (0, 0), 1.6)
        for k in np.linspace(-.78, .78, 7): h.linea([T(L*k, al*.16), T(L*k + 1.5, al*.5), T(L*k, al*.86)], .95, .5, alfa=.75)
        for k in (-.6, -.1, .4): m = np.array([T(L*k, 0), (T(L*k, 0)[0] + w*.9, T(L*k, 0)[1] - w*.56), (T(L*(k + .16), 0)[0] + w*.9, T(L*(k + .16), 0)[1] - w*.56), T(L*(k + .16), 0)]); h.lavado(m, QUEMADO, .74, .4, (0, 0), 1)
        for q in (tp, fr, ld): h.linea(np.vstack([np.linspace(q[i], q[(i+1) % 4], 14) for i in range(4)]), 1.7, .25, (0, 0), crudo=True)
    trozo(104, 96, 54, 26, 34, -10); trozo(208, 92, 54, 26, 34, 10); trozo(152, 126, 62, 28, 36, 0); menta(h, 176, 106, 24, -20); menta(h, 172, 108, 22, 200); return h

def cuaderno(S=5):
    h = Hoja(150, 116, S, 231, 1.2); h.lavado(elipse(80, 104, 60, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    t = caja(30, 14, 96, 88, 6); h.tapar(t); h.lavado(t, (126, 178, 190), .80, .6, (.6, .6), 1.4, .3); h.linea(t, 1.8, .2, (0, .01), crudo=True); h.linea([(42, 15), (42.4, 58), (42, 101)], 1.2, .2)
    for y in range(24, 98, 12): h.linea(elipse(30, y, 6, 3.4, 60, 330, 24), 1.4, .1, (0, 0), crudo=True)
    e = caja(56, 30, 56, 30, 4); h.tapar(e); h.lavado(e, CREMA, .5, .4, (0, 0), .8); h.linea(e, 1.4, .15, (0, .01), crudo=True); h.linea([(64, 41), (84, 40.4), (104, 41)], 1.3, .4); h.linea([(64, 50), (80, 49.6), (94, 50)], 1.3, .4)
    c = suave([(84, 90), (72, 80), (73, 71), (80, 69), (84, 74), (88, 69), (95, 71), (96, 80)], .8, True); h.tapar(c); h.lavado(c, (224, 84, 84), .82, .5, (0, 0), .6); h.linea(c, 1.3, .1, (0, .01), crudo=True); return h

def termometro(S=5):
    h = Hoja(150, 122, S, 233, 1.2); cx, cy = 75, 56; h.lavado(elipse(78, 112, 34, 6), SOMBRA, .42, .1, (0, 0), 1.4)
    h.linea([(75, 12), (75, 6), (69, 3), (64, 8)], 2.0, .1, (0, .1)); pi = np.array([(66, 96), (84, 96), (92, 110), (58, 110)], float); h.tapar(pi); h.lavado(pi, METAL, .5, .5, (0, 0), .8); h.linea(np.vstack([np.linspace(pi[i], pi[(i+1) % 4], 12) for i in range(4)]), 1.6, .15, (0, 0), crudo=True)
    a = elipse(cx, cy, 45, 45); h.tapar(a); h.lavado(a, METAL, .5, .6, (.5, .5), 1); h.linea(a, 1.9, .15, (0, .01), crudo=True); b = elipse(cx, cy, 37, 37); h.tapar(b); h.linea(b, 1.3, .15, (0, .01), crudo=True)
    z = np.vstack([elipse(cx, cy, 34, 34, 250, 325, 30), elipse(cx, cy, 26, 26, 325, 250, 30)]); h.lavado(z, (240, 150, 84), .85, .4, (0, 0), .8)
    for i in range(11): t = R(150 + 24*i); r0 = 34; r1 = 27 if i % 2 == 0 else 30; h.linea([(cx + r0*math.cos(t), cy + r0*math.sin(t)), (cx + (r0+r1)/2*math.cos(t), cy + (r0+r1)/2*math.sin(t)), (cx + r1*math.cos(t), cy + r1*math.sin(t))], 1.4, 0, (0, 0))
    t = R(292); h.linea([(cx - 7*math.cos(t), cy - 7*math.sin(t)), (cx + 10*math.cos(t), cy + 10*math.sin(t)), (cx + 27*math.cos(t), cy + 27*math.sin(t))], 2.4, .05, (0, .5)); h.punto(cx, cy, 4); return h
