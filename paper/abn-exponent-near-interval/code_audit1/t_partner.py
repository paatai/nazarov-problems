# Curated by Paata Ivanisvili
# Theorem 1.1 with an arbitrary partner: S = long interval + short components, T = 2 to 5 intervals of comparable lengths, |S|=|T|=1.
import numpy as np
from multiprocessing import Pool
from martin import Martin
def job(seed):
    from t_eig import slope
    rng=np.random.default_rng(1000+seed); k=rng.integers(1,4); m=rng.uniform(.02,.15); l=rng.dirichlet(np.ones(k))*m; S=[(0.0,1-m)]; hi=1-m; lo=0.0
    for q in l:
        d=10**rng.uniform(-3,-.2)
        if rng.uniform()<.5: S.append((hi+d,hi+d+q)); hi+=d+q
        else: S.append((lo-d-q,lo-d)); lo-=d+q
    n=rng.integers(2,6); L=rng.dirichlet(np.ones(n)*3); x=0; T=[]
    for q in L: T.append((x,x+q)); x+=q+10**rng.uniform(-3,-.5)
    s,_,_=slope(S,T,9.0,12.0); ms=Martin(S,120); mt=Martin(T,120)
    return seed,s,1-2*ms.max(),1-2*mt.max(),4*ms.max()*mt.max(),len(S),len(T)
if __name__=="__main__":
    with Pool(6) as p: R=p.map(job,range(60),chunksize=1)
    for r in sorted(R,key=lambda r:-r[1])[:10]: print("%2d slope 2A~%.4f (bound 1) d(S)=%.4f d(T)=%.4f 4m(S)m(T)=%.4f comps %d %d"%r)
    print("largest slope:",max(r[1] for r in R))
