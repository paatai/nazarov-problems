# Curated by Paata Ivanisvili
"""Lemma 4.4: det Sigma(x,y) >= c min(rho,1)^10 for spherical harmonics (all distances) and the plane wave,
   and the conditional moments (4.2) for rho >= eps^(1/3), |s|,|s'| <= eps.  High precision (mpmath)."""
import numpy as np
import mpmath as mp
mp.mp.dps = 40


def legendre3(n, t):
    """P_n, P_n', P_n'' at t (recurrences, exact also at t=1 up to rounding)"""
    p0, p1 = mp.mpf(1), t
    d0, d1 = mp.mpf(0), mp.mpf(1)
    s0, s1 = mp.mpf(0), mp.mpf(0)
    if n == 0:
        return p0, d0, s0
    for k in range(1, n):
        p2 = ((2 * k + 1) * t * p1 - k * p0) / (k + 1)
        d2 = d0 + (2 * k + 1) * p1
        s2 = s0 + (2 * k + 1) * d1
        p0, p1, d0, d1, s0, s1 = p1, p2, d1, d2, s1, s2
    return p1, d1, s1


def det_sphere(n, rho):
    nu = mp.sqrt(n * (n + 1)); th = rho / nu
    c, s = mp.cos(th), mp.sin(th)
    p, d, dd = legendre3(n, c)
    k = p
    fy = -d * s / nu            # Cov(f(x), d1 f(y))
    xf = d * s / nu             # Cov(d1 f(x), f(y))
    a = (-dd * s * s + d * c) / nu ** 2
    b = d / nu ** 2             # normal derivatives
    h = mp.mpf(1) / 2
    A = mp.matrix([[1, 0, k, fy], [0, h, xf, a], [k, xf, 1, 0], [fy, a, 0, h]])
    return mp.det(A) * (h * h - b * b)


def det_plane(rho):
    k = mp.besselj(0, rho); k1 = -mp.besselj(1, rho)
    k2 = -(mp.besselj(0, rho) - mp.besselj(1, rho) / rho)
    h = mp.mpf(1) / 2
    A = mp.matrix([[1, 0, k, k1], [0, h, -k1, -k2], [k, -k1, 1, 0], [k1, -k2, 0, h]])
    return mp.det(A) * (h * h - (k1 / rho) ** 2)


def cond_moment(rho, s, sp, rng, M=200000):
    """plane wave: E|det H(x) det H(y)| given f(x)=s, f(y)=sp, zero gradients"""
    K = 96
    z = [2 * mp.pi * (j + mp.mpf(1) / 2) / K for j in range(K)]
    fun = []
    for shift in (0, rho):
        for (a, b) in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)):
            fun.append([(1j * mp.cos(t)) ** a * (1j * mp.sin(t)) ** b * mp.expj(shift * mp.cos(t)) for t in z])
    C = mp.matrix(12, 12)
    for i in range(12):
        for j in range(12):
            C[i, j] = mp.re(mp.fsum(u * mp.conj(v) for u, v in zip(fun[i], fun[j]))) / K
    I = [0, 1, 2, 6, 7, 8]; J = [3, 4, 5, 9, 10, 11]
    S = mp.matrix(6, 6); B = mp.matrix(6, 6); D = mp.matrix(6, 6)
    for i in range(6):
        for j in range(6):
            S[i, j] = C[I[i], I[j]]; B[i, j] = C[J[i], I[j]]; D[i, j] = C[J[i], J[j]]
    w = mp.matrix([s, 0, 0, sp, 0, 0])
    Si = S ** -1
    m = B * (Si * w); V = D - B * Si * B.T
    m = np.array([float(m[i]) for i in range(6)]); V = np.array([[float(V[i, j]) for j in range(6)] for i in range(6)])
    e, U = np.linalg.eigh((V + V.T) / 2)
    X = m + (rng.standard_normal((M, 6)) * np.sqrt(np.maximum(e, 0))) @ U.T
    q = np.abs(X[:, 0] * X[:, 2] - X[:, 1] ** 2) * np.abs(X[:, 3] * X[:, 5] - X[:, 4] ** 2)
    return q.mean(), np.abs(m).max(), V.diagonal().max()


if __name__ == "__main__":
    grid = [mp.mpf(10) ** (mp.mpf(j) / 8) for j in range(-24, 1)]
    print("plane wave: det/min(rho,1)^10")
    r = [det_plane(x) / min(x, 1) ** 10 for x in grid + [mp.mpf(j) / 10 for j in range(11, 400)]]
    print("  min %.3e  max %.3e  at rho->0 %.3e" % (min(r), max(r), r[0]))
    for n in (3, 5, 10, 30, 100, 400):
        nu = mp.sqrt(n * (n + 1)); top = mp.pi * nu / 2
        pts = [x for x in grid if x <= top] + [1 + (top - 1) * mp.mpf(j) / 300 for j in range(1, 301)]
        r = [det_sphere(n, x) / min(x, 1) ** 10 for x in pts]
        i = min(range(len(r)), key=lambda t: r[t])
        kk = max(abs(legendre3(n, mp.cos(x / nu))[0]) for x in pts if x >= 1)
        print("n=%d: min %.3e at rho=%.3f, max %.3e, rho->0: %.3e; max |K| for bar d>=1: %.4f" % (n, r[i], pts[i], max(r), r[0], kk))
    rng = np.random.default_rng(0)
    print("conditional second moments (4.2), plane wave: eps, rho/eps^(1/3), (s,s'), E|det det|, max|cond mean|, max cond var")
    for eps in (1e-1, 1e-2, 1e-4, 1e-6):
        for q in (1, 1.5, 3):
            rho = q * eps ** (1 / 3)
            for (s, sp) in ((eps, -eps), (eps, eps)):
                v = cond_moment(mp.mpf(rho), mp.mpf(s), mp.mpf(sp), rng, 40000)
                print("  %.0e %.1f (%+.0e,%+.0e)  %.4f  %.3f  %.3f" % (eps, q, s, sp, *v))
