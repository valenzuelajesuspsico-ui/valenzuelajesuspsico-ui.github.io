import sys, cv2, numpy as np, trazo, importlib, os
D='/tmp/dibujos_sal/'; os.makedirs(D, exist_ok=True)
import galletas, postres, chicos
def webp(ruta, rgba):
    b=np.dstack([rgba[...,2],rgba[...,1],rgba[...,0],rgba[...,3]]); cv2.imwrite(ruta,(np.clip(b,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
def acuarela(h, esc, tinta=(39,69,78)):
    im=h.imagen(tinta=tinta,escala=esc); al=1-im.min(axis=2); a2=np.maximum(al,1e-4)[...,None]
    return np.dstack([np.clip((im-(1-a2))/a2,0,1),al])
def saca(nombre, f, esc=2.5, grosor=None, gis=False, S=4):
    trazo.GROSOR=grosor or 1.0
    h=f(S) if f.__code__.co_argcount else f()
    webp(D+nombre+'.webp', acuarela(h,esc))
    if gis: webp(D+nombre+'-gis.webp', h.gis(escala=esc))
