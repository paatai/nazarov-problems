# Curated by Paata Ivanisvili
# (Q*) on concentric rings: ring s = 1..R has kappa*s equally spaced points of radius s, filled from the centre outwards, inside a ring in van der Corput order. x_0 = 0.
import numpy as np
from qstar import Dval
def vdc(n):
    k=np.arange(n); b=max(1,int(np.ceil(np.log2(max(n,2))))); r=np.zeros(2**b); 
    for i in range(b): r+=((np.arange(2**b)>>i)&1)/2.0**(i+1)
    return np.argsort(np.argsort(r[:n])) if False else r[:n]
def rings(R,kap,order='vdc',rng=None):
    pts=[0j]
    for s in range(1,R+1):
        n=int(kap*s); th=np.arange(n)/n
        if order=='vdc': key=np.argsort(np.array([int(format(i,'012b')[::-1],2) for i in range(n)])); idx=np.argsort(key) if False else key
        elif order=='random': idx=rng.permutation(n)
        else: idx=np.arange(n)
        pts+=list(s*np.exp(2j*np.pi*(th[idx]+0.137*s)))
    return np.array(pts)
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for ell in (0.0,1.0):
        for kap in (4,8):
            for order in ('vdc','random','cyclic'):
                print('ell=%.0f kappa=%d %s: '%(ell,kap,order),'  '.join('R=%d: D=%.2f (L=%d)'%((R,)+Dval(rings(R,kap,order,rng),ell)) for R in (2,4,8,12,16,20)),flush=True)
