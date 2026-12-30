# Curated by Paata Ivanisvili
# checks for the capacity theorem (Section 5 of C5)
import numpy as np, sys
from rkl import *
from crit import zerosE
from fam import lists
r=.44; B=2*np.log((1+r*r)/(1-r*r)); print("B(.44)=%.4f, slope bound 2r/(1-r^2)*sqrt(B)=%.4f (<= 1)"%(B,2*r/(1-r*r)*np.sqrt(B)))
th=(1/r-np.sqrt(1/r**2-4))/2; print("theta=S/alpha <= %.4f"%th)
# grid check of the two options; K = constant in log E_n(y1)-log E_n(y2) <= K m (y2-y1)/L
K=(1+th**2)*r*r; print("K=%.4f"%K)
a=np.linspace(0,1,1001)[:,None]; x=np.linspace(1e-6,1-1e-6,2001)[None,:]; R=a*np.log(1/x)+(1-a)*np.log(1/(1-x)); m1=R-a*B-K*x; m2=R-(1-a)*B-K*(1-x); g=np.maximum(m1,m2); i=np.unravel_index(np.argmin(g),g.shape); print("grid: min of the better option %.5f at a/m=%.3f, xi=%.4f"%(g.min(),a[i[0],0],x[0,i[1]]))
rng=np.random.default_rng(3); m=int(sys.argv[1]); setprec(1200)
Es=[[(0,1)],[(0,.1),(.9,1)],[(0,.3),(.35,.7),(.8,1)],[(0,.02),(.98,1)],[(.2,.3),(.9,1)],[(0,.05),(.5,.55),(.95,1)]]
for s in (.44,1.,2.,3.):
    W=(-9,)
    for ie,E in enumerate(Es):
        X,w,cap=eq(E,19); Q=np.linspace(-1e-6,1+1e-6,23)
        for nl,lam in lists(m,s*m,rng):
            for nz,T in zerosE(m,E,rng):
                try: _,_,a=hk(lam,T,np.concatenate([X,Q]),True,True)
                except Exception: continue
                U=a[:len(X)]-np.log(np.abs(X[:,None]-T[None,:])).sum(1); D=(a[len(X):]-w @ U)/m-np.log(cap); v=D.max()+np.log(cap)
                if v>W[0]: W=(v,nl,nz,"E%d"%ie,"x*=%.2f"%Q[D.argmax()])
    print("m=%d s=%.2f: max over base points in I of D_E/m-log(L/cap E) = %.4f %s"%(m,s,W[0],W[1:]),flush=True)
