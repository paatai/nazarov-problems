# Curated by Paata Ivanisvili
# U = int |v|^2 dmubar / |v|^2 for the minimizer v (mu = M*mubar): since d log cost^2 / dM = 2(U-1) along the ray, a bound U <= C(1+(n/M)^{1/2})
# for all measures and heads (|K| = n) gives cost^2 <= exp(C'(n+M)). Hill climbing of  U / (1 + (n/M)^{1/2})  over measure (atoms), mass and head.
# Usage: u_growth.py seconds seed Mmin Mmax nmax Qmax [power]   (power p: divide by 1 + (n/M)^p; default 0.5)
import sys, time, math
import numpy as np
from s_up_climb import quantities
if __name__ == "__main__":
    T, seed, Mmin, Mmax, nmax, Qmax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    pw = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
    def obj(w, x, M, K):
        try:
            c, U, _ = quantities(w, x, M, K)
            return U / (1 + (len(K) / M) ** pw) if c < 1e16 and np.isfinite(U) else -1
        except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError, FloatingPointError): return -1
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 7)); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax)))); st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: g = int(rng.integers(1, 6)); K = [g * k for k in range(1, n + 1)]
        elif st == 2: a = int(rng.integers(1, 20)); K = sorted(rng.choice(np.arange(a, a + 2 * n + 1), n, replace=False).tolist())
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J); cur = obj(w, x, M, K); step = 0.25
        for it in range(150):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.75: M2 = min(Mmax, max(Mmin, M * math.exp(step * rng.standard_normal())))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = obj(w2, x2, M2, K2)
            if v > cur: w, x, M, K, cur = w2, x2, M2, K2, v
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x) if a > 1e-3]))
    res.sort(key=lambda r: -r[0])
    print("U/(1+(n/M)^%g): %d climbs (seed %d, %.0f s, %g <= M <= %g, n <= %d, positions <= %d). Largest values:" % (pw, len(res), seed, time.time() - t0, Mmin, Mmax, nmax, Qmax))
    for r in res[:6]: print("  %.4f  M = %.4f  K = %s  atoms %s" % r, flush=True)
