# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): (1) near-extremal progressions (period a little larger than |I|/2, one hole at the centre):
# V/(n rho) for growing n rho; prediction: linear growth, limit <= pi. (2) n rho ~ 1: random/lacunary sums with unit coefficients,
# threshold at the (1-rho)-quantile: log(sup/quantile) grows like (1/2) log n, so A(n) >= c log n.
import numpy as np, time
from lf1_attack import basis, lp
N=1600; x=(np.arange(N)+0.5)/N*2-1; iy=N//2; t0=time.time()
for rho in (0.02,0.05):
    H=np.zeros(N,bool); m=int(rho*N); H[iy-m//2:iy-m//2+m]=True
    for step in (0.5,0.8,0.95):
        out=[]
        for h in (10,20,30,45,60):
            if step*h>N/16: continue
            B=basis('freq',[k*step for k in range(h+1)],x,None); n=B.shape[1]; r=lp(B,iy,H)
            if r is not None: out.append((n,round(n*rho,2),round(float(np.log(r[0])),3),round(float(np.log(r[0])/(n*rho)),3)))
        print('rho',rho,'step',step,'(n, n rho, V, V/(n rho)):',out,'%.0fs'%(time.time()-t0),flush=True)
rng=np.random.default_rng(0)
for n in (16,64,256,1024):
    vals=[]
    for t in range(20):
        lam=np.sort(rng.uniform(0,4**5*n,n)); y=rng.uniform(0,1,400000//max(1,n//64)); p=np.abs(np.exp(2j*np.pi*np.outer(y[:20000],lam)).sum(1)); q=np.quantile(p,1-1.0/n); vals.append(np.log(n/q))
    print('unit coefficients n=%d: log(sup/quantile_{1-1/n}) = %.3f, (1/2)log n = %.3f'%(n,np.mean(vals),0.5*np.log(n)),flush=True)
