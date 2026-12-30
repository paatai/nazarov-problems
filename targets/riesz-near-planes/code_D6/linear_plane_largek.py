# Curated by Paata Ivanisvili
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln
from linear_plane import Phi
def forms(k,l,L,N=170,NC=260):
    x,w=leggauss(N); a=(x+1)*L/2; w=w*L/2; th,wt=leggauss(NC); th=(th+1)*np.pi/2; wt=wt*np.pi/2; c=np.cos(th)
    ang=eval_gegenbauer(l,(k-2)/2,c)/eval_gegenbauer(l,(k-2)/2,1.0); lw=(k-2)*np.log(np.sin(th)); W=wt*np.exp(lw-lw.max())*ang
    A=a[:,None,None]; B=a[None,:,None]; K2=np.maximum(A**2+B**2-2*A*B*c[None,None,:],0); K=np.sqrt(K2); f=np.sqrt(np.pi/2)
    lr=0.5*(k-1)*np.log(a); 
    # weights a^{(k-1)/2} grow; the kernel decays like exp(-K2/2): combine logs
    lg=lr[:,None,None]+lr[None,:,None]-K2/2; sc=lg.max(); E=np.exp(lg-sc)
    P1=f*E*((A+B)*(1-K2/2-(A-B)**2/2)+K**3); PN=f*E*(A+B); N0=E*(1+0.5*(A+B))
    PH=Phi(K2/2)*np.exp(lr[:,None,None]+lr[None,:,None]-sc)-Phi((A**2+B**2)/2)*np.exp(lr[:,None,None]+lr[None,:,None]-sc)
    s=np.sqrt(w); o=lambda M:(s[:,None]*(M*W).sum(2)*s[None,:])
    g=s*np.exp(lr-a**2/2-(lr-a**2/2).max()); return o(P1+PH),o(PN),o(N0),g
for k in (12,20,40,80):
    L=np.sqrt(k)*1.9+6
    for l in range(4):
        M1,MN,N0,g=forms(k,l,L); n=len(g); P=np.eye(n)
        if l==0: g=g/np.linalg.norm(g); P=np.linalg.svd(np.eye(n)-np.outer(g,g))[0][:,:n-1]
        s=lambda M:P.T @ ((M+M.T)/2) @ P; ev,U=np.linalg.eigh(s(N0)); keep=ev>1e-8*ev.max(); U=U[:,keep]/np.sqrt(ev[keep])
        out=[round(float(np.linalg.eigvalsh(U.T @ (s(M1)+kap*s(MN)) @ U)[0]),3) for kap in (0.6*(k-1),k-1.0,2*(k-1.0))]
        print("k",k,"l",l,"kappa=0.6(k-1),k-1,2(k-1):",out,"dim",int(keep.sum()),flush=True)
