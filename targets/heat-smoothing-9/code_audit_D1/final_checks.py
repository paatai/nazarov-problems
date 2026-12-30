# Curated by Paata Ivanisvili
# (3') on random f; comparison constants quoted in Section 6
import numpy as np
rng=np.random.default_rng(0); mn=9; mn2=9
for t in range(4000):
    n=rng.integers(2,5); N=2**n; p=rng.choice([2.2,3,4,7,15]); q=p/2; k=1-1/q
    W=np.array([[(-1)**bin(x&s).count("1") for s in range(N)] for x in range(N)],float); L=np.array([bin(s).count("1") for s in range(N)])
    f=rng.normal(size=N)*np.exp(rng.normal(size=N)*rng.choice([0,1,2])); f/=np.abs(f).max(); R=np.sign(f)*np.abs(f)**q
    lhs=sum((np.abs(f)**p).mean()-(np.abs((f+f[np.arange(N)^(1<<j)])/2)**p).mean() for j in range(n))
    r=(L*(W.T @ R/N)**2).sum(); a=(L*(W.T @ np.abs(R)/N)**2).sum()
    mn=min(mn,(lhs-r-k*a)/lhs)
    g=f-f.mean(); g/=np.abs(g).max(); S=sum((np.abs(g)**p).mean()-(np.abs((g+g[np.arange(N)^(1<<j)])/2)**p).mean() for j in range(n)); e=(np.abs(g)**p).mean(); v=e-(np.abs(g)**q).mean()**2
    mn2=min(mn2,(S-e-2*(p-2)/p**2*v)/e)
print("(3') min relative slack:",mn,"; Theorem 1 with the extra variance term, min slack:",mn2)
for p in (4.,6.):
    print("p",p,"HMO rate",(2*p-2)/(p*p-2*p+2),"p^2/(2p^2-4p+4) =",p*p/(2*p*p-4*p+4),"2^(2-p) =",2**(2-p))
u=np.linspace(1.0001,50,2000001)
for p in (4.,6.):
    s=p/(p-2); K=((u**s+u**-s)/(u-1/u)).min(); print("p",p,"kappa_HMO^2 =",K*K,"1/(1+kappa^-2) =",1/(1+1/K**2),"improved rate",(4*p-4)/(p*p*(1+1/K**2)))
