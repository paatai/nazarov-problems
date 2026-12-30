# Curated by Paata Ivanisvili
# Attack on Theorem 1 with another objective: N / max(T, T*, A2/4). If tests on 1_I(affine) were not enough
# for r = 2, this quotient should grow with the number of atoms faster than for r = 1.
import numpy as np, sys
import theorem1 as t1
def obj(p):
    N,A,a,b=t1.const(*p); return N/max(a,b,A/4)
t1.ratio=obj
seed,r,n,steps=map(int,sys.argv[1:5]); rng=np.random.default_rng(seed); out=[]
for kind in ('random','lac','rot'):
    p=max((t1.rand(kind,n,n,r,rng) for _ in range(20)),key=obj); b,p=t1.climb(p,steps,rng); N,A,a,b2=t1.const(*p)
    out.append('%s %.3f (N %.3g A2 %.3g T %.3g T* %.3g)'%(kind,b,N,A,a,b2))
print('r=%d n=%d seed=%d: '%(r,n,seed)+' | '.join(out),flush=True)
