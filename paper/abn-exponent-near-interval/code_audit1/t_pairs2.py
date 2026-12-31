# Curated by Paata Ivanisvili
# The pairs with the largest quotients again, at larger t.
import numpy as np
from multiprocessing import Pool
from martin import Martin
from t_pairs import rs
def job(a):
    from t_eig import slope
    seed,t1,t2=a
    rng=np.random.default_rng(seed); kind=["near","far","mix"][seed%3]
    mS,mT=rng.uniform(.02,.25,2); S=rs(rng,kind,rng.integers(1,4),mS); T=rs(rng,kind,rng.integers(1,4),mT)
    s,_,_=slope(S,T,t1,t2); ms=Martin(S,150); mt=Martin(T,150)
    return seed,kind,t1,t2,s,ms.meas()*mt.meas(),4*ms.max()*mt.max()
if __name__=="__main__":
    with Pool(8) as p: R=p.map(job,[(s,a,b) for s in (20,18,12,35) for a,b in ((9,11),(13,15),(18,20))],chunksize=1)
    for r in R: print("%2d %-5s t=%g..%g 2A~%.4f |S||T|=%.4f 4mm=%.4f"%r)
