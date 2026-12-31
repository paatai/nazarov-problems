# Curated by Paata Ivanisvili
# the negative margins of finite_t.py for Prop 5.2(b), 5.3 must shrink when t grows
import numpy as np,time
from finite_t import test
rng=np.random.default_rng(77); t0=time.time(); bad=[]
while time.time()-t0<45:
    m=int(rng.choice([2,3])); L=rng.dirichlet(np.ones(m)*2)
    if L.min()<.03: continue
    g=np.exp(rng.uniform(-3.5,0,m-1)); u=np.concatenate([[0],np.cumsum(L[:-1]+g)]); E=[(float(p),float(p+l)) for p,l in zip(u,L)]; q=float(rng.uniform(.05,.12)); k=float(rng.choice([.018,.05,.45]))
    r,c=test(E,q,k,8,16,verbose=False); bad.append((min(r['5.2b'],r['5.3']),E,q,k))
bad.sort(key=lambda z:z[0])
for v,E,q,k in bad[:4]:
    out=[]
    for a,b in ((8,16),(16,32),(24,48)):
        r,c=test(E,q,k,a,b,neta=6,verbose=False); out.append('t=%d-%d: 5.2b %+.4f, 5.3 %+.4f (one factor t: %.4f)'%(a,b,r['5.2b'],r['5.3'],c))
    print('m=%d q=%.3f k=%.3f | '%(len(E),q,k)+' | '.join(out),flush=True)
print('sampled',len(bad))
