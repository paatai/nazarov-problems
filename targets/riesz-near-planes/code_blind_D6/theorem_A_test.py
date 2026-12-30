# Curated by Paata Ivanisvili
# Numerical test of Theorem A (blind reading of n045 part D6).
# Coordinates on the ideal triangle: u = sin(th)^2, v = sin(2 th)/(2p), 0<th<pi/2, 0<p<1;
# then du dv / v^2 = 2 dth dp (total area pi).
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import gamma, pi


def c_s(s):
    # int_0^oo (t+1/t)^(-s-1) dt/t = Gamma((s+1)/2)^2 / (2 Gamma(s+1))
    return gamma((s + 1) / 2) ** 2 / (2 * gamma(s + 1))


def c_s_quad(s, n=4000):
    # trapezoidal rule in log t (exponentially accurate)
    h = 0.02
    L = np.arange(-n, n + 1) * h
    return h * np.sum((2 * np.cosh(L)) ** (-s - 1.0))


def K(z, s):
    return z * np.linalg.norm(z) ** (-s - 1)


def lhs(x, y, s):
    return K(x, s) @ K(x - y, s) + K(y, s) @ K(y - x, s) + K(x, s) @ K(y, s)


def rhs(x, y, s, panels=60, n=20):
    xx, yy, xy = x @ x, y @ y, x @ y
    A2 = xx * yy - xy ** 2
    g, w = leggauss(n)

    def graded(a, b):
        # composite Gauss rule graded towards both ends of (a,b)
        m = (a + b) / 2
        e = (b - a) / 2 * 0.6 ** np.arange(panels)
        left = a + np.concatenate([[0.0], e[::-1]])
        nodes, weights = [], []
        for lo, hi in zip(left[:-1], left[1:]):
            nodes.append((lo + hi) / 2 + (hi - lo) / 2 * g)
            weights.append((hi - lo) / 2 * w)
        nodes = np.concatenate(nodes)
        weights = np.concatenate(weights)
        return np.concatenate([nodes, a + b - nodes[::-1]]), np.concatenate([weights, weights[::-1]])

    th, wth = graded(0.0, pi / 2)
    p, wp = graded(0.0, 1.0)
    TH, P = np.meshgrid(th, p, indexing="ij")
    u = np.sin(TH) ** 2
    v = np.sin(2 * TH) / (2 * P)
    N = (u * u * xx - 2 * u * xy + yy) / v + v * xx
    F = 4 * s * (s + 1) * A2 * N ** (-s - 2) - s * (s - 1) * N ** (-s)
    return 2 * wth @ F @ wp / (2 * s * c_s(s))


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for s in (0.3, 1.0, 1.5, 2.0, 3.7, 7.0):
        assert abs(c_s(s) - c_s_quad(s)) < 1e-10 * c_s(s)
    print("   s   d        lhs                    rhs               rel.err")
    worst = 0
    for s in (0.3, 0.9, 1.0, 1.5, 2.0, 2.7, 4.0, 6.5):
        for d in (1, 2, 3, 5):
            x, y = rng.normal(size=d), rng.normal(size=d)
            L, R = lhs(x, y, s), rhs(x, y, s)
            scale = sum(abs(q) for q in (K(x, s) @ K(x - y, s), K(y, s) @ K(y - x, s), K(x, s) @ K(y, s)))
            err = abs(L - R) / scale
            worst = max(worst, err)
            print(f"{s:5.1f} {d:3d} {L:22.12e} {R:22.12e} {err:10.1e}")
    # collinear triples, A = 0, the point 0 inside / outside the segment
    for a in (-2.0, -0.5, 0.3, 0.9, 1.7, 5.0):
        for s in (0.6, 1.0, 2.5):
            x = np.array([1.0, 2.0, -0.5])
            L, R = lhs(x, a * x, s), rhs(x, a * x, s)
            scale = abs(L) + 1e-3
            worst = max(worst, abs(L - R) / scale)
            print(f"collinear a={a:5.2f} s={s:4.1f} {L:22.12e} {R:22.12e} {abs(L-R)/scale:10.1e}")
    print("worst relative error", worst)
