# Curated by Paata Ivanisvili
"""Checks for constructor_A2.md.

(1) ball arithmetic (python-flint): c_4 < 0.6897, c_5 < 0.7482 and the end point inequalities of Section 3 (used in the proof);
(2) random tests (evidence only) of the pointwise inequalities (4.1), (4.2), (4.5) and of the numbers in (4.6)-(4.8).
"""
import math
import numpy as np
from flint import arb, ctx

ctx.prec = 100


def C(m, a):
    x, y = a.sin(), a.cos()
    return x * y ** (m + 1) * (x * x).hypgeom_2f1(arb(1), arb(m + 2) / 2, arb(3) / 2)


def numbers():
    for d, cb in ((4, "0.6897"), (5, "0.7482")):
        cb = arb(cb)
        h = (d + 1) * cb / d; a0 = h.acos()
        assert (d - 1) * d * (C(d - 1, a0) - h * C(d - 2, a0)) - h ** d < 0        # negative means h > (d+1)c_d/d
        cs = cb * (d + 1) / (d - 1); q = (2 * cs - 1) ** 2 - 1
        assert cs - d * q.sqrt() / (d - 1) > 0 and (d - (1 - q).sqrt()) / (d - 1) < cs
        print("d = %d: c_d < %s, c* = %s, q = %s: end point inequalities verified" % (d, cb.str(5), cs.str(6), q.str(6)))
    assert arb("0.5") + arb(2).sqrt() / 2 - arb(6) / 5 > 0                          # d >= 6
    a = arb("0.6").acos()
    assert (arb("0.6") + a) * (2 + 2 * a + 2 * arb("0.4").sqrt()) < arb("7.84")     # d = 2
    print("d >= 6 and d = 2: verified")


def config(rng, eps):
    """unit vectors p_j in R^n with sum lam_j p_j = 0 and first coordinates r_j >= -(1-eps/2), sup of the r_j near 1"""
    while True:
        n = rng.integers(2, 6); k = rng.integers(2, n + 2)
        r = np.where(rng.random(k) < .5, 1, -1) * (1 - rng.random(k) ** 2 * rng.choice([.01, .1, 1]))
        q = rng.normal(size=(k, n - 1)); q *= (np.sqrt(np.maximum(1 - r * r, 0)) / np.linalg.norm(q, axis=1))[:, None]
        P = np.c_[r, q]
        # close the configuration: add the points that make 0 a convex combination
        lam = rng.dirichlet(np.ones(k)); z = -(lam @ P); m = np.linalg.norm(z)
        if m > 1e-3: P = np.vstack([P, z / m]); lam = np.r_[lam, m]; lam /= lam.sum()
        if P[:, 0].min() >= -(1 - eps / 2): return P, lam


def config_small(rng):
    """configurations with m < 0.01: two clusters near +-e_1 and a few closing points of small weight"""
    while True:
        n = rng.integers(2, 6); kp, km = rng.integers(1, 5, size=2); u = 10.0 ** rng.uniform(-6, -3)
        r = np.r_[1 - u * rng.random(kp), -(1 - u * (0.3 + rng.random(km)))]
        q = rng.normal(size=(kp + km, n - 1)); q *= (np.sqrt(1 - r * r) / np.linalg.norm(q, axis=1))[:, None]
        P = np.c_[r, q]; lam = np.r_[rng.dirichlet(np.ones(kp)), rng.dirichlet(np.ones(km))] / 2
        z = -(lam @ P); m = np.linalg.norm(z)
        if m > 1e-12: P = np.vstack([P, z / m]); lam = np.r_[lam, m]; lam /= lam.sum()
        eps = min(1.0, 2 * (1 + P[:, 0].min()))                                     # largest eps with r_j >= -(1-eps/2)
        if eps > 0 and lam @ (1 - P[:, 0] ** 2) < 0.01: return P, lam, eps


def random_tests():
    rng = np.random.default_rng(1); w41 = w42 = w45 = math.inf; n45 = 0
    for it in range(12000):
        small = it % 2 == 0
        if small: P, lam, eps = config_small(rng)
        else: eps = rng.choice([.02, .1, .5]); P, lam = config(rng, eps)
        r = P[:, 0]; m = lam @ (1 - r * r); assert m >= eps / 2 - 1e-9
        y = rng.uniform(10, 11) if small else rng.normal() * 2
        a = P[:, 0] * y + P[:, 1:] @ rng.normal(size=P.shape[1] - 1); x = 1 - 1e-3 * eps * rng.random(); X = x * y
        A = lam @ abs(a); w = max(X, a.max()) + max(-X, (-a).max())
        w41 = min(w41, w - 2 * A)
        if abs(X) > 0: w42 = min(w42, w - 2 * A - max(abs(X) - A, 0) ** 2 / abs(X))
        if small:
            Jp, Jm = r > 0, r <= 0; mp, mm = lam[Jp].sum(), lam[Jm].sum()
            assert (1 - m) / 2 - 1e-12 <= min(mp, mm)
            Sp, Sm = (lam[Jp] @ a[Jp]) / mp, -(lam[Jm] @ a[Jm]) / mm
            dp, dm = lam[Jp] @ abs(a[Jp] - Sp) / mp, lam[Jm] @ abs(-a[Jm] - Sm) / mm
            Re = lam[Jp] @ np.maximum(-a[Jp], 0) + lam[Jm] @ np.maximum(a[Jm], 0)
            n45 += 1; w45 = min(w45, w - 2 * A - (max(X - Sp, 0) / 2 + dp / 4 + dm / 2 - 5 * Re))
    print("random tests, smallest differences (have to be >= 0 up to rounding): (4.1) %.1e, (4.2) %.1e, (4.5) %.1e (%d configurations)" % (w41, w42, w45, n45))
    # conditional mean of w-2A for 10 <= y <= 11 against 0.084 eps, sampled
    worst = math.inf
    for it in range(150):
        P, lam, eps = config_small(rng); y = rng.uniform(10, 11, size=20000); a = np.outer(y, P[:, 0]) + rng.normal(size=(20000, P.shape[1] - 1)) @ P[:, 1:].T
        X = (1 - 1e-3 * eps) * y; w = np.maximum(X, a.max(1)) + (-a).max(1); worst = min(worst, (w - 2 * abs(a) @ lam).mean() / eps)
    print("smallest sampled value of E[w-2A | 10<=y<=11]/eps: %.3f (the text claims >= 0.084)" % worst)
    psi = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi) - z * 0.5 * math.erfc(z / math.sqrt(2))
    print("min over |r| <= 0.7 of 0.495(9.8-10|r|)-5 Psi(10|r|): %.3f (has to be >= 1)" % min(0.495 * (9.8 - 10 * t) - 5 * psi(10 * t) for t in np.linspace(0, .7, 701)))


if __name__ == "__main__":
    numbers()
    random_tests()
