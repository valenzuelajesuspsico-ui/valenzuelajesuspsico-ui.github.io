import math, numpy as np
from trazo import *

TOSTADO, CARAMELO, CACAO, MIEL = (214, 158, 92), (186, 118, 58), (120, 74, 52), (243, 190, 92)

def chispa(h, x, y, t, rot, ry=1.0):
    n = 7; r = [t * h.rnd.uniform(.72, 1.1) for _ in range(n)]
    p = [(x + r[i]*math.cos(2*math.pi*i/n + rot), y + ry*r[i]*math.sin(2*math.pi*i/n + rot)) for i in range(n)]
    p = suave(p, .8, True)
    h.tapar(p, True); h.lavado(p, CACAO, .95, .5, (.4, .3), .8, .2, nube=.3)
    h.linea(p, 1.15, .12, (0, 0), crudo=True)
    h.linea([(x - t*.45, y - ry*t*.25), (x - t*.05, y - ry*t*.5), (x + t*.35, y - ry*t*.35)], .7, .05)

def canto(h, cx, cy, rx, ry, g, k=1):
    """Galleta acostada: cara de arriba y canto."""
    arriba = elipse(cx, cy, rx, ry, irr=.035, rnd=h.rnd)
    abajo = elipse(cx, cy + g, rx*.985, ry, irr=.03, rnd=h.rnd)
    izq = arriba[np.argmin(arriba[:, 0])]; der = arriba[np.argmax(arriba[:, 0])]
    lado = np.vstack([elipse(cx, cy, rx, ry, 180, 0, 40), elipse(cx, cy + g, rx*.985, ry, 4, 176, 60)])
    cuerpo = np.vstack([elipse(cx, cy, rx, ry, 180, 360, 50), elipse(cx, cy + g, rx*.99, ry, 0, 180, 60)])
    h.tapar(cuerpo); h.lavado(cuerpo, TOSTADO, .62, .5, (1.4, 1), 2.0)
    # canto más tostado
    c2 = np.vstack([elipse(cx, cy, rx, ry, 0, 180, 60), elipse(cx, cy + g, rx*.985, ry, 180, 0, 60)])
    h.lavado(c2, CARAMELO, .5, .45, (.8, .8), 1.4)
    b = elipse(cx, cy + g, rx*.985, ry, -6, 186, 90, irr=.02, rnd=h.rnd)
    h.linea(b, 1.9, .5, (.05, .05), crudo=True)
    h.linea([(izq[0], cy - 1), (izq[0] - .8, cy + g*.5), (izq[0] + .8, cy + g + 1)], 1.6)
    h.linea([(der[0], cy - 1), (der[0] + .8, cy + g*.5), (der[0] - .8, cy + g + 1)], 1.6)
    return arriba

def galletas(S=4):
    h = Hoja(320, 236, S, 4)
    # sombra de la mesa
    h.lavado(elipse(150, 206, 138, 15), (150, 176, 184), .42, .2, (0, 0), 3, .2)
    # torre de tres, de abajo hacia arriba
    for i, (cx, cy, rx) in enumerate([(112, 182, 74), (118, 161, 71), (110, 139, 73)]):
        a = canto(h, cx, cy, rx, 17, 15)
        if i < 2:
            h.linea(elipse(cx, cy, rx, 17, 8, 172, 60, irr=.03, rnd=h.rnd), 1.2, .4, crudo=True)
        # grietas y chispas en el canto
        for _ in range(5):
            ang = h.rnd.uniform(25, 155); x, y = cx + rx*math.cos(math.radians(ang)), cy + 17*math.sin(math.radians(ang))
            h.linea([(x, y + 1), (x + h.rnd.uniform(-2, 2), y + 5), (x + h.rnd.uniform(-3, 3), y + h.rnd.uniform(8, 12))], .85, .3)
        for ang in ([52, 118] if i == 1 else [78, 140] if i == 0 else [60, 104]):
            x, y = cx + rx*.985*math.cos(math.radians(ang)), cy + 8 + 17*math.sin(math.radians(ang))
            chispa(h, x, y, 4.4, h.rnd.uniform(0, 6), .8)
    # cara de la de arriba
    cx, cy, rx, ry = 110, 139, 73, 17
    cara = elipse(cx, cy, rx, ry, irr=.03, rnd=h.rnd)
    h.linea(cara, 1.8, .5, (0, .05), crudo=True)
    for x, y, t in [(70, 138, 5), (92, 131, 5.5), (118, 142, 6), (140, 133, 5.2), (160, 141, 4.6), (96, 146, 4.8), (126, 129, 4)]:
        chispa(h, x, y, t, h.rnd.uniform(0, 6), .5)
    for p in [[(82, 144), (87, 141), (84, 137)], [(106, 134), (112, 136), (116, 133)], [(146, 143), (150, 139), (156, 138)]]:
        h.linea(p, .8, .2)
    # la recargada, de frente y con mordida
    X, Y, R = 226, 141, 66
    disco = elipse(X, Y, R*.94, R, irr=.028, rnd=h.rnd, rot=-10, esc=12)
    grosor = disco + np.array([-9, 4])
    h.tapar(np.vstack([grosor])); h.lavado(grosor, CARAMELO, .7, .5, (0, 0), 1.6); h.linea(grosor, 1.8, .4, (0, 0), crudo=True)
    # mordida
    boca = skia.Path()
    for bx, by, br in [(278, 88, 19), (262, 78, 13), (291, 106, 14)]: boca.addCircle(bx, by, br)
    cam = skia.Op(h.camino(disco), boca, skia.PathOp.kDifference_PathOp)
    ext = skia.Op(h.camino(np.vstack([grosor])), boca, skia.PathOp.kIntersect_PathOp)
    h.tapar(ext); h.tapar(cam)
    h.lavado(cam, TOSTADO, .60, .6, (1.6, 1.4), 2.4, luz=(208, 118, 74))
    # contorno siguiendo la silueta ya mordida
    ms = skia.PathMeasure(cam, True); L = ms.getLength(); pts = []
    for i in range(int(L / 1.1)):
        pos, _t = ms.getPosTan(i * 1.1); pts.append((pos.x(), pos.y()))
    k = int(np.argmin([(x - 180)**2 + (y - 190)**2 for x, y in pts])); pts = pts[k:] + pts[:k]
    h.linea(np.array(pts), 2.0, .35, (.02, .03), crudo=True)
    # miga de la mordida
    h.c.save(); h.c.clipPath(cam, skia.ClipOp.kIntersect, True)
    for bx, by, br in [(278, 88, 22.5), (262, 78, 16.5), (291, 106, 17.5)]:
        h.linea(elipse(bx, by, br, br, 60, 260, 50, irr=.05, rnd=h.rnd), .8, .5, crudo=True)
    h.c.restore()
    for x, y, t in [(196, 104, 7), (226, 96, 6.2), (186, 140, 7.4), (214, 132, 8), (246, 128, 7), (204, 168, 7), (236, 162, 8), (262, 150, 6), (222, 190, 6.4), (252, 184, 5), (180, 168, 5)]:
        chispa(h, x, y, t, h.rnd.uniform(0, 6))
    for p in [[(200, 120), (207, 117), (212, 120), (219, 116)], [(228, 146), (234, 143), (240, 147)], [(192, 154), (198, 157), (204, 154)], [(244, 110), (249, 114), (247, 119)], [(214, 176), (221, 174), (226, 178)], [(262, 166), (258, 171), (262, 176)], [(230, 112), (236, 114)]]:
        h.linea(p if len(p) > 2 else [p[0], ((p[0][0]+p[1][0])/2, (p[0][1]+p[1][1])/2 + 1), p[1]], .85, .25)
    # sombra a pluma en la orilla
    h.rayado(np.vstack([elipse(X, Y, R*.93, R*.98, -5, 100, 50, rot=-10), elipse(X - 9, Y - 8, R*.9, R*.93, 100, -5, 50, rot=-10)]), -48, 3.3, .75, .75)
    # migajas
    for x, y, r in [(286, 202, 3), (296, 208, 2), (274, 211, 2.2), (300, 197, 1.6), (40, 212, 2), (30, 206, 1.4)]:
        q = elipse(x, y, r*1.2, r, irr=.12, rnd=h.rnd); h.lavado(q, TOSTADO, .7, .3, (0, 0), .4); h.linea(q, .8, .1, (0, 0), crudo=True)
    return h

