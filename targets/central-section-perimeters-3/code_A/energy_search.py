# Curated by Paata Ivanisvili
# Random and local search for small values of (energy)/D over smooth symmetric convex bodies (evidence for the inequality (ZI)).
import numpy as np, time, sys
from energy_parts import parts
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
T0=time.time(); Tmax=float(sys.argv[2]) if len(sys.argv)>2 else 240
def ev(V,q,eps): 
    r=parts(V,q,eps); return r['total']/r['D'],r['Zstar']/r['D'],r['nonloc']/r['D'],r
best=(9,None); bz=(9,None); worstnl=0
for name,V,q in [("needle 4",np.diag([1,1,.25]),2),("disc 4",np.diag([1,1,4.]),2),("needle 6",np.diag([1,1,1/6.]),2),("disc 6",np.diag([1,1,6.]),2),("prolate 3",np.diag([1,1,1/3.]),2)]:
    r=ev(np.array(V,float),q,0.0); print(f"{name}: total/D={r[0]:.4f} Zstar/D={r[1]:.4f} nonloc/D={r[2]:.5f} D={r[3]['D']:.3f}",flush=True)
n=0
while time.time()-T0<Tmax:
    m=rng.integers(3,13); q=int(rng.choice([2,4,6,8])); V=rng.normal(size=(m,3)); V/=np.linalg.norm(V,axis=1,keepdims=True); V*=rng.uniform(.5,1.2,size=(m,1)); eps=float(rng.choice([.01,.05,.3]))
    cur=ev(V,q,eps); n+=1
    for it in range(12):
        W=V+rng.normal(size=V.shape)*.12; c=ev(W,q,eps); n+=1
        if c[0]<cur[0]: V,cur=W,c
        worstnl=max(worstnl,abs(c[2])); 
        if c[1]<bz[0]: bz=(c[1],c[3])
    if cur[0]<best[0]: best=(cur[0],cur[3]); print(f"[{n}] best total/D={best[0]:.4f} D={best[1]['D']:.4f} ratio={best[1]['ratio']:.3f} | min Zstar/D={bz[0]:.4f} (D={bz[1]['D']:.3f}) | max |nonloc|/D={worstnl:.5f}",flush=True)
print(f"done n={n} best={best[0]:.4f} minZ/D={bz[0]:.4f} max|nonloc|/D={worstnl:.5f}")
