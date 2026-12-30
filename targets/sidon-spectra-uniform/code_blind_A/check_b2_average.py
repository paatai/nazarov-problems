# Curated by Paata Ivanisvili
# Claim B2, averaging step.  v uniform on [1,1+kappa], M = kappa^(-2).
# (i)  average of #{n: n/v in Sigma, |n/v| > M} <= (1+kappa)^2 |Sigma|
# (ii) weight K(s) = (1/kappa) #{n>=1: |s| <= n <= (1+kappa)|s|} / |s| <= 3/kappa for all s != 0
# (iii) the set of t in [0,1) with v(t+k) in E for some k has measure <= |E|/v
import numpy as np
rng = np.random.default_rng(2)

def count(v, ints):
    n = np.arange(-20000, 20001)
    n = n[n != 0]
    s = n / v
    ok = np.zeros(len(n), dtype=bool)
    for a, b in ints:
        ok |= (s >= a) & (s < b)
    return ok.sum()

for kappa in [0.5, 0.25, 0.1]:
    M = kappa ** -2
    for trial in range(3):
        k = int(rng.integers(3, 40))
        a = np.sort(rng.uniform(M, 60 * M, size=k)) * rng.choice([-1, 1], size=k)
        w = rng.uniform(0.01, 1.5, size=k)
        ints, grid = [], np.linspace(-61 * M - 2, 61 * M + 2, 2000001)
        mask = np.zeros(len(grid), dtype=bool)
        for ai, wi in zip(a, w):
            lo, hi = (ai, ai + wi) if ai > 0 else (ai - wi, ai)
            ints.append((lo, hi))
            mask |= (grid >= lo) & (grid < hi)
        size = mask.mean() * (grid[-1] - grid[0])
        vs = 1 + kappa * (np.arange(400) + 0.5) / 400
        av = np.mean([count(v, ints) for v in vs])
        print("kappa=%.2f |Sigma|=%7.3f average=%7.3f bound (1+kappa)^2|Sigma|=%7.3f" % (kappa, size, av, (1 + kappa) ** 2 * size))
    s = np.exp(np.linspace(np.log(1e-3), np.log(1e4), 400001))
    K = (np.floor((1 + kappa) * s + 1e-12) - np.ceil(s - 1e-12) + 1).clip(min=0) / (kappa * s)
    print("   max K(s) = %.3f <= 3/kappa = %.3f" % (K.max(), 3 / kappa))

for trial in range(3):
    v = 1 + 0.3 * rng.uniform()
    ints = [(x, x + rng.uniform(0, 0.1)) for x in rng.uniform(-30, 30, size=9)]
    T = (np.arange(200000) + 0.5) / 200000
    cov = np.zeros(len(T), dtype=bool)
    grid = np.linspace(-31, 31, 3000001)
    mk = np.zeros(len(grid), dtype=bool)
    for a, b in ints:
        mk |= (grid >= a) & (grid < b)
    for k in range(-40, 41):
        y = v * (T + k)
        for a, b in ints:
            cov |= (y >= a) & (y < b)
    print("covered %.4f <= |E|/v = %.4f" % (cov.mean(), mk.mean() * 62 / v))
