r"""Sanity checks (evidence only) for the B2 reduction.

p has an (n-1)-fold zero at 0  <=>  p(z) = C z^{n-1} Phi(z),  Phi(z) = E exp(i z <s, lam>),  s ~ Dirichlet(1,...,1).
For z = n t e^{i th}, b_k = i e^{i th} lam_k:
  Phi(z) = (n-1)! n^{1-n} J(t; b),   J(t; b) = (1/2 pi i) \oint e^{n u} prod_k (u - t b_k)^{-1} du.
Centring b (beta = b - mean b) gives J(t; b) = e^{n t bbar} J(t; beta), and with the saddle point u0
((1/n) sum 1/(u0 - t beta_k) = 1), d_k = 1/(u0 - t beta_k):
  J(t; beta) = (P0 / 2 pi) K,  P0 = e^{n u0} prod d_k,  K = int_R prod_k e^{i y d_k}/(1 + i y d_k) dy.
K_unpert = 2 pi n^{n-1} e^{-n}/(n-1)!.
"""
import numpy as np
from math import lgamma, log, exp, pi
from scipy.integrate import quad
from scipy.special import jv
from scipy.optimize import brentq

rng = np.random.default_rng(7)


def J_contour(n, gam, M=None):
    """(1/2 pi i) \\oint_{|u|=1} e^{n u} prod (u - gam_k)^{-1} du, trapezoid rule, returned as log-modulus and phase."""
    if M is None:
        M = 16 * n + 256
    th = 2 * pi * np.arange(M) / M
    u = np.exp(1j * th)
    logf = n * u - np.sum(np.log(u[:, None] - gam[None, :]), axis=1) + np.log(u)  # du = i u dth
    mx = np.max(logf.real)
    val = np.mean(np.exp(logf - mx))
    return mx + np.log(val)  # complex log of J (branch irrelevant)


def saddle(n, gam):
    u = 1.0 + 0j
    for _ in range(100):
        S = np.mean(1 / (u - gam)) - 1
        dS = -np.mean(1 / (u - gam) ** 2)
        u = u - S / dS
    return u


def K_numeric(d):
    def integrand(y, part):
        w = y * d
        val = np.exp(np.sum(1j * w - np.log(1 + 1j * w)))
        return val.real if part == 0 else val.imag
    re = quad(integrand, -np.inf, np.inf, args=(0,), limit=400, epsabs=1e-14, epsrel=1e-11)[0]
    im = quad(integrand, -np.inf, np.inf, args=(1,), limit=400, epsabs=1e-14, epsrel=1e-11)[0]
    return re + 1j * im


print("== identity J(t;b) = e^{n t bbar} (P0/2pi) K ==")
for n, t in ((20, 0.025), (40, 0.1), (60, 0.2)):
    lam = rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n)
    lam /= np.maximum(1, np.abs(lam))
    b = 1j * lam
    logJ = J_contour(n, t * b)
    beta = b - b.mean()
    gam = t * beta
    u0 = saddle(n, gam)
    d = 1 / (u0 - gam)
    K = K_numeric(d)
    logJ2 = n * t * b.mean() + n * u0 + np.sum(np.log(d)) - np.log(2 * pi) + np.log(K)
    Kun = 2 * pi * exp((n - 1) * log(n) - n - lgamma(n))
    dlog = logJ - logJ2
    dlog = dlog.real + 1j * ((dlog.imag + pi) % (2 * pi) - pi)
    print(f"n={n} t={t}: |u0-1|={abs(u0-1):.2e}, mean d={np.mean(d):.6f}, "
          f"log-ratio of the two sides={dlog:.2e},  |K/K_unpert - 1|={abs(K/Kun-1):.2e}")

print("\n== {+-1} spectrum: first zero of Phi on the real axis is j_{m-1/2,1}; ratio to n ==")
for m in (10, 30, 60, 100):
    nu = m - 0.5
    f = lambda z: jv(nu, z)
    zs = np.arange(nu, nu + 20 * nu ** (1 / 3) + 10, 0.05)
    v = f(zs)
    idx = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0][0]
    z1 = brentq(f, zs[idx], zs[idx + 1])
    print(f"n={2*m}: first zero j={z1:.3f},  j/n={z1/(2*m):.4f}")


def winding(n, lam, R, M=2000):
    """number of zeros of Phi in |z|<R by the argument principle (log Phi tracked along the circle)."""
    th = 2 * pi * np.arange(M + 1) / M
    vals = []
    for a in th:
        z = R * np.exp(1j * a)
        tt = abs(z) / n
        b = 1j * (z / abs(z)) * lam
        vals.append(J_contour(n, tt * b))
    vals = np.array(vals)
    ph = np.unwrap(vals.imag)
    return (ph[-1] - ph[0]) / (2 * pi)


print("\n== argument principle: zeros of Phi in |z| < n t for some spectra ==")
tests = {
    "pm1": lambda n: np.array([1.0] * (n // 2) + [-1.0] * (n - n // 2)) + 1e-9 * rng.standard_normal(n),
    "circle": lambda n: np.exp(2j * pi * np.arange(n) / n),
    "random_disc": lambda n: (lambda z: z / np.maximum(1, np.abs(z)))(rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n)),
    "three_pts": lambda n: np.exp(2j * pi * (np.arange(n) % 3) / 3) + 1e-9 * rng.standard_normal(n),
    "one_vs_rest": lambda n: np.array([1.0] + [-1.0] * (n - 1)) + 1e-9 * rng.standard_normal(n),
}
import sys
only = sys.argv[1:]
for name, gen in tests.items():
    if only and name not in only:
        continue
    for n in (40, 120):
        lam = gen(n).astype(complex)
        row = []
        for t in (1 / 40, 0.1, 0.25, 0.4):
            row.append(round(winding(n, lam, n * t, M=600), 3))
        print(f"{name:12s} n={n}: zeros in |z|<n*t for t=1/40,0.1,0.25,0.4 : {row}")
