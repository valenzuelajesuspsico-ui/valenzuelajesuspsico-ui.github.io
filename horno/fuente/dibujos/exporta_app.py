# Exporta los dibujos de la app a ../img. Uso: python3 exporta_app.py [nombres]
import sys, os; AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
import cv2, numpy as np, trazo, importlib
from exporta import acuarela
from concurrent.futures import ProcessPoolExecutor
D=os.path.join(AQUI,'..','img',''); os.makedirs(D,exist_ok=True)
def recorta(rgba, m=4):
    a=rgba[...,3]>.02; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]
    y0,y1,x0,x1=max(0,ys[0]-m),min(a.shape[0],ys[-1]+m+1),max(0,xs[0]-m),min(a.shape[1],xs[-1]+m+1); return rgba[y0:y1,x0:x1]
def uno(t):
    n,mod,fn,esc,g,q,cort=t; trazo.GROSOR=g or 1.0; m=importlib.import_module(mod); h=getattr(m,fn)(); im=acuarela(h,esc); im=recorta(im) if cort else im
    b=np.dstack([im[...,2],im[...,1],im[...,0],im[...,3]]); f=D+n+'.webp'; cv2.imwrite(f,(np.clip(b,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q]); return n,im.shape[1],im.shape[0],os.path.getsize(f)
T=[(n,'pasteles2',n,1.75,None,82,True) for n in ('molde_redondo','molde_plancha')]+[(n,'pasteles2',n,1.12,None,82,True) for n in ('tresleches','bizcocho','angel')]
T+=[(n,'postres2',n,1.12,None,82,True) for n in ('flan','jericalla','crujiente','quebrada','merengues','capirotada','calabaza','manzanas','pina')]+[('cuaderno','postres2','cuaderno',2.2,None,82,True),('termometro','postres2','termometro',2.2,None,82,True)]
T+=[(n,'postres',n,1.12,1.4,82,True) for n in ('pastel','tarta','choux')]+[('mantequilla','interfaz','mantequilla',1.12,1.4,82,True)]
T+=[(n,'pasteles2',n,2.2,None,80,False) for n in ('p_hundido','p_volcan','p_crudo','p_tostado','p_pegado','p_apretado')]+[(n,'fallas2',n,2.2,None,80,False) for n in ('t_encogida','t_aguada','t_tostada','f_hoyitos','f_liquido','f_roto','c_bajado','c_crudo','e_pegajoso','e_dorado')]+[(n,'interfaz',n,2.2,None,80,False) for n in ('m_extendida','m_tostada','m_cruda','m_dura')]
T+=[('perilla','aparato','perilla',2.7,None,82,False),('perillita','aparato','perillita',2.7,None,82,False),('inicio_no','aparato','inicio_no',2.7,None,82,False),('inicio_si','aparato','inicio_si',2.7,None,82,False)]+[(n,'aparato',n,2.6,None,82,False) for n in ('b_vacio','b_vent','b_luz','b_hielo')]+[(n,'aparato',n,2.1,None,78,True) for n in ('rej_abajo','rej_medio','rej_arriba','espacios')]
T+=[('horno','chicos','horno',2.3,None,82,True),('abeja','chicos','abeja',2.2,None,84,True)]+[(n,'interfaz',n,1.9,None,72,False) for n in ('pantalla','caliente','boton','contorno','mancha','pincel','tiempo')]
if __name__=='__main__':
    el=[t for t in T if not sys.argv[1:] or t[0] in sys.argv[1:]]; tot=0
    with ProcessPoolExecutor(2) as ex:
        for n,w,hh,b in ex.map(uno,el): tot+=b; print(f'{n} {w}x{hh} {b//1024}K',end=' | ')
    print('\nTOTAL',tot//1024,'KB',len(el))
