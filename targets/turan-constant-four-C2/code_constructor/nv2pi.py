# Curated by Paata Ivanisvili
# is an interval of length 2 pi/h (h = largest gap) disconjugate for symmetric lists? first conjugate point by Sherman's two-point determinants
import numpy as np
from flint import acb_mat, acb, arb, ctx
from multiprocessing import Pool
I_=acb(0,1)
def W(lam,j,n,d):
    d=arb(d); M=[]
    for b in range(j): M.append([(I_*arb(l))**b for l in lam])
    ex=[(I_*arb(l)*d).exp() for l in lam]
    for b in range(n-j): M.append([(I_*arb(l))**b*e for l,e in zip(lam,ex)])
    return acb_mat(M).det()
def first(lam,j,n,dmax,steps):
    prev=None;ph=None
    for i in range(1,steps+1):
        d=dmax*i/steps; v=W(lam,j,n,d); a=abs(v)
        if ph is None: ph=v/a
        s=(v/ph).real; sg=1 if s>0 else (-1 if s<0 else 0)
        if prev and sg*prev<0: return d-dmax/steps/2
        if sg: prev=sg
    return None
def job(seed):
    ctx.prec=250; rng=np.random.default_rng(seed); n=int(rng.integers(3,9)); m=n-1; g=rng.random(m)
    if rng.random()<.6: g=np.where(rng.random(m)<.5,1.,g*.3+.01)
    g=np.maximum(g,g[::-1]) if rng.random()<.5 else (g+g[::-1])/2; g=g/g.max(); lam=np.cumsum(np.r_[0,g]); lam-=lam.mean(); lam=lam.tolist()
    best=(99,None)
    for j in range((n+1)//2,n):
        d=first(lam,j,n,7.5,300)
        if d and d<best[0]: best=(d,j)
    return best[0],best[1],n,np.round(lam,3).tolist()
if __name__=="__main__":
    with Pool(8) as P: R=P.map(job,range(1500),chunksize=10)
    R.sort(key=lambda r:r[0]); print("lists",len(R),"first conjugate point below 2pi-0.03:",sum(r[0]<2*np.pi-.03 for r in R)); 
    for r in R[:6]: print("d*h=%.3f j=%s n=%d"%(r[0],r[1],r[2]),r[3])
