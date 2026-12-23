"""Numerical checks of the intermediate claims of blind_reconstruction_C.md (evidence only, no proof).

T1  Lemma 2 (planar Meyer-Reisner): random origin-symmetric polygons; midpoints of area-delta chords lie in K_delta.
T2  Lemma 1: number of chords bisected by a given point m != 0 for strictly convex symmetric bodies.
T3  Chord identity (2) on a genuine NON-elliptic solution of K_delta = lambda K.  Symmetric ones do not exist (that is the
    theorem), so a 5-fold symmetric, not origin-symmetric solution is computed by Newton's method; the identity does not use K = -K.
    The start of the proof (Lemma 6) fails for it: <x,e>^2 has 4 critical points on the period.
T4  Mechanism: for random circle homeomorphisms alpha, beta the operator g -> int_alpha^beta g has |mu_3| > |mu_4|.
T5  Lemma 10: extremal ellipses in both cases A and B give forms with at least 4 critical points.
"""
import numpy as np
from scipy.optimize import brentq, fsolve

rng = np.random.default_rng(12345)


# ---------- polygons ----------
def random_symmetric_polygon(n):
    ang = np.sort(rng.uniform(0, np.pi, n))
    r = rng.uniform(0.6, 1.6, n)
    pts = np.c_[r * np.cos(ang), r * np.sin(ang)]
    pts = np.vstack([pts, -pts])
    from scipy.spatial import ConvexHull
    hull = ConvexHull(pts)
    return pts[hull.vertices]


def area(poly):
    x, y = poly[:, 0], poly[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - y * np.roll(x, -1))


def clip(poly, u, t):
    """part of poly in {<x,u> >= t} and the two boundary points on the line"""
    d = poly @ u - t
    out, cut = [], []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        da, db = d[i], d[(i + 1) % n]
        if da >= 0:
            out.append(a)
        if da * db < 0:
            z = a + (b - a) * da / (da - db)
            out.append(z)
            cut.append(z)
    return np.array(out), np.array(cut)


def T1(trials=60, ndir=360):
    worst = -np.inf
    for _ in range(trials):
        K = random_symmetric_polygon(rng.integers(2, 8))
        A = area(K)
        if A < 0.2:
            continue
        delta = rng.uniform(0.02, 0.48) * A
        th = (np.arange(ndir) + 0.37) * 2 * np.pi / ndir
        U = np.c_[np.cos(th), np.sin(th)]
        t = np.empty(ndir)
        M = np.empty((ndir, 2))
        for i in range(ndir):
            h = (K @ U[i]).max()
            f = lambda s: (area(clip(K, U[i], s)[0]) if len(clip(K, U[i], s)[0]) > 2 else 0.0) - delta
            t[i] = brentq(f, 0.0, h * (1 - 1e-13), xtol=1e-14)
            M[i] = clip(K, U[i], t[i])[1].mean(axis=0)
        worst = max(worst, (M @ U.T - t[None, :]).max())
    print("T1  max over midpoints m and directions u of <m,u> - t_delta(u):", worst, "(must be <= 0 up to rounding)")


def T2(trials=200):
    counts = {}
    for _ in range(trials):
        a4, b4, a2 = 0.05 * rng.uniform(-1, 1), 0.05 * rng.uniform(-1, 1), 0.2 * rng.uniform(-1, 1)
        rho = lambda p: 1 + a2 * np.cos(2 * p) + a4 * np.cos(4 * p) + b4 * np.sin(4 * p)
        p = np.linspace(0, 2 * np.pi, 4001)[:-1]
        c = np.c_[rho(p) * np.cos(p), rho(p) * np.sin(p)]
        d1 = np.roll(c, -1, 0) - c
        d2 = np.roll(d1, -1, 0)
        if (d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]).min() <= 0:
            continue
        i = rng.integers(len(p))
        m = rng.uniform(0.02, 0.97) * c[i]
        # p and p-2m both on the boundary: zeros of the gauge of p-2m minus 1
        q = c - 2 * m
        g = np.hypot(q[:, 0], q[:, 1]) / rho(np.arctan2(q[:, 1], q[:, 0])) - 1
        k = int(np.sum(g * np.roll(g, -1) < 0))
        counts[k] = counts.get(k, 0) + 1
    print("T2  number of p with p, 2m-p on the boundary (2 = one bisected chord):", counts)


# ---------- a non-elliptic solution without central symmetry ----------
GL_x, GL_w = np.polynomial.legendre.leggauss(60)


class Body:
    def __init__(self, c, sym):
        self.c, self.k = np.asarray(c, float), sym * np.arange(len(c))

    def h(self, t, d=0):
        t = np.asarray(t, float)[..., None]
        return np.sum(self.c * self.k ** d * np.cos(self.k * t + d * np.pi / 2), axis=-1) if d else np.sum(
            self.c * np.cos(self.k * t), axis=-1)

    def x(self, t):
        h, h1 = self.h(t), self.h(t, 1)
        return np.stack([h * np.cos(t) - h1 * np.sin(t), h * np.sin(t) + h1 * np.cos(t)], -1)

    def sector(self, a, b):
        s = 0.5 * (b - a) * GL_x + 0.5 * (a + b)
        return 0.5 * (b - a) * np.sum(GL_w * 0.5 * self.h(s) * (self.h(s) + self.h(s, 2)))

    def chord(self, th, lam):
        u = np.array([np.cos(th), np.sin(th)])
        lev = lam * self.h(th)
        F = lambda t: self.x(t) @ u - lev
        a = brentq(F, th - np.pi, th, xtol=1e-15)
        b = brentq(F, th, th + np.pi, xtol=1e-15)
        return a, b

    def cap(self, th, lam):
        a, b = self.chord(th, lam)
        p, q = self.x(a), self.x(b)
        return self.sector(a, b) - 0.5 * (p[0] * q[1] - p[1] * q[0])


def T3(sym=5, eps=0.004, J=5):
    n = 4 * J
    th = np.arange(n) * 2 * np.pi / sym / n
    phi0 = brentq(lambda f: np.sin(sym * f) - sym * np.sin(f) * np.cos(f), np.arccos(0.4), np.arccos(0.05))
    lam0 = np.cos(phi0)

    def unpack(z):
        return z[0], Body(np.r_[1.0, eps, z[1:]], sym)

    def res(z):
        lam, B = unpack(z)
        v = np.array([B.cap(t, lam) for t in th])
        return np.array([2 * np.mean(v * np.cos(j * sym * th)) for j in range(1, J + 1)])

    z = fsolve(res, np.r_[lam0, np.zeros(J - 1)], xtol=1e-13)
    lam, B = unpack(z)
    tt = np.linspace(0, 2 * np.pi, 97)[:-1]
    caps = np.array([B.cap(t, lam) for t in tt])
    curv = (B.h(np.linspace(0, 7, 2000)) + B.h(np.linspace(0, 7, 2000), 2)).min()
    print("T3  lambda0 = %.6f, lambda = %.8f, coefficients" % (lam0, lam), B.c)
    print("    min radius of curvature %.4f (convex), oscillation of the cap area %.2e" % (curv, np.ptp(caps)))
    worst_mid = worst_id = 0
    size = 0
    for t in tt:
        a, b = B.chord(t, lam)
        p, q, x = B.x(a), B.x(b), B.x(t)
        worst_mid = max(worst_mid, np.abs((p + q) / 2 - lam * x).max())
        s = np.linalg.norm(q - p) / 2 * B.h(t)  # q-p = 2 s x', |x'| = 1/h
        xp = np.array([-np.sin(t), np.cos(t)]) / B.h(t)
        for Q in (np.array([[1, 0], [0, 0]]), np.array([[0, .5], [.5, 0]]), np.array([[0, 0], [0, 1]]), np.eye(2)):
            lhs, rhs = q @ Q @ q - p @ Q @ p, 2 * lam * s * 2 * (x @ Q @ xp)
            worst_id = max(worst_id, abs(lhs - rhs))
            if Q[0, 0] == Q[1, 1] == 1:
                size = max(size, abs(rhs))
    print("    max |midpoint - lambda x| = %.2e;  max error in the chord identity = %.2e;  max |2 lam s f'| for Q = |x|^2: %.2e (body is not a disc)"
          % (worst_mid, worst_id, size))
    s = np.linspace(0, 2 * np.pi, 20001)[:-1]
    X = B.x(s)

    def crit(f):
        d = np.roll(f, -1) - f
        return int(np.sum(d * np.roll(d, -1) < 0))
    print("    critical points of <x,e>^2 on the full period:", crit(X[:, 0] ** 2), " of |x|^2:", crit((X ** 2).sum(1)))


# ---------- mechanism ----------
def T4(trials=40, N=300):
    worst = 0
    ex = None
    for _ in range(trials):
        t = (np.arange(N) + 0.5) / N

        def homeo():
            w = np.zeros(N)
            for j in range(1, 5):
                w += rng.normal() * np.cos(2 * np.pi * j * t) + rng.normal() * np.sin(2 * np.pi * j * t)
            w = np.exp(0.5 * w)
            c = np.cumsum(w)
            return c / c[-1]
        a = homeo() + rng.uniform(0, 1)
        b0 = homeo()
        # length beta - alpha must stay in (0,1)
        L = b0 - (a - a[0]) - (b0[0] - 0)
        lo, hi = -L.min(), 1 - L.max()
        if hi - lo < 0.05:
            continue
        b = a + L + rng.uniform(lo + 0.02, hi - 0.02)
        G = np.arange(N + 1) / N
        A = np.zeros((N, N))
        for i in range(N):
            for sh in range(-1, 4):
                ov = np.minimum(b[i] + 1, G[1:] + sh) - np.maximum(a[i] + 1, G[:-1] + sh)
                A[i] += np.clip(ov, 0, None)
        A /= np.exp(rng.normal(size=1) * np.cos(2 * np.pi * t))[:, None]
        mu = np.sort(np.abs(np.linalg.eigvals(A)))[::-1]
        if mu[3] / mu[2] > worst:
            worst, ex = mu[3] / mu[2], mu[:6]
    print("T4  max |mu_4|/|mu_3| over random (alpha,beta,w):", worst, " moduli there:", np.round(ex, 5))


def T5():
    N = 200001

    def crit(f):
        d = np.diff(np.r_[f, f[0]])
        d = d[np.abs(d) > 1e-13]
        return int(np.sum(d * np.roll(d, -1) < 0))
    p = np.linspace(0, np.pi, N)[:-1]
    # Case A: square, regular hexagon, l_4 ball (largest ellipse is the disc)
    for name, rho in (("square", 1 / np.maximum(np.abs(np.cos(p)), np.abs(np.sin(p)))),
                      ("hexagon", 1 / np.max([np.abs(np.cos(p - j * np.pi / 3)) for j in range(3)], axis=0)),
                      ("l_4 ball", (np.abs(np.cos(p)) ** 4 + np.abs(np.sin(p)) ** 4) ** (-0.25))):
        print("T5  A %-8s critical points of |x|^2 mod +-:" % name, crit(rho ** 2))
    # Case B: disc arc |phi - pi/2| <= L/2 (L >= pi/2), closed by the two tangent lines at its ends
    for L in (np.pi / 2, 2.0, 2.8):
        psi = np.clip(p, np.pi / 2 - L / 2, np.pi / 2 + L / 2)
        e1, e2 = np.pi / 2 - L / 2, np.pi / 2 + L / 2 - np.pi
        inside = np.abs(p - np.pi / 2) <= L / 2
        gauge = np.maximum(np.abs(np.cos(p - e1)), np.abs(np.cos(p - e2)))
        rho = np.where(inside, 1.0, 1 / gauge)
        eps = 0.02
        f0, f1 = rho ** 2, rho ** 2 * (1 + eps * np.cos(2 * (p - np.pi / 2)))
        print("T5  B arc length %.3f: |x|^2 has %d, perturbed form has %d critical points mod +-" % (L, crit(f0), crit(f1)))


if __name__ == "__main__":
    T1()
    T2()
    T3()
    T4()
    T5()
