"""Galletas de mantequilla (con duya rizada), cómo quedan cuando algo sale mal, y piezas de la pantalla."""
import math, numpy as np
from trazo import *
DORADO, CARAMELO, QUEMADO, CRUDO = (226, 174, 104), (190, 122, 60), (104, 62, 40), (250, 230, 182)
SOMBRA, MIEL, CIELO, ROSA = (150, 176, 184), (246, 190, 84), (150, 200, 220), (240, 158, 170); R = math.radians

def roseta(h, x, y, r, ry=.70, g=6, estado='bien', giro=0, n=12, sombra=True):
    P = lambda f, a: (x + r*f*math.cos(R(a)), y + r*ry*f*math.sin(R(a)))
    if sombra: h.lavado(elipse(x + 3, y + g + r*ry*.35, r*1.08, r*ry*.82), SOMBRA, .42, .1, (0, 0), 1.5)
    on = .05 if estado != 'plana' else .012
    bor = lambda k=1: np.array([P((1 + on*math.cos(R(a*n + giro*n)))*k, a) for a in np.linspace(0, 360, 241)])
    b = bor(); base = b + np.array([0, g]); col = {'bien': DORADO, 'tostada': (168, 104, 58), 'cruda': DORADO, 'plana': DORADO}[estado]
    h.tapar(base); h.lavado(base, CARAMELO, .70, .4, (.2, .2), 1); h.linea(np.vstack([base[-6:], base[:128]]), 1.6, .2, (.03, .03), crudo=True)
    h.tapar(b); h.lavado(b, col, .74 if estado != 'tostada' else .88, .7, (.6, .5), 1.2, .3, luz=(x - r*.25, y - r*ry*.35, r*.8) if estado != 'tostada' else (x, y, r*.5))
    aro = np.vstack([b, bor(.70)[::-1]]); h.lavado(aro, QUEMADO if estado == 'tostada' else CARAMELO, .60 if estado == 'tostada' else .30, .3, (0, 0), 1.2)
    if estado == 'cruda':
        c = np.array([P(.52*(1 + .05*math.cos(R(a*5))), a) for a in np.linspace(0, 360, 90)]); h.tapar(c); h.lavado(c, CRUDO, .8, .4, (0, 0), .8, luz=(x - 4, y - 3, r*.35)); h.linea(c, 1.0, .3, (0, .05), alfa=.9, crudo=True)
        h.linea([P(.3, 200), P(.12, 250), P(.3, 340)], .9, .2, alfa=.8); h.linea([P(.28, 130), P(.2, 80), P(.32, 30)], .9, .2, alfa=.8)
    for i in range(n):
        a0 = 360/n*(i + .5) + giro - 40; ini = .56 if estado == 'cruda' else .20
        fs = np.linspace(ini, .97, 9)
        if estado == 'plana' and i % 3: fs = np.linspace(.5, .8, 5)
        h.linea([P(f, a0 + 46*f**1.15) for f in fs], 1.25 if estado != 'plana' else .9, .15, (.12, .05), alfa=1 if estado != 'plana' else .65)
        if estado in ('bien', 'tostada') and i % 2 == 0: h.linea([P(f, a0 + 15 + 46*f**1.15) for f in np.linspace(.55, .86, 5)], .7, .1, alfa=.65)
    h.linea(b, 1.8, .15, (0, .01), crudo=True)
    if estado != 'cruda': h.linea([P(.20, giro + 30), P(.14, giro + 120), P(.16, giro + 210), P(.07, giro + 300)], 1.2, .1)
    return b

def mantequilla(S=4):
    h = Hoja(320, 188, S, 61)
    for x, y, r, gi in [(94, 58, 45, 8), (196, 52, 45, 22), (56, 118, 49, 0), (152, 116, 50, 14), (250, 112, 49, 4)]: roseta(h, x, y, r, .72, 8, 'bien', gi)
    for _ in range(26):  # azúcar
        x, y = h.rnd.uniform(20, 290), h.rnd.uniform(24, 150); h.punto(x, y, h.rnd.uniform(.5, .9), .45)
    return h

def m_extendida(S=5):
    h = Hoja(150, 92, S, 4, 1.15); h.lavado(elipse(78, 60, 68, 22), SOMBRA, .36, .1, (0, 0), 2)
    p = suave([(8, 50), (14, 30), (38, 18), (62, 22), (78, 27), (96, 19), (124, 20), (142, 38), (138, 60), (114, 72), (90, 68), (74, 63), (56, 72), (28, 70)], .8, True)
    b = p + np.array([0, 3]); h.tapar(b); h.lavado(b, CARAMELO, .7, .4, (.2, .2), .8); h.linea(b, 1.2, .2, (0, .02), crudo=True)
    h.tapar(p); h.lavado(p, DORADO, .62, .9, (.6, .5), 1.6, luz=(74, 40, 46)); h.linea(p, 1.7, .25, (0, .02), crudo=True)
    for X in (42, 108):
        for i in range(9):
            a0 = i*40 + X; h.linea([(X + 27*f*math.cos(R(a0 + 46*f)), 45 + 19*f*math.sin(R(a0 + 46*f))) for f in np.linspace(.35, .85, 6)], .85, .3, alfa=.62)
    h.linea([(76, 29), (74, 40), (78, 50), (75, 62)], .9, .4, alfa=.7); return h

def m_tostada(S=5):
    h = Hoja(150, 92, S, 6, 1.15); b = roseta(h, 75, 48, 44, .72, 7, 'tostada', 6)
    h.rayado(np.vstack([elipse(75, 48, 43, 31, 5, 120, 40), elipse(71, 44, 40, 28, 120, 5, 40)]), -50, 2.8, .8, .75)
    for x in (56, 75, 94): h.linea([(x, 13), (x + 3, 9), (x - 1, 5), (x + 2, 1)], 1.0, .2, alfa=.7)
    return h
def m_cruda(S=5):
    h = Hoja(150, 92, S, 9, 1.15); roseta(h, 75, 46, 45, .72, 7, 'cruda', 3); return h
def m_dura(S=5):
    h = Hoja(150, 92, S, 12, 1.15); q = Hoja(150, 92, S, 12, 1.15); roseta(q, 75, 46, 46, .72, 7, 'bien', 3, sombra=False)
    q.lavado(elipse(75, 46, 46, 33), CARAMELO, .30, .2, (0, 0), 1)
    gr = [(70, 0), (74, 14), (66, 24), (76, 34), (67, 44), (77, 55), (69, 66), (75, 92)]
    h.lavado(elipse(78, 62, 60, 20), SOMBRA, .40, .1, (0, 0), 2)
    for lado, dx, dy, ro in ((np.array([(0, 0)] + gr + [(0, 92)], float), -7, 1, -3), (np.array(gr + [(150, 92), (150, 0)], float), 8, 2, 4)):
        m = q.mascara(lado); M = cv2.getRotationMatrix2D((75*S, 46*S), -ro, 1); M[:, 2] += (dx*S, dy*S)
        w = lambda im, v: cv2.warpAffine(im, M, (h.W, h.H), flags=cv2.INTER_LINEAR, borderValue=v)
        ob = w(q.obj*m, 0); lav = w(1 - (1 - q.lav)*m[..., None], (1, 1, 1)); ti = w(q.tinta()*m, 0)
        h.obj = np.maximum(h.obj, ob); h.lav = h.lav*(1 - ob[..., None]) + lav*ob[..., None]
        arr = np.zeros((h.H, h.W, 4), np.uint8); arr[..., 3] = (ti*255).astype(np.uint8); im = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)
        h.c.save(); h.c.scale(1/S, 1/S); h.c.drawImage(im, 0, 0); h.c.restore()
        c, s_ = math.cos(R(ro)), math.sin(R(ro)); G = [(75 + (a-75)*c - (b-46)*s_ + dx, 46 + (a-75)*s_ + (b-46)*c + dy) for a, b in gr if 9 < b < 90]; h.linea(np.array(G), 1.6, .1, (0, 0), crudo=False)
    for x, y in [(74, 82), (82, 86), (68, 87), (90, 82)]: e = elipse(x, y, 1.9, 1.5, irr=.15, rnd=h.rnd); h.tapar(e); h.lavado(e, DORADO, .8, .3, (0, 0), .3); h.linea(e, .8, .05, (0, 0), crudo=True)
    return h

# ---- piezas de pantalla ----
def _p(w, hh, color, f, sem, linea=0, r=14, m=5, S=4, nube=.6, dist=1.8):
    h = Hoja(w, hh, S, sem); c = caja(m, m, w - 2*m, hh - 2*m, r)
    if color: h.obj = np.maximum(h.obj, h.mascara(c)); h.lavado(c, color, f, .7, (.8, .8) if linea else (0, 0), dist, .26, nube=nube)
    if linea: h.linea(c, linea, .45, (.004, .01), crudo=True)
    return h
def pantalla(S=4): return _p(350, 206, CIELO, .52, 3, 2.1, 16)
def caliente(S=4): return _p(350, 206, (250, 176, 92), .70, 3, 2.1, 16)
def boton(S=4): return _p(350, 66, MIEL, .82, 5, 2.0, 16, nube=.4)
def contorno(S=4): return _p(170, 58, None, 0, 7, 1.7, 13)
def mancha(S=4): return _p(166, 122, MIEL, .50, 9, 0, 40, 9, dist=4)
def pincel(S=4):
    h = Hoja(240, 26, S, 14); n = 50; xs = np.linspace(6, 234, n); a, b = ruido1(n, 7, h.rnd), ruido1(n, 7, h.rnd)
    p = np.vstack([np.c_[xs, 9 + a*1.6 - .010*(xs - 6)], np.c_[xs[::-1], 18 + b*1.8 - .010*(xs[::-1] - 6)]]); h.obj = h.mascara(p); h.lavado(p, MIEL, .80, .5, (0, 0), 1.4, .3, nube=.6); return h
def tiempo(S=4):
    h = Hoja(30, 400, S, 21); n = 90; ys = np.linspace(4, 396, n); a, b = ruido1(n, 7, h.rnd), ruido1(n, 7, h.rnd)
    p = np.vstack([np.c_[8 + a*1.5, ys], np.c_[22 + b*1.5, ys[::-1]]]); h.obj = h.mascara(p); h.lavado(p, MIEL, .85, .5, (0, 0), 1.6, .3, nube=.5); return h
