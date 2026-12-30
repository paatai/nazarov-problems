# Curated by Paata Ivanisvili
# Certificate for (D), M = 2, junction in the middle of J = [-c,c]: positivity of kappa and the moment condition (a).
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def setup(B, c=.5, n=60):
    t,w=leggauss(n); t=c*t; w=c*w
    K=np.sqrt(w)[:,None]*B*np.sinc(B*(t[:,None]-t[None,:]))*np.sqrt(w)[None,:]
    lam,V=np.linalg.eigh(K); l0=lam[-1]; psi=V[:,-1]/np.sqrt(w); psi*=np.sign(psi.sum())
    # half interval nodes
    u,v=leggauss(n); u=c/2+c/2*u; v=c/2*v
    psih=(B*np.sinc(B*(u[:,None]-t[None,:])) @ (w*psi))/l0
    return t,w,psi,l0,u,v,psih
def quantities(B, y, c=.5):
    t,w,psi,l0,u,v,psih=setup(B,c)
    sc=np.sin(2*np.pi*np.outer(y,u)) @ (v*psih); cc=np.cos(2*np.pi*np.outer(y,u)) @ (v*psih)
    m=400; yy,ww=leggauss(m); yy=B/2*yy; ww=B/2*ww
    Psi=lambda s: np.cos(2*np.pi*np.outer(s,t)) @ (w*psi)
    P=Psi(yy); Py=Psi(y)
    inside=np.abs(y)<B/2
    D=yy[None,:]-y[:,None]; D=np.where(np.abs(D)<1e-13,1e-13,D)
    R=((P[None,:]-Py[:,None])/D) @ ww+Py*np.log(np.abs((B/2-y)/(B/2+y)))
    sinf=-R/(2*np.pi*l0); st=sinf-sc
    off=l0*(sc**2+2*st*sc-cc**2)          # = -Upsilon on I^c ; kappa = off/|b|^4
    on=(1-l0)*(cc**2-sc**2)+2*l0*st*sc    # = kappa |b|^4 on I
    b2=sc**2+cc**2
    dens=np.where(inside,on,off)/b2       # |p_2|^2
    return l0,dens,on,off,inside,sc,cc,st
if __name__=="__main__":
    for B in [.2,.5,1.,2.,3.,4.]:
        y=np.concatenate([np.linspace(1e-6,B/2-1e-6,400),np.linspace(B/2+1e-6,B/2+30,6000)])
        l0,dens,on,off,ins,sc,cc,st=quantities(B,y)
        print("B",B,"lam0",round(l0,6),"min dens on I",dens[ins].min(),"min dens off I",dens[~ins].min(),"dens at 30:",dens[-1])
