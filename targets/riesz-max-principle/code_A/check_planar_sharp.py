"""Theorem 2.6 check (s = 1, m = 2): the off-plane field of a planar measure is a functional of the in-plane field E.

For f = sum of Gaussian bumps on R^2 x {0}, compare at (x', h):
  T = int y'(|y'|^2+h^2)^{-1} f dy'      with  int P_h E,  P_h = (h^2/pi)(|y|^2+h^2)^{-2},
  N = -h int (|y'|^2+h^2)^{-1} f dy'     with  (h/pi) int y (|y|^2+h^2)^{-2} . E(x'+y) dy,
where E = R_2 f is explicit (Gauss law for each radial bump).
"""
import numpy as np
from scipy import integrate

BUMPS = [((0.3, -0.2), 0.25, 1.0), ((-0.5, 0.4), 0.15, 0.7), ((0.8, 0.9), 0.4, 1.3)]  # (centre, sigma, mass)


def f(y):
    return sum(M / (2 * np.pi * sg ** 2) * np.exp(-((y[0] - c[0]) ** 2 + (y[1] - c[1]) ** 2) / (2 * sg ** 2))
               for c, sg, M in BUMPS)


def E(y):
    out = np.zeros(2)
    for c, sg, M in BUMPS:
        d = np.array([c[0] - y[0], c[1] - y[1]])
        r2 = d @ d
        out += M * d * (-np.expm1(-r2 / (2 * sg ** 2))) / r2 if r2 > 1e-300 else 0.0
    return out


def polar(fun, x0, rmax=np.inf):
    def g(th, r):
        y = (x0[0] + r * np.cos(th), x0[1] + r * np.sin(th))
        return fun(y, r, th) * r
    return integrate.dblquad(g, 0, rmax, 0, 2 * np.pi, epsabs=1e-10, epsrel=1e-10)[0]


x0, h = (0.1, 0.35), 0.6
direct_T = [polar(lambda y, r, th, i=i: (r * (np.cos(th), np.sin(th))[i]) / (r * r + h * h) * f(y), x0) for i in (0, 1)]
direct_N = polar(lambda y, r, th: -h / (r * r + h * h) * f(y), x0)
via_T = [polar(lambda y, r, th, i=i: h * h / np.pi / (r * r + h * h) ** 2 * E(y)[i], x0) for i in (0, 1)]
via_N = polar(lambda y, r, th: h / np.pi * r / (r * r + h * h) ** 2 * (np.cos(th) * E(y)[0] + np.sin(th) * E(y)[1]), x0)
print("T direct", direct_T, " via E", via_T)
print("N direct", direct_N, " via E", via_N)


def J(alpha, beta):
    """(1/pi) int (|z|^2+1)^{-2} |a + beta z| dz with |a| = alpha: norm of the functional (a, beta) -> a.T + beta N."""
    g = lambda th, r: (r * r + 1) ** -2 * np.hypot(alpha + beta * r * np.cos(th), beta * r * np.sin(th)) * r
    return integrate.dblquad(g, 0, np.inf, 0, 2 * np.pi, epsabs=1e-11, epsrel=1e-11)[0] / np.pi


for t in np.linspace(0, np.pi / 2, 7):
    print("angle %.4f  J = %.6f" % (t, J(np.cos(t), np.sin(t))))
print("pi/2 = %.6f" % (np.pi / 2))
