# Curated by Paata Ivanisvili
# progressions with multiplicity k, step D (|I|=1): maximise excess = (log K - log K_poly([1-d,1]))/(2m) over sets E of r intervals
import numpy as np, sys
from kern import logK, logKpoly
from multiprocessing import Pool
def E_of(p,r,d):
    L=np.exp(p[:r]); L=L/L.sum()*d; G=np.exp(p[r:2*r]); G=G/G.sum()*(1-d); E=[];x=0
    for i in range(r): x+=G[i]; E.append((float(x),float(x+L[i]))); x+=L[i]
    return E
def run(job):
    k,N,D,d,r,seed=job; rng=np.random.default_rng(seed); n=k*N; m=n-1; cl=[(D*(j-(N-1)/2),k) for j in range(N)]; base=logKpoly(n,d)
    def f(p):
        try: return (logK(cl,E_of(p,r,d),900)-base)/(2*m)
        except Exception: return -9
    best=(-9,None)
    for _ in range(14):
        p=np.r_[rng.normal(size=r)*.8,rng.normal(size=r)*1.2]; v=f(p)
        if v>best[0]: best=(v,p)
    s=.4
    for _ in range(60):
        p=best[1]+s*rng.normal(size=2*r)*(rng.random(2*r)<.6); v=f(p)
        if v>best[0]: best=(v,p); s=min(.6,s*1.4)
        else: s=max(.02,s*.9)
    return job,best[0],[tuple(np.round(e,3).tolist()) for e in E_of(best[1],r,d)]
if __name__=="__main__":
    jobs=[(k,N,D,d,r,s) for (k,N) in ((1,20),(2,12),(3,8)) for D in (3.,5.,5.75,6.28125,7.,8.,12.5625) for d in (.2,.5) for r in (2,3) for s in range(2)]
    res={}
    with Pool(8) as P:
        for j,v,E in P.imap_unordered(run,jobs):
            q=j[:5]; 
            if q not in res or v>res[q][0]: res[q]=(v,E)
    for q in sorted(res): 
        k,N,D,d,r=q; print("k=%d N=%d D=%.1f d=%.1f r=%d excess %.4f (T4 allows %.4f)"%(k,N,D,d,r,res[q][0],np.log(4/d)-logKpoly(k*N,d)/(2*(k*N-1))),res[q][1],flush=True)
