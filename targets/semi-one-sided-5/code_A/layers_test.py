# Curated by Paata Ivanisvili
# Dangerous configuration from the fourth pass (SKETCH.md of semi-one-sided-4): s groups of atoms at far apart places x_j, group j spread over a
# width ~1/A_j (so it is resolved into several modes only at the scale A_j), and a block of s consecutive head positions at each scale A_j.
# For each configuration: random placement, then hill climbing over masses and positions inside the groups (group structure kept).
# Output: log cost against log D(M,n) and against n+M. Double precision, 200-bit check of the best case. Usage: layers_test.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
from random_test import logD
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); res = []
while time.time() - t0 < T:
    s = int(rng.integers(2, 5)); lam = float(rng.choice([3.0, 4.0, 6.0])); A0 = int(rng.integers(2, 6)); A = [int(round(A0 * lam ** j)) for j in range(s)]
    if A[-1] + s > 260: continue
    K = sorted({a + i for a in A for i in range(s)}); n = len(K); M = float(rng.choice([4, 8, 16, 24])); m = int(rng.integers(2, 5))
    x0 = np.sort(rng.uniform(0, 1, s)); perm = rng.permutation(s)
    pos = np.concatenate([x0[perm[j]] + rng.uniform(-1, 1, m) * rng.uniform(0.3, 2.0) / A[j] for j in range(s)]) % 1
    w = rng.dirichlet(np.ones(s * m)) * M; lD = logD(M, n)
    f = lambda w, x: logcost_np(delta_np(mu_hat(w, x, K[-1]), K[-1]), K)
    cur = f(w, pos); step = 0.3; scale = np.repeat([1 / a for a in A], m)
    for it in range(120):
        w2, x2 = w.copy(), pos.copy()
        if rng.random() < 0.6: x2 = (pos + step * scale * rng.standard_normal(s * m) * (rng.random(s * m) < 0.4)) % 1
        else: w2 = w * np.exp(step * 2 * rng.standard_normal(s * m)); w2 *= M / w2.sum()
        c = f(w2, x2)
        if c > cur: w, pos, cur = w2, x2, c
        elif it % 20 == 19: step *= 0.75
    res.append((cur / (n + M), cur, lD, M, s, m, A, n)); res.sort(key=lambda r: -r[0])
print("%d configurations (seed %d). Largest log cost/(n+M):" % (len(res), seed))
for r in res[:6]: print("  %.3f  log cost %.3f (log D = %.3f), M = %g, s = %d groups of %d atoms, blocks of s at %s, n = %d" % r)
worst = max(res, key=lambda r: r[1] - r[2]); print("  largest log cost - log D: %.3f" % (worst[1] - worst[2]), worst)
