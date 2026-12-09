#!/usr/bin/env python3
"""Numerical check of R3 (d = 3):  P_K(u) - M_K(u) = (1/2) V_f(u) + O(eps^3)  for h_K = 1 + f.

K is the convex body with support function h = 1 + eps*p on S^2 (p smooth on R^3, restricted to S^2).
  * P_K(u): area of the planar body with support function h|C_u, computed as (1/2) int (h^2 - h'^2) dtheta
    (spectrally, via FFT).
  * Section at height t:  h_t(w) = min_{|alpha|<pi/2} [1 + eps p(cos a w + sin a u) - t sin a] / cos a
    (support function of K cap {<x,u> = t} by convex duality; the function is convex in s = tan a,
    hence unimodal in a).  Area by the same formula.
  * M_K(u) = max_t area(t)  (sqrt(area) is concave in t, so area is unimodal).
  * V_f(u) = int_{C_u} (d_u f - m_u)^2 ds, d_u f(w) = eps * grad p(w) . u  (tangential derivative).
Run:  nice -n 10 python3 check_R3_defect.py
"""
import numpy as np

GR = (np.sqrt(5.0) - 1.0) / 2.0


def frame(u):
    u = u / np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - np.dot(a, u) * u
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    return u, e1, e2


def area_from_support(hvals):
    """Area of a planar convex body from its support function on a uniform theta-grid."""
    N = len(hvals)
    c = np.fft.fft(hvals) / N
    k = np.fft.fftfreq(N, d=1.0 / N)
    return np.pi * np.sum((1.0 - k ** 2) * np.abs(c) ** 2)


def golden_min_vec(F, a, b, iters=90):
    for _ in range(iters):
        c = b - GR * (b - a)
        d = a + GR * (b - a)
        fc, fd = F(c), F(d)
        m = fc < fd
        b = np.where(m, d, b)
        a = np.where(m, a, c)
    x = 0.5 * (a + b)
    return x, F(x)


def section_area(p, eps, u, W, t):
    def G(alpha):
        X = np.cos(alpha)[:, None] * W + np.sin(alpha)[:, None] * u
        return (1.0 + eps * p(X) - t * np.sin(alpha)) / np.cos(alpha)

    n = W.shape[0]
    _, val = golden_min_vec(G, np.full(n, -0.7), np.full(n, 0.7))
    return area_from_support(val)


def defect(p, gradp, eps, u, N=128):
    u, e1, e2 = frame(u)
    th = 2 * np.pi * np.arange(N) / N
    W = np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2
    P = area_from_support(1.0 + eps * p(W))
    # maximise the section area over t (scalar golden section on -area)
    a, b = -0.3, 0.3
    for _ in range(70):
        c = b - GR * (b - a)
        d = a + GR * (b - a)
        if -section_area(p, eps, u, W, c) < -section_area(p, eps, u, W, d):
            b = d
        else:
            a = c
    tstar = 0.5 * (a + b)
    M = section_area(p, eps, u, W, tstar)
    du = eps * (gradp(W) @ u)
    m = du.mean()
    V = 2 * np.pi * np.mean((du - m) ** 2)
    return P, M, V, tstar, m


# ---- test functions ------------------------------------------------------------------------
def p1(X):  # H3 + H3 + H2 + H2 + H1 mixture (polynomials restricted to S^2)
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    return (x ** 3 - 3 * x * y ** 2) + 0.7 * x * y * z + 0.5 * (x ** 2 - y ** 2) + 0.3 * x * z + 0.2 * z


def g1(X):
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    gx = 3 * x ** 2 - 3 * y ** 2 + 0.7 * y * z + 1.0 * x + 0.3 * z
    gy = -6 * x * y + 0.7 * x * z - 1.0 * y
    gz = 0.7 * x * y + 0.3 * x + 0.2
    return np.stack([gx, gy, gz], axis=1)


def p2(X):  # smooth, non-polynomial, no parity
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    return np.sin(2 * x + y) + z ** 3 + x * y * np.exp(z)


def g2(X):
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    c = np.cos(2 * x + y)
    return np.stack([2 * c + y * np.exp(z), c + x * np.exp(z), 3 * z ** 2 + x * y * np.exp(z)], axis=1)


def p3(X):  # purely odd cubic: the case relevant for R4-R6
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    return x * y * z + 0.4 * (x ** 3 - 3 * x * y ** 2) + 0.3 * (2 * z ** 3 - 3 * z * (x ** 2 + y ** 2))


def g3(X):
    x, y, z = X[:, 0], X[:, 1], X[:, 2]
    gx = y * z + 0.4 * (3 * x ** 2 - 3 * y ** 2) + 0.3 * (-6 * z * x)
    gy = x * z + 0.4 * (-6 * x * y) + 0.3 * (-6 * z * y)
    gz = x * y + 0.3 * (6 * z ** 2 - 3 * (x ** 2 + y ** 2))
    return np.stack([gx, gy, gz], axis=1)


def main():
    rng = np.random.default_rng(7)
    dirs = [rng.normal(size=3) for _ in range(4)] + [np.array([0, 0, 1.0])]
    for name, p, g in [("p1 (H1+H2+H3 mix)", p1, g1), ("p2 (smooth, non-polynomial)", p2, g2),
                       ("p3 (odd cubic)", p3, g3)]:
        print("=" * 100)
        print("test function", name)
        print("%8s %3s %14s %14s %14s %12s" % ("eps", "u#", "P-M", "V/2", "D=P-M-V/2", "D/eps^3"))
        worst = {}
        for eps in [0.04, 0.02, 0.01, 0.005, 0.0025]:
            for i, u in enumerate(dirs):
                P, M, V, ts, m = defect(p, g, eps, u)
                D = P - M - 0.5 * V
                worst[eps] = max(worst.get(eps, 0), abs(D) / eps ** 3)
                print("%8.4f %3d %14.6e %14.6e %14.6e %12.4f   t*=%.3e m_u=%.3e" %
                      (eps, i, P - M, 0.5 * V, D, D / eps ** 3, ts, m))
        print("max_u |D|/eps^3 by eps:", {k: round(v, 4) for k, v in worst.items()})


if __name__ == "__main__":
    main()
