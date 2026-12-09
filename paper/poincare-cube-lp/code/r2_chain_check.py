"""Check (floating point) the intermediate bound used in the R2 proof on random admissible g:
  F := E|grad f|^p - E|f|^p + |E f|^p  >=  (p/2)(1+eta)^{-d} E[|grad' a|^2+|grad' b|^2] - W2max E a^2 + |m|^p ,
  W2max = (1-eta)^{-d} [p(p-1)/2 + d eta^2/(6(1-eta^2))],
where f = x_1 + g, g = a(x') + x_1 b(x'), E b = 0, eta = max(||g||_inf, max|grad g|), d = 2-p."""
import itertools
import numpy as np

rng = np.random.default_rng(7)


def cube(n):
    X = np.array(list(itertools.product([-1, 1], repeat=n)))
    idx = {tuple(x): i for i, x in enumerate(X)}
    nb = np.array([[idx[tuple(np.where(np.arange(n) == j, -x, x))] for j in range(n)] for x in X])
    return X, nb


worst = np.inf
count = 0
for n in [2, 3, 4, 5, 6]:
    X, nb = cube(n)
    x1 = X[:, 0].astype(float)
    flip1 = nb[:, 0]
    for trial in range(3000):
        p = rng.uniform(1.0, 2.0)
        d = 2 - p
        g = rng.normal(size=len(X)) * rng.uniform(0.01, 1) + (rng.uniform() < 0.3) * rng.normal() * 0.5
        g -= np.mean(x1 * g) * x1                     # E[x_1 g] = 0
        gn = np.sqrt(np.sum(((g[:, None] - g[nb]) / 2) ** 2, axis=1))
        sz = max(np.max(np.abs(g)), np.max(gn))
        eta_target = rng.uniform(0.01, 1 / 3) if rng.uniform() < 0.5 else rng.uniform(0.01, 0.6)
        g *= eta_target / sz
        eta = eta_target
        f = x1 + g
        fn = np.sqrt(np.sum(((f[:, None] - f[nb]) / 2) ** 2, axis=1))
        F = np.mean(fn ** p) - np.mean(np.abs(f) ** p) + abs(np.mean(f)) ** p
        a = (g + g[flip1]) / 2                        # even part in x_1
        b = x1 * (g - g[flip1]) / 2                   # g = a + x_1 b
        ga = np.sum(((a[:, None] - a[nb[:, 1:]]) / 2) ** 2, axis=1)
        gb = np.sum(((b[:, None] - b[nb[:, 1:]]) / 2) ** 2, axis=1)
        m = np.mean(a)
        W2 = (1 - eta) ** (-d) * (p * (p - 1) / 2 + d * eta ** 2 / (6 * (1 - eta ** 2)))
        LB = p / 2 * (1 + eta) ** (-d) * np.mean(ga + gb) - W2 * np.mean(a ** 2) + abs(m) ** p
        worst = min(worst, F - LB)
        count += 1
print(f"{count} random admissible g (n=2..6, p in [1,2], eta up to 0.6): min of F - LB = {worst:.3e}  (should be >= 0)")
