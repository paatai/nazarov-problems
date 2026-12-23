# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for constructor_A.md (Busemann-Petty Problem 8, bodies of revolution, n = 2k+2).

phi in [0, pi/2] is the angle between the normal and the axis; h(phi) the support function of the meridian body, rho(beta) its radial
function (beta measured from the axis), y = sin phi, t = cos beta.
  a(phi)  = c_k y^{-(2k-1)} int_0^y rho^{n-1}(t) (y^2-t^2)^{k-1} dt      (section volume / kappa_{n-1})
  f(phi)  = (h+h'') (h+h' cot phi)^{n-2}                                 (curvature function)
  x(phi)  = h sin phi + h' cos phi ,  x^{n-1} = (n-1) int_0^y f y^{n-2} dy
(1) for ellipsoids with semi-axes R (equator), b (pole):  f = C a^{n+1} with one constant C = (R^{n-1} b)^{-(n-1)}.
(2) direct check of a(phi) against a Monte Carlo value of the section volume.
"""
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(1)
NG = 48
gx, gw = np.polynomial.legendre.leggauss(NG)
gs, gw = (gx + 1) / 2, gw / 2           # nodes on (0,1)


def kappa(m):
    return np.exp(m / 2 * np.log(np.pi) - gammaln(1 + m / 2))


class Body:
    """h^2 = sum of even harmonics; h given with two derivatives"""

    def __init__(self, h, h1, h2):
        self.h, self.h1, self.h2 = h, h1, h2
        p = np.linspace(0, np.pi / 2, 4001)
        beta = p + np.arctan2(h1(p), h(p))
        self.ok = np.all(np.diff(beta) > 0) and np.all(h(p) > 0) and np.all(h(p) + h2(p) > 0)
        self.p, self.beta, self.rad = p, beta, np.hypot(h(p), h1(p))

    def rho(self, beta):
        # invert beta(p) by Newton from the table
        p = np.interp(beta, self.beta, self.p)
        for _ in range(4):
            H, H1, H2 = self.h(p), self.h1(p), self.h2(p)
            g = p + np.arctan2(H1, H) - beta
            p = p - g * (H ** 2 + H1 ** 2) / (H * (H + H2))
        return np.hypot(self.h(p), self.h1(p))

    def a(self, phi, n):
        k = (n - 2) // 2
        y = np.sin(phi)[:, None]
        t = y * gs[None, :]
        w = gw * (1 - gs ** 2) ** (k - 1)
        return (self.rho(np.arccos(t)) ** (n - 1) * w).sum(1) / w.sum()

    def f(self, phi, n):
        H, H1, H2 = self.h(phi), self.h1(phi), self.h2(phi)
        return (H + H2) * (H + H1 / np.tan(phi)) ** (n - 2)


def ellipse(R, b):
    q = lambda p: R * R * np.sin(p) ** 2 + b * b * np.cos(p) ** 2
    h = lambda p: np.sqrt(q(p))
    h1 = lambda p: (R * R - b * b) * np.sin(p) * np.cos(p) / h(p)
    h2 = lambda p: (R * R - b * b) * np.cos(2 * p) / h(p) - h1(p) ** 2 / h(p)
    return Body(h, h1, h2)


def trig(c):
    m = 2 * np.arange(len(c))
    h = lambda p: sum(ci * np.cos(mi * p) for ci, mi in zip(c, m))
    h1 = lambda p: sum(-ci * mi * np.sin(mi * p) for ci, mi in zip(c, m))
    h2 = lambda p: sum(-ci * mi * mi * np.cos(mi * p) for ci, mi in zip(c, m))
    return Body(h, h1, h2)


phi = np.linspace(0, np.pi / 2, 602)[1:-1]
for n in (4, 6, 8, 10):
    R, b = 1.3, 0.6
    E = ellipse(R, b)
    q = E.f(phi, n) / E.a(phi, n) ** (n + 1)
    print("n=%d ellipsoid: f/a^(n+1) in [%.10f, %.10f], predicted %.10f" % (n, q.min(), q.max(), (R ** (n - 1) * b) ** (-(n - 1))), flush=True)

# (2) Monte Carlo section volume for a non-ellipsoidal body, n = 6
n = 6
K = trig([1.0, 0.06, -0.012, 0.004])
ph = 0.7
v = rng.normal(size=(400000, n - 1))
v /= np.linalg.norm(v, axis=1)[:, None]
height = np.abs(v[:, 0]) * np.sin(ph)         # v[:,0] = coordinate along (-cos phi, sin phi)
mc = K.rho(np.arccos(height)) ** (n - 1)
print("n=6 section volume/kappa: formula %.6f, Monte Carlo %.6f +- %.6f" % (K.a(np.array([ph]), n)[0], mc.mean(), mc.std() / np.sqrt(len(mc))))
