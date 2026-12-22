"""Curated by Paata Ivanisvili

Two independent formulas for the positive kernel of the quadratic term R[G]:
 (A) audit_hostile_A3.md, Section 6: r(a,b) = F + (b/a)(1-a^2) H (product formula for Bessel functions), symmetrized;
 (B) addendum_one_interval.md, Lemma A: k_{x,y}(1)/(2 x y) (fractional derivative in the variable S^{-2}).
"""
import numpy as np
from scipy.special import gamma
from kernel import make

rng = np.random.default_rng(7); M = 4000; psi = (np.arange(M) + .5) * np.pi / M
for d in (5, 6, 7, 8, 9, 10, 11, 12, 15, 20):
    al = (d - 2) / 2; c = 2 * gamma(al + .5) / (np.sqrt(np.pi) * gamma(al)); K = make(al)[0]
    rho = lambda u: c * np.clip(1 - u * u, 0, None) ** (al - 1); drho = lambda u: 2 * (al - 1) * c * u * np.clip(1 - u * u, 1e-300, None) ** (al - 2)      # -rho'
    x = rng.uniform(.03, .97, 400); y = rng.uniform(.03, .97, 400); x, y = np.minimum(x, y), np.maximum(x, y); ok = y - x > .01; x, y = x[ok], y[ok]

    def r(a, b):
        u = a[:, None] * b[:, None] + np.sqrt((1 - a * a) * (1 - b * b))[:, None] * np.cos(psi)[None]
        return rho(u).mean(1) + b / a * (1 - a * a) * (drho(u) * np.sin(psi) ** 2).mean(1)
    A = (r(x, y) + r(y, x)) / 2; B = K(x, y) / (2 * x * y)
    print(f"d={d:2d}: {len(x)} random points, max |A - B| = {np.abs(A - B).max():.1e}, max |A| = {np.abs(A).max():.2f}, min A = {A.min():.2e}")
