# Curated by Paata Ivanisvili
# (CVX): is M_f(s) = log max_{u>=0,v} E f (P_s u)^a P_s v/(||u||^a||v||) = log max_u ||P_s(U^a f)||/||u||^a convex in s, for arbitrary real f?
import numpy as np, sys
from scipy.optimize import minimize
def wh(n):
    H = np.array([[1.]])
    for _ in range(n): H = np.block([[H, H], [H, -H]])
    return H
class M:
    def __init__(s, n, p): s.n, s.N0, s.H, s.a, s.p = n, 1 << n, wh(n), 1-2/p, p; s.lev = np.array([bin(i).count('1') for i in range(s.N0)])
    def val(s, f, sig, y0s):
        PP = s.H @ np.diag(np.exp(-sig*s.lev)/s.N0) @ s.H; a = s.a
        def fun(y):
            u = y*y; U = PP @ u+1e-300; W = U**a; G = PP @ (W*f); nu = np.mean(u*u); ng = np.mean(G*G); h = PP @ (G/ng/s.N0); gu = PP @ (a*W/U*f*h)-a*u/nu/s.N0
            return -(.5*np.log(ng)-a/2*np.log(nu)), -gu*2*y
        best = (9e9, None)
        for y0 in y0s:
            o = minimize(fun, y0, jac=True, method='L-BFGS-B', options=dict(maxiter=3000, ftol=1e-16, gtol=1e-12))
            if o.fun < best[0]: best = (o.fun, o.x)
        return -best[0], best[1]
def test(n, p, f, grid, rng, ns=6):
    m = M(n, p); y = [np.abs(f)**(p/4)+1e-3]+[np.abs(rng.normal(size=m.N0))**rng.choice([.5, 1, 3]) for _ in range(ns)]; sols = []; vals = []
    for s in grid: v, z = m.val(f, s, y); vals.append(v); sols.append(z); y[1:2] = [z]
    for i in range(len(grid)-2, -1, -1):          # backward sweep with warm starts
        v, z = m.val(f, grid[i], [sols[i+1], sols[i]]); 
        if v > vals[i]: vals[i], sols[i] = v, z
    return np.array(vals), sols
if __name__ == '__main__':
    rng = np.random.default_rng(1); grid = np.arange(0, 2.01, .1)
    for p in (2.5, 3, 4, 8):
        for n in (2, 3, 4):
            worst = 9; cnt = 0; mean = []
            for t in range(24 if n < 4 else 10):
                f = rng.normal(size=1 << n)*np.exp(rng.normal(size=1 << n)*rng.choice([0, 1, 2])); 
                if t % 3 == 0: f = np.abs(f)*np.where(rng.random(1 << n) < .2, -1, 1)
                v, _ = test(n, p, f, grid, rng, 4); D = v[2:]-2*v[1:-1]+v[:-2]; worst = min(worst, D.min()); mean.append(D.mean()); cnt += (D < -1e-7).any()
            print(f'p={p} n={n}: min second difference {worst:+.2e}, number of f with violation {cnt}, mean second difference {np.mean(mean):.3f}', flush=True)
