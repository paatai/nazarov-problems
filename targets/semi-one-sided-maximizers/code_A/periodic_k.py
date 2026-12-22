# Curated by Paata Ivanisvili
"""For K = {k}: is the best measure found by search() the uniform measure on a rotation of the k-th roots of unity? (numerical evidence only)"""
import warnings
from maxi import *
warnings.filterwarnings('ignore'); rng=np.random.default_rng(6)
def periodic(t,m,k):
    """distance of the measure from its k-periodization: compare moments mu^(q), 0<q<k, and |mu^(k)|/M"""
    q=np.arange(1,k+1); mu=(m[None,:]*np.exp(-2j*np.pi*np.outer(q,t))).sum(1)/m.sum(); return np.abs(mu[:-1]).max() if k>1 else 0.0, abs(mu[-1])
for k in (2,3,4,5,6,7):
    for M in (.1,.3,1.,3.,8.):
        b,vals=search([k],M,rng,[],nrand=40); c,t,m,v=b; low,top=periodic(t,m,k)
        print('k=%d M=%4.1f: cost^2/(1+4M^2)=%.7f, atoms %2d, max_{0<q<k}|mu^(q)|/M=%.4f, |mu^(k)|/M=%.6f, 2nd best/best=%.5f'%(k,M,c/(1+4*M*M),len(t),low,top,vals[1]/vals[0] if len(vals)>1 else 1),flush=True)
