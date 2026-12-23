# Curated by Paata Ivanisvili
# Comparison route to Conjecture X. Along mu_t = t*mubar (mubar a probability measure), d/dt cost_t(K)^2 = 2( int |v*|^2 dmubar - |v*|^2 ),
# v* the optimal certificate (envelope argument). For one atom and K = {1..n}: d/dt D(t,n)^2 = 2( Psi_n(D^2) - D^2 ), Psi_n(sum E_q^2) = (sum E_q)^2.
# Test 1: the derivative formula (finite differences). Test 2: the static inequality  int |v*|^2 dmubar <= Psi_n(|v*|^2).
import sys, time, math
import numpy as np
from adversary import delta_np, mu_hat
def Ecoef(t, n): return np.real(delta_np(-np.full(n + 1, t, complex), n))
def Psi(n, x):
    lo, hi = 0.0, 1.0
    while (Ecoef(hi, n) ** 2).sum() < x: hi *= 2
    for _ in range(80):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if (Ecoef(mid, n) ** 2).sum() < x else (lo, mid)
    return Ecoef(lo, n).sum() ** 2
def opt(d, K):
    N = K[-1]; C = np.zeros((N + 1, len(K)), complex)
    for j, k in enumerate(K): C[:k + 1, j] = np.conj(d[k::-1])
    q, _ = np.linalg.qr(C / np.linalg.norm(C, axis=0)); e0 = np.zeros(N + 1, complex); e0[0] = 1
    r = e0 - q @ (q.conj().T @ e0); r -= q @ (q.conj().T @ r); s = np.linalg.norm(r) ** 2
    return r / s, 1 / s                                    # optimal certificate and cost^2
if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); worst = []; dif = 0.0; cnt = 0
    while time.time() - t0 < T:
        cnt += 1; n = int(rng.integers(1, 7)); t = float(np.exp(rng.uniform(math.log(0.1), math.log(5)))); J = int(rng.integers(1, 5))
        w = rng.dirichlet(np.ones(J)); x = rng.uniform(0, 1, J) if rng.random() < 0.6 else rng.integers(0, 6, J) / 6.0
        g = int(rng.integers(1, 5)); K = sorted(rng.choice(np.arange(1, 40), n, replace=False).tolist()) if rng.random() < 0.7 else [g * k for k in range(1, n + 1)]
        mh = mu_hat(w, x, K[-1]); v, c2 = opt(delta_np(t * mh, K[-1]), K)
        V = np.array([np.polyval(v[::-1], np.exp(2j * np.pi * xx)) for xx in x]); I = float((w * np.abs(V) ** 2).sum())
        if cnt % 50 == 0:                                      # check the derivative formula
            h = 1e-5 * t; _, cp = opt(delta_np((t + h) * mh, K[-1]), K); _, cm = opt(delta_np((t - h) * mh, K[-1]), K)
            dif = max(dif, abs((cp - cm) / (2 * h) - 2 * (I - c2)) / max(1.0, abs(2 * (I - c2))))
        worst.append((I / Psi(n, c2), t, n, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)])); worst.sort(key=lambda r: -r[0]); worst = worst[:6]
    print("%d cases (seed %d). Relative error of the derivative formula (finite differences): %.2e" % (cnt, seed, dif))
    print("largest int|v*|^2 dmubar / Psi_n(|v*|^2):")
    for r in worst: print("   %.5f  t = %.3f n = %d K = %s mubar %s" % r)
