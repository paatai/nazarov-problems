# Curated by Paata Ivanisvili
# One atom of mass M at 1 (real case): R_last = cost(K)^2 / cost(K minus max K)^2. Hill climbing over M and K of R_last / (1 + M/n)^2.
# For several atoms removing the largest element can cost 1 + 4M^2 (n-periodic measure); is it harmless for one atom?
# Double precision; best cases rechecked in 400-bit ball arithmetic (model.py). Usage: one_atom_last.py seconds seed Mmax nmax Qmax
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat, logcost_np

def val(M, K):
    d = delta_np(M * mu_hat(np.ones(1), np.zeros(1), K[-1]), K[-1]); lc = logcost_np(d, K); lp = logcost_np(d, K[:-1]) if len(K) > 1 else 0.0
    return math.exp(2 * (lc - lp)) / (1 + M / len(K)) ** 2 if lc < 19 else -1.0   # beyond e^19 double precision is not reliable

def val_hp(M, K, prec=400):
    from flint import ctx
    from model import log_coeffs, delta_from_log, gram, Head
    ctx.prec = prec; Q = K[-1]; d = delta_from_log(log_coeffs(Q, atoms=[(M, 0.0)]), Q); H = Head(d, gram(d, Q)); out = [0.0]
    for k in K: out.append(H.add(k))
    return math.exp(2 * (out[-1] - out[-2])) / (1 + M / len(K)) ** 2

if __name__ == "__main__":
    T, seed, Mmax, nmax, Qmax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(Mmax)))); st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: K = sorted(rng.choice(np.arange(1, 3 * n + 1), n, replace=False).tolist())
        elif st == 2: a = int(rng.integers(1, Qmax - n + 1)); K = list(range(a, a + n))
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        cur = val(M, K); step = 0.3
        for it in range(150):
            M2, K2 = M, list(K); u = rng.random()
            if u < 0.35: M2 = min(Mmax, max(0.05, M * math.exp(step * rng.standard_normal())))
            elif u < 0.6: i = int(rng.integers(0, n)); K2[i] = max(1, K2[i] + int(rng.integers(-2, 3))); K2 = sorted(set(K2))
            else: i = int(rng.integers(0, n)); K2[i] = int(rng.integers(1, Qmax + 1)); K2 = sorted(set(K2))
            if len(K2) != n or K2[-1] > Qmax: continue
            v = val(M2, K2)
            if v > cur: M, K, cur = M2, K2, v
            elif it % 30 == 29: step *= 0.7
        res.append((cur, M, K))
    res.sort(key=lambda r: -r[0])
    print("one atom, R_last/(1+M/n)^2: %d climbs (seed %d, %.0f s, M <= %g, n <= %d, positions <= %d). Largest (double | 400 bits):" % (len(res), seed, time.time() - t0, Mmax, nmax, Qmax))
    for v, M, K in res[:8]: print("  %.4f | %.4f  M = %.4f  K = %s" % (v, val_hp(M, K), M, K), flush=True)
