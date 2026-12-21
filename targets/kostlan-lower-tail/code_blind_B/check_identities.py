"""Sanity checks (evidence only) for blind reconstruction B of claim K5.

Notation: sigma = normalised surface measure on S^m, Y ~ sigma, n odd,
  H_n(x)   = int sgn(y_0) (x.y)^n dsigma(y)          (a homogeneous polynomial of degree n),
  mu_n     = E|Y_0|^n = Gamma((n+1)/2) Gamma((m+1)/2) / (sqrt(pi) Gamma((n+m+1)/2)),
  Gt(t)    = H_n(x)/mu_n for |x| = 1, x_0 = t   (claimed: Gt(t) = E[Psi(psi(t) R)]),
  Psi(z)   = 2 Phi(z) - 1,  psi(t) = t/sqrt(1-t^2),  R ~ chi_{n+1}.
Checks:
  (A) the closed form of Gt against direct quadrature over S^m (m = 1, 2, 3);
  (B) ||H_n||_H^2 computed from Bombieri-Weyl coefficients equals int sgn(y_0) H_n dsigma = mu_n E|Gt(Y_0)| <= mu_n;
  (C) n^{m/2} mu_n is bounded above and below;
  (D) min_{t >= a/sqrt n} Gt(t) and min_{|t| <= a/sqrt n} Gt'(t)/sqrt n stay bounded below, uniformly in n.
"""
import itertools
import math

import mpmath as mp
import numpy as np
from scipy import integrate, special

mp.mp.dps = 40


def mu(n, m):
    return math.exp(math.lgamma((n + 1) / 2) + math.lgamma((m + 1) / 2)
                    - 0.5 * math.log(math.pi) - math.lgamma((n + m + 1) / 2))


def chi_logpdf(r, n):
    # density of R ~ chi_{n+1}: r^n e^{-r^2/2} / (2^{(n-1)/2} Gamma((n+1)/2))
    return n * np.log(r) - r * r / 2 - ((n - 1) / 2) * math.log(2) - math.lgamma((n + 1) / 2)


def Gt_formula(t, n):
    if abs(t) >= 1:
        return math.copysign(1.0, t)
    p = t / math.sqrt(1 - t * t)
    lo, hi = max(1e-12, math.sqrt(n) - 40), math.sqrt(n) + 40
    f = lambda r: special.erf(p * r / math.sqrt(2)) * math.exp(chi_logpdf(r, n))
    return integrate.quad(f, lo, hi, limit=400, epsabs=1e-13, epsrel=1e-12)[0]


def Gt_prime_formula(t, n):
    p = t / math.sqrt(1 - t * t)
    dp = (1 - t * t) ** -1.5
    lo, hi = max(1e-12, math.sqrt(n) - 40), math.sqrt(n) + 40
    f = lambda r: 2 * math.exp(-(p * r) ** 2 / 2) / math.sqrt(2 * math.pi) * r * math.exp(chi_logpdf(r, n))
    return dp * integrate.quad(f, lo, hi, limit=400, epsabs=1e-13, epsrel=1e-12)[0]


def Gt_quadrature(t, n, m):
    """H_n(x)/mu_n by direct quadrature over S^m, x = (t, s, 0, ..., 0)."""
    s = math.sqrt(1 - t * t)
    if m == 1:
        # y = (cos a, sin a), a uniform on [0, 2pi)
        f = lambda a: math.copysign(1.0, math.cos(a)) * (t * math.cos(a) + s * math.sin(a)) ** n
        pts = [math.pi / 2, 3 * math.pi / 2]
        val = integrate.quad(f, 0, 2 * math.pi, points=pts, limit=400, epsabs=1e-14)[0] / (2 * math.pi)
        return val / mu(n, m)
    # m >= 2: y_0 = u has density c_m (1-u^2)^{(m-2)/2}; given u, y = (u, sqrt(1-u^2) eta), eta ~ unif S^{m-1};
    # w = eta_1 has density d_m (1-w^2)^{(m-3)/2} on [-1,1] (arcsine law for m = 2; use w = cos b then).
    cm = math.exp(math.lgamma((m + 1) / 2) - 0.5 * math.log(math.pi) - math.lgamma(m / 2))
    if m == 2:
        inner = lambda u: integrate.quad(
            lambda b: (t * u + s * math.sqrt(1 - u * u) * math.cos(b)) ** n, 0, math.pi,
            limit=200, epsabs=1e-15)[0] / math.pi
    else:
        dm = math.exp(math.lgamma(m / 2) - 0.5 * math.log(math.pi) - math.lgamma((m - 1) / 2))
        inner = lambda u: integrate.quad(
            lambda w: dm * (1 - w * w) ** ((m - 3) / 2) * (t * u + s * math.sqrt(1 - u * u) * w) ** n, -1, 1,
            limit=200, epsabs=1e-15)[0]
    f = lambda u: math.copysign(1.0, u) * cm * (1 - u * u) ** ((m - 2) / 2) * inner(u)
    val = integrate.quad(f, -1, 1, points=[0.0], limit=200, epsabs=1e-14)[0]
    return val / mu(n, m)


def rkhs_norm_sq_coeffs(n, m):
    """||H_n||_H^2 = sum_alpha (n!/alpha!) (int sgn(y_0) y^alpha dsigma)^2, exact moments via Gaussian polar decomposition."""
    def abs_moment(k):  # E|Z_0|^k
        return mp.power(2, mp.mpf(k) / 2) * mp.gamma(mp.mpf(k + 1) / 2) / mp.sqrt(mp.pi)

    def moment(k):  # E Z^k
        return mp.mpf(0) if k % 2 else mp.fac2(k - 1) if k > 0 else mp.mpf(1)

    EZn = mp.power(2, mp.mpf(n) / 2) * mp.gamma(mp.mpf(n + m + 1) / 2) / mp.gamma(mp.mpf(m + 1) / 2)
    total = mp.mpf(0)
    for rest in itertools.product(range(0, n + 1, 2), repeat=m):
        a0 = n - sum(rest)
        if a0 < 0 or a0 % 2 == 0:
            continue
        num = abs_moment(a0)
        for k in rest:
            num *= moment(k)
        integ = num / EZn  # int sgn(y_0) y^alpha dsigma
        multinom = mp.factorial(n) / (mp.factorial(a0) * mp.fprod(mp.factorial(k) for k in rest))
        total += multinom * integ ** 2
    return float(total)


def int_sgn_H(n, m):
    """int sgn(y_0) H_n(y) dsigma(y) = mu_n int |Gt(y_0)| dsigma, via the closed form of Gt."""
    cm = math.exp(math.lgamma((m + 1) / 2) - 0.5 * math.log(math.pi) - math.lgamma(m / 2))
    if m == 1:
        f = lambda a: abs(Gt_formula(math.cos(a), n)) / (2 * math.pi)
        return mu(n, m) * integrate.quad(f, 0, 2 * math.pi, limit=400, epsabs=1e-12)[0]
    f = lambda u: cm * (1 - u * u) ** ((m - 2) / 2) * abs(Gt_formula(u, n))
    return mu(n, m) * integrate.quad(f, -1, 1, points=[0.0], limit=400, epsabs=1e-13)[0]


def main():
    print("(A) closed form of Gt vs direct quadrature on S^m")
    for m in (1, 2, 3):
        for n in (5, 11, 21):
            err = 0.0
            for t in (0.0, 0.05, 0.1, 0.2, 0.35, 0.6, 0.9):
                err = max(err, abs(Gt_formula(t, n) - Gt_quadrature(t, n, m)))
            print(f"  m={m} n={n:3d}  max |formula - quadrature| over 7 values of t = {err:.2e}")

    print("(B) RKHS norm of H_n: coefficients vs int sgn(y_0) H_n dsigma vs mu_n")
    for m, ns in ((1, (5, 11, 21, 41)), (2, (5, 11, 21)), (3, (5, 11))):
        for n in ns:
            a = rkhs_norm_sq_coeffs(n, m)
            b = int_sgn_H(n, m)
            print(f"  m={m} n={n:3d}  ||H_n||^2 (coeffs) = {a:.12e}   int sgn*H = {b:.12e}   mu_n = {mu(n, m):.6e}"
                  f"   ratio ||H_n||^2/mu_n = {a / mu(n, m):.4f}")

    print("(C) n^{m/2} mu_n")
    for m in (1, 2, 3, 4):
        print("  m=%d: " % m + "  ".join(f"n={n}: {n ** (m / 2) * mu(n, m):.4f}" for n in (11, 101, 1001, 10001, 100001)))

    print("(D) uniform lower bounds (a = 1/2): min_{t >= a/sqrt n} Gt(t), min_{|t| <= a/sqrt n} Gt'(t)/sqrt n")
    a = 0.5
    for n in (11, 51, 201, 1001, 5001, 20001):
        ts_out = (a / math.sqrt(n) * np.array([1.0, 1.5, 3.0, 10.0])).tolist() + [0.5, 0.9, 0.999]
        g_out = min(Gt_formula(t, n) for t in ts_out if t < 1)
        ts_in = a / math.sqrt(n) * np.linspace(0, 1, 6)
        d_in = min(Gt_prime_formula(t, n) / math.sqrt(n) for t in ts_in)
        print(f"  n={n:6d}  min Gt outside band = {g_out:.4f}  (proof bound Psi(a/2)/2 = {special.erf(a / 2 / math.sqrt(2)) / 2:.4f});"
              f"  min Gt'/sqrt n in band = {d_in:.4f}  (proof bound sqrt(2/pi) e^(-8a^2)/4 = {math.sqrt(2 / math.pi) * math.exp(-8 * a * a) / 4:.4f})")


if __name__ == "__main__":
    main()
