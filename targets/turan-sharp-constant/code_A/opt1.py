# Curated by Paata Ivanisvili
import mpmath as mp, random, sys
import numpy as np
from scipy.optimize import minimize
mp.mp.dps=90
def K(lam,R):
    n=len(lam)
    G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            d=lam[j]-lam[i]
            G[i,j]=2*(mp.sin(d)/d if d!=0 else mp.mpf(1))
    v=[mp.e**(1j*l*R) for l in lam]
    x=mp.lu_solve(G,mp.matrix([mp.conj(z) for z in v]))
    return mp.re(sum(v[i]*x[i] for i in range(n)))
def Kpol(n,R):
    return sum(mp.mpf(2*k+1)/2*mp.legendre(k,R)**2 for k in range(n))
rng=np.random.default_rng(0)
for n in (2,3,4):
    for R in ('1','1.01','1.1','1.5','3'):
        R=mp.mpf(R); base=Kpol(n,R)
        def f(gaps):
            g=[abs(mp.mpf(float(x)))+mp.mpf('1e-6') for x in gaps]
            lam=[mp.mpf(0)]
            for x in g: lam.append(lam[-1]+x)
            return -float(K(lam,R)/base)
        best=(0,None)
        for tr in range(10):
            x0=rng.uniform(0.2,6,size=n-1)*rng.choice([0.3,1,2])
            r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=250,xatol=1e-4,fatol=1e-10))
            if -r.fun>best[0]: best=(-r.fun,np.abs(r.x))
        print(n,mp.nstr(R,4),'max ratio',best[0],'gaps',np.round(best[1],4)); sys.stdout.flush()
