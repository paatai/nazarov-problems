# Curated by Paata Ivanisvili
# same as e2test but zeros in [0.15,1], x in [0.15,1], larger n, windows ~ 1/(density of zeros)
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
from e2test import solve
def job(q):
    cl,T,name,s=q; n=sum(k for _,k in cl); Tn=np.array(T); c=2.2/(n*max(s,2.0)/3.0)
    try: F=solve(cl,T,0.0,3600)
    except Exception as e: return None
    H=(-1,-.66,-.33,0,.33,.66,1); top=max(F.logq(float(c*h)) for h in H); out=[]
    for x in np.linspace(0.15,1.0,52):
        v=max(F.logq(float(x+c*h)) for h in H); Pm=max(np.minimum(0,np.log(np.abs(x+c*h-Tn)/Tn)).sum() for h in H); P2=max((np.log(np.abs(x+c*h-Tn)/Tn)).sum() for h in H)
        out.append(((v-top-Pm)/n,float(x),(v-top-P2)/n))
    return name,min(out),min(o[2] for o in out)
def make(rng,n,s,k):
    while True:
        w=rng.dirichlet(np.ones(k)*rng.choice([.5,1,3])); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
        if m[-1]<1: continue
        mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]
        c=rng.integers(1,5); ty=rng.random()
        if ty<.7:
            cc=rng.random(c)*.85+.15; ww=rng.dirichlet(np.ones(c)); T=np.concatenate([a+rng.choice([.01,.05,.1])*(rng.random(1+int(round(b*n)))-.5) for a,b in zip(cc,ww)])
        else: T=.15+.85*rng.random(n+3)
        T=np.clip(T,.15,1)
        if len(T)<n-1: continue
        T=np.sort(rng.permutation(T)[:n-1]+1e-6*rng.random(n-1)); return cl,list(map(float,T)),"%s T:%s"%([(round(a/n,2),b) for a,b in cl],np.round(np.quantile(T,[0,.25,.5,.75,1]),2)),s
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        jobs=[make(rng,n,s,k) for _ in range(N)]
        with Pool(8) as P: res=[r for r in P.imap(job,jobs) if r]
        res.sort(key=lambda r:r[1][0]); print("s=%.2f k=%d n=%d (%d): min Delta: "%(s,k,n,len(res)),"; ".join("%.3f at x=%.2f %s"%(r[1][0],r[1][1],r[0]) for r in res[:2])," | min(u-U^tau diff) %.3f"%min(r[2] for r in res),flush=True)
