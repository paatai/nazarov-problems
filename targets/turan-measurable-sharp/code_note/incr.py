# Curated by Paata Ivanisvili
# increments: |phi_n(R)|^2 = K_n - K_{n-1} for exponentials on [-1,1], compare with (2n-1)/2 P_{n-1}(R)^2 ; also derivative-type quantities
import sys, numpy as np
from flint import acb, arb, acb_mat, ctx
from scipy.optimize import minimize
from measE import K, legendre
ctx.prec=300
def incr(lam,ivs,T):
    return K(lam,ivs,T)-K(lam[:-1],ivs,T)
def run(n,R,tries,seed):
    rng=np.random.default_rng(seed)
    pl=legendre(n,arb(R))
    base=arb(2*n-1)/2*pl[n-1]**2
    ivs=[(-1.0,1.0)]
    def lamof(z): return [0.0]+[float(x) for x in z]
    def f(z):
        lam=lamof(z)
        s=sorted(lam)
        if min(np.diff(s))<1e-3: return 0.0
        v=float((incr(lam,ivs,R)/base).mid())
        return -v
    best=(0,None)
    for tr in range(tries):
        z=rng.uniform(-8,8,size=n-1)*rng.choice([0.3,1,2])
        r=minimize(f,z,method='Nelder-Mead',options=dict(maxiter=600,xatol=1e-4,fatol=1e-9))
        if -r.fun>best[0]: best=(-r.fun,lamof(r.x))
    print('n',n,'R',R,'max incr ratio',best[0],np.round(best[1],3)); sys.stdout.flush()
for n in (2,3,4,5):
    for R in (1.0,1.05,1.5,4.0):
        run(n,R,12,n)
