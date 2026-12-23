# Curated by Paata Ivanisvili
# Local search for small values of T(K)/(8 pi D), T(K) = int (per_K - R rho_K) C^{-1}(||.||_K) dsigma, over smooth symmetric convex bodies (evidence only).
import numpy as np, time, sys
from energy_parts import parts
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); Tmax=float(sys.argv[2]); Rmax=float(sys.argv[3])
def ev(V,q,eps):
    r=parts(V,q,eps); return (r['total']-r['Zstar']-(r['A']*r['B']-r['AB']))/r['D'],r
best=9; n=0
while time.time()-T0<Tmax:
    m=rng.integers(3,16); q=int(rng.choice([2,4,6,8,10])); V=rng.normal(size=(m,3)); V/=np.linalg.norm(V,axis=1,keepdims=True); V*=rng.uniform(.5,1.2,size=(m,1)); eps=float(rng.choice([.003,.02,.2]))
    c,r=ev(V,q,eps); n+=1
    if r['ratio']>Rmax*1.3: continue
    for it in range(25):
        W=V+rng.normal(size=V.shape)*rng.choice([.05,.15]); c2,r2=ev(W,q,eps); n+=1
        if c2<c and (r2['ratio']<=Rmax or r2['ratio']<r['ratio']): V,c,r=W,c2,r2
    if c<best and r['ratio']<=Rmax: best=c; print(f"[{n}] m={m} q={q} T/(8 pi D)={c:.4f} D={r['D']:.4f} ratio={r['ratio']:.3f} nonloc/D={r['nonloc']/r['D']:.5f} Zstar/D={r['Zstar']/r['D']:.4f}",flush=True)
print("done",n,"min T/(8 pi D) =",round(best,4))
