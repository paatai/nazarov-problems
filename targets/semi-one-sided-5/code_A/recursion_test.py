# Curated by Paata Ivanisvili
# Do the square roots d_i of the increments (head positions added in increasing order, d_0 = 1) satisfy the recursion of the majorant,
#   d_i <= (2M/i) sum_{j=1}^{i} j d_{i-j}      (equality for E: E_i = (2M/i) sum_j j E_{i-j}) ?
# Also the weaker  d_i <= 2M sum_{j<i} d_j  and the ratio d_i/E_i.  Usage: recursion_test.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); w1, w2 = [], []; cnt = 0
while time.time() - t0 < T:
    cnt += 1; n = int(rng.integers(2, 8)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(8)))); J = int(rng.integers(1, 6))
    w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 6, J) / 6.0
    g = int(rng.integers(1, 5)); K = sorted(rng.choice(np.arange(1, 40), n, replace=False).tolist()) if rng.random() < 0.7 else [g * k for k in range(1, n + 1)]
    d = delta_np(mu_hat(w, x, K[-1]), K[-1]); c2 = [1.0] + [math.exp(2 * logcost_np(d, K[:i])) for i in range(1, n + 1)]
    dd = [1.0] + [math.sqrt(max(c2[i] - c2[i - 1], 0)) for i in range(1, n + 1)]
    r1 = max(dd[i] / ((2 * M / i) * sum(j * dd[i - j] for j in range(1, i + 1))) for i in range(1, n + 1))
    r2 = max(dd[i] / (2 * M * sum(dd[:i])) for i in range(1, n + 1))
    w1.append((r1, M, K)); w2.append((r2, M, K))
w1.sort(key=lambda r: -r[0]); w2.sort(key=lambda r: -r[0])
print("%d cases (seed %d)" % (cnt, seed))
print(" recursion d_i <= (2M/i) sum j d_{i-j}: largest ratio", [("%.4f" % r[0], "M=%.3f" % r[1], r[2]) for r in w1[:4]])
print(" weaker d_i <= 2M sum_{j<i} d_j: largest ratio", [("%.4f" % r[0], "M=%.3f" % r[1], r[2]) for r in w2[:4]])
