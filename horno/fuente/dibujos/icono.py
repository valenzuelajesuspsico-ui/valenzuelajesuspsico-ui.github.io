"""Ícono de la app: el horno con una abeja encima. Uso: python3 icono.py → ../../icon-*.png"""
import os, sys, math; AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
import numpy as np, cv2, trazo
from trazo import *
MIEL=(246,190,84); CIELO=(150,200,218); SOMBRA=(150,176,184)

def icono(S=11):
    h=Hoja(128,128,S,5,1.0)
    h.lavado(caja(-14,-14,156,156,2),CIELO,.62,.2,(0,0),3,.22,nube=.34)
    h.lavado(elipse(64,108,46,5),(70,110,126),.42,.1,(0,0),1.4)
    # patas y cuerpo
    for x in (30,86): p=caja(x,102,12,6.5,2); h.tapar(p); h.lavado(p,SOMBRA,.7,.3,(0,0),.4); cierra(h,p,2.4)
    cj=caja(21,54,86,50,8); h.tapar(cj); h.lavado(cj,(190,206,212),.36,.6,(1.0,.8),1.2,.16,nube=.4); cierra(h,cj,3.3,.03)
    # vidrio con el pastel adentro
    v=caja(28.5,62,49,34,5); h.tapar(v); h.lavado(v,(246,166,72),.95,.45,(.3,.3),.8,.2,luz=(53,80,25),nube=.25); cierra(h,v,2.6,.03)
    m=np.array([(38,81.5),(68,81.5),(66,91.5),(40,91.5)],float); m=np.vstack([np.linspace(m[i],m[(i+1)%4],14,endpoint=False) for i in range(4)])
    h.tapar(m); h.lavado(m,(206,214,216),.55,.4,(0,0),.4); cierra(h,m,1.9)
    q=np.vstack([elipse(53,82,16,11,180,360,40),[[69,82],[37,82]]]); h.tapar(q); h.lavado(q,(222,150,84),.8,.5,(0,0),.5,luz=(50,76,9)); cierra(h,q,1.9)
    # tablero
    l=caja(84.5,63,15.5,11,2.4); h.tapar(l); h.lavado(l,(120,182,210),.85,.4,(0,0),.4); cierra(h,l,2.0)
    k=elipse(92.2,86.5,7,7); h.tapar(k); h.lavado(k,(214,224,226),.4,.4,(0,0),.4); cierra(h,k,2.2); h.linea([(92.2,81.2),(92.2,83.4),(92.2,86)],2.0,0,(0,0))
    abeja(h,60,54.5,1.2); return h

def cierra(h,p,w,tem=.1):
    """Contorno cerrado sin muesca: la línea se encima un poco donde termina."""
    h.linea(np.vstack([p,p[1:max(6,len(p)//14)]]),w,tem,(0,0),pres=.3,crudo=True)

def abeja(h,x,y,k=1.0):
    """Abeja redonda y risueña, posada en el horno. x, y es donde se apoya."""
    P=lambda a,b:(x+a*k,y+(b-14)*k)
    for a,b,rot,rx,ry in ((4.5,-13.5,112,12,7.6),(13.5,-10.5,146,10.5,6.6)):
        p=elipse(*P(a,b),rx*k,ry*k,rot=rot); h.tapar(p); h.lavado(p,(206,226,234),.4,.7,(.3,.3),.6); cierra(h,p,2.0)
    c=suave([P(*q) for q in ((-9,1),(-5,-8),(5,-10.5),(16,-7),(22,2),(16,11),(5,14),(-5,11))],.7,True)
    h.tapar(c); h.lavado(c,MIEL,1.0,.4,(0,0),.7,.12,luz=(*P(4,-5),11*k),nube=.16)
    for a in (5.5,13.8):
        f=suave([P(*q) for q in ((a-2.3,-14),(a+2.1,-14),(a+3.6,1),(a+1.8,17),(a-2.6,17),(a-.8,1))],.7,True)
        h.c.drawPath(skia.Op(h.camino(f),h.camino(c),skia.PathOp.kIntersect_PathOp),skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,236)))
    cierra(h,c,2.5); h.linea([P(21.5,2),P(24.5,2.6),P(27,2)],2.4,0,(0,.6))
    b=elipse(*P(-10,2),10.6*k,10.2*k); h.tapar(b); h.lavado(b,(250,206,112),.9,.4,(0,0),.6,.12,luz=(*P(-13,-2),8*k),nube=.15); cierra(h,b,2.5)
    h.lavado(elipse(*P(-4.9,5.4),2.7*k,1.9*k),(232,120,96),.62,.1,(0,0),.3)
    for a in (-14.4,-6.6): h.punto(*P(a,1),1.75*k)
    h.linea([P(-13.4,4.8),P(-12.2,6.5),P(-10.7,7.1),P(-9.2,6.5),P(-8,4.8)],1.7,0,(.1,.1))
    for a,b in (((-14,-7.4),(-19,-14.5)),((-8,-8),(-8.6,-16))): h.linea([P(*a),P((a[0]+b[0])/2-1.2,(a[1]+b[1])/2),P(*b)],1.9,.05,(0,0)); h.punto(*P(*b),1.8*k)

def fondo(k,S=8):
    """Solo el papel azul y la sombra, para la versión que Android recorta en círculo."""
    h=Hoja(128,128,S,5,1.0); h.lavado(caja(-14,-14,156,156,2),CIELO,.62,.2,(0,0),3,.22,nube=.34); h.lavado(elipse(64,64+(108-64)*k,46*k,5*k),(70,110,126),.42,.1,(0,0),1.4); return h.imagen(escala=4)

if __name__=='__main__':
    D=os.path.join(AQUI,'..','..',''); h=icono(); im=cv2.resize(h.imagen(escala=8),(1024,1024),interpolation=cv2.INTER_AREA); png=lambda x:(np.clip(x,0,1)[...,::-1]*255+.5).astype(np.uint8)
    m=skia.Surface(2048,2048); m.getCanvas().drawRoundRect(skia.Rect(0,0,2048,2048),460,460,skia.Paint(AntiAlias=True,Color=skia.ColorBLACK)); al=np.array(m.makeImageSnapshot().toarray())[...,3]
    for t in (512,192): cv2.imwrite(D+f'icon-{t}.png',np.dstack([cv2.resize(png(im),(t,t),interpolation=cv2.INTER_AREA),cv2.resize(al,(t,t),interpolation=cv2.INTER_AREA)]))
    k=.87; M=np.float32([[k/2,0,256*(1-k)],[0,k/2,256*(1-k)]]); mas=cv2.resize(np.maximum(h.obj,h.tinta()),(1024,1024),interpolation=cv2.INTER_AREA)
    a=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),.6),M,(512,512),flags=cv2.INTER_AREA); b=cv2.warpAffine(cv2.GaussianBlur(mas,(0,0),.6),M,(512,512),flags=cv2.INTER_AREA)[...,None]; cv2.imwrite(D+'icon-maskable-512.png',png(a*b+fondo(k)*(1-b)))
    print([(f,os.path.getsize(D+f)//1024) for f in ('icon-192.png','icon-512.png','icon-maskable-512.png')])
