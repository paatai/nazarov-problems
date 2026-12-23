# Curated by Paata Ivanisvili
# Explicit certificates from the operator D = z d/dz - z G', delta = exp(-G): if v(0)=1 and (delta v)^(k)=0 for k in K', then
# v - D v / k satisfies the same conditions and also (delta .)^(k) = 0, and truncation to frequencies <= k keeps all conditions at positions <= k.
#   one-shot:  P_{<=k_n} prod_{k in K} (1 - D/k) 1     iterated:  v_m = P_{<=k_m} (1 - D/k_m) v_{m-1}  (increasing order of K)
# Both are optimal for K = {1..n}. Compare log-norms with log cost and log D(M,n). Double precision. Usage: euler_cert.py seconds seed
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
from random_test import logD
def D_op(v, Gj):                                     # (z d/dz - zG') v on frequencies 0..N, Gj[j] = j * G^(j)
    N = len(v) - 1; out = np.arange(N + 1) * v
    for p in range(1, N + 1): out[p] -= np.dot(Gj[1:p + 1], v[p - 1::-1][:p])
    return out
def certs(muh, K):
    N = K[-1]; Gj = 2 * np.arange(N + 1) * muh[:N + 1]
    v = np.zeros(N + 1, complex); v[0] = 1
    for k in K: v = v - D_op(v, Gj) / k
    one = 0.5 * math.log((np.abs(v) ** 2).sum())
    v = np.zeros(N + 1, complex); v[0] = 1
    for k in K:
        w = v - D_op(v, Gj) / k; w[k + 1:] = 0; v = w
    return one, 0.5 * math.log((np.abs(v) ** 2).sum()), v
if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); a1, a2 = [], []; cnt = 0; bad = 0
    while time.time() - t0 < T:
        cnt += 1; n = int(rng.integers(1, 8)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(6)))); J = int(rng.integers(1, 5))
        w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 6, J) / 6.0
        g = int(rng.integers(1, 5)); K = sorted(rng.choice(np.arange(1, 40), n, replace=False).tolist()) if rng.random() < 0.7 else [g * k for k in range(1, n + 1)]
        muh = mu_hat(w, x, K[-1]); one, it, v = certs(muh, K); d = delta_np(muh, K[-1]); lD = logD(M, n); lc = logcost_np(d, K)
        res = max(abs(sum(d[k - m] * v[m] for m in range(k + 1))) for k in K); bad += res > 1e-6 * math.exp(it)
        a1.append((one - lD, one - lc, M, K)); a2.append((it - lD, it - lc, M, K))
    a1.sort(key=lambda r: -r[0]); a2.sort(key=lambda r: -r[0])
    print("%d cases (seed %d); constraint violations of the iterated certificate: %d" % (cnt, seed, bad))
    for name, a in (("one-shot", a1), ("iterated", a2)):
        print(" %s: largest log|v| - log D(M,n) (and - log cost):" % name)
        for r in a[:4]: print("    %+.4f (%+.4f) M = %.3f K = %s" % r)
        print("    fraction with |v| > D: %.4f" % (sum(r[0] > 1e-9 for r in a) / len(a)))
