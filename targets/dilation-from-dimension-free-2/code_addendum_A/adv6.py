# Curated by Paata Ivanisvili
import numpy as np
from exact6 import h,margin,sizeD,rnd
rng=np.random.default_rng(7)
def quot(e,d):
    e=np.sort(np.clip(e,0,1)); l,r=e[0::2],e[1::2]; D=sizeD(l,r,d,600); A=1-(r-l).sum()
    return A/D**d if D>1e-4 else 9.
# 1. adversarial search: minimize the quotient over sets with k intervals (random local search, multiplicative and additive moves), excluding |A|>0.97 (quotient ->1 trivially)
best=[]
for t in range(60):
    d=rng.uniform(.1,.9); k=rng.integers(1,6); l,r=rnd(rng,k,rng.uniform(.2,.9),rng.integers(0,3)); e=np.empty(2*k); e[0::2],e[1::2]=l,r
    q=quot(e,d) if 1-(r-l).sum()<.97 else 9.; s=.1
    for it in range(260):
        f=np.sort(np.clip(e+s*rng.normal(size=2*k)*(rng.random(2*k)<.6),0,1)); a=1-(f[1::2]-f[0::2]).sum()
        qf=quot(f,d) if a<.97 else 9.
        if qf<q: q,e=qf,f
        else: s=max(s*.97,1e-5)
    l,r=e[0::2],e[1::2]; D=sizeD(l,r,d,6000); best.append(((1-(r-l).sum())/D**d if D>0 else 9.,d,1-(r-l).sum(),D,np.round(e,4)))
best.sort(key=lambda w:w[0]); print("adversarial search, 60 starts, 260 steps each; smallest quotients (recomputed on a fine grid):")
for w in best[:6]: print("  %.9f delta=%.3f |A|=%.4f |D|=%.4f B=%s"%w)
# 2. effect of a coarse grid: x, y, z only on the grid j/n (B not aligned with the grid): the computed core is too large
for n in (25,50,100,200,800,3200):
    rng=np.random.default_rng(3); mn=9.; bad=0
    for t in range(60):
        d=rng.uniform(.2,.8); l,r=rnd(rng,rng.integers(1,8),rng.uniform(.1,.9),rng.integers(0,3)); g=np.arange(1,n)/n
        cB=lambda x: np.clip(np.minimum(np.atleast_1d(x)[:,None],r)-l,0,None).sum(1); C=cB(g); N=len(g)
        X=g[:,None]; Y=g[None,:]; dB=C[:,None]-C[None,:]
        ok1=np.where(Y<X, dB<=h(np.maximum(X-Y,0),g[-1]-X,d)+1e-12, True).all(1); ok2=np.where(Y>X, -dB<=h(np.maximum(Y-X,0),X-g[0],d)+1e-12, True).all(1)
        D=(ok1&ok2).mean(); A=1-(r-l).sum()
        if D>0: q=A/D**d; mn=min(mn,q); bad+=q<1
    print("grid 1/%d: smallest quotient over 60 random sets %.4f, below 1 in %d cases"%(n,mn,bad),flush=True)
