"""Numerical checks of the ingredients of R2-R3 (evidence only).

(a) Lemma lem:section, A_K(theta) = c_n int_0^1 g(sx)(1-x^2)^{(n-4)/2} dx, s = sin(alpha), checked against an independent slicing
    formula: for a body of revolution {|x'| <= r(x_n)}, the hyperplane theta^perp, theta = e_1 sin(alpha) + e_n cos(alpha), has
    the orthonormal basis w = e_1 cos(alpha) - e_n sin(alpha), e_2..e_{n-1}; the point a w + y (y in span(e_2..e_{n-1})) lies in K iff
    a^2 cos^2(alpha) + |y|^2 <= r(a sin(alpha))^2, so A_K = int kappa_{n-2} (r(a sin alpha)^2 - a^2 cos^2 alpha)_+^{(n-2)/2} da.
    Bodies: l_p meridians |x|^p + |y|^p <= 1 (p = 1.5, 3, 4) and ellipsoids E_{R,Z}; n = 4, 6, 8, 10.
(b) (BP5) for E_{R,Z} through the formula: H(s) A_n[g](s) = c_n N_n Z R^{n-1}.
(c) The sign-change chain of R3: for random phi on [0,1] with int_0^1 phi(z)(1-z^2)^{k-1} dz = 0, eta(s) := N_n^{-1} int_0^1 phi(sx)
    (1-x^2)^{k-1} dx satisfies S^-(eta) <= S^-(phi) - 1 (if eta is not identically 0).  k = 1..6.
(d) R2 for smooth meridians symmetric in both axes against the exact unit disc: S^-_Q(h-1) = S^-_Q(rho-1).
"""
import math
import random

import mpmath as mp
import numpy as np

mp.mp.dps = 20


def sphere_area(m):  # |S^{m-1}|, the (m-1)-dim sphere in R^m
    return 2 * mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2)


def kappa(m):  # volume of the unit ball in R^m
    return mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2 + 1)


def cn(n):
    return 2 * sphere_area(n - 2) / (n - 1)


def A_formula(gfun, s, n):
    return cn(n) * mp.quad(lambda x: gfun(s * x) * (1 - x * x) ** (mp.mpf(n - 4) / 2), [0, 1])


def A_slicing(rfun, alpha, n, amax):
    ca, sa = mp.cos(alpha), mp.sin(alpha)

    def integrand(a):
        v = rfun(a * sa) ** 2 - (a * ca) ** 2
        return kappa(n - 2) * v ** (mp.mpf(n - 2) / 2) if v > 0 else mp.mpf(0)

    # the integrand vanishes outside [-a*, a*]; find a* by bisection on r(a sin)^2 - a^2 cos^2
    lo, hi = mp.mpf(0), mp.mpf(amax)
    for _ in range(200):
        mid = (lo + hi) / 2
        if rfun(mid * sa) ** 2 - (mid * ca) ** 2 > 0:
            lo = mid
        else:
            hi = mid
    return 2 * mp.quad(integrand, [0, lo])


def check_a():
    print("(a) lem:section vs slicing: max relative error")
    worst = mp.mpf(0)
    for n in (4, 6, 8, 10):
        for p in (mp.mpf(1.5), mp.mpf(3), mp.mpf(4)):
            r = lambda y, p=p: (1 - abs(y) ** p) ** (1 / p) if abs(y) < 1 else mp.mpf(0)
            g = lambda z, p=p, n=n: (abs(z) ** p + (1 - z * z) ** (p / 2)) ** (-(n - 1) / p)
            for alpha in (mp.mpf("0.1"), mp.mpf("0.7"), mp.mpf("1.2"), mp.pi / 2 - mp.mpf("0.05")):
                A1 = A_formula(g, mp.sin(alpha), n)
                A2 = A_slicing(r, alpha, n, 1.5)
                worst = max(worst, abs(A1 / A2 - 1))
        for (R, Z) in ((mp.mpf(1), mp.mpf(2)), (mp.mpf(2), mp.mpf("0.5"))):
            r = lambda y, R=R, Z=Z: R * mp.sqrt(1 - (y / Z) ** 2) if abs(y) < Z else mp.mpf(0)
            g = lambda z, R=R, Z=Z, n=n: ((1 - z * z) / R ** 2 + z * z / Z ** 2) ** (-mp.mpf(n - 1) / 2)
            for alpha in (mp.mpf("0.3"), mp.mpf("1.0"), mp.mpf("1.5")):
                A1 = A_formula(g, mp.sin(alpha), n)
                A2 = A_slicing(r, alpha, n, 3 * max(R, Z))
                worst = max(worst, abs(A1 / A2 - 1))
    print("   ", mp.nstr(worst, 5))


def check_b():
    print("(b) (BP5) residual for E_{R,Z}: max |H A / (c_n N_n Z R^{n-1}) - 1|")
    worst = mp.mpf(0)
    for n in (4, 6, 8, 10, 12):
        Nn = mp.quad(lambda x: (1 - x * x) ** (mp.mpf(n - 4) / 2), [0, 1])
        for (R, Z) in ((mp.mpf(1), mp.mpf(2)), (mp.mpf(2), mp.mpf("0.5")), (mp.mpf("1.3"), mp.mpf("0.7"))):
            g = lambda z, R=R, Z=Z, n=n: ((1 - z * z) / R ** 2 + z * z / Z ** 2) ** (-mp.mpf(n - 1) / 2)
            for s in (mp.mpf(0), mp.mpf("0.2"), mp.mpf("0.6"), mp.mpf("0.95"), mp.mpf(1)):
                H = mp.sqrt(Z ** 2 + (R ** 2 - Z ** 2) * s ** 2)
                val = H * A_formula(g, s, n) / (cn(n) * Nn * Z * R ** (n - 1))
                worst = max(worst, abs(val - 1))
    print("   ", mp.nstr(worst, 5))


def count_changes(vals, tol):
    s = np.sign(np.where(np.abs(vals) <= tol, 0.0, vals))
    s = s[s != 0]
    return int(np.sum(s[1:] != s[:-1])) if len(s) > 1 else 0


def check_c(ntests=3000, seed=7):
    print("(c) chain: S^-(eta) <= S^-(phi) - 1 under int phi (1-z^2)^{k-1} = 0")
    rng = np.random.default_rng(seed)
    xg, wg = np.polynomial.legendre.leggauss(160)
    xg, wg = (xg + 1) / 2, wg / 2  # Gauss-Legendre on [0,1]
    S = np.linspace(0, 1, 4001)[1:-1]
    hist = {}
    viol = 0
    for t in range(ntests):
        k = 1 + t % 6
        J = rng.integers(2, 12)
        a = rng.normal(size=J) / np.arange(1, J + 1) ** rng.uniform(0, 1.5)
        w = (1 - xg ** 2) ** (k - 1)
        Nn = np.sum(wg * w)

        def phi0(z):
            return sum(a[j] * np.sin((j + 1) * np.pi * z) for j in range(J))

        # project out the constraint with the mode sin(pi z)
        c0 = np.sum(wg * w * phi0(xg)) / np.sum(wg * w * np.sin(np.pi * xg))

        def phi(z):
            return phi0(z) - c0 * np.sin(np.pi * z)

        eta = np.array([np.sum(wg * w * phi(s * xg)) for s in S]) / Nn
        sp = count_changes(phi(S), 1e-12)
        se = count_changes(eta, 1e-13)
        hist[(k, sp - se)] = hist.get((k, sp - se), 0) + 1
        if np.max(np.abs(eta)) > 1e-10 and se > sp - 1:
            viol += 1
    print("    violations:", viol)
    print("    histogram {(k, S^-(phi) - S^-(eta)): count}:")
    for key in sorted(hist):
        print("      ", key, hist[key])


def check_d(ntests=400, seed=11):
    print("(d) R2 vs the exact unit disc, smooth meridians symmetric in both axes")
    from r1_smooth_accurate import Smooth
    rng = random.Random(seed)
    phis = np.linspace(1e-6, np.pi / 2 - 1e-6, 20001)
    ok = 0
    tot = 0
    hist = {}
    for _ in range(ntests):
        J = rng.randint(1, 6)
        while True:
            a = [0.0] * (2 * J)
            b = [0.0] * (2 * J)
            for j in range(1, J + 1):
                a[2 * j - 1] = rng.uniform(-0.5, 0.5) / (2 * j) ** 2  # coefficient of cos(2j t)
            S = Smooth(1.0 + rng.uniform(-0.02, 0.02), a, b)
            tt = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
            h, hp, hpp = S.h_all(tt)
            if (h + hpp).min() > 0.05:
                break
        h, _, _ = S.h_all(phis)
        r, _ = S.rho(phis)
        c1, c2 = count_changes(h - 1, 1e-12), count_changes(r - 1, 1e-12)
        tot += 1
        ok += int(c1 == c2)
        hist[(c1, c2)] = hist.get((c1, c2), 0) + 1
    print("    equal counts:", ok, "of", tot, "; histogram:", dict(sorted(hist.items())))


if __name__ == "__main__":
    check_a()
    check_b()
    check_c()
    check_d()
