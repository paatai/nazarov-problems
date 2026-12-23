"""Curated by Paata Ivanisvili.

Numerical tests of the two mechanisms of the proof (evidence only).

A. Lemma 1 on random origin-symmetric polygons (not strictly convex, with parallel sides): the midpoint y of every
   chord that cuts off area delta satisfies |K cap {<x-y,w> >= 0}| >= delta for all directions w.

B. The counting argument of Lemma 3 on a non-elliptic centrally symmetric pair (table G, invariant curve dK of the outer
   billiard about G).  For odd n the curves  G(t) = e^{it} + eps e^{int},  K(t) = G(t) + r G'(t),  r = tan x,
   tan(nx) = n tan(x)  form such a pair (explicit example from the literature on outer billiards).  Identity (2.2)
   reads Q(b)-Q(a) = 2 r d/dt Q(G(t)); so if Q|dK is unimodal on dK/{+-1}, then Q|G must have exactly 2 critical points
   on G/{+-1}.  Also: G is never homothetic to dK.

C. A symmetric body that is not a solution: along a path of forms from <x,e>^2 to a form with 4 critical points the
   number of zeros of D_Q = Q(b)-Q(a) stays 2 as long as Q is unimodal, while a double zero of the derivative appears.
"""
import numpy as np
from scipy.optimize import brentq


def clip_area(poly, w, c):
    """area of poly cap {<x,w> >= c}"""
    out = []
    m = len(poly)
    s = poly @ w - c
    for i in range(m):
        j = (i + 1) % m
        if s[i] >= 0:
            out.append(poly[i])
        if (s[i] > 0 > s[j]) or (s[i] < 0 < s[j]):
            t = s[i] / (s[i] - s[j])
            out.append(poly[i] + t * (poly[j] - poly[i]))
    if len(out) < 3:
        return 0.0
    q = np.array(out)
    x, y = q[:, 0], q[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def chord_mid(poly, w, c):
    s = poly @ w - c
    pts = []
    m = len(poly)
    for i in range(m):
        j = (i + 1) % m
        if s[i] * s[j] < 0:
            t = s[i] / (s[i] - s[j])
            pts.append(poly[i] + t * (poly[j] - poly[i]))
        elif s[i] == 0:
            pts.append(poly[i])
    return 0.5 * (pts[0] + pts[1])


def part_a(rng):
    worst = np.inf
    for trial in range(30):
        k = int(rng.integers(2, 6))
        v = rng.normal(size=(k, 2)) * np.array([1.0, rng.uniform(0.2, 1)])
        pts = np.vstack([v, -v])
        from scipy.spatial import ConvexHull
        poly = pts[ConvexHull(pts).vertices]
        area = clip_area(poly, np.array([1.0, 0.0]), -1e9)
        for frac in (0.02, 0.2, 0.4, 0.49):
            delta = frac * area
            for th in rng.uniform(0, 2 * np.pi, 6):
                w = np.array([np.cos(th), np.sin(th)])
                hmax = np.max(poly @ w)
                c = brentq(lambda c: clip_area(poly, w, c) - delta, 0, hmax)
                y = chord_mid(poly, w, c)
                for ph in np.linspace(0, 2 * np.pi, 181):
                    u = np.array([np.cos(ph), np.sin(ph)])
                    worst = min(worst, (clip_area(poly, u, y @ u) - delta) / area)
    print("A. min over tests of (|K cap H_y,w| - delta)/|K| = %.2e  (Lemma 1 predicts >= 0)" % worst)


def crit_count(vals):
    """number of cyclic sign changes of the differences of a periodic sequence"""
    d = np.sign(np.roll(vals, -1) - vals)
    d = d[d != 0]
    return int(np.sum(d != np.roll(d, -1)))


def part_b(rng):
    t = np.pi * np.arange(4000) / 4000
    for n in (5, 7, 9):
        f = lambda x: np.sin(n * x) * np.cos(x) - n * np.sin(x) * np.cos(n * x)
        grid = np.linspace(1e-3, np.pi / 2 - 1e-3, 4001)
        roots = [brentq(f, grid[i], grid[i + 1]) for i in range(4000) if f(grid[i]) * f(grid[i + 1]) < 0]
        for x in roots:
            r = np.tan(x)
            eps_k = abs(np.cos(n * x) / np.cos(x))
            eps = 0.9 * min(1.0, eps_k) / n ** 2
            G = lambda s: np.exp(1j * s) + eps * np.exp(1j * n * s)
            dG = lambda s: 1j * np.exp(1j * s) + 1j * n * eps * np.exp(1j * n * s)
            K = lambda s: G(s) + r * dG(s)
            bis = np.max(np.abs(K(t) - (G(t + 2 * x) - r * dG(t + 2 * x))))
            g, k = G(t), K(t)
            two, more, bad = 0, 0, 0
            for _ in range(4000):
                q = rng.normal(size=3)
                if rng.random() < 0.5:
                    q = np.array([1.0, 1.0, 0.0]) + 0.05 * q
                Q = lambda z: q[0] * z.real ** 2 + q[1] * z.imag ** 2 + q[2] * z.real * z.imag
                ck, cg = crit_count(Q(k)), crit_count(Q(g))
                if ck == 2:
                    two += 1
                    if cg != 2:
                        bad += 1
                else:
                    more += 1
            ratio = np.abs(k) / np.abs(np.interp(np.angle(k) % np.pi, np.sort(np.angle(g) % np.pi),
                                               np.abs(g)[np.argsort(np.angle(g) % np.pi)], period=np.pi))
            print("B. n=%d x=%.6f: invariance error %.1e; forms with 2 critical points on dK: %d (violations of the count on G: %d),"
                  " with more: %d; radial ratio K/G in [%.5f, %.5f] (not homothetic)"
                  % (n, x, bis, two, bad, more, ratio.min(), ratio.max()))


def part_c():
    """K = {h = 1 + c cos 4 theta}, not a solution; lambda = 1/2."""
    c, lam = 0.05, 0.5
    M = 6000
    th = np.pi * (np.arange(M) + 0.37) / M  # shifted grid: no sample is an exact zero
    h = lambda s: 1 + c * np.cos(4 * s)
    hp = lambda s: -4 * c * np.sin(4 * s)
    X = lambda s: (h(s) + 1j * hp(s)) * np.exp(1j * s)

    def end(sign):
        lo, hi = np.zeros(M), np.full(M, np.pi)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            val = (X(th + sign * mid) * np.exp(-1j * th)).real
            big = val > lam * h(th)
            lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
        return X(th + sign * 0.5 * (lo + hi))

    a, b, x = end(-1), end(+1), X(th)
    eperp = 1j * np.exp(1j * th)
    rows = []
    for s in np.linspace(0, 1, 21):
        A, B = 1.0, 1.0 - s
        Q = lambda z: A * z.real ** 2 + B * z.imag ** 2
        G = A * x.real * eperp.real + B * x.imag * eperp.imag
        D = Q(b) - Q(a)
        zg = int(np.sum(np.sign(G) != np.sign(np.roll(G, -1))))
        zd = int(np.sum(np.sign(D) != np.sign(np.roll(D, -1))))
        rows.append((1 - s, zg, zd))
    print("C. forms x1^2 + s x2^2 on a non-solution: (s, sign changes of G_Q, sign changes of D_Q)")
    print("   " + " ".join("(%.2f,%d,%d)" % r for r in rows))


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    part_a(rng)
    part_b(rng)
    part_c()
