"""Numerical sanity checks (evidence only) for blind_reconstruction_B2.md.

1. Lemma 1.1: R_p(y,h) <= 2^delta |h|^p ; Q_p(s) >= (p(p-1)/2) 2^-delta s^2 (|s|<=1), Q_p(s) >= |s|^p/4 (|s|>=1).
2. Lemma 3.1: Phi_p(a+Z) = 1 + |a|^p - E|a+Z|^p ; K(a,delta) = (1 - Phi)/(p(p-1)/2) <= 1 + 1.32 delta + 15 delta^2 ;
   Phi >= 0.18 delta - 15.5 delta^2 ; and the actual min over a of Phi/delta.
3. Lemma 4.1: C_L = max(||Lambda_1(Z)||_3, ||Lambda_2(Z)||_3) ; pointwise check |F(a+z)-l_a(z)| <= delta max(Lambda_1,Lambda_2) ;
   actual sup_a ||F(a+Z)-l_a(Z)||_{p'} / delta.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
rng = np.random.default_rng(0)


def lemma11():
    worst_b = 0.0
    worst_c1 = np.inf
    worst_c2 = np.inf
    for p in [1.5, 1.6, 1.75, 1.9, 1.99, 1.9999]:
        d = 2 - p
        y = rng.standard_cauchy(200000) * rng.choice([0.01, 1, 100], 200000)
        h = rng.standard_cauchy(200000) * rng.choice([0.01, 1, 100], 200000)
        # double precision cancels catastrophically when |h| << |y| (relative error ~ 1e-16 y^2/h^2);
        # those points are checked in 80-digit arithmetic in check_R_highprec.py
        keep = np.abs(h) >= 1e-3 * np.abs(y)
        y, h = y[keep], h[keep]
        F = np.sign(y) * np.abs(y) ** (p - 1)
        R = np.abs(y + h) ** p - np.abs(y) ** p - p * F * h
        worst_b = max(worst_b, np.max(R / (2 ** d * np.abs(h) ** p)))
        s = np.linspace(-1, 1, 200001)
        s = s[s != 0]
        Q = np.abs(1 + s) ** p - 1 - p * s
        worst_c1 = min(worst_c1, np.min(Q / (p * (p - 1) / 2 * 2 ** (-d) * s ** 2)))
        s2 = np.concatenate([-np.logspace(0, 6, 100000), np.logspace(0, 6, 100000)])
        Q2 = np.abs(1 + s2) ** p - 1 - p * s2
        worst_c2 = min(worst_c2, np.min(Q2 / (np.abs(s2) ** p / 4)))
    print("Lemma 1.1(b): max R/(2^d|h|^p) =", worst_b, "(should be <= 1)")
    print("Lemma 1.1(c): min Q/((p(p-1)/2)2^-d s^2) on |s|<=1 =", worst_c1, "(>= 1)")
    print("Lemma 1.1(c): min Q/(|s|^p/4) on |s|>=1 =", worst_c2, "(>= 1)")


def phi_affine(a, p):
    a = mp.mpf(a)
    p = mp.mpf(p)
    f = lambda z: abs(a + z) ** p * mp.npdf(z)
    E = mp.quad(f, [-mp.inf, -a - 1, -a, -a + 1, mp.inf])
    return 1 + abs(a) ** p - E


def lemma31():
    print("\nLemma 3.1 (main term):")
    agrid = [0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 2.5, 3, 4, 6, 10, 30, 100, 1e3, 1e4, 1e6]
    for d in [1e-4, 1e-3, 5e-3, 1e-2, 5e-2, 0.1, 0.5]:
        p = 2 - d
        P = p * (p - 1) / 2
        minratio, argmin, maxK_excess = None, None, -1e9
        ok_K = True
        for a in agrid:
            Phi = phi_affine(a, p)
            K = (1 - Phi) / P
            bound = 1 + 1.32 * d + 15 * d * d
            if K > bound:
                ok_K = False
            r = Phi / d
            if minratio is None or r < minratio:
                minratio, argmin = r, a
            maxK_excess = max(maxK_excess, float((K - 1) / d))
        lower = 0.18 - 15.5 * d
        print(f"  delta={d:g}: min_a Phi/delta = {float(minratio):.6f} at a={argmin}; "
              f"max_a (K-1)/delta = {maxK_excess:.6f}; K<=1+1.32d+15d^2: {ok_K}; "
              f"lemma lower bound 0.18-15.5d = {lower:.4f}")


def Lam1(z):
    return 1 + (2 + abs(z)) * mp.log(3 + abs(z))


def Lam2(z):
    return 8 + z * z / 2 + 2 * abs(z) * mp.log(3 + abs(z))


def norm3(f):
    return mp.quad(lambda z: abs(f(z)) ** 3 * mp.npdf(z), [-mp.inf, 0, mp.inf]) ** (mp.mpf(1) / 3)


def F(y, p):
    return mp.sign(y) * abs(y) ** (p - 1)


def ell(a, z, p):
    if abs(a) <= 2:
        return a + z
    return F(a, p) + (p - 1) * abs(a) ** (p - 2) * z


def lemma41():
    print("\nLemma 4.1 (linear term):")
    n1, n2 = norm3(Lam1), norm3(Lam2)
    print(f"  ||Lambda_1(Z)||_3 = {float(n1):.4f}, ||Lambda_2(Z)||_3 = {float(n2):.4f}, C_L = {float(max(n1, n2)):.4f}")
    worst_pt = 0.0
    for d in [1e-3, 1e-2, 0.1, 0.5]:
        p = mp.mpf(2) - d
        for a in [0, 0.5, 1, 1.9, 2, 2.01, 3, 5, 10, 100, 1e4, -3, -50]:
            for z in np.concatenate([np.linspace(-30, 30, 601), [-a - 1e-9, -a + 1e-9, -a]]):
                z = mp.mpf(z)
                lhs = abs(F(a + z, p) - ell(a, z, p))
                rhs = d * max(Lam1(z), Lam2(z))
                worst_pt = max(worst_pt, float(lhs / rhs))
    print(f"  pointwise max |F(a+z)-l_a(z)| / (delta max(Lam1,Lam2)) = {worst_pt:.4f} (should be <= 1)")
    for d in [1e-3, 1e-2, 0.1]:
        p = mp.mpf(2) - d
        pp = p / (p - 1)
        best = 0
        for a in [0, 0.3, 1, 2, 2.5, 3, 5, 10, 100, 1e4]:
            a = mp.mpf(a)
            g = lambda z: abs(F(a + z, p) - ell(a, z, p)) ** pp * mp.npdf(z)
            val = mp.quad(g, [-mp.inf, -a - 1, -a, -a + 1, mp.inf]) ** (1 / pp)
            best = max(best, float(val / d))
        print(f"  delta={float(d):g}: max_a ||F(a+Z)-l_a(Z)||_p' / delta = {best:.4f}")


if __name__ == "__main__":
    lemma11()
    lemma31()
    lemma41()
