# Curated by Paata Ivanisvili
"""Checks of the one-dimensional lemmas behind Theorem 2 (floating point, evidence only).
mu: density ~ l(s)^n on [0,1], l affine, n = d-2.  D_d = max of I2/I1 - I1/I0.
(1) the constant D_d; (2) for random concave a and convex b with 0 <= b <= a <= 1: (Var a - Var b) / (2 E(a-b)) <= D_d;
(3) the same after local maximization over piecewise linear a, b."""
import numpy as np
from scipy.optimize import minimize_scalar, minimize

G = 4000
s = (np.arange(G) + 0.5) / G


def D(d):
    f = lambda k: -(lambda w: (w @ s**2) / (w @ s) - (w @ s) / w.sum())((1 - s + np.exp(k) * s) ** (d - 2))
    r = minimize_scalar(f, bounds=(-12, 12), method='bounded', options={'xatol': 1e-9})
    return -r.fun, np.exp(r.x)


def ratio(a, b, w):
    w = w / w.sum(); L = w @ (a - b)
    return ((w @ a**2 - (w @ a)**2) - (w @ b**2 - (w @ b)**2)) / (2 * L) if L > 1e-9 else 0.0


def conc(z, m):      # concave function on m+1 nodes from free parameters: values clipped by the concave envelope
    x = np.linspace(0, 1, m + 1); return np.interp(s, x, z)


def envelope(y):     # least concave majorant on the grid of nodes
    n = len(y); x = np.arange(n); hull = [0]
    for i in range(1, n):
        while len(hull) > 1 and (y[hull[-1]] - y[hull[-2]]) * (i - hull[-1]) <= (y[i] - y[hull[-1]]) * (hull[-1] - hull[-2]): hull.pop()
        hull.append(i)
    return np.interp(x, hull, y[hull])


if __name__ == '__main__':
    print('D_2 .. D_8:', [round(D(d)[0], 6) for d in range(2, 9)], ' 1-sqrt(2/3) =', round(1 - np.sqrt(2 / 3), 6))
    rng = np.random.default_rng(1); m = 12
    for d in [2, 3, 4, 7]:
        Dd = D(d)[0]; worst = 0
        def val(v):
            k = v[0]; ya = envelope(1 / (1 + np.exp(-v[1:m + 2]))); yb = -envelope(-ya * 1 / (1 + np.exp(-v[m + 2:2 * m + 3])))
            yb = np.minimum(yb, ya); yb = np.maximum(-envelope(-yb), 0)
            return abs(ratio(conc(ya, m), conc(yb, m), (1 - s + np.exp(np.clip(k, -12, 12)) * s) ** (d - 2)))
        for _ in range(400):
            worst = max(worst, val(np.concatenate([[rng.normal() * 2], rng.normal(size=2 * m + 2) * rng.uniform(0.3, 4)])))
        best = 0
        for _ in range(4):
            v0 = np.concatenate([[rng.normal()], np.linspace(-3, 3, m + 1) + rng.normal(size=m + 1) * .3, np.full(m + 1, 2.0) + rng.normal(size=m + 1) * .3])
            r = minimize(lambda v: -val(v), v0, method='Nelder-Mead', options={'maxiter': 6000, 'maxfev': 6000, 'adaptive': True}); best = max(best, -r.fun)
        print(f"d={d}: D_d={Dd:.5f}  random max={worst:.5f}  optimized={best:.5f}", flush=True)
