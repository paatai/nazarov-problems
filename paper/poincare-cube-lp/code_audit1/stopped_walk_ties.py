"""Paper audit 1: the 96 stopping rules of code/stopped_walk.py, reporting every rule with R_p <= 1 + 1e-9
(the stored output prints only the first minimiser) and whether that rule is tau == 1 (f = x_1).
Usage: python3 stopped_walk_ties.py n
"""
import itertools
import sys
import numpy as np

n = int(sys.argv[1])
idx = np.arange(2**n, dtype=np.int64)
x = (1 - 2 * ((idx[None, :] >> np.arange(n)[:, None]) & 1)).astype(np.int16)
X = np.cumsum(x, axis=0).astype(np.float64)


def stopped(c, t0, k0):
    f = X[-1].copy()
    tau = np.full(2**n, n)
    done = np.zeros(2**n, bool)
    for k in range(k0, n + 1):
        hit = (~done) & (np.abs(X[k - 1]) >= c * np.sqrt(k + t0))
        f[hit] = X[k - 1][hit]
        tau[hit] = k
        done |= hit
    return f, tau


def R(f, p):
    g2 = np.zeros_like(f)
    for j in range(n):
        g2 += ((f - f[idx ^ (1 << j)]) / 2) ** 2
    return np.mean(g2 ** (p / 2)) / (np.mean(np.abs(f) ** p) - abs(np.mean(f)) ** p)


rules = list(itertools.product([0.6, 0.8, 1.0, 1.1, 1.2, 1.4, 1.7, 2.0], [0, 1, 3, 6], [1, 2, 4]))
cache = {r: stopped(*r) for r in rules}
for p in [1.2, 1.5, 1.8]:
    vals = sorted((R(f, p), r, bool(np.all(tau == 1))) for r, (f, tau) in cache.items())
    ties = [v for v in vals if v[0] <= 1 + 1e-9]
    nxt = next(v for v in vals if v[0] > 1 + 1e-9)
    print(f'n={n} p={p}: {len(rules)} rules; rules with R_p <= 1+1e-9: {len(ties)}, all of them tau==1: '
          f'{all(t[2] for t in ties)}; min over the others = {nxt[0]:.6f} at {nxt[1]}', flush=True)
