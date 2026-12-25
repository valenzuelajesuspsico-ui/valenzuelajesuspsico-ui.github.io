"""Lo que sale mal en tartas, flanes, choux y merengues (150 x 92)."""
import math, numpy as np
from trazo import *
from pasteles2 import degrade, poros, lados, DORADO, CARAMELO, QUEMADO, CRUDO, SOMBRA, MIEL, METAL, MIGA
AMBAR, CREMA, AGUA = (188, 104, 40), (250, 226, 170), (150, 200, 220); R = math.radians

def _molde(h, cx=75, yt=38, yb=66, rx=62, rb=50, ry=15):
    p = lados(cx, yt, yb, rx, rb, ry, ry*.78); h.tapar(p); h.lavado(p, METAL, .5, .6, (.5, .5), 1.1); degrade(h, p, SOMBRA, .6, cx, cx + rx)
    h.linea(elipse(cx, yb, rb, ry*.78, 178, 2, 60), 1.7, .2, (.02, .02), crudo=True); h.linea([(cx - rx, yt), (cx - (rx+rb)/2 - .8, (yt+yb)/2), (cx - rb, yb)], 1.6, .1); h.linea([(cx + rx, yt), (cx + (rx+rb)/2 + .8, (yt+yb)/2), (cx + rb, yb)], 1.6, .1)
    b = elipse(cx, yt, rx, ry); h.tapar(b); h.lavado(b, METAL, .30, .4, (0, 0), .8); h.linea(b, 1.8, .15, (0, .01), crudo=True); return b

def t_encogida(S=5):
    h = Hoja(150, 92, S, 301, 1.15); h.lavado(elipse(78, 78, 60, 8), SOMBRA, .42, .1, (0, 0), 1.6); _molde(h)
    m = suave([(40, 42), (45, 34), (60, 30), (74, 32), (88, 29), (104, 34), (109, 42), (102, 48), (84, 50), (70, 48), (54, 50)], .8, True); h.tapar(m); h.lavado(m, DORADO, .88, .7, (.4, .4), 1.2, .3, luz=(66, 38, 22)); h.linea(m, 1.7, .25, (0, .01), crudo=True)
    q = suave([(50, 42), (62, 37), (76, 38), (92, 36), (100, 41), (88, 45), (70, 44)], .8, True); h.lavado(q, CARAMELO, .5, .3, (0, 0), .8); h.linea(q, 1.0, .3, (0, .03), alfa=.8, crudo=True)
    for x0, x1, y in ((18, 33, 40), (132, 117, 40)): h.linea([(x0, y), ((x0+x1)/2, y - .4), (x1, y)], 1.4, .05, (0, 0)); d = 1 if x1 > x0 else -1; h.linea([(x1 - 5*d, y - 4), (x1, y), (x1 - 5*d, y + 4)], 1.4, .05, (0, 0))
    return h
def t_aguada(S=5):
    h = Hoja(150, 92, S, 303, 1.15); h.lavado(elipse(80, 78, 58, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    rel = suave([(22, 44), (48, 33), (84, 30), (118, 36), (126, 48), (120, 62), (70, 56), (26, 58)], .8, True); h.tapar(rel); h.lavado(rel, (214, 96, 104), .74, .6, (.4, .4), 1.2, .3, luz=(66, 40, 26)); h.linea(rel, 1.6, .25, (0, .01), crudo=True)
    for x, y in ((44, 42), (66, 38), (90, 40), (108, 46), (56, 50), (82, 50)): e = elipse(x, y, 6.5, 5, irr=.05, rnd=h.rnd); h.tapar(e); h.lavado(e, (206, 70, 104), .85, .5, (0, 0), .6); h.linea(e, 1.1, .12, (0, 0), crudo=True)
    b = suave([(18, 55), (46, 57), (76, 58), (104, 62), (122, 68), (130, 76), (118, 78), (96, 71), (70, 67), (42, 66), (20, 64)], .8, True); h.tapar(b); h.lavado(b, (232, 208, 158), .92, .6, (0, 0), 1.2, .4); h.lavado(suave([(30, 60), (70, 62), (112, 69), (120, 76), (96, 71), (60, 66), (30, 65)], .8, True), CARAMELO, .35, .2, (0, 0), 1); h.linea(b, 1.7, .25, (0, .01), crudo=True)
    o = suave([(12, 60), (10, 44), (18, 36), (27, 41), (25, 54), (24, 64)], .8, True); h.tapar(o); h.lavado(o, DORADO, .9, .5, (0, 0), .8); h.linea(o, 1.7, .2, (0, .01), crudo=True)
    for x, y in ((104, 80), (116, 85)): g = suave([(x, y - 6), (x + 3.4, y), (x, y + 3.4), (x - 3.4, y)], .6, True); h.tapar(g); h.lavado(g, AGUA, .9, .4, (0, 0), .4); h.linea(g, 1.1, .08, (0, .02), crudo=True)
    return h
def t_tostada(S=5):
    h = Hoja(150, 92, S, 305, 1.15); cx, cy, N = 75, 42, 24; h.lavado(elipse(78, 78, 58, 7), SOMBRA, .42, .1, (0, 0), 1.6); on = lambda a: 1 + .028*math.cos(R(a*N)); base = lambda a: (cx + 48*math.cos(R(a)), cy + 21 + 13*math.sin(R(a)))
    p = np.vstack([[(cx + 62*on(a)*math.cos(R(a)), cy + 19*on(a)*math.sin(R(a))) for a in np.linspace(0, 180, 90)], [base(a) for a in np.linspace(180, 0, 60)]]); h.tapar(p); h.lavado(p, CARAMELO, .84, .6, (.4, .4), 1.1, .3)
    for i in range(N): a = 360/N*(i + .5); (2 < a < 178) and h.linea([(cx + 62*on(a)*math.cos(R(a)), cy + 19*on(a)*math.sin(R(a))), ((cx + 62*math.cos(R(a)) + base(a)[0])/2, (cy + 19*math.sin(R(a)) + base(a)[1])/2), base(a)], 1.1, .1, (.02, .2))
    h.linea([base(a) for a in np.linspace(181, -1, 60)], 1.8, .3, crudo=True); h.linea([(cx - 62, cy), (cx - 57, cy + 11), (cx - 48, cy + 21)], 1.6, .1); h.linea([(cx + 62, cy), (cx + 57, cy + 11), (cx + 48, cy + 21)], 1.6, .1)
    a_ = np.array([(cx + 62*on(a)*math.cos(R(a)), cy + 19*on(a)*math.sin(R(a))) for a in np.linspace(0, 360, 300)]); h.tapar(a_); h.lavado(a_, QUEMADO, .92, .6, (0, 0), 1, .3); h.rayado(a_, -50, 3.2, .8, .5); h.linea(a_, 1.7, .2, (0, .01), crudo=True); d = elipse(cx, cy, 51, 13.5); h.tapar(d); h.lavado(d, DORADO, .78, .5, (0, 0), 1, .35); h.linea(d, 1.3, .2, (0, .02), crudo=True)
    for x in (52, 75, 98): h.linea([(x, 19), (x + 3, 14), (x - 1, 8), (x + 2, 2)], 1.0, .2, alfa=.7)
    return h
def _flan(h, cx=75, yt=26, yb=68, rx=38, rb=47, cara=True):
    h.lavado(elipse(cx + 3, yb + 9, rb + 14, 7), SOMBRA, .42, .1, (0, 0), 1.6); p = lados(cx, yt, yb, rx, rb, 9, 11); h.tapar(p); h.lavado(p, CREMA, .94, .5, (.4, .4), 1.1, .25, nube=.3); degrade(h, p, (214, 158, 92), .5, cx - 5, cx + rb)
    h.linea([(cx - rx, yt), (cx - (rx+rb)/2 - .5, (yt+yb)/2), (cx - rb, yb)], 1.7, .15); h.linea([(cx + rx, yt), (cx + (rx+rb)/2 + .5, (yt+yb)/2), (cx + rb, yb)], 1.7, .15); h.linea(elipse(cx, yb, rb, 11, 178, 2, 60), 1.8, .2, (.02, .02), crudo=True)
    got = [(-30, 5, 8), (-14, 4, 16), (4, 5, 9), (18, 4, 19), (31, 4, 9)]; us = np.linspace(-rx - 1, rx + 1, 90); inf = np.array([(cx + u, yt + 9*math.sqrt(max(0, 1 - (u/(rx + 1.01))**2)) + 2 + sum(l*max(0, 1 - abs((u - c)/w)**3) for c, w, l in got)) for u in us]); q = np.vstack([inf, elipse(cx, yt, rx, 9, 0, -180, 60)]); h.tapar(q); h.lavado(q, AMBAR, .92, .5, (.3, .3), .9, .2, luz=(cx - 14, yt - 3, 20)); h.linea(inf, 1.4, .15, (.02, .02), crudo=True); h.linea(elipse(cx, yt, rx, 9, 180, 360, 60), 1.7, .2, (.01, .01), crudo=True)
def f_hoyitos(S=5):
    h = Hoja(150, 92, S, 307, 1.15); _flan(h)
    for x, y, r in [(44, 54, 3.2), (54, 64, 2.6), (62, 54, 2.4), (70, 66, 3.4), (80, 57, 2.8), (92, 63, 3.2), (102, 54, 2.6), (106, 65, 2.4), (48, 44, 2.2), (84, 70, 2.2), (62, 71, 2.2), (98, 45, 2)]: e = elipse(x, y, r, r*.85, irr=.06, rnd=h.rnd); h.tapar(e); h.lavado(e, CARAMELO, .72, .3, (0, 0), .4); h.linea(e, 1.1, .08, (0, 0), crudo=True)
    return h
def f_liquido(S=5):
    h = Hoja(150, 92, S, 309, 1.15); h.lavado(elipse(78, 80, 66, 7), SOMBRA, .34, .1, (0, 0), 1.6)
    p = suave([(8, 72), (26, 62), (38, 50), (50, 38), (66, 31), (84, 32), (99, 40), (110, 52), (124, 63), (142, 72), (126, 81), (92, 85), (52, 84), (22, 80)], .9, True); h.tapar(p); h.lavado(p, CREMA, .94, .6, (.4, .4), 1.4, .25, nube=.3); degrade(h, p, (214, 158, 92), .45, 70, 142); h.linea(p, 1.8, .25, (0, .01), crudo=True)
    c = suave([(50, 40), (64, 32), (84, 32), (100, 41), (96, 47), (92, 58), (87, 48), (76, 46), (71, 60), (65, 47), (56, 48)], .8, True); h.tapar(c); h.lavado(c, AMBAR, .92, .5, (0, 0), .9, .2, luz=(68, 36, 16)); h.linea(c, 1.5, .2, (0, .01), crudo=True)
    for pts in ([(28, 72), (44, 69), (58, 72)], [(86, 74), (104, 70), (122, 73)], [(56, 79), (76, 77), (94, 79)]): h.linea(pts, 1.0, .3, alfa=.75)
    return h
def f_roto(S=5):
    h = Hoja(150, 92, S, 311, 1.15); h.lavado(elipse(80, 79, 64, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    a = np.vstack([suave([(24, 74), (28, 52), (33, 30), (46, 24), (64, 23)], .8), [(64, 23), (60, 33), (67, 42), (60, 52), (67, 62), (62, 78)], suave([(62, 78), (44, 80), (24, 74)], .8)]); b = np.vstack([suave([(80, 27), (96, 30), (110, 38), (120, 56), (128, 74)], .8), suave([(128, 74), (112, 81), (84, 81)], .8), [(84, 81), (78, 68), (86, 58), (78, 46), (85, 37), (80, 27)]])
    for q in (a, b): h.tapar(q); h.lavado(q, CREMA, .94, .5, (.4, .4), 1.1, .25, nube=.3); h.linea(np.vstack([q, q[:1]]), 1.7, .15, (0, 0), crudo=True)
    for q in (np.vstack([suave([(32, 32), (46, 24), (64, 23)], .8), [(61, 32), (54, 34), (50, 44), (44, 35), (38, 40)]]), np.vstack([suave([(80, 27), (96, 30), (111, 40)], .8), [(104, 44), (99, 52), (94, 41), (84, 38)]])): h.tapar(q); h.lavado(q, AMBAR, .92, .4, (0, 0), .7); h.linea(np.vstack([q, q[:1]]), 1.4, .15, (0, 0), crudo=True)
    for x, y, r in ((70, 82, 3.4), (76, 74, 2.4), (72, 68, 1.8)): e = elipse(x, y, r, r*.7, irr=.12, rnd=h.rnd); h.tapar(e); h.lavado(e, CREMA, .9, .3, (0, 0), .3); h.linea(e, 1.1, .05, (0, 0), crudo=True)
    return h
def c_bajado(S=5):
    h = Hoja(150, 92, S, 313, 1.15); h.lavado(elipse(78, 74, 60, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    p = suave([(16, 66), (22, 54), (38, 49), (54, 52), (70, 57), (84, 55), (100, 49), (118, 51), (132, 60), (134, 68), (116, 75), (76, 77), (34, 75)], .8, True); h.tapar(p); h.lavado(p, DORADO, .84, .7, (.4, .4), 1.3, .3, luz=(46, 56, 24)); degrade(h, p, CARAMELO, .6, 60, 134); h.linea(p, 1.8, .25, (0, .01), crudo=True)
    for pts in ([(34, 57), (46, 60), (56, 66)], [(70, 60), (74, 66), (70, 71)], [(92, 58), (100, 62), (112, 59)], [(82, 66), (94, 69), (106, 67)], [(28, 66), (40, 69), (52, 72)]): h.linea(pts, 1.1, .4, alfa=.8)
    s = suave([(20, 48), (24, 28), (44, 14), (75, 9), (106, 14), (126, 28), (130, 48)], .8); k = 0
    while k < len(s) - 6: h.linea(s[k:k+7], 1.1, .05, (0, 0), alfa=.75, crudo=True); k += 12
    return h
def c_crudo(S=5):
    h = Hoja(150, 92, S, 315, 1.15); h.lavado(elipse(78, 78, 56, 7), SOMBRA, .42, .1, (0, 0), 1.6)
    p = suave([(22, 66), (24, 44), (38, 25), (58, 17), (76, 21), (94, 16), (114, 26), (127, 45), (128, 66), (106, 76), (46, 76)], .8, True); h.tapar(p); h.lavado(p, DORADO, .84, .7, (.4, .4), 1.3, .3); degrade(h, p, CARAMELO, .55, 60, 128); h.linea(p, 1.8, .25, (0, .01), crudo=True)
    q = suave([(34, 62), (37, 45), (50, 33), (66, 30), (78, 34), (92, 29), (108, 36), (116, 50), (115, 63), (98, 69), (52, 69)], .8, True); h.tapar(q); h.lavado(q, CRUDO, .92, .5, (0, 0), 1); h.linea(q, 1.4, .25, (0, .01), crudo=True)
    for pts in ([(40, 50), (56, 58), (74, 49), (92, 58), (112, 50)], [(42, 60), (60, 66), (78, 60), (96, 66), (110, 60)], [(52, 38), (62, 46), (80, 40), (96, 44)]): h.linea(pts, 2.0, .4, (.05, .1), alfa=.9)
    return h
def _mer(h, col, f, x=75, y=70, t=30):
    for dy, rx, ry in ((0, 1.5, .42), (-.44, 1.2, .38), (-.84, .86, .32), (-1.16, .5, .24)):
        p = elipse(x, y + dy*t, rx*t, ry*t, irr=.03, rnd=h.rnd); h.tapar(p); h.lavado(p, col, f, .6, (0, 0), 1.2, .3); h.linea(elipse(x, y + dy*t, rx*t, ry*t, -150, 200, 60, irr=.02, rnd=h.rnd), 1.7, .25, (.04, .08), crudo=True)
    q = suave([(x - t*.36, y - t*1.22), (x - t*.12, y - t*1.56), (x + t*.14, y - t*1.98), (x + t*.14, y - t*1.6), (x + t*.36, y - t*1.2), (x, y - t*1.08)], .8, True); h.tapar(q); h.lavado(q, col, f, .5, (0, 0), .7); h.linea(q, 1.6, .15, (.02, .05), crudo=True)
def e_pegajoso(S=5):
    h = Hoja(150, 92, S, 317, 1.15); ch = suave([(20, 80), (40, 73), (75, 71), (112, 73), (132, 80), (112, 87), (75, 89), (38, 87)], .9, True); h.lavado(ch, (232, 196, 120), .74, .6, (0, 0), 1.6); h.linea(ch, 1.0, .3, (.02, .05), alfa=.8, crudo=True); _mer(h, (226, 178, 186), .22)
    for x, y in ((40, 62), (54, 48), (98, 52), (112, 66), (74, 66), (88, 34), (62, 32)): g = suave([(x, y - 5), (x + 3, y), (x, y + 3.2), (x - 3, y)], .5, True); h.tapar(g); h.lavado(g, (240, 178, 84), .92, .4, (0, 0), .3); h.linea(g, 1.1, .06, (0, .02), crudo=True)
    return h
def e_dorado(S=5):
    """Merengue bajo, partido y con las puntas tostadas."""
    h = Hoja(150, 92, S, 319, 1.15); h.lavado(elipse(78, 80, 62, 7), SOMBRA, .42, .1, (0, 0), 1.4); cx, cy, n = 75, 52, 11
    P = lambda f, a: (cx + 60*f*math.cos(R(a)), cy + 25*f*math.sin(R(a))); b = np.array([P(1 + .07*math.cos(R(a*n)), a) for a in np.linspace(0, 360, 241)]); g = b + np.array([0, 9])
    h.tapar(g); h.lavado(g, (236, 214, 178), .8, .4, (0, 0), 1); h.linea(np.vstack([g[-6:], g[:128]]), 1.7, .2, (.03, .03), crudo=True); h.tapar(b); h.lavado(b, (252, 244, 228), .7, .4, (0, 0), 1)
    aro = np.vstack([b, np.array([P(.74 + .05*math.cos(R(a*n)), a) for a in np.linspace(360, 0, 241)])]); h.lavado(aro, CARAMELO, .82, .5, (0, 0), 1.6, .35)
    for i in range(n): a0 = 360/n*(i + .5) - 30; h.linea([P(f, a0 + 40*f) for f in np.linspace(.22, .96, 8)], 1.3, .15, (.12, .05))
    h.linea(b, 1.8, .15, (0, .01), crudo=True)
    for pts in ([(34, 38), (44, 46), (40, 54), (52, 62)], [(116, 42), (104, 48), (108, 57), (97, 66)], [(70, 34), (77, 43), (72, 50), (80, 58)]):
        p = suave(pts, .7); w = np.array([1.9*math.sin(math.pi*k) for k in np.linspace(0, 1, len(p))]); q = np.vstack([p + np.c_[w, 0*w], (p - np.c_[w, 0*w])[::-1]]); h.relleno(q, .92)
    for x in (56, 75, 94): h.linea([(x, 20), (x + 3, 15), (x - 1, 9), (x + 2, 3)], 1.0, .2, alfa=.7)
    return h
