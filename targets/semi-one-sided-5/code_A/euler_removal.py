# Curated by Paata Ivanisvili
# Euler multiplier and removal of one frequency. Let x = C_0 + sum_{j in K} p_j C_j be the residual of C_0 = 1 (x is orthogonal to C_j, j in K), and
# y = sum_{j in K} j p_j C_j. For k in K the vector x - y/k = C_0 + sum_j (1 - j/k) p_j C_j has no C_k-term, and y is orthogonal to x, so
#   R_k = cost(K)^2 / cost(K minus k)^2 <= |x - y/k|^2 / |x|^2 = 1 + |y|^2 / (k^2 |x|^2)   for every k in K.     (E)
# Part 1: check of (E) for random measures and heads (and equality for the n-periodic measure, K = {1..n}, k = n).
# Part 2: for ONE atom, hill climbing over M and K of (1 + |y|^2 / ((max K)^2 |x|^2)) / (1 + M/n)^2: is (E) strong enough to prove the removal lemma there?
# Usage: euler_removal.py seconds seed Mmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from s_up_climb import resid

def euler(d, K):                                     # returns |x|^2, |y|^2 / |x|^2
    N = K[-1]; x = resid(d, K); C = np.zeros((N + 1, len(K)), complex)
    for j, k in enumerate(K): C[:k + 1, j] = np.conj(d[k::-1])
    e0 = np.zeros(N + 1, complex); e0[0] = 1; p, *_ = np.linalg.lstsq(C, x - e0, rcond=None)
    y = C @ (np.array(K) * p); s = float((np.abs(x) ** 2).sum()); return s, float((np.abs(y) ** 2).sum()) / s

def ratios(d, K):
    c = 1 / euler(d, K)[0]; return [c * (float((np.abs(resid(d, [j for j in K if j != k])) ** 2).sum()) if len(K) > 1 else 1.0) for k in K]

if __name__ == "__main__":
    T, seed, Mmax, nmax, Qmax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(300):
        J = int(rng.integers(1, 6)); M = float(rng.uniform(0.1, 5)); w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J)
        n = int(rng.integers(1, 6)); K = sorted(rng.choice(np.arange(1, 25), n, replace=False).tolist()); d = delta_np(M * mu_hat(w, x, K[-1]), K[-1])
        s, q = euler(d, K); worst = max(worst, max(R / (1 + q / k ** 2) for R, k in zip(ratios(d, K), K)))
    print("part 1: 300 random cases, max over k of R_k / (1 + |y|^2/(k^2|x|^2)) = %.10f (must be <= 1)" % worst)
    n = 6; M = 3.0; d = delta_np(M * np.array([1.0 if q % n == 0 else 0.0 for q in range(n + 1)], complex), n); K = list(range(1, n + 1)); q = euler(d, K)[1]
    print("part 1: n-periodic measure, K = {1..6}, M = 3: R_n = %.8f, bound (E) at k = n: %.8f" % (ratios(d, K)[-1], 1 + q / n ** 2))
    def obj(M, K):
        try:
            d = delta_np(M * mu_hat(np.ones(1), np.zeros(1), K[-1]), K[-1]); s, q = euler(d, K)
            return (1 + q / K[-1] ** 2) / (1 + M / len(K)) ** 2 if s > 1e-9 and np.isfinite(q) else -1
        except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError): return -1
    t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); M = float(np.exp(rng.uniform(math.log(0.3), math.log(Mmax)))); st = rng.integers(0, 3)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: K = sorted(rng.choice(np.arange(1, 3 * n + 1), n, replace=False).tolist())
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        cur = obj(M, K); step = 0.3
        for it in range(150):
            M2, K2 = M, list(K)
            if rng.random() < 0.4: M2 = min(Mmax, max(0.3, M * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = obj(M2, K2)
            if v > cur: M, K, cur = M2, K2, v
            elif it % 30 == 29: step *= 0.7
        res.append((cur, M, K))
    res.sort(key=lambda r: -r[0]); print("part 2: one atom, (1 + |y|^2/((max K)^2|x|^2)) / (1+M/n)^2: %d climbs (seed %d, %.0f s, M <= %g, n <= %d, positions <= %d). Largest:" % (len(res), seed, time.time() - t0, Mmax, nmax, Qmax))
    for v, M, K in res[:6]: print("  %.4f  M = %.3f  K = %s" % (v, M, K), flush=True)
