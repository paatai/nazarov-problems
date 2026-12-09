"""Check of (L)(i): int_0^infty D^tr_u du = int_{a'}^a (1/z) exp(-(H(z)-H(a))) dz, a' = (r1+a)/2.
Claims: <= 3.31/(gamma (a-r1)) for r1 < a <= 1, and <= 9/gamma for a >= 1."""
import numpy as np
from scipy.integrate import quad

r1 = 2 ** -0.5


def H(r, g):
    if r < r1:
        return g / 8 * (1 - np.log(2))
    if r < 1:
        return g / 4 * (np.log(r) + 1 - r * r)
    return -g / 4 * np.log(r)


def green(a, g):
    ap = (r1 + a) / 2
    Ha = H(a, g)
    pts = [p for p in (1.0,) if ap < p < a]
    val, _ = quad(lambda z: np.exp(-(H(z, g) - Ha)) / z, ap, a, points=pts or None, limit=400)
    return val


for g in (100, 1e3, 1e4, 1e5):
    worst_ann = max(green(a, g) * g * (a - r1) for a in r1 + np.geomspace(1e-4, 1 - r1, 200))
    worst_out = max(green(a, g) * g for a in np.geomspace(1.0, 1e3, 200))
    print(f"gamma={g:8.0f}: max gamma(a-r1)*G on annulus = {worst_ann:.3f} (claim 3.31); "
          f"max gamma*G for a>=1 = {worst_out:.3f} (claim 9)")
