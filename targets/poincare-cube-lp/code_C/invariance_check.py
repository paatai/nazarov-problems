# Consistency check (evidence only) of Theorem 2.1 (C1) in constructor_C.md on f = alpha + e_2 / binom(n,2)^{1/2}.
# Cube side: exact (f symmetric; S = sum x_i, binomial weights):
#   f = alpha + c (S^2 - n), c = (2 n (n-1))^{-1/2},  |grad f|^2 = 4 c^2 ((n-2) S^2 + n).
# Gauss side, multilinear extension: with Z ~ N(0,1), R2 ~ chi^2_{n-1} independent,
#   f~ = alpha + c ((n-1) Z^2 - R2),  |grad f~|^2 = 4 c^2 ((n-1)^2 Z^2 + R2).
# Prints D = Phi_p(cube) - Phi_p^G and D/delta; C1 predicts |D|/delta <= 7.54 eps^{1/2}, uniformly in p in [1.5, 2).
import numpy as np
from scipy import integrate, stats
from scipy.special import gammaln


def cube(n, alpha, p):
    k = np.arange(n + 1)
    logw = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2.0)
    w = np.exp(logw)
    S = n - 2.0 * k
    c = 1.0 / np.sqrt(2.0 * n * (n - 1))
    f = alpha + c * (S ** 2 - n)
    g2 = 4 * c ** 2 * ((n - 2) * S ** 2 + n)
    return np.sum(w * g2 ** (p / 2)) - (np.sum(w * np.abs(f) ** p) - abs(alpha) ** p)


def gauss(n, alpha, p):
    c = 1.0 / np.sqrt(2.0 * n * (n - 1))
    chi = stats.chi2(n - 1)
    lo, hi = chi.ppf(1e-15), chi.isf(1e-15)
    phi = lambda z: np.exp(-z * z / 2) / np.sqrt(2 * np.pi)

    def inner(r2):
        brk = []
        q = (r2 - alpha / c) / (n - 1)
        if q > 0:
            brk = [-np.sqrt(q), np.sqrt(q)]
        fz = lambda z: (4 * c * c * ((n - 1) ** 2 * z * z + r2)) ** (p / 2) - abs(alpha + c * ((n - 1) * z * z - r2)) ** p
        pts = sorted(set([-12.0] + [b for b in brk if -12 < b < 12] + [12.0]))
        tot = 0.0
        for a, b in zip(pts[:-1], pts[1:]):
            tot += integrate.quad(lambda z: fz(z) * phi(z), a, b, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
        return tot

    val = integrate.quad(lambda r2: inner(r2) * chi.pdf(r2), lo, hi, epsabs=1e-12, epsrel=1e-11, limit=200,
                         points=[n - 1.0])[0]
    return val + abs(alpha) ** p


print("n     alpha  p       Phi_cube/delta   Phi_G/delta     D/delta")
for n in [100, 1000]:
    for alpha in [0.0, 0.5]:
        for p in [1.5, 1.9, 1.99, 1.999]:
            d = 2 - p
            pc, pg = cube(n, alpha, p), gauss(n, alpha, p)
            print("%-5d %.1f    %.3f   %.8f      %.8f     %+.2e" % (n, alpha, p, pc / d, pg / d, (pc - pg) / d), flush=True)
