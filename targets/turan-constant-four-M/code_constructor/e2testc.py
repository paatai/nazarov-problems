# Curated by Paata Ivanisvili
# E2 with corrected smoothing: Delta = avg_x[log|q| - sum_{t>x0/2} log|x-t|] - avg_y[log|q(y)| - sum_{t>x0/2} log|y-t|], windows of width c
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
from e2test import solve
from e2testb import make
def job(q):
    cl,T,name,s=q; n=sum(k for _,k in cl); Tn=np.array(T); c=2.2/(n*max(s,1.0)/3.0) if s>1 else 0.5/n
    try: F=solve(cl,T,0.0,3600)
    except Exception as e: return None
    H=(np.arange(12)+.5)/12*2-1; ly=np.array([F.logq(float(c*h)) for h in H]); out=[]
    for x in np.linspace(0.05,1.0,39):
        A=Tn>x/2; lx=np.array([F.logq(float(x+c*h)) for h in H])
        d=np.mean([lx[i]-np.log(np.abs(x+c*h-Tn[A])).sum() for i,h in enumerate(H)])-np.mean([ly[i]-np.log(np.abs(c*h-Tn[A])).sum() for i,h in enumerate(H)])
        out.append((d/n,float(x)))
    return name,min(out)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        jobs=[make(rng,n,s,k) for _ in range(N)]
        with Pool(8) as P: res=[r for r in P.imap(job,jobs) if r]
        res.sort(key=lambda r:r[1][0]); print("s=%.2f k=%d n=%d (%d): min Delta: "%(s,k,n,len(res)),"; ".join("%.4f at x=%.2f %s"%(r[1][0],r[1][1],r[0]) for r in res[:3]),flush=True)
