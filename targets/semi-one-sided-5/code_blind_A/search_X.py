# Curated by Paata Ivanisvili
# Search for violations of Conjecture X: maximise (cost_mu(K)^2-1)/(D(M,|K|)^2-1) over measures with r <= 4 atoms (Nelder-Mead, random starts).
# Numerical evidence only; for M large the optimizer finds only local maxima.
import numpy as np, sys
from scipy.optimize import minimize
from lib import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def unpack(x, r):
    th = np.concatenate([[0], x[:r-1]]); w = np.exp(x[r-1:2*r-1]-np.max(x[r-1:2*r-1])); return th, w/w.sum(), np.exp(x[2*r-1])
def ratio(x, r, K):
    th, w, M = unpack(x, r); d = expser(M*muhat(th, w, max(K)), -1); v, c = solve(d, K); return (c-1)/(D2(M, len(K))-1)
if __name__ == '__main__':
    for K in ([2], [3], [4], [5], [6], [1, 3], [2, 3], [2, 5], [3, 4], [1, 4], [2, 4], [3, 6], [1, 2, 4], [1, 3, 4], [2, 3, 5]):
        b = (-1,)
        for t in range(40):
            r = int(rng.integers(2, 5)); x0 = np.concatenate([rng.uniform(0, 2*np.pi, r-1), rng.normal(0, 1, r), [rng.uniform(-2, 5)]])
            f = lambda x: -ratio(x, r, K) if -6 < x[-1] < 8 else 0
            try: o = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=1200, xatol=1e-8, fatol=1e-12))
            except Exception: continue
            if -o.fun > b[0]: b = (-o.fun, r, o.x)
        th, w, M = unpack(b[2], b[1])
        print(K, 'max ratio %.10f' % b[0], 'M=%.4g' % M, 'th/pi=', (th/np.pi % 2).round(4), 'w=', w.round(4), flush=True)
