# Curated by Paata Ivanisvili
# DO3 near region, step N2: how low can a contact point be?
import numpy as np
from math import *
c=0.6896416352122605; C1,C2,C4=.032,.13,.07; LAM=.63  # |s-centroid| <= .8-.2*beta, beta>=.853
xg,wg=np.polynomial.legendre.leggauss(40); tt=(xg+1)/2; ww=wg/2
def kappa(D):
    q=((1-tt)*D+tt)**2; A0=np.dot(ww,4*tt**3*(1-tt)**2/q);A1=np.dot(ww,4*tt**4*(1-tt)/q);A2=np.dot(ww,4*tt**5/q); return A0-A1*A1/A2
Dg=np.linspace(0,1.2,121); Kg=np.array([kappa(D) for D in Dg]); kap=lambda D: np.interp(D,Dg,Kg)
psi=np.linspace(-pi,pi,721)
def seg(y1,y2,v):
    # returns max over psi of <n,v>+R*(PB-L*lam0)-c for the segment y1,y2 (3-dim vectors)
    f=(y1-y2)/np.linalg.norm(y1-y2); n=y1-(y1 @ f)*f; s1=(y1-n) @ f; s2=-(y2-n) @ f; a=f @ v; b=sqrt(max(1-a*a,0)); vp=(v-a*f)/b; wv=np.cross(f,vp)
    k=(n @ vp)*np.cos(psi)+(n @ wv)*np.sin(psi); nn2=n @ n; R=np.where(k<0,-k+np.sqrt(1-nn2+k*k),sqrt(1-nn2))
    bp=s1/R; bm=s2/R; X=2-bp-bm; PB=c+C1*X+C2*abs(a)*np.abs(bp-bm)-C4*a*a; L=np.minimum(1-np.cos(psi),1); lam0=b*c-LAM*abs(a)
    val=n @ v+R*(PB-L*lam0)-c
    return val.max(), (abs(a), max((1-bp).max(),(1-bm).max()), np.abs(bp-bm).max(), sqrt(nn2))
if __name__=='__main__':
    # coordinates (e,v',w)
    best=0; rec=None; ext=np.zeros(4)
    for a0 in np.linspace(-.1021,.1021,17):
        v=np.array([a0,sqrt(1-a0*a0),0])
        for bp in (.96,.98,1.):
            for eta in np.concatenate([np.linspace(0,.03,61),np.linspace(.035,.3026,55)]):
                for wfrac in np.linspace(0,1,13):
                    # w^2 kappa(D) <= .00582
                    w=0.4
                    for _ in range(40): w=sqrt(.00582/kap(sqrt(eta**2+w*w)))
                    w*=wfrac; s=sqrt(1-eta**2-w*w)
                    val,e=seg(np.array([bp,0,0]),np.array([-s,-eta,w]),v)
                    if val>=0:
                        ext=np.maximum(ext,e)
                        if eta>best: best,rec=eta,(a0,bp,w,val)
    print('largest admissible depth eta',best,rec,'ranges |a|,x,|x-y|,|n|',ext)
