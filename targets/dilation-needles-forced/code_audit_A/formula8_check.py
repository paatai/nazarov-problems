# Curated by Paata Ivanisvili
"""Formula (8) of Lemma 5 for test sets that are not unions of level sets or of needles, n = 2.

Left side: mu(E), E in K \\ C, by the midpoint rule in Cartesian coordinates.
Right side: int over the needles (measure sigma) and over lambda (density g), with the formulas of the file.
"""
import numpy as np

tests = [lambda x, y: np.sin(5 * x + 3 * y) > 0, lambda x, y: (x > 0.15) & (np.cos(4 * y - x) > 0.2)]


def cart(dens, inG, box, N=3000):
    x0, x1, y0, y1 = box
    hx, hy = (x1 - x0) / N, (y1 - y0) / N
    y = y0 + (np.arange(N) + 0.5) * hy
    tot = np.zeros(len(tests) + 1)
    for i in range(0, N, 250):
        x = x0 + (np.arange(i, min(N, i + 250)) + 0.5) * hx
        X, Y = np.meshgrid(x, y, indexing="ij")
        w = np.where(inG(X, Y), dens(X, Y), 0.0)
        tot += [w.sum()] + [(w * T(X, Y)).sum() for T in tests]
    return tot * hx * hy


def need(x0f, z0f, sig, g, lo, hi, N=2500):
    q = lo + (np.arange(N) + 0.5) * (hi - lo) / N
    l = (np.arange(N) + 0.5) / N
    a, b = x0f(q), z0f(q)
    tot = np.zeros(len(tests) + 1)
    W = sig(q)[:, None] * g(l)[None, :] * (hi - lo) / N / N
    X = a[0][:, None] + l * (b[0] - a[0])[:, None]
    Y = a[1][:, None] + l * (b[1] - a[1])[:, None]
    tot += [W.sum()] + [(W * T(X, Y)).sum() for T in tests]
    return tot


s, a, S = 0.5, 1.0, 2.0
al = lambda v: 2 - v * v
c0 = 1 / 1.4936482656248540
c1 = 1 / (4 - 2 / 3)


def gauge_b(x, y):
    u = x + 1
    return np.where(u > 0, ((u * u + y * y) / (2 * np.where(u > 0, u, 1.0))), 9.0)


fam = {
    "(E+) p centre, kappa=1/2": (
        cart(lambda x, y: 1 / np.pi + 0 * x, lambda x, y: (np.hypot(x, y) > s) & (np.hypot(x, y) <= 1), (-1, 1, -1, 1)),
        need(lambda t: (s * np.cos(t), s * np.sin(t)), lambda t: (np.cos(t), np.sin(t)), lambda t: 0 * t + 1 / (2 * np.pi),
             lambda l: 2 * (1 - s) * (s + l * (1 - s)), -np.pi, np.pi)),
    "(E+) p on the boundary, kappa=1/3": (
        cart(lambda x, y: (x + 1) / np.pi, lambda x, y: (gauge_b(x, y) > s) & (gauge_b(x, y) <= 1), (-1, 1, -1, 1)),
        need(lambda t: (-1 + s * (np.cos(t) + 1), s * np.sin(t)), lambda t: (np.cos(t), np.sin(t)),
             lambda t: (1 + np.cos(t)) ** 2 / (3 * np.pi), lambda l: 3 * (1 - s) * (s + l * (1 - s)) ** 2, -np.pi, np.pi)),
    "(E0) psi=w^2": (
        cart(lambda x, y: c0 * np.exp(y), lambda x, y: (y <= -x * x) & (y > -x * x - a), (-1, 1, -2, 0)),
        need(lambda w: (w, -w * w - a), lambda w: (w, -w * w), lambda w: c0 * np.exp(-w * w),
             lambda l: a * np.exp(-a * (1 - l)), -1, 1)),
    "(E-) alpha=2-v^2, kappa=-1": (
        cart(lambda x, y: c1 * y ** -3.0, lambda x, y: (np.abs(x) <= y) & (y * al(x / y) >= 1) & (y * al(x / y) < S),
             (-2, 2, 0.4, 2.0)),
        need(lambda v: (S / al(v) * v, S / al(v)), lambda v: (v / al(v), 1 / al(v)), lambda v: c1 * al(v),
             lambda l: (S - 1) * (S - l * (S - 1)) ** (-2.0), -1, 1)),
}
for k, (A, B) in fam.items():
    print(f"{k:36s} mu(G): {A[0]:.5f} / {B[0]:.5f};  test sets: " +
          ", ".join(f"{p:.5f} / {q:.5f}" for p, q in zip(A[1:], B[1:])) + f";  max difference {abs(A-B).max():.1e}")
