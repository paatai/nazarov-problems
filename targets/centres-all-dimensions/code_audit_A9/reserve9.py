# Curated by Paata Ivanisvili
# A9, d=8: smallest reserve of the two inequalities by many local minimisations (floating point, 21 values of kappa and 2500 nodes)
import numpy as np, dtest_mod as T
from scipy.optimize import minimize
rng = np.random.default_rng(12)
for reg, a, b in ((1, 1e-4, .3), (1, .3, .8), (1, .8, .9), (2, .9, .92), (2, .92, .96), (2, .96, .9875)):
    f = lambda x: 9 if not (T.c0(x[1], 8) <= x[0] <= 1 and a <= x[1] <= b and 1e-6 <= x[2] <= 1 and 0 <= x[3] <= 1) else np.subtract(*T.sides(*x, 8, reg)); L = []
    for _ in range(12):
        t = rng.uniform(a, b); r = minimize(f, [rng.uniform(.97, 1), t, rng.uniform(.3, .97), rng.uniform(.1, .9)], method='Nelder-Mead', options=dict(maxiter=300, xatol=1e-6, fatol=1e-9)); L.append((r.fun, tuple(float(round(v, 4)) for v in r.x)))
    L.sort(); print('region %d, %.2f <= t <= %.4f: smallest reserve found %.5f at (c,t,y,h) = %s' % (reg, a, b, *L[0]), flush=True)
