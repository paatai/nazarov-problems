# Curated by Paata Ivanisvili
# Hill climbing against the extremal conjecture  log cost_mu(K) <= log D(M,|K|)  (D = cost of {1..n} for one atom of mass M).
# For each trial: a head K (random, blocks, arithmetic progressions, lacunary) and a measure with J atoms of total mass M;
# maximize log cost - log D over positions and masses. Double precision. Usage: hill.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
from random_test import logD
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); res = []
while time.time() - t0 < T:
    n = int(rng.integers(1, 9)); kind = int(rng.integers(0, 4))
    if kind == 0: K = sorted(rng.choice(np.arange(1, 120), n, replace=False).tolist())
    elif kind == 1: g = int(rng.integers(1, 9)); K = [g * k for k in range(1, n + 1)]
    elif kind == 2: s = int(rng.integers(1, 4)); X = [int(round(rng.uniform(1, 4) * 2.5 ** i)) for i in range(n)]; K = sorted({x + j for x in X for j in range(s)})[:n]
    else: a = int(rng.integers(2, 60)); K = sorted({a + int(j) for j in rng.choice(np.arange(0, 3 * n), n, replace=False)})
    if len(K) < n: continue
    M = float(np.exp(rng.uniform(math.log(0.1), math.log(15)))); J = int(rng.integers(1, 9)); lD = logD(M, n); Q = K[-1]
    w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J)
    f = lambda w, x: logcost_np(delta_np(mu_hat(w, x, Q), Q), K) - lD
    cur = f(w, x); step = 0.2
    for it in range(250):
        w2, x2 = w.copy(), x.copy()
        if rng.random() < 0.6: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
        else: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 *= M / w2.sum()
        c = f(w2, x2)
        if c > cur: w, x, cur = w2, x2, c
        elif it % 25 == 24: step *= 0.7
    res.append((cur, M, n, K, J, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)]))
res.sort(key=lambda r: -r[0])
print("%d hill climbs (seed %d, %.0f s). Largest log cost - log D after climbing:" % (len(res), seed, time.time() - t0))
for r in res[:8]: print("  %+.5f  M = %.3f, n = %d, K = %s, J = %d, atoms %s" % r)
print("  number of climbs with log cost - log D > -1e-6:", sum(r[0] > -1e-6 for r in res), "; > 0.01:", sum(r[0] > 0.01 for r in res))
