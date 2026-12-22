# Curated by Paata Ivanisvili
"""Tests (evidence only) of inequality (6.1), |E_P m - c(K)_1| <= D_d for one vertical shadow, and of Theorem 2, d=3; local ascents over random polytopes."""
import numpy as np, time
from scipy.spatial import ConvexHull
rng=np.random.default_rng(5); D3=1-(2/3)**.5
def q(V):
    V=V.copy(); V[:,0]=(V[:,0]-V[:,0].min())/np.ptp(V[:,0]); H=ConvexHull(V); c=V.mean(0); vol=mom=A=M=S=Sm=0
    for s,e in zip(H.simplices,H.equations):
        T=V[s]; w=np.cross(T[1]-T[0],T[2]-T[0])/2; a=np.linalg.norm(w); h=T[:,0].mean(); v=abs((T[0]-c)@w)*2/6*1.0
        vol+=v; mom+=v*(T[:,0].sum()+c[0])/4; S+=a; Sm+=a*h; A+=a*abs(e[0]); M+=a*abs(e[0])*h
    return abs(M/A-mom/vol),abs(Sm/S-mom/vol)
best=[0,0]; T0=time.time(); n=0
for k in (0,1):
    T0=time.time()
    while time.time()-T0<45:
        P=rng.normal(size=(int(rng.integers(4,11)),3))*np.exp(rng.normal(size=3)*rng.choice([.3,1.5,3])); P[:,1:]+=np.outer(P[:,0],rng.normal(size=2)*rng.choice([0,1,5]))
        try: cur=q(P)[k]
        except Exception: continue
        st=.3; f=0
        while f<50 and time.time()-T0<45:
            Q=P+rng.normal(size=P.shape)*st*(rng.random(size=(len(P),1))<.5)*np.abs(P).max(0)
            try: v=q(Q)[k]; n+=1
            except Exception: f+=1; continue
            if v>cur: P,cur=Q,v; f=0
            else: f+=1; st*=.95
        best[k]=max(best[k],cur)
print('d=3, D_3=%.5f: largest value for one shadow (6.1): %.5f, for the two centroids (Theorem 2): %.5f, evaluations %d'%(D3,*best,n))
