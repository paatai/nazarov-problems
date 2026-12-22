# Curated by Paata Ivanisvili
# Evidence only (N029). |E| computed by exact integration in the radial variable v=|B(0,1)|tau^n along the rays from the obstacles z_i
# (only the direction omega is sampled); E={c: sum_{p_i in B(c,dist(c,Z))} m_i > |B(c,dist(c,Z))|}. Lemma: |E| <= sum m_i.
import numpy as np, sys
from math import gamma, pi
rng=np.random.default_rng(int(sys.argv[1]))
def E_measure(n,Z,P,m,S):
    vol=pi**(n/2)/gamma(n/2+1); tot=0.0; tot2=0.0
    for i in range(len(Z)):
        w=rng.normal(size=(S,n)); w/=np.linalg.norm(w,axis=1)[:,None]
        def tau(A):
            d=A-Z[i]; s=w@d.T
            with np.errstate(divide='ignore',invalid='ignore'):
                return np.where(s>0,(d**2).sum(1)[None]/(2*s),np.inf)
        o=[j for j in range(len(Z)) if j!=i]
        T=tau(Z[o]).min(1) if o else np.full(S,np.inf)
        tp=tau(P); idx=np.argsort(tp,axis=1); ts=np.take_along_axis(tp,idx,1); ms=m[idx]
        vs=np.where(np.isinf(ts),np.inf,vol*np.where(np.isinf(ts),1,ts)**n); vT=np.where(np.isinf(T),np.inf,vol*np.where(np.isinf(T),1,T)**n)
        cum=np.cumsum(ms,axis=1); nxt=np.concatenate([vs[:,1:],np.full((S,1),np.inf)],1)
        lo=vs; hi=np.minimum(np.minimum(nxt,vT[:,None]),cum)
        L=np.where(np.isinf(lo),0,np.maximum(0,hi-np.where(np.isinf(lo),0,lo))).sum(1)
        tot+=L.mean()
    return tot
for n in [1,2,3,5,10,20,40]:
    mx=0
    for trial in range(600):
        nz=rng.integers(1,15); npp=rng.integers(1,12); s=10**rng.uniform(-2,0.3)
        Z=rng.normal(size=(nz,n))/np.sqrt(n)
        P=(Z[rng.integers(0,nz,npp)]+s*rng.normal(size=(npp,n))/np.sqrt(n)) if rng.uniform()<0.6 else rng.normal(size=(npp,n))/np.sqrt(n)
        vol=pi**(n/2)/gamma(n/2+1); R=np.exp(rng.uniform(-1.5,1.0)+rng.uniform(-3,3,npp)/n); m=vol*R**n
        mx=max(mx,E_measure(n,Z,P,m,400)/m.sum())
    print("n",n,"largest |E|/sum m =",round(mx,3),flush=True)
