"""e(f; x0; sigma) = inf_a sup_v |F(v) - a v| / (1 + v^2/sigma^2),  F(v) = f(x_v) - f(x0).

Computed on a grid in u = v/sigma (dense near 0, geometric far out).  With s = h(0) = sup |F| w and
b = a sigma / s the objective is  s * max_i |F_i/s - b u_i| w_i,  convex in b, and the minimiser has
|b| <= 4 (since |a| sigma <= |F(sigma)| + 2e <= 4 h(0)); golden-section search in b on [-5, 5].
Grid sup <= true sup, so the result is a (very slight) underestimate of e.
"""
import numpy as np

U_GRID = np.concatenate([-np.geomspace(1e5, 30, 400), np.linspace(-30, 30, 12001)[1:-1],
                         np.geomspace(30, 1e5, 400)])


def e_from_F(Ffun, sigma, u=U_GRID, return_a=False):
    v = sigma * u
    Fv = Ffun(v)
    w = 1.0 / (1.0 + u * u)
    s = float(np.max(np.abs(Fv) * w))
    if s == 0.0:
        return (0.0, 0.0) if return_a else 0.0
    G = Fv / s

    def h(b):
        return np.max(np.abs(G - b * u) * w)

    lo, hi = -5.0, 5.0
    g = (np.sqrt(5) - 1) / 2
    c, d = hi - g * (hi - lo), lo + g * (hi - lo)
    hc, hd = h(c), h(d)
    for _ in range(120):
        if hc <= hd:
            hi, d, hd = d, c, hc
            c = hi - g * (hi - lo)
            hc = h(c)
        else:
            lo, c, hc = c, d, hd
            d = lo + g * (hi - lo)
            hd = h(d)
    b = (lo + hi) / 2
    val = s * min(h(b), h(0.0))
    a = b * s / sigma if h(b) <= h(0.0) else 0.0
    return (val, a) if return_a else val
