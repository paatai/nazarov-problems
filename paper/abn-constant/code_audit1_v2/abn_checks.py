# Curated by Paata Ivanisvili
# Paper audit 1 of paper/abn-constant, Section 6: small numerical checks (evidence only).
import numpy as np, math, random
from math import log, comb
rng=np.random.default_rng(1)
# (1) crossover 2^{1/m} < 16e/(pi m)
f=lambda m: log(2)/m-log(16*math.e/(math.pi*m))
lo,hi=0.1,0.2
for _ in range(60):
    mid=(lo+hi)/2
    if f(mid)>0: lo=mid
    else: hi=mid
print('crossover m = %.5f; f(1) = %.3f < 0'%(hi,f(1)))
# (2) Nazarov's w
w=min((2/a)*(log(16*math.e/math.pi)-log(1-a)) for a in np.linspace(0.5,0.95,4501)); print('w = %.4f'%w)
# (3) Akhtari-Vaaler |c_n| <= C(N,n) M(f) and Corollary 6.2 on random sparse polynomials and random sets F
G=4096; t=np.arange(G)/G
worst_av=0; worst_c1=-9; worst_c2=-9
for trial in range(3000):
    N=rng.integers(1,8); ms=np.sort(rng.choice(60,N+1,replace=False)); c=rng.normal(size=N+1)+1j*rng.normal(size=N+1)
    if trial%3==0: c=np.array([comb(N,k) for k in range(N+1)],float)*np.exp(2j*np.pi*rng.random(N+1)); 
    p=(c[:,None]*np.exp(2j*np.pi*np.outer(ms,t))).sum(0); L=np.log(np.abs(p)+1e-300)
    P=np.zeros(ms[-1]+1,complex); P[ms]=c; r=np.roots(P[::-1]); r=r[np.isfinite(r)]
    logM=log(abs(c[-1]))+np.log(np.maximum(1,np.abs(r))).sum(); M=math.exp(logM)   # Jensen's formula instead of a Riemann sum
    worst_av=max(worst_av,max(abs(c[k])/(comb(N,k)*M) for k in range(N+1)))
    W=np.abs(c).sum(); m=rng.uniform(0.15,1.0); k=max(1,int(m*G)); idx=np.argsort(np.abs(p))[:k]   # worst set: sublevel set
    m=k/G
    rest=np.argsort(np.abs(p))[k:]; intF=logM-L[rest].sum()/G                      # int_F log|f| = log M - int over the complement
    worst_c1=max(worst_c1,log(W)-(N*log(2)/m+intF/m))
    worst_c2=max(worst_c2,log(W)-(N*log(2)/m+0.5*log((np.abs(p[idx])**2).mean())))
print('max |c_n|/(binom M) = %.4f (<=1);  max of log(lhs/rhs) in (6.1): first %.4f, second %.4f (<=0)'%(worst_av,worst_c1,worst_c2))
