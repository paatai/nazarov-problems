# Curated by Paata Ivanisvili
# K1: ratio r = (E_t(x)-E_t(0))/(1/(x-t)+1/t): expected 0<=r<=1 for t<x, r>=1 for t>x.   exact at finite n (no smoothing), real x
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
def job(q):
    cl,T,name=q; n=sum(k for _,k in cl); Tn=np.array(T)
    try: F=Fam(cl,T,0.0,prec=2600)
    except Exception as e: return None
    lo=9e9;hi=-9e9;lo2=9e9
    for x in np.linspace(0.031,1.0,33):
        K=F.kernel(acb(arb(float(x)))).real; P=1/(x-Tn)+1/Tn; r=K/P; a=Tn<x-1e-9; b=Tn>x+1e-9
        if a.any(): lo=min(lo,r[a].min()); hi=max(hi,r[a].max())
        if b.any(): lo2=min(lo2,r[b].min())
    return name,lo,hi,lo2
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        jobs=[]
        for r in range(N):
            w=rng.dirichlet(np.ones(k)*rng.choice([.5,1,3])); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
            if m[-1]<1: continue
            mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]
            c=rng.integers(1,4); T=np.sort(np.concatenate([rng.random()*.9+.05+0.1*(rng.random(1+(n-1)//c)-.5) for _ in range(c)]))[:n-1] if rng.random()<.6 else np.sort(rng.random(n-1)); T=np.clip(T,.004,1)
            T=np.sort(T+1e-7*rng.random(len(T)))
            if len(T)<n-1: continue
            jobs.append((cl,list(map(float,T)),"%s"%([(round(a/n,2),b) for a,b in cl])))
        with Pool(8) as P: res=[r for r in P.imap(job,jobs) if r]
        lo=min(res,key=lambda r:r[1]);hi=max(res,key=lambda r:r[2]);l2=min(res,key=lambda r:r[3])
        print("s=%.2f k=%d (%d lists): t<x: min r=%.3f %s | max r=%.4f %s ; t>x: min r=%.4f %s"%(s,k,len(res),lo[1],lo[0],hi[2],hi[0],l2[3],l2[0]),flush=True)
