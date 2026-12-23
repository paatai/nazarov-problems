# Curated by Paata Ivanisvili
# (1) For given K and M: numerical maximizers of cost_mu(K)^2 over measures of mass M (r atoms, several starts, BFGS on angles and log-weights).
#     Checks Conjecture X (cost^2 <= D(M,|K|)^2) and the inequality only at the maximizer:  (S*)  max_T |v|^2 <= Psi_n(||v||^2),
#     v = v_{mu,K}; at a maximizer int |v|^2 dmubar = max |v|^2 (Proposition 3(d)).  Numerical evidence only.
import numpy as np, sys, itertools
from scipy.optimize import minimize
from lib import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
tt = np.linspace(0, 2*np.pi, 4096, endpoint=False)
def unpack(x, r):
    th = x[:r]; w = np.exp(x[r:]-np.max(x[r:])); return th, w/w.sum()
def cost2(x, r, K, M):
    th, w = unpack(x, r); d = expser(M*muhat(th, w, max(K)), -1); return solve(d, K)
def best(K, M, starts=12):
    b = (-1, None, None)
    for _ in range(starts):
        r = int(rng.integers(1, max(K)+2)); x0 = np.concatenate([rng.uniform(0, 2*np.pi, r), rng.normal(0, 1, r)])
        f = lambda x: -np.log(cost2(x, r, K, M)[1])
        o = minimize(f, x0, method='BFGS', options=dict(maxiter=400, gtol=1e-9))
        if -o.fun > b[0]: b = (-o.fun, r, o.x)
    v, c = cost2(b[2], b[1], K, M); th, w = unpack(b[2], b[1]); vmax = np.max(abs(val(v, tt)))**2
    return c, vmax, th, w
if __name__ == '__main__':
    out = []
    for K in ([1], [2], [3], [5], [1, 2], [1, 3], [2, 3], [2, 4], [1, 4], [2, 5], [3, 5], [1, 2, 4], [1, 3, 5], [2, 3, 5], [1, 2, 3, 5], [2, 4, 5, 7]):
        n = len(K)
        for M in (0.3, 1.0, 3.0, 10.0, 30.0):
            c, vmax, th, w = best(K, M)
            X = c/D2(M, n); S = vmax/Psi(n, c)
            big = w > 1e-3
            print('K=%-14s M=%5.1f  cost^2/D^2 = %.6f   max|v|^2/Psi_n(cost^2) = %.6f   atoms: %s' % (K, M, X, S, ' '.join('%.3f/%.3f' % (t % (2*np.pi)/np.pi, ww) for t, ww in zip(th[big], w[big]))), flush=True)
