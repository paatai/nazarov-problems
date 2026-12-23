# Curated by Paata Ivanisvili
# Evidence only. Bodies of revolution K in R^n with a smooth support function h(phi), phi = angle to the axis, normalized by E(1/h) = 1; b = 1/h.
# Test of (n-1) E[g'(L) b D] <= E[g(L) Lap b], L = (n-1) log rho, D = 1 - rho/h, for several nondecreasing g, and of theta <= C eps.
import numpy as np
from scipy.interpolate import CubicSpline
def run(n, coef):
    N = 200001; ph = np.linspace(1e-6, np.pi / 2, N)                       # even: half of the sphere is enough
    c2 = np.cos(ph) ** 2
    H = 1 + sum(c * c2 ** k for k, c in coef.items())
    dH = sum(c * k * c2 ** (k - 1) * (-np.sin(2 * ph)) for k, c in coef.items())
    d2H = np.gradient(dH, ph)
    assert (H + d2H > 0).all() and (H + dH / np.tan(ph) > 0)[1:].all(), "not convex"
    w = np.sin(ph) ** (n - 2); w[0] *= .5; w[-1] *= .5; w /= w.sum(); E = lambda f: (w * f).sum()
    s = E(1 / H); H, dH, d2H = H * s, dH * s, d2H * s
    b = 1 / H; db = -dH / H ** 2; d2b = -d2H / H ** 2 + 2 * dH ** 2 / H ** 3
    lap = d2b + (n - 2) * db / np.tan(ph)
    # boundary point with normal angle ph: angle psi = ph + atan(h'/h) , rho = sqrt(h^2+h'^2)
    psi = ph + np.arctan2(dH, H); rho = CubicSpline(psi, np.sqrt(H ** 2 + dH ** 2))(np.clip(ph, psi[0], psi[-1]))
    L = (n - 1) * np.log(rho); D = 1 - rho / H; q = np.exp(L); p = q / E(q); eps = np.sqrt(E(lap ** 2)); th = E(np.abs(p - 1))
    out = []
    for name, g, gp in (("e^L", np.exp(L), np.exp(L)), ("L", L, np.ones_like(L)), ("-(1-e^L)_+", -np.maximum(1 - np.exp(L), 0), np.exp(L) * (L < 0)), ("arctan", np.arctan(L), 1 / (1 + L ** 2))):
        out.append("%s: %.3e <= %.3e" % (name, (n - 1) * E(gp * b * D), E(g * lap)))
    print("n=%3d %-28s eps=%.3e theta=%.3e  theta/eps=%.3f min D=%.1e | " % (n, coef, eps, th, th / eps, D.min()) + "; ".join(out))
for n in (4, 10, 40):
    run(n, {1: .2, 2: -.15}); run(n, {1: -.1, 3: .06}); run(n, {2: .03}); run(n, {1: .01, 2: -.03, 3: .02})
