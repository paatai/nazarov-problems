# Curated by Paata Ivanisvili
# (E2): Delta(x) = (1/n)[log|q(x)/q(0)| - sum_k min(0,log|x-t_k|/t_k)] >= -o(1) ?   q in H_Lambda with the n-1 zeros t_k in (0,1]
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
def solve(cl,T,x0,prec):
    n=sum(k for _,k in cl); ctx.prec=prec; F=Fam.__new__(Fam); F.cl=cl; F.n=n; F.c=arb(0.5)
    A=acb_mat([F.ev(arb(t)) for t in T]+[F.ev(acb(arb(x0),arb(0.013)))]); b=acb_mat(n,1); b[n-1,0]=acb(1); X=A.solve(b); F.q=[X[r,0] for r in range(n)]; return F
def job(q):
    cl,T,name=q; n=sum(k for _,k in cl); Tn=np.array(T); c=0.6/n*2
    try: F=solve(cl,T,0.0,2600)
    except Exception as e: return None
    sm=lambda x: float(np.mean([F.logq(float(x+c*h)) for h in (-1,-.5,.5,1)]))
    top=max(F.logq(float(c*h)) for h in (-1,-.5,0,.5,1)); out=[]
    for x in np.linspace(0.05,1.0,39):
        v=max(F.logq(float(x+c*h)) for h in (-1.5,-1,-.5,0,.5,1,1.5)); P=np.minimum(0,np.log(np.abs(x-Tn)/Tn)).sum() ; Pm=max(np.minimum(0,np.log(np.abs(x+c*h-Tn)/Tn)).sum() for h in (-1.5,-1,-.5,0,.5,1,1.5))
        out.append(((v-top-Pm)/n,float(x)))
    return name,min(out),q
def make(rng,n,s,k):
    while True:
        w=rng.dirichlet(np.ones(k)*rng.choice([.5,1,3])); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
        if m[-1]<1: continue
        mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]
        c=rng.integers(1,5); ty=rng.random()
        if ty<.7:
            cc=rng.random(c)*.95+.03; ww=rng.dirichlet(np.ones(c)); T=np.concatenate([a+rng.choice([.01,.05,.1])*(rng.random(1+int(round(b*n)))-.5) for a,b in zip(cc,ww)])
        else: T=rng.random(n+3)
        T=np.clip(T,.004,1)
        if len(T)<n-1: continue
        T=np.sort(rng.permutation(T)[:n-1]+1e-6*rng.random(n-1)); return cl,list(map(float,T)),"%s T:%s"%([(round(a/n,2),b) for a,b in cl],np.round(np.quantile(T,[0,.25,.5,.75,1]),2))
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        jobs=[make(rng,n,s,k) for _ in range(N)]
        with Pool(8) as P: res=[r for r in P.imap(job,jobs) if r]
        res.sort(key=lambda r:r[1][0]); print("s=%.2f k=%d n=%d (%d): min Delta: "%(s,k,n,len(res)),"; ".join("%.3f at x=%.2f %s"%(r[1][0],r[1][1],r[0]) for r in res[:2]),flush=True)
