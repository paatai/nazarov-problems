# Curated by Paata Ivanisvili
# (KEY_d) for symmetric functions on {-1,1}^n (few parameters), 50 digits: ratio  <(d-N)_+R,R> / (kappa^2 <min(N,d)|R|,|R|>)
from mpmath import mp, mpf, binomial, sqrt
import numpy as np
from scipy.optimize import minimize
from math import comb
mp.dps=50
def kraw(n,k,x): return sum((-1)**j*comb(x,j)*comb(n-x,k-j) for j in range(0,k+1))
def data(n): return [[kraw(n,k,x) for x in range(n+1)] for k in range(n+1)], [comb(n,x) for x in range(n+1)]
def ratio(c,n,d,q,num=mpf):
    K,w=data(n); f=[sum(num(c[k-d])*K[k][x] for k in range(d,n+1)) for x in range(n+1)]
    m=max(abs(t) for t in f); f=[t/m for t in f]
    a=[abs(t)**q if t!=0 else num(0) for t in f]; R=[(1 if t>=0 else -1)*s for t,s in zip(f,a)]
    lev=lambda g:[(sum(w[x]*g[x]*K[k][x] for x in range(n+1))/num(2**n))**2/num(comb(n,k)) for k in range(n+1)]
    r=lev(R); s=lev(a); k2=(1-1/q)**2
    low=sum(max(d-k,0)*r[k] for k in range(n+1)); mid=sum(min(k,d)*s[k] for k in range(n+1)); high=sum(max(k-d,0)*r[k] for k in range(n+1))
    return low/(k2*mid), low/((1-1/q)*mid), low/((1-1/q)*mid+high)
rng=np.random.default_rng(4)
for n,d in ((3,2),(4,2),(5,2),(6,2),(4,3),(5,3),(6,3),(7,3),(6,4),(7,4),(8,4),(9,3),(10,5)):
    row=[]
    for p in (2.02,2.5,3.0,4.0,6.0):
        q=p/2; best=(0,None)
        for t in range(40):
            r=minimize(lambda c:-ratio(c,n,d,q,float)[0],rng.normal(size=n-d+1)/np.array([np.sqrt(comb(n,k)) for k in range(d,n+1)]),method="Nelder-Mead",options=dict(maxiter=3000,xatol=1e-9,fatol=1e-12))
            if -r.fun>best[0]: best=(-r.fun,r.x/np.abs(r.x).max())
        hp=ratio([mpf(float(z)) for z in best[1]],n,d,mpf(p)/2)
        row.append((p,round(float(hp[0]),4),round(float(hp[1]),4)))
        if hp[0]>1.0001 and p in (2.5,3.0): print("   VIOLATION n,d,p",n,d,p,"coefficients of e_d..e_n:",[round(float(z),6) for z in best[1]],"ratios (k^2; k; k+high):",[mp.nstr(z,10) for z in hp])
    print("n,d",n,d,"(p, ratio with kappa^2, ratio with kappa):",row,flush=True)
