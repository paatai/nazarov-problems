# Curated by Paata Ivanisvili
# Removal of one frequency (coordinator's item 2): R_k = cost(K)^2 / cost(K minus k)^2. If for every K with |K| = n and every measure of mass M some k in K has
# R_k <= C (1 + M/n)^p, then cost(K)^2 <= prod_{j<=n} C (1 + M/j)^p <= exp(C'(n + M)).
# Hill climbing (measure: atoms; mass; head) of   A: R_{max K} / (1+M/n)^2      B: min_k R_k / (1+M/n)^2      C: R_{min K} / (1+M/n)^2
# Usage: removal_test.py A|B|C seconds seed Mmin Mmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from s_up_climb import resid
def ratios(w, x, M, K):
    N = K[-1]; d = delta_np(M * mu_hat(w, x, N), N); c = 1 / float((np.abs(resid(d, K)) ** 2).sum()); R = []
    for k in K:
        K2 = [j for j in K if j != k]; r = resid(d, K2) if K2 else np.array([1.0 + 0j]); R.append(c * float((np.abs(r) ** 2).sum()))
    return np.array(R)
def obj(kind, w, x, M, K):
    try:
        R = ratios(w, x, M, K); n = len(K); s = (1 + M / n) ** 2
        if not np.all(np.isfinite(R)): return -1
        return float({"A": R[-1], "B": R.min(), "C": R[0]}[kind] / s)
    except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError, FloatingPointError): return -1
if __name__ == "__main__":
    kind, T, seed, Mmin, Mmax, nmax, Qmax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(2, nmax + 1)); J = int(rng.integers(1, 7)); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax)))); st = rng.integers(0, 3)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: a = int(rng.integers(1, 20)); K = sorted(rng.choice(np.arange(a, a + 2 * n + 1), n, replace=False).tolist())
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J); cur = obj(kind, w, x, M, K); step = 0.25
        for it in range(120):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.75: M2 = min(Mmax, max(Mmin, M * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = obj(kind, w2, x2, M2, K2)
            if v > cur: w, x, M, K, cur = w2, x2, M2, K2, v
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x) if a > 1e-3], [round(float(r), 3) for r in ratios(w, x, M, K)]))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s, %g <= M <= %g, 2 <= n <= %d, positions <= %d). Largest values (last column: all ratios R_k):" % (kind, len(res), seed, time.time() - t0, Mmin, Mmax, nmax, Qmax))
    for r in res[:6]: print("  %.4f  M = %.3f  K = %s  atoms %s  R = %s" % r, flush=True)
