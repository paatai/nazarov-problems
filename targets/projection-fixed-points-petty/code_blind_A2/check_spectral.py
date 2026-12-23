# Curated by Paata Ivanisvili
# Lemma 4.1: 2 rho(A_{1/2})^2 / D >= 1 with equality only for two directions, and
# rho(A_{1-g} A_g) >= rho(A_{1/2})^2, for random even measures on the circle (atoms, one vector of each pair).
import numpy as np
rng = np.random.default_rng(0); rho = lambda M: np.abs(np.linalg.eigvals(M)).max()
worst = {}
for n in (2, 3, 4, 6, 12):
    lo, gap = 9, 9
    for _ in range(3000):
        t = rng.uniform(0, np.pi, n); m = rng.exponential(1, n) ** rng.choice([1, 3])
        d = np.abs(np.sin(t[:, None] - t[None, :])); np.fill_diagonal(d, 0); q = np.sqrt(np.outer(m, m))
        K = lambda s: np.where(d > 0, np.where(d > 0, d, 1) ** s, 0) * q
        D = (d * np.outer(m, m)).sum(); r2 = rho(K(.5)) ** 2; lo = min(lo, 2 * r2 / D)
        for g in (0, .25, .75, 1, 1.5, 2): gap = min(gap, rho(K(1 - g) @ K(g)) / r2)
    print("directions %2d: min 2rho(A_1/2)^2/D = %.6f   min rho(A_{1-g}A_g)/rho(A_1/2)^2 = %.6f" % (n, lo, gap))
