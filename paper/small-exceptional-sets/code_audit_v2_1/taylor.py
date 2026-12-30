# Curated by Paata Ivanisvili
# Paper audit 1: random test of Lemma 9.2 (evidence only). The smallest admissible X for given a is computed on a grid.
import numpy as np
rng=np.random.default_rng(4); worst=-9e9
from math import factorial
for tr in range(3000):
    k=int(rng.integers(1,9)); W=rng.choice([.5,2,8]); w0=rng.normal()*5; om=w0+rng.uniform(-W,W,k); c=(rng.normal(size=k)+1j*rng.normal(size=k))*np.exp(rng.normal(size=k)*2)
    d=rng.choice([.2,1,4]); th=rng.choice([.5,.3,.1]); m=int(rng.integers(1,12))
    tau=np.concatenate([np.linspace(-d,d,801),np.geomspace(d,1e4*d,1500),-np.geomspace(d,1e4*d,1500)])
    lf=np.log(np.abs(np.exp(1j*np.outer(tau,om)) @ c)+1e-300); a=lf.max()-rng.random()*3
    X=max(0,((lf-a)/np.maximum(1,np.abs(tau)/d)**.25).max())
    s=np.linspace(-th*d,th*d,201); G=np.exp(1j*np.outer(s,om-w0)) @ c
    T=sum((c*(1j*(om-w0))**i).sum()*s**i/factorial(i) for i in range(m))
    e=np.abs(G-T).max(); worst=max(worst,np.log(e+1e-300)-(np.log(2)+a+4*X+W*d+m*np.log(th)))
print('Lemma 9.2: largest value of log(error)-log(bound):',round(worst,3),'(must be <= 0)')
