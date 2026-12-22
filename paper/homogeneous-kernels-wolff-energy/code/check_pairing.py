# Curated by Paata Ivanisvili
# Numerical evidence for Section 8: J(B Phi) = J(G° Phi) for Phi = S_sigma, and I_0 > 0. No proof uses it.
import numpy as np
from itertools import permutations
from numpy.polynomial.legendre import leggauss
gx, gw = leggauss(32)
def panels(e):
    u, v = e[:-1, None], e[1:, None]; return ((u + v) / 2 + (v - u) / 2 * gx).ravel(), ((v - u) / 2 * gw).ravel()
geo = lambda n: np.concatenate(([0.0], 2.0 ** -np.arange(n, -1.0, -1.0)))
def integrate(f, e, tmax=150):
    """2 int_{t>0} int_{0<xi<pi} f(t,xi) sin(xi)^e; polar coordinates near (0,0)"""
    chi, wc = panels(np.pi / 2 * geo(40)); rho, wr = panels(geo(60)); R, X = np.meshgrid(rho, chi, indexing='ij')
    t, xi = R * np.cos(X), R * np.sin(X); tot = 2 * np.einsum('i,j,ij->', wr, wc, f(t, xi) * np.sin(xi) ** e * R)
    g = geo(30)
    for b in (.5 * g, 1 - .5 * g[::-1], np.pi - (np.pi - 1) * g[::-1]):
        x, wx = panels(b); t0 = np.sqrt(np.maximum(0, 1 - x * x)) * (x < 1); tt, wt = panels(np.arange(0.0, tmax + 1.0))
        XI = np.repeat(x[:, None], len(tt), 1); tot += 2 * np.einsum('i,j,ij->', wx, wt, f(t0[:, None] + tt[None, :], XI) * np.sin(XI) ** e)
    return tot
half = lambda t, x: (2 * np.sin(x / 2) ** 2, 2 * np.sinh(t / 2) ** 2)          # 1 - cos(xi), cosh(t) - 1
def E(t, x): h1, h2 = half(t, x); return (h1 - np.cos(x) * h2) / (h1 + h2) ** 2
for d, s, sig in ((9, 4.5, (1.2, 1.5, 1.8)), (9, 4.5, (0.4, 1.9, 2.2)), (12, 6.5, (1.0, 2.0, 2.5)), (7, 5.0, (0.5, 0.7, 0.8)), (30, 20.5, (3.0, 3.1, 3.4))):
    assert abs(sum(sig) - (d - s)) < 1e-12 and max(sig) < (d - s) / 2
    def psi(t, x): h1, h2 = half(t, x); return sum(np.exp((e[1] - e[0]) * t) * (2 * (h1 + h2)) ** (-e[2]) for e in set(permutations(sig)))
    B = integrate(lambda t, x: 2 * np.cos(x) * E(t, x) * psi(t, x), d - 2 + 3 - s)
    G = integrate(lambda t, x: 4 * np.cos(x) * psi(t, x), d - 2 + 3 - s)
    I0 = integrate(lambda t, x: 2 * np.cos(x) * E(t, x) * psi(t, x), d - 2)
    print("d=%2d s=%4.1f sigma=%-16s J(B Phi) = %.9f   J(G° Phi) = %.9f   I_0 = %.6f   (divided by the area of the unit sphere of R^{d-1})" % (d, s, sig, B, G, I0), flush=True)
