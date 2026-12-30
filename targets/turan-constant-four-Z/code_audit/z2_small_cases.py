# Curated by Paata Ivanisvili
"""Theorem Z in the cases n = 2, 3 (floating point, no proof).  For each p the worst set E of measure delta is a sublevel set of |p|; p is given by its zeros and its gaps; Nelder-Mead from random starts.
Printed: the largest value of sup_I|p|/sup_E|p| * (delta/4)^(n-1), separately for the values of m_* (blocks B with spread(B) < 3(|B|-1))."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(6); x = (np.arange(20000)+.5)/20000
def ratio(z, g, d):                                                                                         # zeros z (complex), gaps g
    lam = np.r_[0, np.cumsum(g)]; m = len(g); A = np.exp(1j*np.outer(z, lam))
    if m == 2: c = np.cross(A[0], A[1])
    else: c = np.array([A[0, 1], -A[0, 0]])
    v = np.abs(np.exp(1j*np.outer(x, lam)) @ c); k = int(round(d*len(x))); s = np.partition(v, k-1)[k-1]; top = max(v.max(), abs(c.sum()), abs(np.exp(1j*lam) @ c)); return top/max(s, 1e-300)
def mstar(g): m = len(g); return max([j-i for i in range(m+1) for j in range(i+1, m+1) if sum(g[i:j]) < 3*(j-i)], default=0)
for n in (2, 3):
    m = n-1
    for d in (.003, .01, .03, .1, .3):
        best = {}
        for st in range(36 if n == 3 else 12):
            lo = [(.02, 2.9), (3., 12.), (.02, 12.)][st % 3]; z0 = np.r_[rng.random(m) if rng.random() < .5 else rng.random()+rng.normal(size=m)*d, rng.normal(size=m)*d*.2, rng.uniform(*lo, m)]
            def f(u):
                g = np.clip(np.abs(u[2*m:]), *lo); return -np.log(ratio(u[:m]+1j*u[m:2*m], g, d))
            r = minimize(f, z0, method="Nelder-Mead", options={"maxiter": 260 if n == 3 else 150, "xatol": 1e-6, "fatol": 1e-7}); g = np.clip(np.abs(r.x[2*m:]), *lo); k = mstar(g); val = np.exp(-r.fun)*(d/4)**m
            if val > best.get(k, (0,))[0]: best[k] = (val, np.round(g, 2).tolist())
        print("n=%d delta=%5.3f: "%(n, d)+" ; ".join("m_*=%d: %.4f gaps %s"%(k, *best[k]) for k in sorted(best))+("   (exact for n=2: %.4f)"%(d/4*(2/d-1)) if n == 2 else "   (polynomials: %.4f)"%((d/4)**2*(2*(2/d-1)**2-1))), flush=True)
