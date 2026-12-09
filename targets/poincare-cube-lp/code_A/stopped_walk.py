"""Killer-style test of the conjecture kappa_p = 1: f = random walk on {-1,1}^n stopped at a square-root boundary
(the Davis-extremal shape, which gives E|X_tau|^p > E S_tau^p for p < 2).  Exact evaluation of R_p on the full cube."""
import numpy as np, sys, itertools
n = int(sys.argv[1])
idx = np.arange(2**n, dtype=np.int64)
x = (1 - 2*((idx[None, :] >> np.arange(n)[:, None]) & 1)).astype(np.int16)   # x[j] = x_{j+1}
X = np.cumsum(x, axis=0).astype(np.float64)                                    # X[k-1] = X_k
def stopped(c, t0, k0):
    f = X[-1].copy(); done = np.zeros(2**n, bool)
    for k in range(k0, n+1):
        hit = (~done) & (np.abs(X[k-1]) >= c*np.sqrt(k + t0))
        f[hit] = X[k-1][hit]; done |= hit
    return f
def R(f, p):
    g2 = np.zeros_like(f)
    for j in range(n):
        g2 += ((f - f[idx ^ (1 << j)])/2)**2
    return np.mean(g2**(p/2)) / (np.mean(np.abs(f)**p) - abs(np.mean(f))**p)
def davis_ratio(c, t0, k0, p):   # E|X_tau|^p / E tau^{p/2} for the same stopping rule (the square function of the walk)
    f = X[-1].copy(); tau = np.full(2**n, float(n)); done = np.zeros(2**n, bool)
    for k in range(k0, n+1):
        hit = (~done) & (np.abs(X[k-1]) >= c*np.sqrt(k + t0))
        f[hit] = X[k-1][hit]; tau[hit] = k; done |= hit
    return np.mean(np.abs(f)**p)/np.mean(tau**(p/2))
for p in [1.2, 1.5, 1.8]:
    best = (np.inf, None); bestD = (0, None)
    for c, t0, k0 in itertools.product([0.6, 0.8, 1.0, 1.1, 1.2, 1.4, 1.7, 2.0], [0, 1, 3, 6], [1, 2, 4]):
        f = stopped(c, t0, k0)
        r = R(f, p); d = davis_ratio(c, t0, k0, p)
        if r < best[0]: best = (r, (c, t0, k0))
        if d > bestD[0]: bestD = (d, (c, t0, k0))
    print(f'n={n} p={p}: min R_p over stopped walks = {best[0]:.5f} at (c,t0,k0)={best[1]};  max E|X_tau|^p/E tau^(p/2) = {bestD[0]:.5f} at {bestD[1]} (Davis s_p^p = {dict([(1.2,1.2285),(1.5,1.1890),(1.8,1.0835)])[p]})', flush=True)
