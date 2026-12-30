# Curated by Paata Ivanisvili
# Paper audit 1, N055: Remark 14.22(b) (numerical evidence). For given d find whether for every s in a grid of (2,d-1)
# there is kappa in (s/2, s-1) with condition (14.2). l = 0,1,2,.. and a grid in eta.
import numpy as np
from scipy.special import loggamma
E=np.concatenate([np.linspace(0.005,80,4000),np.geomspace(80,1e5,600)])
th=lambda y: np.imag(loggamma(y+1j*E))
def good(d,s,kap,lmax=8):
    b=kap/2;tau=(s-1)/2;sig=(d+1-s)/2;x0=(tau-b)/2
    up=np.pi/2+np.arctan(E/x0)
    for l in range(lmax):
        x=x0+l/2
        T=th(x+sig)+th(x+b)-th(x)-th(x+sig+b)
        if (T>=up).any(): return False
    return True
def sup_kappa_ok(d,s):
    ks=s/2+(s/2-1)*np.array([1e-4,1e-3,0.01,0.03,0.1,0.2,0.4,0.6,0.8,0.95,0.999])
    return any(good(d,s,k) for k in ks)
for d in (20,21,25,30,36,37,38,39,40):
    S=np.arange(2.05,d-1,0.25)
    bad=[round(float(s),2) for s in S if not sup_kappa_ok(d,s)]
    print(d,'bad s:',bad[:3],'...',bad[-3:],len(bad))
# positivity for all kappa<s-1 when d<=19 ; first failure for d=20 near s=11
for d in (19,20):
    S=np.arange(1.2,d-1,0.1)
    bad=[round(float(s),2) for s in S if not good(d,s,(s-1)*(1-1e-7))]
    print('kappa -> s-1, d=',d,'bad s:',bad)
