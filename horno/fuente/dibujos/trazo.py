"""Motor de dibujo: línea de pluma con presión variable y lavados de acuarela. Medidas en px a 1x."""
import math, random
import numpy as np, cv2, skia

GROSOR = 1.0  # multiplica el ancho de la línea; más alto para dibujos que se verán chicos

def ruido1(n, escala, rnd):
    """Ruido suave de una dimensión, entre -1 y 1."""
    k = max(4, int(n / max(1, escala)) + 4)
    v = np.array([rnd.uniform(-1, 1) for _ in range(k)], np.float32)
    x = np.linspace(1, k - 2.001, n); i = x.astype(int); t = x - i
    a, b, c, d = v[i - 1], v[i], v[i + 1], v[np.minimum(i + 2, k - 1)]
    return .5 * (2*b + (c - a)*t + (2*a - 5*b + 4*c - d)*t*t + (3*b - a - 3*c + d)*t**3)

def ruido2(h, w, celda, semilla, octavas=3):
    rs = np.random.RandomState(semilla); out = np.zeros((h, w), np.float32); amp, tot = 1., 0.
    for o in range(octavas):
        c = max(2., celda / 2**o)
        a = rs.rand(int(h / c) + 4, int(w / c) + 4).astype(np.float32)
        g = cv2.resize(a, (int(a.shape[1] * c) + 1, int(a.shape[0] * c) + 1), interpolation=cv2.INTER_CUBIC)
        out += amp * g[int(c):int(c) + h, int(c):int(c) + w]; tot += amp; amp *= .5
    return np.clip(out / tot, 0, 1)

def suave(pts, paso=1.1, cerrado=False):
    """Catmull-Rom y remuestreo por longitud."""
    p = np.asarray(pts, float)
    if len(p) > 2 and len(p) < 60:
        q = np.vstack([p[-1], p, p[0], p[1]]) if cerrado else np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]])
        res = []
        for i in range(1, len(q) - 2):
            t = np.linspace(0, 1, 14, endpoint=False)[:, None]
            a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]
            res.append(.5*(2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
        p = np.vstack(res + [q[-2][None]])
    elif cerrado:
        p = np.vstack([p, p[:1]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    n = max(3, int(s[-1] / paso))
    u = np.linspace(0, s[-1], n)
    return np.c_[np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])]

def elipse(cx, cy, rx, ry, a0=0, a1=360, n=None, rot=0, irr=0, rnd=None, esc=9):
    n = n or max(24, int(abs(a1 - a0) / 3))
    t = np.radians(np.linspace(a0, a1, n))
    f = 1 + (irr * ruido1(n, esc, rnd) if irr else 0)
    if irr and abs(a1 - a0) >= 359:
        k = n // 6; w = np.linspace(0, 1, k); f[-k:] = f[-k:] * (1 - w) + f[0] * w
    x, y = rx * np.cos(t) * f, ry * np.sin(t) * f
    r = math.radians(rot)
    return np.c_[cx + x*math.cos(r) - y*math.sin(r), cy + x*math.sin(r) + y*math.cos(r)]

def caja(x, y, w, h, r=4, n=7):
    """Rectángulo de esquinas redondas, en puntos seguidos."""
    p = []
    for cx, cy, a in ((x+w-r, y+r, -90), (x+w-r, y+h-r, 0), (x+r, y+h-r, 90), (x+r, y+r, 180)):
        p += [(cx + r*math.cos(math.radians(a + 90*i/n)), cy + r*math.sin(math.radians(a + 90*i/n))) for i in range(n+1)]
    p = np.array(p + p[:1]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; u = np.linspace(0, s[-1], int(s[-1]/1.1))
    return np.c_[np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])]

class Hoja:
    def __init__(s, w, h, S=4, semilla=1, grosor=None):
        s.g = GROSOR if grosor is None else grosor
        s.w, s.h, s.S = w, h, S; s.W, s.H = int(w*S), int(h*S)
        s.rnd = random.Random(semilla); s.sem = semilla * 100
        s.sup = skia.Surface(s.W, s.H); s.c = s.sup.getCanvas(); s.c.clear(skia.Color(0, 0, 0, 0)); s.c.scale(S, S)
        s.lav = np.ones((s.H, s.W, 3), np.float32); s.obj = np.zeros((s.H, s.W), np.float32)
        s.Y, s.X = np.mgrid[0:s.H, 0:s.W].astype(np.float32)

    def camino(s, pts, cerrado=True):
        p = skia.Path(); p.addPoly([skia.Point(float(a), float(b)) for a, b in pts], cerrado); return p

    def mascara(s, camino):
        m = skia.Surface(s.W, s.H); c = m.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); c.scale(s.S, s.S)
        c.drawPath(camino if isinstance(camino, skia.Path) else s.camino(camino), skia.Paint(AntiAlias=True, Color=skia.ColorBLACK))
        return np.array(m.makeImageSnapshot().toarray())[..., 3].astype(np.float32) / 255

    def tapar(s, pts, lavado=True):
        """Lo de atrás no se transparenta: borra línea y color dentro de la figura."""
        cam = pts if isinstance(pts, skia.Path) else s.camino(pts)
        s.c.drawPath(cam, skia.Paint(AntiAlias=True, BlendMode=skia.kClear))
        if lavado:
            m = s.mascara(cam); s.obj = np.maximum(s.obj, m); m = m[..., None]; s.lav = s.lav * (1 - m) + m

    def linea(s, pts, w=1.7, tem=.3, punta=(.10, .16), pres=.45, cerrado=False, alfa=1.0, crudo=False):
        p = np.asarray(pts, float) if crudo else suave(pts, cerrado=cerrado)
        n = len(p)
        if n < 3: return
        d = np.gradient(p, axis=0); L = np.hypot(d[:, 0], d[:, 1]) + 1e-6; nx, ny = -d[:, 1]/L, d[:, 0]/L
        p = p + np.c_[nx, ny] * (tem * ruido1(n, 16, s.rnd))[:, None]
        a = w * s.g * (1 - pres*.35 + pres * ruido1(n, 26, s.rnd) * .6)
        u = np.linspace(0, 1, n)
        if punta[0]: a *= np.clip(u / punta[0], 0, 1) ** .6 * .85 + .15
        if punta[1]: a *= np.clip((1 - u) / punta[1], 0, 1) ** .6 * .85 + .15
        a = np.maximum(a, .32 * s.g) / 2
        pol = np.vstack([p + np.c_[nx, ny] * a[:, None], (p - np.c_[nx, ny] * a[:, None])[::-1]])
        s.c.drawPath(s.camino(pol), skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * alfa))))

    def relleno(s, pts, alfa=1.0):
        s.c.drawPath(s.camino(pts), skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * alfa))))

    def punto(s, x, y, r, alfa=1.0):
        s.c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(255 * alfa))))

    def rayado(s, region, ang=-55, sep=3.4, w=.75, alfa=.85, largo=(.55, 1.0), densidad=1.0):
        """Rayado de sombra dentro de una figura, con largos desiguales."""
        r = skia.Region(); cam = s.camino(region); b = cam.getBounds()
        s.c.save(); s.c.clipPath(cam, skia.ClipOp.kIntersect, True)
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        cx, cy = b.centerX(), b.centerY(); R = math.hypot(b.width(), b.height()) / 2 + 2
        t = -R
        while t < R:
            if s.rnd.random() < densidad:
                k = s.rnd.uniform(*largo); o = s.rnd.uniform(-1, 1) * (1 - k) * R
                x0, y0 = cx + nx*t + ux*(o - R*k), cy + ny*t + uy*(o - R*k)
                x1, y1 = cx + nx*t + ux*(o + R*k), cy + ny*t + uy*(o + R*k)
                s.linea([(x0, y0), ((x0+x1)/2 + s.rnd.uniform(-.5, .5), (y0+y1)/2 + s.rnd.uniform(-.5, .5)), (x1, y1)], w, tem=.12, punta=(.05, .3), alfa=alfa)
            t += sep * s.rnd.uniform(.8, 1.2)
        s.c.restore()

    def lavado(s, pts, color, fuerza=.62, borde=.55, desfase=(1.6, 1.2), dist=2.6, grano=.28, luz=None, nube=.55, recorte=None):
        """Mancha de acuarela: orilla cargada, grano del papel y zonas más aguadas."""
        s.sem += 1; S = s.S
        cam = pts if isinstance(pts, skia.Path) else s.camino(pts)
        m = s.mascara(cam)
        dx = (ruido2(s.H, s.W, 26*S, s.sem) - .5) * 2 * dist * S + (ruido2(s.H, s.W, 6*S, s.sem+7) - .5) * dist * S
        dy = (ruido2(s.H, s.W, 26*S, s.sem+13) - .5) * 2 * dist * S + (ruido2(s.H, s.W, 6*S, s.sem+17) - .5) * dist * S
        m = cv2.remap(m, s.X + dx - desfase[0]*S, s.Y + dy - desfase[1]*S, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        m = cv2.GaussianBlur(m, (0, 0), .55*S)
        m = np.clip((m - .32) / .36, 0, 1)
        orilla = np.clip(m - cv2.GaussianBlur(m, (0, 0), 2.6*S), 0, 1)
        fondo = 1 - nube * ruido2(s.H, s.W, 38*S, s.sem+23)
        gr = 1 + grano * (ruido2(s.H, s.W, 2.2*S, s.sem+31, 2) - .5) * 2
        a = m * fondo * gr
        if luz is not None:  # (x, y, radio): zona de luz donde el color casi no llega
            x, y, r = luz; d = np.hypot(s.X/S - x, s.Y/S - y) / r
            a *= np.clip(.28 + .72 * np.clip(d - .25, 0, 1), 0, 1)
        a = np.clip(fuerza * (a + borde * orilla * 1.5), 0, 1)
        if recorte is not None: a *= s.mascara(recorte)
        col = np.array(color, np.float32) / 255
        s.lav *= 1 - a[..., None] * (1 - col)

    def tinta(s):
        return np.array(s.sup.makeImageSnapshot().toarray())[..., 3].astype(np.float32) / 255

    def imagen(s, tinta=(39, 69, 78), fuerza_tinta=.94, escala=3):
        a = s.tinta() * fuerza_tinta
        gr = 1 - .10 * ruido2(s.H, s.W, 1.6*s.S, 991, 2); a = a * gr
        im = s.lav * (1 - a[..., None]) + np.array(tinta, np.float32) / 255 * a[..., None]
        im = cv2.resize(im, (int(s.w*escala), int(s.h*escala)), interpolation=cv2.INTER_AREA)
        return np.clip(im, 0, 1)

    def gis(s, tinta=(250, 247, 238), escala=3):
        """El mismo dibujo en gis sobre pizarra: RGBA, línea clara y color empolvado."""
        c = 1 - s.lav; a = np.clip(c.max(axis=2), 0, 1); col = 1 - c / np.maximum(a, 1e-3)[..., None]
        cl = (.82 - .62 * a)[..., None]; col = np.where((a > .02)[..., None], col * (1 - cl) + cl, .93)
        g1 = ruido2(s.H, s.W, 1.7*s.S, 771, 2); g2 = ruido2(s.H, s.W, 12*s.S, 773, 2)
        grano = np.clip(.90 + .62*(g1 - .5) + .22*(g2 - .5), .30, 1)
        polvo = s.obj * (.46 + .40 * np.clip(a * 1.5, 0, 1)) * grano
        l = s.tinta() * np.clip(.80 + .55*(g1 - .5), 0, 1)
        al = polvo * (1 - l) + l
        rgb = col * (polvo * (1 - l))[..., None] + np.array(tinta, np.float32)/255 * l[..., None]
        P = cv2.resize(np.dstack([rgb, al]), (int(s.w*escala), int(s.h*escala)), interpolation=cv2.INTER_AREA)
        al = P[..., 3]; rgb = P[..., :3] / np.maximum(al, 1e-4)[..., None]
        return np.dstack([np.clip(rgb, 0, 1), al])

    def guardar(s, ruta, **k):
        """PNG con transparencia: el blanco del papel se vuelve transparente."""
        im = s.imagen(**k); al = 1 - im.min(axis=2); al2 = np.maximum(al, 1e-4)[..., None]
        rgb = np.clip((im - (1 - al2)) / al2, 0, 1)
        out = np.dstack([rgb[..., ::-1], al]); cv2.imwrite(ruta, (out * 255 + .5).astype(np.uint8))
        return im
