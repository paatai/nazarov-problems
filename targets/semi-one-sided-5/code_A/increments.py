# Curated by Paata Ivanisvili
# Term-wise form of Conjecture X: add the head positions one at a time (increasing or decreasing order); is the i-th increment of cost^2
# at most E_i^2 (E = exp(2Mz/(1-z)))?  For the dense head in increasing order the increments are |(1/delta)^(i)|^2 <= E_i^2.
# Random measures (atoms) and heads, double precision. Usage: increments.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
def Ecoef(M, n): return np.real(delta_np(-np.full(n + 1, M, complex), n))
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
worst = {"inc": [], "dec": []}; cnt = 0
while time.time() - t0 < T:
    cnt += 1; n = int(rng.integers(2, 8)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(8)))); J = int(rng.integers(1, 6))
    w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 6, J) / 6.0
    g = int(rng.integers(1, 5)); K = sorted(rng.choice(np.arange(1, 40), n, replace=False).tolist()) if rng.random() < 0.7 else [g * k for k in range(1, n + 1)]
    d = delta_np(mu_hat(w, x, K[-1]), K[-1]); E = Ecoef(M, n)
    for name, order in (("inc", K), ("dec", K[::-1])):
        prev = 1.0; ratio = 0.0
        for i in range(1, n + 1):
            c2 = math.exp(2 * logcost_np(d, sorted(order[:i]))); ratio = max(ratio, (c2 - prev) / E[i] ** 2); prev = c2
        worst[name].append((ratio, M, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)]))
for name in worst:
    worst[name].sort(key=lambda r: -r[0])
    print("%s order, %d cases (seed %d): largest max_i (increment_i / E_i^2):" % (name, cnt, seed))
    for r in worst[name][:4]: print("   %.4f  M = %.3f K = %s atoms %s" % r)
