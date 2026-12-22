# Curated by Paata Ivanisvili
# Is the certificate supported on {0} u K (v = 1 + sum_i x_i z^{k_i}, triangular system (delta v)^(k_i) = 0) already below D(M,n)?
# Also: exact cost vs D(M,n). Random measures (atoms), random heads. Double precision. Usage: tri_test.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
from random_test import logD
def tri(d, K):
    K = sorted(K); n = len(K); x = np.zeros(n, complex)
    for i, k in enumerate(K): x[i] = -d[k] - sum(x[j] * d[k - K[j]] for j in range(i))
    return 0.5 * math.log(1 + (abs(x) ** 2).sum())
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); worst_tri = []; cnt = 0
while time.time() - t0 < T:
    cnt += 1; n = int(rng.integers(1, 9)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(10)))); J = int(rng.integers(1, 7))
    w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J) if rng.random() < 0.7 else rng.integers(0, 6, J) / 6.0
    kind = rng.integers(0, 3)
    if kind == 0: K = sorted(rng.choice(np.arange(1, 60), n, replace=False).tolist())
    elif kind == 1: g = int(rng.integers(1, 6)); K = [g * k for k in range(1, n + 1)]
    else: a = int(rng.integers(1, 20)); K = sorted({a + int(j) for j in rng.choice(np.arange(0, 2 * n), n, replace=False)})
    if len(K) < n: continue
    d = delta_np(mu_hat(w, x, K[-1]), K[-1]); lD = logD(M, n); lt = tri(d, K); lc = logcost_np(d, K)
    worst_tri.append((lt - lD, lc - lD, M, n, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)])); worst_tri.sort(key=lambda r: -r[0]); worst_tri = worst_tri[:6]
print("%d examples (seed %d). Largest log||v_tri|| - log D (with log cost - log D):" % (cnt, seed))
for r in worst_tri: print("  %+.4f  (%+.4f)  M = %.3f, n = %d, K = %s, atoms %s" % r)
