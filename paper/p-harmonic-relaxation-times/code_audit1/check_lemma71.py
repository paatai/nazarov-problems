# Lemma 7.1: smallest kappa that is needed in random and adversarial trials
from core import *
rng=np.random.default_rng(1)
def solveY(a,X,p):
    lo=(X-a).min()-abs(a).max()-1; hi=(X-a).max()+abs(a).max()+1
    for _ in range(200):
        m=(lo+hi)/2
        if phi(a+m-X,p).sum()>0: hi=m
        else: lo=m
    return (lo+hi)/2
def ok(a,X,p,k):
    q=(1+abs(a))**(p-2); q/=q.sum(); Y=solveY(a,X,p); return k*(Y-0.25)<=math.log((q*np.exp(k*(X-X.max()))).sum())+k*X.max()+1e-9
for p in (1.1,1.3,1.5,1.8,2,2.5,3,4,6,10):
    need=2.0; 
    for tr in range(1500):
        d=int(rng.integers(1,9)); scale=10**rng.uniform(-3,4)
        a=rng.standard_cauchy(d)*scale if tr%2 else rng.normal(size=d)*scale
        if d==1: a=np.zeros(1)
        else:
            s=phi(a[:-1],p).sum(); a[-1]=-np.sign(s)*abs(s)**(1/(p-1))
        if not np.isfinite(a).all() or abs(a).max()>1e8: continue
        X=rng.normal(size=d)*10**rng.uniform(-2,3)
        if tr%3==0: X=-abs(X)*50; X[int(rng.integers(d))]=10**rng.uniform(-2,3)   # one neighbour high, others very low
        k=need
        while not ok(a,X,p,k) and k<400: k*=1.1
        need=max(need,k)
    print('p=%g  kappa needed in trials: %.2f'%(p,need))
