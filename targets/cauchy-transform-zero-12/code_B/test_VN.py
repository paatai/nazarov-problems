# Curated by Paata Ivanisvili
# X = unit disc, x_0 = 0, one more end at r = 0.5: real end points of V_N (outer approximations of V), real unknowns b_1..b_{2N}, t, A, D.
import numpy as np, sys
from scipy.optimize import minimize
from test_GN import ratio
r = 0.5; rng = np.random.default_rng(1)
def safe(N, x):
    # maximum over k <= N: for very large coefficients the eigenvalue routine is unreliable, but then k = 1 fails
    try: return min(max(ratio(k, x[:-3], x[-3], x[-2], x[-1], r) for k in range(1, N+1)), 1e6)
    except Exception: return 1e6
def solve(N, sgn, starts):
    best = None
    for s in range(starts):
        b1 = (0.999, -0.999)[s] if s < 2 else rng.uniform(-1, 1); b = np.zeros(2*N); b[0] = b1
        x0 = np.concatenate([b, [1/r+b1*r, -1/r**2+b1, 1/r**3]])+(0.001 if s < 2 else 0.02)*rng.normal(size=2*N+3)
        f = lambda x: sgn*x[-1]/x[-2]
        con = {'type': 'ineq', 'fun': lambda x: 1-safe(N, x)}
        o = minimize(f, x0, constraints=[con], method='SLSQP', options={'maxiter': 300, 'ftol': 1e-10})
        if con['fun'](o.x) > -1e-6 and abs(o.x[-2]) > 1e-3 and (best is None or o.fun < best): best = o.fun
    return None if best is None else sgn*best
for N in (1, 2, 3, 4):
    print(N, 'left', solve(N, 1, 12), 'right', solve(N, -1, 12), flush=True)
print('exact V: left -2.666667 right -1.285438')
