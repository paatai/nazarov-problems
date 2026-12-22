# Curated by Paata Ivanisvili
# Random search for violations of  cost_mu(K) <= D(M,n) := |(exp(2Mz/(1-z)))_{<=n}|_2  (= cost of {1,...,n} for one atom of mass M), |K| = n, mass(mu) = M.
# Double precision; candidates with ratio > 0.9 are recomputed in 400-bit arithmetic. Usage: random_test.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
def logD(M, n):
    b = delta_np(-np.full(n + 1, M, complex), n)          # coefficients of exp(+2Mz/(1-z))
    return 0.5 * math.log((abs(b) ** 2).sum())
if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); cnt = 0; top = []
    while time.time() - t0 < T:
        cnt += 1; M = float(np.exp(rng.uniform(math.log(0.05), math.log(12)))); n = int(rng.integers(1, 7)); Q = int(rng.integers(n, 80))
        J = int(rng.integers(1, 9)); kind = rng.integers(0, 4)
        w = rng.dirichlet(np.ones(J) * rng.choice([0.3, 1, 5])) * M
        if kind == 0: x = rng.uniform(0, 1, J)
        elif kind == 1: x = rng.integers(0, 12, J) / rng.integers(1, 12)
        elif kind == 2: x = rng.uniform(0, 0.02, J)
        else: x = (rng.integers(0, 6, J) / 6 + rng.uniform(0, 0.01, J)) % 1
        K = sorted(rng.choice(np.arange(1, Q + 1), n, replace=False).tolist())
        if rng.random() < 0.3: g = int(rng.integers(1, 6)); K = [g * k for k in range(1, n + 1)]
        d = delta_np(mu_hat(w, x, K[-1]), K[-1]); lc = logcost_np(d, K); lD = logD(M, n)
        top.append((lc - lD, lc, lD, M, n, K, [(round(float(a), 4), round(float(b), 5)) for a, b in zip(w, x)])); top.sort(key=lambda r: -r[0]); top = top[:5]
    print("%d random examples, seed %d. Largest log cost - log D:" % (cnt, seed))
    for r in top: print("  %.6f  (log cost %.5f, log D %.5f, M = %.4f, n = %d, K = %s, atoms %s)" % r[:7])
