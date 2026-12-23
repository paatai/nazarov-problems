"""Sanity checks for the write-up (evidence only).  Curated by Paata Ivanisvili.
(1) C5(b): log( 8 n B(k/n) kappa_n^{1-2k/n} / m_0(k) ) / log n stays bounded (this is the polynomial loss).
(2) C5(a): Gamma(a)/|Gamma(a+ib)| <= exp( b^2/2 (1/a^2 + 1/a) ).
(3) bilinear identity (E) used for C6 and C7, N = 2 (n = 4), 0 < k < 2, tested on h = Q_1^{-(n-k)/2}, psi = Q_2^{-(n-k)/2}
    with two unrelated positive definite quadratic forms (both sides are bilinear and such functions span a dense set)."""
import numpy as np
from scipy.special import gammaln, loggamma, gamma, kv


def logkappa(n): return n / 2 * np.log(np.pi) - gammaln(n / 2 + 1)
def logB(y, n): return n * y * np.log(2 * np.pi) + n / 2 * (y * np.log(y) - (1 - y) * np.log(1 - y))
def logm0(n, k): return n / 2 * np.log(np.pi) + k * np.log(2) + gammaln(k / 2) - gammaln((n - k) / 2)


worst, low = -9, 9
for n in list(range(3, 200)) + [500, 1000, 5000, 20000, 100000]:
    ks = np.arange(1, (n - 1) // 2 + 1)
    v = (np.log(8 * n) + logB(ks / n, n) + (1 - 2 * ks / n) * logkappa(n) - logm0(n, ks)) / np.log(n)
    worst = max(worst, v.max()); low = min(low, v.min())
print("(1) exponent C in ||T_k|| <= n^C over all n tested: range [%.3f, %.3f]" % (low, worst))
a = np.logspace(-2, 3, 200)[:, None]; b = np.logspace(-3, 3, 200)[None, :]
lhs = gammaln(a) - loggamma(a + 1j * b).real
print("(2) max of lhs - rhs (should be <= rounding):", (lhs - b ** 2 / 2 * (1 / a ** 2 + 1 / a)).max())

N, n = 2, 4
rng = np.random.default_rng(3)


def spd():
    A = rng.normal(size=(4, 4)); return A @ A.T / 4 + 0.6 * np.eye(4)


def quad(M, x):
    return np.einsum("...i,ij,...j->...", x, M, x)


def ft_slice(A, B, D, om, xi, al):
    """FT in w of (w'Aw + 2 w'B om + om'D om)^{-al} at xi (arrays (...,2))"""
    Ai = np.linalg.inv(A)
    w0 = -np.einsum("ij,...j->...i", Ai @ B, om)
    s = quad(D - B.T @ Ai @ B, om)
    rho = np.sqrt(quad(Ai, xi))
    nu = al - N / 2
    Phi = 2 * np.pi ** (N / 2) / gamma(al) * (rho / (2 * np.sqrt(s))) ** nu * kv(nu, np.sqrt(s) * rho)
    return np.exp(-1j * np.sum(w0 * xi, axis=-1)) * Phi / np.sqrt(np.linalg.det(A))


xg, wg = np.polynomial.legendre.leggauss(16)
def comp(br):
    X = np.concatenate([0.5 * (b - a) * xg + 0.5 * (a + b) for a, b in zip(br[:-1], br[1:])])
    W = np.concatenate([0.5 * (b - a) * wg for a, b in zip(br[:-1], br[1:])])
    return X, W


for k in (0.5, 1.0, 1.7):
    al = (n - k) / 2
    Q1, Q2 = spd(), spd()
    m = 64
    an = 2 * np.pi * np.arange(m) / m
    ph, wph = comp(np.linspace(0, np.pi / 2, 9))
    P, U, V = np.meshgrid(ph, an, an, indexing="ij")
    X = np.stack([np.cos(P) * np.cos(U), np.cos(P) * np.sin(U), np.sin(P) * np.cos(V), np.sin(P) * np.sin(V)], axis=-1)
    dens = (2 * np.sin(P) * np.cos(P)) * wph[:, None, None] / m ** 2          # probability measure on S^3
    m0 = np.exp(logm0(n, k))
    L = np.sum(dens * m0 / np.sqrt(np.linalg.det(Q1)) * quad(np.linalg.inv(Q1), X) ** (-k / 2) * quad(Q2, X) ** (-al))
    s, ws = comp(np.concatenate([np.linspace(-60, -4, 15), np.linspace(-4, 4.5, 18)[1:]]))
    r = np.exp(s)
    TH, OM = np.meshgrid(an, an, indexing="ij")
    th = np.stack([np.cos(TH), np.sin(TH)], -1); om = np.stack([np.cos(OM), np.sin(OM)], -1)
    tot = 0
    for ri, wi in zip(r, ws):
        c = ft_slice(Q1[:2, :2], Q1[:2, 2:], Q1[2:, 2:], om, ri * th, al)
        p = ft_slice(Q2[2:, 2:], Q2[2:, :2], Q2[:2, :2], th, ri * om, al)
        tot += wi * ri ** k * np.mean(c * p)
    CN = (2 * np.pi) ** 2 / (2 * np.pi ** 2)
    print("(3) k=%.1f  LHS %.10f   RHS %.10f (imag %.1e)" % (k, L, (CN * tot).real, (CN * tot).imag))
