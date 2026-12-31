# Curated by Paata Ivanisvili
# Random pairs S = K + short components, T = K + short components: slope of log(1/delta(S,tT)) against |S||T| and 4 m(S) m(T).
import numpy as np, sys
from multiprocessing import Pool
from martin import Martin
def rs(rng,kind,k,m):
    comps=[(-.5,.5)]; l=rng.dirichlet(np.ones(k))*m; used=[(-.5,.5)]
    for i in range(k):
        for _ in range(500):
            if kind=="near": d=10**rng.uniform(-4,-1.5)
            elif kind=="far": d=rng.uniform(.1,1.0)
            else: d=10**rng.uniform(-3.5,0)
            a=.5+d; b=a+l[i]
            if rng.uniform()<.4: a,b=-b,-a
            if all(b<x-1e-5 or a>y+1e-5 for x,y in used): used.append((a,b)); comps.append((a,b)); break
    return comps
def job(seed):
    from t_eig import slope
    rng=np.random.default_rng(seed); kind=["near","far","mix"][seed%3]
    mS,mT=rng.uniform(.02,.25,2); S=rs(rng,kind,rng.integers(1,4),mS); T=rs(rng,kind,rng.integers(1,4),mT)
    s,_,_=slope(S,T,7.0,9.0); ms=Martin(S,150); mt=Martin(T,150); 
    return seed,kind,s,ms.meas()*mt.meas(),4*ms.max()*mt.max(),ms.meas()-2*ms.max(),mt.meas()-2*mt.max(),len(S),len(T)
if __name__=="__main__":
    with Pool(8) as p: R=p.map(job,range(48),chunksize=1)
    w=max(r[2]/r[3] for r in R)
    for r in sorted(R,key=lambda r:-r[2]/r[3])[:12]: print("%2d %-5s 2A~%.4f |S||T|=%.4f 4m(S)m(T)=%.4f d(S)=%.4f d(T)=%.4f comps %d %d ratio %.4f"%(r+(r[2]/r[3],)))
    print("largest quotient 2A/(|S||T|):",w)
