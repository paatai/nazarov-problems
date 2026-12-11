"""Evidence only: inputs of Corollary H10 (Euclidean-radial f).
(1) sigma(||w||_1 >= a sqrt(n)) >= 1/12 on the sphere S^{n-1}, a = 1/(2 sqrt 3).
(2) For w in that set, the cube S0 = w - lam s0 sign(w) + s0 Q, s0 = kappa0/sqrt(n), kappa0 = lam a/2, has
    E|y|^2 <= 1 - delta, delta = (2/3) lam^2 a^2, and min |y| >= 1 - (1+lam) kappa0.
(3) Monte Carlo of mu_w = -n E log|y| against the bound n delta/2 and of the band constant c_w(theta)."""
import numpy as np

rng = np.random.default_rng(5)
a = 1 / (2 * np.sqrt(3))
for n in [1, 2, 3, 5, 10, 30, 100, 1000]:
    W = rng.standard_normal((20000, n))
    W /= np.linalg.norm(W, axis=1, keepdims=True)
    frac = np.mean(np.abs(W).sum(axis=1) >= a * np.sqrt(n))
    print(f"n={n:5d}: sigma(||w||_1 >= a sqrt n) ~ {frac:.3f} (claim >= 1/12 = 0.083)")

for lam in [0.2, 0.5, 0.9]:
    k0 = lam * a / 2
    delta = 2 * lam * k0 * a - k0 ** 2 * (lam ** 2 + 1 / 3)
    theta = lam * a / 24
    for n in [1, 3, 10, 100, 1000]:
        s0 = k0 / np.sqrt(n)
        worst_c, worst_ratio = np.inf, np.inf
        for _ in range(20):
            w = rng.standard_normal(n)
            w /= np.linalg.norm(w)
            if np.abs(w).sum() < a * np.sqrt(n):
                continue
            sg = np.where(w >= 0, 1.0, -1.0)
            c0 = w - lam * s0 * sg
            Y = c0 + s0 * rng.uniform(-1, 1, (4000, n))
            r2 = (Y ** 2).sum(axis=1)
            Ey2 = (np.abs(w) - lam * s0) @ (np.abs(w) - lam * s0) + n * s0 ** 2 / 3
            assert Ey2 <= 1 - delta + 1e-12
            mu = -n * np.mean(0.5 * np.log(r2))
            A = -n * np.log(1 - (1 + lam) * k0)
            c = (1 - theta) * mu / 2 - theta * (A - mu)
            worst_c = min(worst_c, c / (n * lam ** 2 * a ** 2 / 12))
            worst_ratio = min(worst_ratio, mu / (n * delta / 2))
        print(f"lam={lam:.1f} n={n:5d}: min mu_w/(n delta/2) = {worst_ratio:.3f} (claim >= 1), "
              f"min c_w/(n lam^2 a^2/12) = {worst_c:.3f} (claim >= 1)")
