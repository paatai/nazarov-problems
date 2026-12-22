# Curated by Paata Ivanisvili
# Audit: constructor_A4.md, 6.2: a >= a_min(mu').  Half perimeter of {|s|<=mu', |z-kappa s|<=a, |x|<=M_*} for all tilts kappa, also those for which the circle cuts the corner.
import numpy as np
MS = np.sqrt(np.pi ** 2 / 4 - 1); th = np.linspace(0, 2 * np.pi, 40001); C, S = np.cos(th), np.sin(th)
def half(a, k, mu):
    r = np.minimum(MS, np.minimum(mu / np.maximum(abs(S), 1e-15), a / np.maximum(abs(C - k * S), 1e-15))); return np.hypot(np.diff(r * C), np.diff(r * S)).sum() / 2
def amin(mu):     # definition of the text
    lo, hi = .3, 1.6
    for _ in range(60):
        a = (lo + hi) / 2; k = max((np.sqrt(MS ** 2 - mu ** 2) - a) / mu, 0)
        if a + mu * np.sqrt(1 + k * k) < np.pi / 2: lo = a
        else: hi = a
    return lo
for mu in (.56, .58, .6, .61, .62):
    am = amin(mu); best = max((half(a, k, mu), a, k) for a in np.linspace(mu, am, 25) for k in np.linspace(0, 1.95, 60)); print("mu' %.2f a_min %.5f : largest half perimeter over a<=a_min and all tilts %.6f (a %.4f, kappa %.3f), pi = %.6f" % (mu, am, *best, np.pi))
