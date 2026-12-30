# Curated by Paata Ivanisvili
# Sigma fixed; gradient ascent of log 1/delta in S only, |S| fixed; compare with the interval J
import sys, math, numpy as np, time
from hp import solve, ctx
from ascent import clean, norm, move, rnd
ctx.prec=220
def run(S,G,s,steps=60):
    S=norm(S,s); L,rS,_=solve(S,G); st=0.03*s; L0=L
    for k in range(steps):
        S2=norm(clean(move(S,rS,st),1e-3),s); L2,a,_=solve(S2,G)
        if L2>L or (len(S2)<len(S) and L2>L-0.05): S,L,rS=S2,L2,a; st=min(st*1.4,0.1*s)
        else:
            st*=0.4
            if st<1e-5*s: break
        if len(S)==1: break
    return S,L,L0,max(rS)/min(rS)-1,k
seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed); s=math.sqrt(T); t0=time.time()
while time.time()-t0<float(sys.argv[3]):
    N=int(rng.integers(2,4)); G=norm(rnd(rng,N,s),s); LJ=solve([(-s/2,s/2)],G)[0]
    for q in range(3):
        M=int(rng.integers(2,5)); S,L,L0,dev,k=run(rnd(rng,M,s),G,s)
        print(f"T={T} N={N} M={M} start {L0:.2f} -> {len(S)} comp, L={L:.3f}, interval J: {LJ:.3f}  dev {dev:.1e} it {k}", '' if L<=LJ+1e-6 else '  *** S BETTER THAN J '+str([(round(float(l),3),round(float(r),3)) for l,r in S]),[(round(float(l),3),round(float(r),3)) for l,r in G],flush=True)
