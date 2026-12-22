# Curated by Paata Ivanisvili
# (Z') for fixed heads K: maximize int|v|^2 dmubar / Lambda(M,|K|)^2 over measures (J <= 6 atoms) and masses Mmin..Mmax only (K is not changed).
# Heads that are q*{1..n} are excluded (there the q-periodic measures give the value 1). Prints, for each |K|, the largest value over the
# heads tried and the head; best cases rechecked with 600 bits. Usage: z_fixed_heads.py seconds seed Mmin Mmax nmax Qmax
import sys, time, math
import numpy as np
from math import gcd
from functools import reduce
from z_climb import value, recheck
T, seed, Mmin, Mmax, nmax, Qmax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
rng = np.random.default_rng(seed); t0 = time.time(); best = {}; cnt = 0
while time.time() - t0 < T:
    n = int(rng.integers(1, nmax + 1)); K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist()); q = reduce(gcd, K)
    if K == [q * j for j in range(1, n + 1)]: continue
    cnt += 1
    for start in range(2):
        J = int(rng.integers(1, 7)); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax)))); w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J)
        cur = value("Zp", w, x, M, K); step = 0.3
        for it in range(200):
            w2, x2, M2 = w.copy(), x.copy(), M; u = rng.random()
            if u < 0.45: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.75: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            else: M2 = min(Mmax, max(Mmin, M * math.exp(step * rng.standard_normal())))
            v = value("Zp", w2, x2, M2, K)
            if v > cur: w, x, M, cur = w2, x2, M2, v
            elif it % 25 == 24: step *= 0.7
        if n not in best or cur > best[n][0]: best[n] = (cur, K, M, w.copy(), x.copy())
print("fixed heads: %d heads, 2 starts each (seed %d, %.0f s, %g <= M <= %g, positions <= %d)" % (cnt, seed, time.time() - t0, Mmin, Mmax, Qmax))
for n in sorted(best):
    v, K, M, w, x = best[n]; keep = [(round(float(a), 4), round(float(b), 5)) for a, b in zip(w, x) if a > 1e-3]
    print("  |K| = %d: largest ratio %.6f at K = %s, M = %.4f, atoms %s; recheck %.6f" % (n, v, K, M, keep, recheck("Zp", w, x, M, K)), flush=True)
