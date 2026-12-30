# Curated by Paata Ivanisvili
# Direct numerical test of Lemma 4 (not part of the proof): N(u,c) <= F(u,c)=int w(v) (P(u-v,c)+P(u+v,c))/2 dv
import numpy as np
from scipy.integrate import quad
def g(z): return 0.23*z**-1.5 if z>=8 else 0.23*8**-1.5*(2.5-3*z/16)
worst=0
rng=np.random.default_rng(0)
for lam in [3,3.5,5,8,20,60,300,2000]:
    h=(lam+1)/2
    for z in [0.2,0.6,1,2,3,4,5,6,8,10,14,20,40]:
        u=z/h
        T=(np.sinh(z)-z)/(np.cosh(z)-1)
        ym=2*T*np.sinh(u)-4*np.sinh(u/2)**2
        if ym<=0: continue
        for f in [0.05,0.15,0.3,0.5,0.7,0.85,0.95]:
            y=min(ym,4)*f; c=1-y/2
            D2=y+4*np.sinh(u/2)**2
            logN=-(lam+1)*np.log(D2/y)+np.log(np.cosh(z)-1)+np.log(max(2*T*np.sinh(u)-D2,1e-300)/y)   # N*y^lam
            P=lambda r: (1+4*np.sinh(r/2)**2/y)**(-lam)
            wd=np.sqrt(y/lam)
            pts=[p for p in [u-6*wd,u-2*wd,u,u+2*wd,u+6*wd] if p>0]
            I=0; a=[0]+pts+[u+30*wd]
            for p,q in zip(a[:-1],a[1:]): I+=quad(lambda v: h*g(h*v)*0.5*P(u-v),p,q,limit=200)[0]
            r=np.exp(logN)/I
            if r>worst: worst=r; arg=(lam,z,f)
print("max N/F =",worst,"at (lambda,z,fraction)",arg)
