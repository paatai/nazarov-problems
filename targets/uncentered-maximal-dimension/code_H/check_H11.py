"""Evidence only: inputs of Corollary H11 (cross-polytope, f = phi(||x||_1)).
omega = eps * w, w uniform on the simplex; cube S0 = omega - lam s0 eps + s0 Q, s0 = kappa/n,
kappa = lam/(4(2 lam+1)(1+lam)). Claims: sigma(N < 2n(1+lam)kappa) >= 1/2, N = #{w_i < (1+lam)s0};
on that set E||y0||_1 <= 1 - lam kappa/2, and c_w(theta) >= n lam kappa/8 for theta = lam/(16(1+lam))."""
import numpy as np

rng = np.random.default_rng(7)
for lam in [0.2, 0.5, 0.9]:
    kap = lam / (4 * (2 * lam + 1) * (1 + lam))
    theta = lam / (16 * (1 + lam))
    for n in [1, 2, 5, 20, 100, 1000]:
        s0 = kap / n
        Wall = rng.exponential(size=(4000, n))
        Wall /= Wall.sum(axis=1, keepdims=True)
        Nall = (Wall < (1 + lam) * s0).sum(axis=1)
        frac = np.mean(Nall < 2 * n * (1 + lam) * kap)
        worst_mean, worst_c = -np.inf, np.inf
        for w in Wall[Nall < 2 * n * (1 + lam) * kap][:15]:
            V = rng.uniform(-1, 1, (4000, n))
            norm1 = np.abs(w - lam * s0 + s0 * V).sum(axis=1)
            worst_mean = max(worst_mean, norm1.mean() - (1 - lam * kap / 2))
            mu = -n * np.mean(np.log(norm1))
            A = 2 * n * (1 + lam) * kap
            c = (1 - theta) * mu / 2 - theta * (A - mu)
            worst_c = min(worst_c, c / (n * lam * kap / 8))
        print(f"lam={lam:.1f} n={n:5d}: sigma(Omega_1) ~ {frac:.3f} (>= 0.5), "
              f"max E||y0||_1 - (1 - lam kappa/2) = {worst_mean:+.2e} (<= 0), min c_w/(n lam kappa/8) = {worst_c:.2f} (>= 1)")
