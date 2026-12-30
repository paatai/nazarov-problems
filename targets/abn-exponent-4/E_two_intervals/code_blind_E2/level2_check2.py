# Curated by Paata Ivanisvili
# Level 2 check 2 (see section 10 of n131_E2_blind_reconstruction.md)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from k7 import *
def onelevel(q,k,nd=60):
    n=nval(q,k); H=HN(q,k); B=1+k; dst=(H-q)/(1-q); out=9e9
    for d in np.concatenate([np.linspace(0,k/B,nd)[1:],[dst] if 0<dst<k/B else []]):
        z=max(H,q+(1-q)*d)/n-1
        if z<=0: return 0
        R1=0
        if z>.2: D=np.linspace(.2,min(z,6),400); R1=2*n/B*((z-D)*a(D-.1)).max()
        D=np.linspace(0,z,300); R5=8*(n/B)**2*(np.minimum(D/2,.1)*(z-D)**2).max(); out=min(out,max(R1,R5)/d)
    return out
best=min((onelevel(min(r*k,.5),k),k,min(r*k,.5)) for k in np.linspace(.05,.25,41) for r in 10**np.linspace(-7,1.1,82))
print('one level, k in [1/20,1/4]: min ratio, k, q:',best)
rng=np.random.default_rng(3); m=9e9
for t in range(6000):
    k=10**rng.uniform(-9,np.log10(.25)); q=min(.5,k*10**rng.uniform(-6,6)); r=margins(q,k,8)
    if r[2]<m: m=r[2]; arg=(k,q)
print('random points: min ratio',m,arg)
