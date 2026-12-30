# Curated by Paata Ivanisvili
# macroscopic two-cluster formula: solve for (A,B), compute w(x)-w(x*) = int log|(x-t)/(x*-t)| dnu - (u(x)-u(x*)) and compare with int log 1/(t-x*) dnu
import numpy as np
from scipy.optimize import brentq, minimize
rng=np.random.default_rng(1)
def solveAB(t,nu,s):
    # c, r with t in (c-r,c+r): F1: sum nu/sqrt(r^2-(t-c)^2) = s ; F2: sum nu (t-c)/sqrt(..)=0
    def cr(r):
        lo,hi=t.max()-r,t.min()+r; f=lambda c: (nu*(t-c)/np.sqrt(np.maximum(r*r-(t-c)**2,1e-300))).sum()
        e=1e-13*(1+r); return brentq(f,lo+e,hi-e,xtol=1e-15)
    rmin=(t.max()-t.min())/2
    def g(lr):
        r=rmin+np.exp(lr); c=cr(r); return (nu/np.sqrt(r*r-(t-c)**2)).sum()-s
    a,b=-27.,8.
    if g(a)<0: return None
    lr=brentq(g,a,b,xtol=1e-13); r=rmin+np.exp(lr); return cr(r),r
def wdiff(t,nu,c,r,xs,x,K=160):
    # w(x)-w(xs), w' = (1/2) sum nu (1-S(y)/S(t))/(y-t), S(y)=sqrt(r^2-(y-c)^2)_+ ; Gauss-Legendre pieces
    pts=sorted(set([xs,x]+[p for p in (c-r,c+r) if xs<p<x])); tot=0; St=np.sqrt(r*r-(t-c)**2)
    z,w=np.polynomial.legendre.leggauss(K)
    for a,b in zip(pts[:-1],pts[1:]):
        # substitution to soften square roots
        th=(z+1)*np.pi/2; y=a+(b-a)*(1-np.cos(th))/2; dy=(b-a)/2*np.sin(th)*np.pi/2*w
        Sy=np.sqrt(np.maximum(r*r-(y-c)**2,0)); d=y[:,None]-t[None,:]; q=np.where(np.abs(d)>1e-9,(1-Sy[:,None]/St[None,:])/np.where(np.abs(d)>1e-9,d,1),((y-c)[:,None]/St[None,:]**2)); tot+=(dy*(q*nu).sum(1)).sum()/2
    return tot
if __name__=="__main__":
    worst=(9,)
    for it in range(40000):
        k=rng.integers(1,5); t=np.sort(rng.random(k)); 
        if rng.random()<.5: t=np.clip(t**rng.choice([.2,3.]),0,1)
        if k>1 and np.diff(t).min()<1e-4: continue
        nu=rng.dirichlet(np.ones(k)*rng.choice([.3,1.,3.])); s=np.exp(rng.uniform(np.log(.3),np.log(12)))
        if t.min()<1e-3: continue
        try: ab=solveAB(t,nu,s)
        except Exception: continue
        if ab is None: continue
        c,r=ab; L=(nu*np.log(1/t)).sum(); x=rng.random() if rng.random()<.7 else 1.
        v=L-wdiff(t,nu,c,r,0.,x)
        if v<worst[0]: worst=(v,s,t.round(4),nu.round(3),round(x,3),"zone",round(c-r,3),round(c+r,3),"L",round(L,4)); print(worst,flush=True)
