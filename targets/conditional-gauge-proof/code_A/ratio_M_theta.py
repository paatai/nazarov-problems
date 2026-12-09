"""Ratio M/theta for q = lam * 1_{B(0,1)} in R^3 (generator Delta, G = 1/(4 pi |x-y|)).

theta = sup_x Gq(x) = Gq(0) = lam/2.
For x, y on the e1-axis:  G_2(x,y)/G(x,y) = lam/(4 pi) * I(x,y),
I(x,y) = int_{B_1} |x-y| / (|x-z| |z-y|) dz  (cylindrical coordinates around e1).
Ratio  R(x,y) = (G_2/G)/theta = I(x,y) / (2 pi).   3G bound for n = 3:  R <= 2.
"""
import numpy as np
from scipy import integrate, optimize


def I(x1, y1):
    d = abs(x1 - y1)

    def inner(z1):
        rmax = np.sqrt(max(1.0 - z1 * z1, 0.0))
        f = lambda r: r * d / (np.sqrt((z1 - x1) ** 2 + r * r) * np.sqrt((z1 - y1) ** 2 + r * r))
        pts = []
        val, _ = integrate.quad(f, 0.0, rmax, limit=200)
        return val

    brk = [p for p in (x1, y1) if -1 < p < 1]
    val, _ = integrate.quad(inner, -1.0, 1.0, points=brk or None, limit=400)
    return 2 * np.pi * val


def R(x1, y1):
    return I(x1, y1) / (2 * np.pi)


if __name__ == "__main__":
    print("symmetric pairs x=-s, y=+s:")
    for s in [0.1, 0.25, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.5, 2.0]:
        print(f"  s={s:4.2f}  M_ratio={R(-s, s):.5f}")
    best = optimize.minimize(lambda v: -R(v[0], v[1]), x0=[-0.6, 0.6], method="Nelder-Mead",
                             options=dict(xatol=1e-4, fatol=1e-6))
    print("max over axis pairs: x1=%.4f y1=%.4f ratio=%.5f" % (best.x[0], best.x[1], -best.fun))
