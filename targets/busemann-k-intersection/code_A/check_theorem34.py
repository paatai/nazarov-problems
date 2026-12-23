# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for Theorems 3 and 4 of constructor_A.md.

(a) loss of the two general bounds, compared with the ball:
    interpolation:  log N(k)/lambda(k) <= (1-t) log lambda(s0) + t log lambda(s1) - log lambda(k)
    Hausdorff-Young: 2^{1/p'-1/p} A_p^{n-1} C_p / lambda_un(k), printed with C_p = 1 (the constant C_p depends on p only).
(b) the bilinear identity behind Theorem 4 for n = 4 (N = 2), k = 1 and k = 1.5, for ellipsoids that are not bi-radial:
    int_S (T_k f) g dtheta = int_e int_zeta int_0^infty r^{k-1} \\hat phi_e(r zeta) \\hat chi_zeta(r e) dr dzeta de.
"""
import numpy as np
from scipy.special import gammaln, kv, gamma


def loglam(n, s):
    return (n / 2 - s) * np.log(np.pi) + gammaln(s / 2) - gammaln((n - s) / 2)


print("(a)  n   k   interpolation: (1/k) log-loss   3k^2/n^2     HY: (1/k) log(loss with C_p=1)")
for n, k in [(5, 2), (7, 2), (7, 3), (8, 3), (20, 9), (50, 3), (50, 24), (200, 3), (200, 90), (1000, 400)]:
    q = n / k
    m = 2 * int(np.floor(q / 2))
    s0, s1 = n / m, n / (m + 2)
    t = (s0 - k) / (s0 - s1)
    loss = (1 - t) * loglam(n, s0) + t * loglam(n, s1) - loglam(n, k)
    p = n / (n - k)
    pp = n / k
    logA = 0.5 * (np.log(p) / p - np.log(pp) / pp)
    hy = (n - 1) * logA + gammaln((n - k) / 2) - gammaln(k / 2) - (1 - 2 * k / n) * gammaln(n / 2)
    print("   %4d %4d      %.6f                    %.6f        %.6f" % (n, k, loss / k, 3 * k * k / n / n, hy / k))

# (b) F = (x^T A x)^{-(4-k)/2}: explicit transforms
N = 2


def matern(rho, a):
    """Fourier transform on R^2 of (1+|w|^2)^{-a} at |xi| = rho"""
    return 2 * np.pi ** a / gamma(a) * rho ** (a - 1) * kv(a - 1, 2 * np.pi * rho)


def phihat(A, e, xi, a):
    """transform in w of (quadratic form A at (e,w))^{-a}, e, w in R^2"""
    P, Q, R = A[:2, :2], A[:2, 2:], A[2:, 2:]
    Ri = np.linalg.inv(R)
    c = -Ri @ Q.T @ e                      # centre
    m0 = e @ P @ e + e @ Q @ c             # minimum value
    Li = np.linalg.inv(np.linalg.cholesky(R))
    rho = np.linalg.norm(Li @ xi, axis=0) * np.sqrt(m0)
    ph = np.exp(-2j * np.pi * (c @ xi))
    return ph * m0 ** (-a) * m0 * abs(np.linalg.det(Li)) * matern(rho, a)


rng = np.random.default_rng(3)
M1, M2 = rng.normal(size=(4, 4)), rng.normal(size=(4, 4))
A = np.eye(4) + 0.25 * M1 @ M1.T
C = np.eye(4) + 0.25 * M2 @ M2.T
for k in (1.0, 1.5):
    a = (4 - k) / 2
    lam = np.exp(loglam(4, k))
    # left side, Monte Carlo on S^3
    th = rng.normal(size=(2_000_000, 4))
    th /= np.linalg.norm(th, axis=1)[:, None]
    TF = lam / np.sqrt(np.linalg.det(A)) * np.einsum("ij,jk,ik->i", th, np.linalg.inv(A), th) ** (-k / 2)
    G = np.einsum("ij,jk,ik->i", th, C, th) ** (-a)
    v = TF * G * 2 * np.pi ** 2
    left = v.mean()
    err = v.std() / np.sqrt(len(v))
    # right side; Gamma(eta,zeta) has the roles of the blocks exchanged
    Cs = np.block([[C[2:, 2:], C[2:, :2]], [C[:2, 2:], C[:2, :2]]])
    na = 48
    ang = 2 * np.pi * np.arange(na) / na
    xg, wg = np.polynomial.legendre.leggauss(80)
    s = 1.5 * (xg + 1)                    # r = s^3 on (0,27^(1)) handles r^{k-1}
    rr, wr = s ** 3, 1.5 * wg * 3 * s ** 2
    tot = 0
    for al in ang:
        e = np.array([np.cos(al), np.sin(al)])
        for be in ang:
            z = np.array([np.cos(be), np.sin(be)])
            u = phihat(A, e, np.outer(z, rr), a) * phihat(Cs, z, np.outer(e, rr), a)
            tot += (wr * rr ** (k - 1) * u.real).sum()
    right = tot * (2 * np.pi / na) ** 2
    print("(b) k = %.1f: left (MC) %.5f +- %.5f   right %.5f" % (k, left, err, right))
