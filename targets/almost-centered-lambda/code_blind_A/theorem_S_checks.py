# Curated by Paata Ivanisvili
"""Sanity checks for blind reconstruction A2 (n = 3, p0 = 3).  Not part of the proofs.

Test 1  two-point inequality R(y,z) = sigma(y)(w(z)-1)/|y-z|^2 <= 1, w = h^(-2), for random ellipsoids (closed forms, Carlson R_F).
Test 2  the same and the pointwise bound |d_nu sigma| |d_nu h| <= 2 for two disjoint balls at the same potential (image charges).
Test 3  Corollary S1 for ellipsoids: int dS/|d_nu h| = |E|^2 n (sum A_i^-2)/cap, i.e. S1 <=> C <= A1 A2 A3 (sum A_i^-2)/3, C = 1/R_F.
Test 4  Theorem S for f = sum m_i/|x-y_i| (random charges): t^3 |{f>t}| is non-increasing (volumes by quasi Monte Carlo).
"""
import numpy as np
from scipy.special import elliprf
from scipy.stats import qmc
rng = np.random.default_rng(11)


def ellipsoid(A, y, z):
    sig = 3 / np.sum(A ** -2.) * (1 - np.sum(y ** 2 / A ** 2, axis=1))
    lo, hi = np.zeros(len(z)), np.sum(z ** 2, axis=1) + 1e-300        # root of sum z_i^2/(A_i^2+lam) = 1
    for _ in range(200):
        mid = (lo + hi) / 2
        g = np.sum(z ** 2 / (A ** 2 + mid[:, None]), axis=1) > 1
        lo, hi = np.where(g, mid, lo), np.where(g, hi, mid)
    lam = (lo + hi) / 2
    h = elliprf(*(A[i] ** 2 + lam for i in range(3))) / elliprf(*(A ** 2))
    return sig, h ** -2.


def test1():
    top = 0
    for k in range(60):
        A = np.exp(rng.uniform(-1.6, 1.6, 3)) if k else np.ones(3)
        N = 20000
        u = rng.normal(size=(N, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
        y = A * u * rng.random(N)[:, None] ** rng.choice([.05, .3, 1.], N)[:, None]
        v = rng.normal(size=(N, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        z = A * v * (1 + rng.exponential(1, N) * rng.choice([.01, .1, 1, 10], N))[:, None]
        near = rng.random(N) < .6                                       # z close to the ray from y through the boundary
        z = np.where(near[:, None], A * u * (1 + rng.exponential(.3, N) * rng.choice([.03, .3, 1], N))[:, None], z)
        s, w = ellipsoid(A, y, z)
        R = s * (w - 1) / np.sum((y - z) ** 2, axis=1)
        if k == 0:
            print('Test 1: unit ball: max R = %.6f (exact supremum 1)' % R.max())
        else:
            top = max(top, R.max())
    print('Test 1: 59 random ellipsoids, 1.2e6 pairs: max R = %.6f' % top, flush=True)
    assert top <= 1 + 1e-9


def two_balls(r1, r2, D, nimg=700):
    """charges (position on the axis, charge) with potential 1 on both spheres, centres 0 and D"""
    q, p = [r1, r2], [0.0, D]
    a, b = [(r1, 0.0)], [(r2, D)]
    for _ in range(nimg):
        na = [(-c * r1 / x, r1 ** 2 / x) for c, x in b]                 # images in ball 1 of charges in ball 2
        nb = [(-c * r2 / (D - x), D - r2 ** 2 / (D - x)) for c, x in a]
        a, b = na, nb
        for c, x in a + b:
            q.append(c); p.append(x)
    return np.array(q), np.array(p)


def test2():
    for r1, r2, g in ((1, 1, .5), (1, 1, .05), (1, .3, .1), (1, .1, .02), (1, 1, 3.)):
        D = r1 + r2 + g
        q, p = two_balls(r1, r2, D)
        P = np.stack([p, 0 * p, 0 * p], 1)
        h = lambda x: np.sum(q / np.linalg.norm(x[:, None] - P, axis=2), axis=1)
        gr = lambda x: -np.sum((q / np.linalg.norm(x[:, None] - P, axis=2) ** 3)[:, :, None] * (x[:, None] - P), axis=1)
        N = 4000
        u = rng.normal(size=(N, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
        w1 = rng.random(N) < .5
        c, r = np.where(w1, 0, D), np.where(w1, r1, r2)
        C = np.stack([c, 0 * c, 0 * c], 1)
        bd = C + r[:, None] * u
        assert np.abs(h(bd) - 1).max() < 1e-6
        prod = 2 * r * np.linalg.norm(gr(bd), axis=1)
        y = C + (r * rng.random(N) ** rng.choice([.05, .4], N))[:, None] * u
        z = bd + (rng.exponential(.3, N) * rng.choice([.03, .3, 3], N))[:, None] * (u + .5 * rng.normal(size=(N, 3)))
        out = (np.linalg.norm(z, axis=1) > r1) & (np.linalg.norm(z - [D, 0, 0], axis=1) > r2)
        s = r ** 2 - np.sum((y - C) ** 2, axis=1)
        R = (s * (h(z) ** -2. - 1) / np.sum((y - z) ** 2, axis=1))[out]
        S1 = np.sum([4 * np.pi * rr ** 2 * np.mean(1 / np.linalg.norm(gr(bd[m]), axis=1)) for rr, m in ((r1, w1), (r2, ~w1))]) / (3 * 4 * np.pi / 3 * (r1 ** 3 + r2 ** 3))
        print('Test 2: radii %g, %g, gap %g: max R = %.6f, max |d sigma||d h|/2 = %.6f, S1 quotient (>= 1): %.4f' % (r1, r2, g, R.max(), prod.max() / 2, S1), flush=True)
        assert R.max() <= 1 + 1e-6 and prod.max() <= 2 + 1e-5 and S1 >= 1 - 1e-6


def test3():
    A = np.exp(rng.uniform(-3, 3, (200000, 3)))
    C = 1 / elliprf(*(A[:, i] ** 2 for i in range(3)))
    q = A.prod(1) * np.sum(A ** -2., axis=1) / 3 / C
    print('Test 3: S1 quotient for 200000 ellipsoids: minimum %.9f (>= 1)' % q.min())
    assert q.min() >= 1 - 1e-12


def test4():
    U = qmc.Sobol(3, seed=5).random_base2(22)
    worst = -1
    for k in range(12):
        m = rng.integers(2, 9)
        Y = rng.normal(size=(m, 3)) * rng.choice([.3, 1.])
        M = np.exp(rng.normal(size=m)); M /= M.sum()
        L = 6.0
        x = (2 * U - 1) * L
        f = np.zeros(len(x))
        for c, yy in zip(M, Y):
            f += c / np.linalg.norm(x - yy, axis=1)
        tmin = f[np.abs(x).max(axis=1) > L * .98].max() * 1.02           # the level sets for t > tmin stay inside the box
        ts = tmin * 1.15 ** np.arange(0, 14)
        V = np.array([(f > t).mean() for t in ts]) * (2 * L) ** 3
        Dv = ts ** 3 * V
        err = Dv * np.sqrt(1 / np.maximum(V / (2 * L) ** 3 * len(x), 1))
        inc = np.max((Dv[1:] - Dv[:-1]) / (err[1:] + err[:-1]))
        worst = max(worst, inc)
    print('Test 4: 12 random charge distributions, 14 levels each: largest increase of t^3|{f>t}| in units of the (Monte Carlo) error: %.2f' % worst)
    print('        limit for t->0 is (4 pi/3) M^3 = %.4f; last example: first and last value %.4f, %.4f' % (4 * np.pi / 3, Dv[0], Dv[-1]))


if __name__ == '__main__':
    test1(); test2(); test3(); test4()
