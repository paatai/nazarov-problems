# Curated by Paata Ivanisvili
# hill climbing of the flux ratio away from the pair of intervals: maximize  max_s int_{a>s}|D|a/(|T||{a>s}|), S and T with gaps >= gmin, components >= .1
import sys, time, numpy as np
from flux import flux
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); t=float(sys.argv[3]); gm=float(sys.argv[4])
def dec(L,G): 
    L=np.array(L)/sum(L); x=0; r=[]
    for i in range(len(L)):
        r.append((round(x,4),round(x+L[i],4))); x+=L[i]+(G[i] if i<len(G) else 0)
    return r
def val(p):
    S=dec(p[0],p[1]); T=dec(p[2],p[3])
    if S[-1][1]>3 or T[-1][1]>3 or min(b-a for a,b in S+T)<.06: return -9,None
    a,xg,r,N,Ha=flux(S,T,t,h=.012); ok=(r[:,1]>.05)&(r[:,1]<1.0)&(r[:,0]>.03); return (np.max(np.where(ok,r[:,3],-9)) if ok.any() else -9), (S,T,a.max())
best=[]
while time.time()-T0<float(sys.argv[2]):
    M=rng.integers(2,4); N=rng.integers(2,4); p=[rng.exponential(size=M)+.2,rng.exponential(size=M-1)*.3+gm,rng.exponential(size=N)+.2,rng.exponential(size=N-1)*.3+gm]; v,inf=val(p); st=.3
    for k in range(45):
        if time.time()-T0>float(sys.argv[2]): break
        q=[np.maximum(x*np.exp(st*rng.normal(size=len(x))),gm if i%2 else .02) for i,x in enumerate(p)]; w,i2=val(q)
        if w>v: p,v,inf=q,w,i2
        else: st=max(st*.95,.03)
    if inf: best.append((v,inf))
best.sort(key=lambda z:-z[0]); print("t=%g gaps>=%g: %d climbs"%(t,gm,len(best)))
for v,(S,T,m) in best[:5]: print("  ratio %.4f, max a %.3f"%(v,m),[tuple(map(float,q)) for q in S],[tuple(map(float,q)) for q in T])
