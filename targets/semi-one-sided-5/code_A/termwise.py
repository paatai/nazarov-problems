# Curated by Paata Ivanisvili
# Gram-Schmidt flow in the mass M (mu = M*mubar): e_0 = 1, e_1, ..., e_n = orthonormalization of C_0, C_{k_1}, ..., C_{k_n} (increasing order),
# alpha_i = <1/delta, e_i>, cost(K_j)^2 = sum_{i<=j} |alpha_i|^2, G_{im} = int conj(e_i) e_m dmubar,
#   alpha_i' = (G_ii - 1) alpha_i + 2 sum_{m<i} G_{im} alpha_m          (checked here against finite differences).
# Tests by hill climbing over mubar (atoms), M and K (last index n):
#   (T)  d|alpha_n|/dM <= 2 sum_{m<n} |alpha_m|      (T for all n implies |alpha_n| <= E_n(M), hence Conjecture X)
#   (Y)  |alpha_n| <= E_n(M).
# Usage: termwise.py T|Y seconds seed [nmax] [Qmax] [Mmax]
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from ode_test import Ecoef

def flow(w, x, M, K):
    N = K[-1]; mh = M * mu_hat(w, x, N); d = delta_np(mh, N)
    phi = delta_np(-mh, N)                                              # 1/delta = exp(+2 sum mu^ z^q)
    C = np.zeros((N + 1, len(K) + 1), complex); C[0, 0] = 1
    for j, k in enumerate(K): C[:k + 1, j + 1] = np.conj(d[k::-1])
    q, r = np.linalg.qr(C); s = np.diag(r); ph = np.where(np.abs(s) > 0, s / np.abs(np.where(s == 0, 1, s)), 1); q = q * ph   # positive diagonal
    al = q.conj().T @ phi                                               # alpha_i = <phi, e_i>
    Z = np.exp(2j * np.pi * np.outer(x, np.arange(N + 1))) @ q          # Z[j, i] = e_i(zeta_j)
    G = (Z.conj().T * w) @ Z                                            # G_{im} = sum_j w_j conj(e_i(z_j)) e_m(z_j)
    n = len(K); dal = (np.real(np.diag(G)) - 1) * al + 2 * np.array([sum(G[i, m] * al[m] for m in range(i)) for i in range(n + 1)])
    return al, dal, G

def value(kind, w, x, M, K):
    try:
        al, dal, G = flow(w, x, M, K); n = len(K); a = abs(al[n])
        if not np.isfinite(a) or np.sum(np.abs(al) ** 2) > 1e10: return -1.0
        if kind == "Y": return a / Ecoef(M, n)[n]
        den = 2 * np.abs(al[:n]).sum()
        dn = np.real(np.conj(al[n]) * dal[n]) / a if a > 1e-8 else abs(dal[n])
        return dn / den
    except (np.linalg.LinAlgError, FloatingPointError, ZeroDivisionError):
        return -1.0

if __name__ == "__main__":
    kind, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    nmax = int(sys.argv[4]) if len(sys.argv) > 4 else 6; Qmax = int(sys.argv[5]) if len(sys.argv) > 5 else 40; Mmax = float(sys.argv[6]) if len(sys.argv) > 6 else 8.0
    # check the flow equation by finite differences
    rng = np.random.default_rng(seed); err = 0
    for _ in range(20):
        J = 3; w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J); K = sorted(rng.choice(np.arange(1, 20), 4, replace=False).tolist()); M = 2.0; h = 1e-5
        al, dal, _ = flow(w, x, M, K); ap, _, _ = flow(w, x, M + h, K); am, _, _ = flow(w, x, M - h, K)
        err = max(err, np.max(np.abs((ap - am) / (2 * h) - dal) / (1 + np.abs(dal))))
    print("flow equation vs finite differences: largest relative error %.1e" % err)
    t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 6)); M = float(np.exp(rng.uniform(math.log(0.05), math.log(Mmax))))
        st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: g = int(rng.integers(1, 5)); K = [g * k for k in range(1, n + 1)]
        elif st == 2: a = int(rng.integers(1, 15)); K = sorted(rng.choice(np.arange(a, a + 2 * n + 1), n, replace=False).tolist())
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J); cur = value(kind, w, x, M, K); step = 0.25
        for it in range(160):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.8: M2 = min(Mmax, M * math.exp(step * rng.standard_normal()))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            val = value(kind, w2, x2, M2, K2)
            if val > cur: w, x, M, K, cur = w2, x2, M2, K2, val
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, [(round(float(a), 4), round(float(b), 5)) for a, b in zip(w, x)]))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s, n <= %d, positions <= %d, M <= %g). Largest values:" % (kind, len(res), seed, time.time() - t0, nmax, Qmax, Mmax))
    for r in res[:8]: print("  %.5f  M = %.4f  K = %s  atoms (weight, position) %s" % r, flush=True)
