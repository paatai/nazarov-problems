# Curated by Paata Ivanisvili
# Test of Theorem 11.1 (each coefficient, and the sum of all |c_j|): random sums with 2 to 5 terms, random sets and sublevel sets. Evidence only.
# Output: for each constant K the largest value of (log of left side - log of right side)/(n-1) for the coefficients and for the sum; it must be <= 0.
import numpy as np
from math import comb, pi
rng=np.random.default_rng(11); worst={}
for trial in range(20000):
    n=int(rng.integers(2,6)); DI,K=[(2*pi,2.),(pi,3.6),(2.8,4.),(float(rng.uniform(pi,20)),3.6),(float(rng.uniform(2.8,pi)),4.)][int(rng.integers(0,5))]
    k=np.sort(rng.choice(np.arange(0,12),n,replace=False)).astype(float); 
    if rng.random()<.4: k=np.arange(n).astype(float)
    N=1500; x=(np.arange(N)+.5)/N; 
    if rng.random()<.5: c=rng.normal(size=n)+1j*rng.normal(size=n)
    else:
        z=np.exp(1j*DI*rng.random()); c=np.array([comb(n-1,j)*(-1)**j for j in range(n)],complex)*z**(-k)
        if rng.random()<.5: c*=1+.3*rng.normal(size=n)
    p=np.abs(np.exp(1j*DI*np.outer(x,k)) @ c); l=np.log(p+1e-300); t=rng.uniform(.02,1); E=np.sort(l)[:max(1,int(t*N))] if rng.random()<.7 else l[rng.random(N)<t]
    if len(E)<20: continue
    d=len(E)/N; gm=np.mean(E)
    r=max(np.log(abs(c[j]))-np.log(comb(n-1,j))-(n-1)*np.log(K/(2*d))-gm for j in range(n)); s=np.log(np.abs(c).sum())-(n-1)*np.log(K/d)-gm
    key=float(round(K,1)),('2pi' if DI==2*pi else 'other'); worst[key]=tuple(max(a,b) for a,b in zip(worst.get(key,(-9,-9)),(r/(n-1),s/(n-1))))
print({k:tuple(round(float(v),4) for v in w) for k,w in worst.items()})
