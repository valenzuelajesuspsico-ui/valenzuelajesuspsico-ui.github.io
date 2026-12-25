import math, sys, numpy as np
from trazo import *

TOSTADO, CARAMELO, CACAO, MIEL = (214, 158, 92), (186, 118, 58), (112, 68, 48), (244, 196, 104)
FRESA, FRAMBUESA, MORA, HOJA, SOMBRA, CREMA = (224, 84, 84), (206, 70, 104), (84, 96, 152), (128, 164, 116), (150, 176, 184), (250, 226, 170)
R = math.radians

def fresa(h, x, y, t, rot=0, mitad=False):
    """Fresa entera (con hojas) o a la mitad (con corazón claro)."""
    base = [(0, -1.0), (.55, -.92), (.92, -.45), (.80, .15), (.42, .78), (0, 1.12), (-.42, .78), (-.80, .15), (-.92, -.45), (-.55, -.92)]
    c, s_ = math.cos(R(rot)), math.sin(R(rot))
    T = lambda a, b: (x + t*(a*c - b*s_), y + t*(a*s_ + b*c))
    p = suave([T(a, b) for a, b in base], .8, True)
    h.tapar(p); h.lavado(p, FRESA, .92, .5, (.7, .5), 1.1, .2, luz=(T(-.25, -.2)[0], T(-.25, -.2)[1], t*.75) if not mitad else (T(0, 0)[0], T(0, 0)[1], t*1.0), nube=.3)
    h.linea(p, 1.6, .18, (0, .02), crudo=True)
    if mitad:
        q = suave([T(a*.52, b*.55 + .05) for a, b in base], .8, True); h.linea(q, .8, .2, (0, .1), alfa=.8, crudo=True)
        for a in (-60, -20, 20, 60, 120, 160, 200, 240):
            u, v = math.cos(R(a)), math.sin(R(a)); h.linea([T(.56*u, .6*v), T(.68*u, .74*v), T(.76*u, .84*v)], .6, 0, alfa=.8)
    else:
        for a, b in [(-.45, -.45), (.05, -.5), (.5, -.4), (-.25, -.05), (.28, 0), (-.42, .3), (.05, .38), (.38, .38), (0, .75)]:
            X, Y = T(a, b); h.linea([(X, Y - t*.07), (X + .2, Y), (X, Y + t*.07)], 1.1, 0, (0, 0))
        for k in (-62, -28, 0, 30, 64):
            a0 = T(0, -.98); a1 = T(.55*math.sin(R(k)) - .1, -.98 - .10 + .42*abs(math.sin(R(k)))); a2 = T(.95*math.sin(R(k)), -1.02 - .34*math.cos(R(k)) + .30*abs(math.sin(R(k))))
            a3 = T(.55*math.sin(R(k)) + .12, -.86)
            q = suave([a0, a1, a2, a3], .7, True); h.tapar(q); h.lavado(q, HOJA, .85, .4, (.3, .3), .5); h.linea(q, .95, .1, (0, 0), crudo=True)

def frambuesa(h, x, y, t):
    c = [(0, 0)] + [(.62*math.cos(R(a)), .58*math.sin(R(a))) for a in range(10, 370, 60)]
    sil = elipse(x, y, t*1.02, t*.96, irr=.07, rnd=h.rnd, esc=6)
    h.tapar(sil); h.lavado(sil, FRAMBUESA, .90, .45, (.5, .5), .9, .2, luz=(x - t*.35, y - t*.4, t*.7), nube=.35)
    for a, b in sorted(c[1:], key=lambda v: v[1]) + c[:1]:
        q = elipse(x + a*t, y + b*t, t*.40, t*.38, irr=.05, rnd=h.rnd)
        h.tapar(q, False); h.linea(q, .95, .12, (0, 0), crudo=True)
        h.linea(elipse(x + a*t - t*.08, y + b*t - t*.1, t*.18, t*.16, 190, 280, 8), .6, 0, (0, 0), alfa=.55, crudo=True)

def arandano(h, x, y, t):
    p = elipse(x, y, t, t*.95, irr=.025, rnd=h.rnd)
    h.tapar(p); h.lavado(p, MORA, .92, .5, (.5, .4), .7, .2, luz=(x - t*.4, y - t*.35, t*.6), nube=.35); h.linea(p, 1.4, .15, (0, 0), crudo=True)
    for a in range(0, 360, 72):
        h.linea([(x + t*.12, y - t*.18), (x + t*.12 + t*.26*math.cos(R(a + 10)), y - t*.18 + t*.2*math.sin(R(a + 10))), (x + t*.12 + t*.36*math.cos(R(a)), y - t*.18 + t*.27*math.sin(R(a)))], .9, 0, (0, .4))

def menta(h, x, y, t, rot):
    c, s_ = math.cos(R(rot)), math.sin(R(rot)); T = lambda a, b: (x + t*(a*c - b*s_), y + t*(a*s_ + b*c))
    p = suave([T(0, 0), T(.35, -.36), (T(.8, -.34)), T(1.25, 0), T(.8, .34), T(.35, .36)], .8, True)
    h.tapar(p); h.lavado(p, HOJA, .85, .5, (.5, .4), .8); h.linea(p, 1.2, .15, (0, 0), crudo=True)
    h.linea([T(.02, 0), T(.6, .03), T(1.15, 0)], .8, .1)
    for k in (.35, .6, .85):
        h.linea([T(k, 0), T(k + .13, -.12), T(k + .2, -.2)], .55, 0); h.linea([T(k, 0), T(k + .13, .12), T(k + .2, .2)], .55, 0)

# ------------------------------------------------------------------ pastel
def pastel(S=4):
    h = Hoja(320, 268, S, 11); cx, yt, yb, rx, ry = 158, 108, 200, 86, 20; t1, t2 = 14, 112
    E = lambda y, a, k=1: (cx + rx*k*math.cos(R(a)), y + ry*k*math.sin(R(a)))
    arco = lambda y, a, b, n=60, k=1: np.array([E(y, x, k) for x in np.linspace(a, b, n)])
    h.lavado(elipse(cx + 6, 255, 84, 8), SOMBRA, .42, .2, (0, 0), 2.5, .2)
    # base del platón
    pie = np.vstack([[(cx - 9, 222), (cx - 8, 234), (cx - 22, 242), (cx - 46, 248)], elipse(cx, 249, 46, 7, 180, 0, 30), [(cx + 22, 242), (cx + 8, 234), (cx + 9, 222)]])
    h.tapar(pie); h.lavado(pie, SOMBRA, .38, .5, (1, 1), 1.4)
    h.linea([(cx - 9, 222), (cx - 8, 234), (cx - 22, 242), (cx - 46, 248)], 1.7); h.linea([(cx + 9, 222), (cx + 8, 234), (cx + 22, 242), (cx + 46, 248)], 1.7)
    h.linea(elipse(cx, 249, 46, 7, 176, 4, 40), 1.8, crudo=True)
    pl = np.vstack([elipse(cx, 206, 120, 21, 180, 360, 60), elipse(cx, 212, 119, 21, 0, 180, 60)])
    h.tapar(pl); h.lavado(pl, SOMBRA, .26, .5, (1, 1), 1.6)
    h.linea(elipse(cx, 206, 120, 21, 0, 360, 120, irr=.008, rnd=h.rnd), 1.8, .3, (.02, .02), crudo=True); h.linea(elipse(cx, 212, 119, 21, 2, 178, 80), 1.6, .3, crudo=True)
    h.lavado(elipse(cx + 8, 207, 100, 15), SOMBRA, .30, .1, (0, 0), 1.5)
    # cuerpo
    izq = np.vstack([arco(yt, 180, t2, 60), arco(yb, t2, 180, 60)]); der = np.vstack([arco(yt, t1, 0, 16), arco(yb, 0, t1, 16)])
    tapa = np.vstack([arco(yt, t1, t2 - 360, 120), [(cx, yt)]])
    caraA = [(cx, yt), E(yt, t1), E(yb, t1), (cx, yb)]; caraB = [(cx, yt), E(yt, t2), E(yb, t2), (cx, yb)]
    for q in (tapa, izq, der, caraA, caraB): h.tapar(np.array(q))
    # betún: apenas sombreado a los lados
    h.lavado(np.vstack([arco(yt, 180, 150, 16), arco(yb, 150, 180, 16)]), (226, 178, 170), .42, .3, (0, 0), 2)
    h.lavado(np.vstack([arco(yb - 20, 180, t2, 40), arco(yb, t2, 180, 40)]), (226, 178, 170), .24, .2, (0, 0), 2)
    h.lavado(der, (226, 178, 170), .45, .3, (0, 0), 1.2)
    # interior: capas de bizcocho y crema
    for cara, P, sm in ((caraA, t1, .62), (caraB, t2, .80)):
        for a, b in ((.05, .27), (.34, .60), (.67, .96)):
            p0, p1 = (cx, yt + (yb-yt)*a), E(yt, P); q = [(cx, yt + (yb-yt)*a), (p1[0], p1[1] + (yb-yt)*a), (p1[0], p1[1] + (yb-yt)*b), (cx, yt + (yb-yt)*b)]
            h.lavado(q, TOSTADO, sm, .5, (0, 0), 1.0, .5, nube=.35)
            for ya in (a, b):
                x0, y0, x1, y1 = cx, yt + (yb-yt)*ya, p1[0], p1[1] + (yb-yt)*ya
                h.linea([(x0 + (x1-x0)*k, y0 + (y1-y0)*k + h.rnd.uniform(-.7, .7)) for k in np.linspace(0, 1, 7)], 1.0, .3, (.02, .02))
            for _ in range(11):  # migajón
                k, v = h.rnd.uniform(.08, .92), h.rnd.uniform(a + .04, b - .04)
                X, Y = cx + (p1[0]-cx)*k, yt + (p1[1]-yt)*k + (yb-yt)*v
                h.linea(elipse(X, Y, h.rnd.uniform(.8, 1.9), h.rnd.uniform(.5, 1.0), 0, 300, 9), .6, 0, (0, 0), alfa=.75, crudo=True)
    h.linea([(cx, yt), (cx + .4, (yt+yb)/2), (cx, yb)], 1.5); h.linea([E(yt, t1), E(yb, t1)][0:1] + [(E(yt, t1)[0] + .4, (yt+yb)/2 + 6), E(yb, t1)], 1.7); h.linea([E(yt, t2), (E(yt, t2)[0] - .4, (yt+yb)/2 + 18), E(yb, t2)], 1.8)
    h.linea([(cx, yb), (E(yb, t1)[0]*.5 + cx*.5, E(yb, t1)[1]*.5 + yb*.5), E(yb, t1)], 1.4); h.linea([(cx, yb), (E(yb, t2)[0]*.5 + cx*.5, E(yb, t2)[1]*.5 + yb*.5), E(yb, t2)], 1.4)
    h.linea([(cx - rx, yt), (cx - rx - .6, (yt+yb)/2), (cx - rx, yb)], 1.9); h.linea([(cx + rx, yt), (cx + rx + .6, (yt+yb)/2), (cx + rx, yb)], 1.8)
    h.linea(arco(yb, 180, t2, 60), 1.9, .4, crudo=True); h.linea(arco(yb, t1, 0, 14), 1.7, .2, (0, 0), crudo=True)
    # cobertura que escurre
    gotas = [(176, 7, 10), (162, 8, 26), (147, 7, 13), (132, 8, 33), (119, 5.5, 17), (8, 6, 20), (-4, 6, 9)]
    def baja(a): return 6 + sum(l * max(0, 1 - abs((a - c) / w)**3.2) for c, w, l in gotas)
    fL = np.array([(E(yt, a)[0], E(yt, a)[1] + baja(a)) for a in np.linspace(180, t2, 150)]); fR = np.array([(E(yt, a)[0], E(yt, a)[1] + baja(a)) for a in np.linspace(t1, 0, 30)])
    for f, a0, a1 in ((fL, t2, 180), (fR, 0, t1)):
        q = np.vstack([f, arco(yt, a0, a1, 40)]); h.tapar(q); h.lavado(q, FRAMBUESA, .84, .6, (.6, .8), 1.0, .2, nube=.3); h.linea(f, 1.6, .25, (.03, .03), crudo=True)
        for c, w, l in gotas:
            if l > 15 and min(a0, a1) < c < max(a0, a1): X, Y = E(yt, c - 2); h.linea([(X - 1.6, Y + 5), (X - 2, Y + l*.5), (X - 1.6, Y + l*.72)], .8, 0, alfa=.55)
    h.tapar(tapa); h.lavado(tapa, FRAMBUESA, .74, .5, (.8, .6), 1.8, .2, luz=(cx - 34, yt - 6, 58), nube=.4)
    h.linea(arco(yt, t1, t2 - 360, 150), 1.8, .3, (.01, .01), crudo=True)
    h.linea([(cx, yt), (E(yt, t1)[0]*.5 + cx*.5, E(yt, t1)[1]*.5 + yt*.5), E(yt, t1)], 1.5); h.linea([(cx, yt), (E(yt, t2)[0]*.5 + cx*.5, E(yt, t2)[1]*.5 + yt*.5), E(yt, t2)], 1.5)
    # fruta arriba
    menta(h, 146, 92, 22, 205); menta(h, 168, 88, 20, -28)
    fresa(h, 172, 82, 15, 14); arandano(h, 116, 104, 7.4); fresa(h, 136, 84, 17, -12); arandano(h, 158, 98, 7.8); arandano(h, 190, 101, 7); fresa(h, 156, 70, 14.500, 2)
    return h

# ------------------------------------------------------------------ tarta
def tarta(S=4):
    h = Hoja(320, 206, S, 23); cx, cy = 160, 86; N = 34
    on = lambda a, k=.019: 1 + k*math.cos(R(a*N))
    aro = np.array([(cx + 138*on(a)*math.cos(R(a)), cy + 51*on(a)*math.sin(R(a))) for a in np.linspace(0, 360, 361)])
    dentro = elipse(cx, cy - 1, 119, 41, irr=.006, rnd=h.rnd, n=160)
    base = lambda a: (cx + 110*math.cos(R(a)), cy + 47 + 40*math.sin(R(a)))
    h.lavado(elipse(cx + 4, 172, 124, 18), SOMBRA, .44, .2, (0, 0), 3, .2)
    pared = np.vstack([[ (cx + 138*on(a)*math.cos(R(a)), cy + 51*on(a)*math.sin(R(a))) for a in np.linspace(0, 180, 120)], [base(a) for a in np.linspace(180, 0, 90)]])
    h.tapar(pared); h.lavado(pared, TOSTADO, .74, .6, (.8, 1), 1.6, .3)
    h.lavado(np.vstack([[base(a) for a in np.linspace(0, 100, 60)], [(cx + 138*math.cos(R(a)), cy + 51*math.sin(R(a)) + 8) for a in np.linspace(60, 0, 40)]]), CARAMELO, .42, .3, (0, 0), 2)
    for i in range(N + 1):
        a = 360/N*(i + .5)
        if 2 < a < 178:
            x0, y0 = cx + 138*on(a)*math.cos(R(a)), cy + 51*on(a)*math.sin(R(a)); x1, y1 = base(a)
            h.linea([(x0, y0), (x0*.6 + x1*.4 + (1.6 if x0 > cx else -1.6), y0*.55 + y1*.45), (x1, y1)], 1.25, .2, (.02, .2))
    for i in range(N):
        a = 360/N*i
        if 4 < a < 86: h.linea([(cx + 137*math.cos(R(a)), cy + 51*math.sin(R(a)) + 7), (cx + 128*math.cos(R(a)), cy + 50*math.sin(R(a)) + 17), (cx + 119*math.cos(R(a)), cy + 48*math.sin(R(a)) + 28)], .7, .2, alfa=.7)
    h.linea([base(a) for a in np.linspace(181, -1, 90)], 1.9, .4, crudo=True)
    h.linea([(cx - 139, cy), (cx - 130, cy + 22), (cx - 110, cy + 47)], 1.8, .3); h.linea([(cx + 139, cy), (cx + 130, cy + 22), (cx + 110, cy + 47)], 1.8, .3)
    h.tapar(aro); h.lavado(aro, MIEL, .62, .55, (1, .8), 1.4, .3); h.linea(aro, 1.8, .25, (.01, .01), crudo=True)
    h.tapar(dentro); h.lavado(dentro, CREMA, .8, .3, (0, 0), 1.2); h.linea(dentro, 1.2, .3, (.02, .03), crudo=True)
    fr = []
    for f, n, d in ((.84, 18, 4), (.52, 11, 12), (.20, 4, 40)):
        for i in range(n):
            a = 360/n*i + d; x, y = cx + 119*f*math.cos(R(a)), cy - 4 + 41*f*math.sin(R(a)); fr.append((y, x, f, i, a))
    for y, x, f, i, a in sorted(fr):
        k = 1 + .14*(y - cy)/40
        if f == .84: (frambuesa if i % 2 else arandano)(h, x, y, (10.6 if i % 2 else 9.2)*k)
        elif f == .52: fresa(h, x, y, 12.8*k, math.degrees(math.atan2(41*math.sin(R(a)), 119*math.cos(R(a)))) - 90, mitad=True)
        else: arandano(h, x, y, 8.4*k)
    menta(h, cx - 2, cy - 7, 21, 208); menta(h, cx + 2, cy - 7, 21, -30); frambuesa(h, cx, cy - 7, 10.500)
    return h

# ------------------------------------------------------------------ choux y merengue
def bolita(h, x, y, rx, ry, glas=True, sem=0):
    n = 90; t = np.linspace(0, 2*math.pi, n); f = 1 + .020*np.cos(5*t + sem) + .018*np.sin(8*t + sem*2)
    p = np.c_[x + rx*np.cos(t)*f, y + ry*np.sin(t)*f*np.where(np.sin(t) > 0, .86, 1)]
    h.tapar(p); h.lavado(p, TOSTADO, .78, .6, (1, 1), 1.8, .3, luz=(x - rx*.35, y - ry*.1, rx*.9)); h.linea(p, 1.9, .3, (.01, .02), crudo=True)
    s2 = np.vstack([elipse(x, y, rx*.97, ry*.86, 8, 150, 40), elipse(x - 3, y - 7, rx*.97, ry*.80, 150, 8, 40)]); h.lavado(s2, CARAMELO, .5, .3, (0, 0), 1.4)
    for _ in range(5):
        a = h.rnd.uniform(20, 160); u = h.rnd.uniform(.45, .85); X, Y = x + rx*u*math.cos(R(a)), y + ry*u*math.sin(R(a))*.86
        h.linea([(X - 5, Y - h.rnd.uniform(0, 2)), (X, Y + h.rnd.uniform(-1, 2)), (X + 4, Y - h.rnd.uniform(-1, 2)), (X + 8, Y + h.rnd.uniform(-1, 1))], .85, .4)
    if glas:
        got = [(-.78, 5), (-.45, 13), (-.12, 7), (.2, 15), (.52, 8), (.82, 4)]
        u = np.linspace(-1, 1, 90); yy = [y - ry*.12 + 2 + sum(l*max(0, 1 - abs((q - c - .04*math.sin(sem))/.17)**2.8) for c, l in got) for q in u]
        inf = np.c_[x + rx*.965*u*.985, yy]; inf[0, 1] = inf[-1, 1] = y - ry*.12
        cap = np.vstack([inf, [(x + rx*f0*math.cos(a), y + ry*f0*math.sin(a)) for a, f0 in ((a, 1.0 + .018*math.cos(5*a + sem)) for a in np.linspace(-.12, -math.pi + .12, 60))]])
        h.tapar(cap); h.lavado(cap, CACAO, .96, .4, (.4, .4), 1.0, .2, nube=.22)
        br = suave([(x - rx*.55, y - ry*.42), (x - rx*.38, y - ry*.68), (x - rx*.12, y - ry*.80), (x - rx*.14, y - ry*.70), (x - rx*.34, y - ry*.55), (x - rx*.47, y - ry*.34)], .8, True); h.tapar(br); h.lavado(br, CACAO, .30, .1, (0, 0), .5)
        h.linea(cap, 1.7, .25, (.01, .02), crudo=True)

def merengue(h, x, y, t):
    capas = [(0, 1.0, .36), (-.36, .80, .32), (-.68, .56, .26), (-.94, .32, .2)]
    h.lavado(elipse(x + 3, y + t*.34, t*1.1, t*.2), SOMBRA, .5, .1, (0, 0), 1.4)
    for i, (dy, rx, ry) in enumerate(capas):
        p = elipse(x, y + dy*t, rx*t, ry*t, irr=.03, rnd=h.rnd); h.tapar(p); h.lavado(np.vstack([elipse(x, y + dy*t, rx*t, ry*t, -20, 120, 30), elipse(x - t*.25, y + dy*t - t*.06, rx*t*.8, ry*t*.8, 120, -20, 30)]), (226, 178, 186), .5, .2, (0, 0), 1)
        h.linea(elipse(x, y + dy*t, rx*t, ry*t, -150, 210 if i == 0 else 196, 60, irr=.02, rnd=h.rnd), 1.6, .3, (.04, .1), crudo=True)
        h.linea([(x - rx*t*.9, y + dy*t + ry*t*.1), (x - rx*t*.2, y + dy*t + ry*t*.45), (x + rx*t*.6, y + dy*t + ry*t*.1)], .8, .3, alfa=.75)
    q = suave([(x - t*.26, y - t*1.02), (x - t*.12, y - t*1.26), (x + t*.10, y - t*1.62), (x + t*.12, y - t*1.3), (x + t*.27, y - t*1.0), (x, y - t*.92)], .8, True); h.tapar(q); h.linea(q, 1.5, .2, (.02, .06), crudo=True)

def choux(S=4):
    h = Hoja(320, 232, S, 37)
    h.lavado(elipse(146, 204, 134, 15), SOMBRA, .46, .2, (0, 0), 3, .2)
    for i, (x, y, rx, ry, g) in enumerate([(64, 172, 45, 36, True), (222, 172, 45, 36, True), (143, 176, 46, 37, True), (102, 116, 44, 35, True), (184, 116, 44, 35, True), (143, 62, 43, 35, True)]):
        bolita(h, x, y, rx, ry, g, i*1.7)
    merengue(h, 288, 186, 25)
    return h

# ------------------------------------------------------------------ pan dulce
def panconcha(h, x, y, rx, ry, color, sem=0):
    n = 100; t = np.linspace(0, 2*math.pi, n); f = 1 + .012*np.cos(3*t + sem)
    pan = np.c_[x + rx*np.cos(t)*f, y + ry*np.sin(t)*f]
    h.tapar(pan); h.lavado(pan, TOSTADO, .82, .6, (1, 1), 1.6, .3); h.linea(pan, 2.0, .3, (.01, .02), crudo=True)
    A = (x + rx*.02, y + ry*.86); k = 7; an = np.linspace(168, 372, k + 1); P = lambda a, f=1: (x + rx*.86*f*math.cos(R(a)), y - ry*.05 + ry*.84*f*math.sin(R(a)))
    for i in range(k):
        a0, a1 = an[i] + 2.2, an[i+1] - 2.2; am = (a0 + a1)/2; p0, p1, pm = P(a0), P(a1), P(am, 1.10)
        c0 = ((A[0]+p0[0])/2 + rx*.17*math.cos(R(a0)), (A[1]+p0[1])/2 + ry*.10); c1 = ((A[0]+p1[0])/2 + rx*.17*math.cos(R(a1)), (A[1]+p1[1])/2 + ry*.10)
        sx = (i - (k-1)/2)*rx*.052
        q = suave([(A[0] + sx - 1, A[1] - abs(sx)*.3), c0, p0, pm, p1, c1, (A[0] + sx + 1, A[1] - abs(sx)*.3)], .9, True)
        h.tapar(q); h.lavado(q, color, .80, .5, (.6, .5), 1.2, .55, luz=(x - rx*.3, y - ry*.35, rx*.75), nube=.4); h.linea(q, 1.25, .35, (.01, .02), crudo=True)
        for _ in range(3):  # cuarteado de la cubierta
            u = h.rnd.uniform(.35, .85); X, Y = A[0] + (pm[0]-A[0])*u, A[1] + (pm[1]-A[1])*u
            h.linea([(X - 4, Y + h.rnd.uniform(-2, 2)), (X, Y + h.rnd.uniform(-1.500, 1.500)), (X + 4, Y + h.rnd.uniform(-2, 2))], .65, .3, alfa=.7)
    h.rayado(np.vstack([elipse(x, y, rx*.985, ry*.985, 5, 95, 40), elipse(x - 5, y - 6, rx*.95, ry*.95, 95, 5, 40)]), -50, 3.2, .75, .7)

def pan(S=4):
    h = Hoja(320, 214, S, 51)
    h.lavado(elipse(160, 186, 138, 18), SOMBRA, .46, .2, (0, 0), 3, .2)
    panconcha(h, 96, 100, 80, 70, (246, 200, 96), 1.0); panconcha(h, 216, 118, 88, 77, (240, 142, 162), 2.2)
    return h

