# Curated by Paata Ivanisvili
# N213, D1, blind reconstruction: numerical test of the two lemmas behind the proof of S3 and of the stronger form of S3.
# F(a) = |a|^{q-1} a, q = p/2, kappa = 1 - 2/p.
# L1: G_p(a,b) >= |F(a)-F(b)|^2/4 + (kappa/4)(|a|^q-|b|^q)^2                      (all a, b in H)
# L2: |E F(f)|^2 <= kappa^2 Var(|f|^q)                                             (E f = 0)
# S3+: sum K G_p(f(x),f(y)) >= E|f|^p + kappa(1-kappa) Var(|f|^q)                  (spectral gap 1, E f = 0)
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)
PS = [2.0, 2.01, 2.2, 2.5, 3.0, 4.0, 5.0, 7.0, 10.0, 25.0]


def nrm(v):
    return np.sqrt(np.sum(v * v, axis=-1))


def F(v, q):
    r = nrm(v)
    return v * np.where(r > 0, r, 1.0)[..., None] ** (q - 1)


def test_L1(m=400000):
    print("L1: smallest value of (left side - right side)/(|a|^p+|b|^p), claim >= 0 (up to rounding)")
    for p in PS:
        q, k = p / 2, 1 - 2 / p
        th = rng.random(m) * np.pi
        th[: m // 8] = 0
        th[m // 8 : m // 4] = np.pi
        c = rng.random(m) ** rng.choice([0.2, 1.0, 5.0], size=m)
        a = np.stack([np.ones(m), np.zeros(m)], 1)
        b = np.stack([c * np.cos(th), c * np.sin(th)], 1)
        G = (1 + c**p) / 2 - nrm((a + b) / 2) ** p
        R = nrm(F(a, q) - F(b, q)) ** 2 / 4 + k / 4 * (1 - c**q) ** 2
        D = (G - R) / (1 + c**p)
        i = np.argmin(D)
        print("  p=%5.2f  min %.3e  at |b|/|a|=%.4f angle/pi=%.4f" % (p, D[i], c[i], th[i] / np.pi))


def test_L2(starts=60):
    print("L2: largest value of |E F(f)|^2 / (kappa^2 Var |f|^q), claim <= 1")
    for p in PS[1:]:
        q, k = p / 2, 1 - 2 / p
        best = 0.0
        for s in range(starts):
            n, d = int(rng.integers(2, 6)), int(rng.integers(1, 4))

            def obj(z):
                w = np.exp(z[:n] - z[:n].max()); w = w / w.sum()
                f = z[n:].reshape(n, d); f = f - w @ f
                r = nrm(f); s_ = r.max()
                if s_ == 0:
                    return 0.0
                f = f / s_; r = r / s_
                v = w @ r ** (2 * q) - (w @ r**q) ** 2
                if v < 1e-9:
                    return 0.0
                return -float(np.sum((w @ F(f, q)) ** 2) / (k * k * v))

            r = minimize(obj, rng.normal(size=n + n * d), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-10, fatol=1e-13))
            best = max(best, -r.fun)
        print("  p=%5.2f  max %.8f" % (p, best))


def test_S3plus(trials=20000):
    print("S3+: smallest value of (sum K G - E|f|^p - kappa(1-kappa)Var|f|^q)/E|f|^p, claim >= 0")
    worst = {p: 9.0 for p in PS}
    for t in range(trials):
        n, d = int(rng.integers(2, 8)), int(rng.integers(1, 4))
        pi = rng.gamma(rng.choice([0.3, 1.0, 5.0]), size=n) + 1e-3; pi /= pi.sum()
        A = np.triu(rng.random((n, n)) ** rng.choice([1.0, 6.0]), 1); K = A + A.T
        L = (np.diag(K.sum(1)) - K) / 2; sq = np.sqrt(pi)
        w, V = np.linalg.eigh(L / np.outer(sq, sq))
        K = K / w[1]
        f = rng.normal(size=(n, d)) * np.exp(rng.normal(size=(n, 1)))
        if t % 3 == 0:  # near the second eigenvector, and near functions of constant modulus
            f = np.outer(V[:, 1] / sq, rng.normal(size=d)) + 0.1 * rng.normal() * rng.normal(size=(n, d))
        f = f - pi @ f
        for p in PS:
            q, k = p / 2, 1 - 2 / p
            r = nrm(f); a = r**p
            G = (a[:, None] + a[None, :]) / 2 - nrm((f[:, None] + f[None, :]) / 2) ** p
            v = pi @ r ** (2 * q) - (pi @ r**q) ** 2
            worst[p] = min(worst[p], (np.sum(K * G) - pi @ a - k * (1 - k) * v) / (pi @ a))
    for p in PS:
        print("  p=%5.2f  min %.3e" % (p, worst[p]))


if __name__ == "__main__":
    test_L1()
    test_L2()
    test_S3plus()
