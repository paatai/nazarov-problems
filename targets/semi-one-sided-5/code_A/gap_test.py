# Curated by Paata Ivanisvili
# Gap-confined certificate of the fourth pass: v_0 = 1, v_i = v_{i-1} - (r_i/P(p_i)^2) sum_{p<=p_i} conj(delta_p) z^{k_i-p}, p_i = k_i-k_{i-1}-1,
# r_i = (delta v_{i-1})^(k_i). It is optimal for {1..n} and for n = 1. Question: is |v_n| <= D(M,n) for every measure and head?
# Random and structured cases. Usage: gap_test.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
from random_test import logD
def gap(d, K):
    N = K[-1]; v = np.zeros(N + 1, complex); v[0] = 1; prev = 0; P2 = np.cumsum(np.abs(d) ** 2)
    for k in K:
        p = k - prev - 1; r = sum(d[k - m] * v[m] for m in range(prev + 1))
        for q in range(p + 1): v[k - q] -= r / P2[p] * np.conj(d[q])
        prev = k
    return 0.5 * math.log((np.abs(v) ** 2).sum())
if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); top = []; cnt = 0; viol = 0
    while time.time() - t0 < T:
        cnt += 1; n = int(rng.integers(1, 9)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(10)))); J = int(rng.integers(1, 6))
        w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 6, J) / 6.0
        kind = rng.integers(0, 4)
        if kind == 0: K = sorted(rng.choice(np.arange(1, 60), n, replace=False).tolist())
        elif kind == 1: g = int(rng.integers(1, 6)); K = [g * k for k in range(1, n + 1)]
        elif kind == 2: X = [int(round(2 * 2.0 ** i)) for i in range((n + 1) // 2)]; K = sorted({y for a in X for y in (a, a + 1)})[:n]
        else: a = int(rng.integers(1, 20)); K = sorted({a + int(j) for j in rng.choice(np.arange(0, 2 * n), n, replace=False)})
        if len(K) < n: continue
        d = delta_np(mu_hat(w, x, K[-1]), K[-1]); g_ = gap(d, K); lD = logD(M, n); lc = logcost_np(d, K); viol += g_ > lD + 1e-6
        top.append((g_ - lD, g_ - lc, M, n, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)])); top.sort(key=lambda r: -r[0]); top = top[:6]
    print("%d examples (seed %d), gap certificate above D in %d. Largest log|v_gap| - log D (and - log cost):" % (cnt, seed, viol))
    for r in top: print("  %+.4f (%+.4f)  M = %.3f n = %d K = %s atoms %s" % r)
