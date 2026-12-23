# Curated by Paata Ivanisvili
# Hill climbing against two inequalities for the minimizer of cost_mu(K), mu = M*mubar (mubar = J atoms, probability):
#   (S)  U*c <= Psi_n(c),     c = cost^2, U = int |x|^2 dmubar / |x|^2, x = residual (x_K), Psi_n(sum_{q<=n} E_q(t)^2) = (sum_{q<=n} E_q(t))^2;
#   (UP) (U-1) * min_{k in K} log( c(K) / c(K minus k) ) <= C   (coordinator's product inequality).
# Moves: atom positions, weights, the mass M, and swaps in K. Double precision (QR); best cases rechecked in ball arithmetic by recheck().
# Usage: s_up_climb.py S|UP seconds seed [nmax] [Qmax] [Mmax]
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
from ode_test import Psi

def resid(d, K):
    if len(K) == 0:
        r = np.zeros(1, complex); r[0] = 1; return r
    N = K[-1]; C = np.zeros((N + 1, len(K)), complex)
    for j, k in enumerate(K): C[:k + 1, j] = np.conj(d[k::-1])
    C /= np.linalg.norm(C, axis=0); q, _ = np.linalg.qr(C)
    e0 = np.zeros(N + 1, complex); e0[0] = 1
    r = e0 - q @ (q.conj().T @ e0); r -= q @ (q.conj().T @ r)
    return r

def quantities(w, x, M, K, need_R=False):
    N = K[-1]; d = delta_np(M * mu_hat(w, x, N), N); r = resid(d, K); s = float((abs(r) ** 2).sum()); c = 1 / s
    Z = np.exp(2j * np.pi * x); vals = np.array([np.polyval(r[::-1], z) for z in Z]); U = float((w * abs(vals) ** 2).sum() / s)
    if not need_R: return c, U, None
    logR = []
    for k in K:
        K2 = [j for j in K if j != k]; r2 = resid(d, K2); logR.append(math.log(c * float((abs(r2) ** 2).sum())))
    return c, U, min(logR)

def objective(kind, w, x, M, K):
    try:
        if kind == "S":
            c, U, _ = quantities(w, x, M, K)
            if c > 1e9: return -1.0
            return U * c / Psi(len(K), c)
        c, U, mlr = quantities(w, x, M, K, True)
        if c > 1e9: return -1.0
        return (U - 1) * mlr
    except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError):
        return -1.0

if __name__ == "__main__":
    kind, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    nmax = int(sys.argv[4]) if len(sys.argv) > 4 else 7; Qmax = int(sys.argv[5]) if len(sys.argv) > 5 else 40; Mmax = float(sys.argv[6]) if len(sys.argv) > 6 else 8.0
    rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); J = int(rng.integers(1, 6)); M = float(np.exp(rng.uniform(math.log(0.1), math.log(Mmax))))
        st = rng.integers(0, 4)
        if st == 0: K = list(range(1, n + 1))
        elif st == 1: g = int(rng.integers(1, 4)); K = [g * k for k in range(1, n + 1)]
        else: K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist())
        w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J)
        cur = objective(kind, w, x, M, K); step = 0.25
        for it in range(160):
            w2, x2, M2, K2 = w.copy(), x.copy(), M, list(K); u = rng.random()
            if u < 0.35: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
            elif u < 0.6: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 /= w2.sum()
            elif u < 0.8: M2 = min(Mmax, M * math.exp(step * rng.standard_normal()))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            val = objective(kind, w2, x2, M2, K2)
            if val > cur: w, x, M, K, cur = w2, x2, M2, K2, val
            elif it % 20 == 19: step *= 0.75
        res.append((cur, M, K, [(round(float(a), 4), round(float(b), 5)) for a, b in zip(w, x)]))
    res.sort(key=lambda r: -r[0])
    print("%s: %d climbs (seed %d, %.0f s, n <= %d, positions <= %d, M <= %g). Largest values:" % (kind, len(res), seed, time.time() - t0, nmax, Qmax, Mmax))
    for r in res[:8]: print("  %.5f  M = %.4f  K = %s  atoms (weight, position) %s" % r, flush=True)
