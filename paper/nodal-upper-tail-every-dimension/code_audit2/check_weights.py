# Curated by Paata Ivanisvili
# Paper audit 2, optional improvement: the weights of the version of Lemma 2.1 without logarithm (evidence only).
# w1(mu)=sum_{a+b=mu} (t/2+1-|a|)(t+1-|b|).  Claims: w1(mu) >= min(x,t/2+2)^3/8 with x=3t/2+2-|mu|,
# and both sums (t/2+1-|a|) sum_b (t+1-|b|)/w1(a+b), (t+1-|b|) sum_a (t/2+1-|a|)/w1(a+b) are at most 48.
# Then the lemma itself for random and clustered nodes.
import numpy as np
from itertools import product
rng=np.random.default_rng(3)
print("Curated by Paata Ivanisvili")
for t in [2,4,6,10,20,50,100,400,1000,2000]:
    a=np.arange(-t//2,t//2+1); b=np.arange(-t,t+1)
    A=t/2+1-abs(a); B=t+1.-abs(b); w=np.convolve(A,B); mu=np.arange(-3*t//2,3*t//2+1)
    x=1.5*t+2-abs(mu); low=(w/(np.minimum(x,t/2+2)**3/8)).min()
    s1=max(A[i]*(B/w[i:i+2*t+1]).sum() for i in range(t+1))
    s2=max(B[k]*(A/w[k:k+t+1]).sum() for k in range(2*t+1))
    print("t=%5d  min w1/(min(x,t/2+2)^3/8)=%.3f  first sum %.3f  second sum %.3f"%(t,low,s1,s2))
def sv(Y,t):
    B=np.array(list(product(range(-t,t+1),repeat=Y.shape[1]))); return np.linalg.svd(np.exp(1j*Y@B.T),compute_uv=False)
bad=0; worst=0
for m,ts in [(1,[2,4,8,16,32]),(2,[2,4,8])]:
    for t in ts:
        for rep in range(20):
            n=int(rng.integers(3,min(200,3*(2*t+1)**m))); c=rng.uniform(-3,3,(max(1,n//(1+rep%9)),m))
            Y=c[rng.integers(len(c),size=n)]+10**rng.uniform(-4,0)*rng.normal(size=(n,m)); p,q=sv(Y,t),sv(Y,3*t//2)
            for ls in np.linspace(-12,3,46):
                s=10**ls; k=(p>=s).sum(); k2=(q>=max(np.sqrt(2)*(t+1)**(1.5*m)*s*s,1e-10)).sum()
                bad+=k2>4*48**m*k
                if k: worst=max(worst,k2/k)
print("lemma without logarithm: violations %d, largest ratio of the ranks %.2f"%(bad,worst))
