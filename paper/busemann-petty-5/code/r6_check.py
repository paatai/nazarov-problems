"""R6: second-order expansion of the Santalo product Psi(K) = vol(K) vol(K°) near the ball, and Psi(IK).

Prediction (my derivation): for rho_K = 1 + eps*phi, phi = sum_k phi_k (even spherical harmonics, averages w.r.t. normalized measure)
   Psi(K)/Psi(B)  = 1 - eps^2 sum_k q_k <phi_k^2> + O(eps^3),     q_k = (n/2) (k(k+n-2) - 2n)
   Psi(IK)/Psi(B) = 1 - eps^2 sum_k q_k ((n-1) lam_k)^2 <phi_k^2> + O(eps^3),  lam_k = P_k^{(n)}(0) (Funk-Hecke multiplier)
Part 1: lam_k formula and (n-1)|lam_k| < 1 for even k >= 4, n >= 3.
Part 2: direct numerics in R^3 for zonal phi = P_2, P_4, P_6 (symmetrized difference quotient in eps).
"""
import numpy as np
from math import comb
from scipy.special import eval_gegenbauer, eval_legendre
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss


def lam(k, n):
    a = (n - 2) / 2.0
    return eval_gegenbauer(k, a, 0.0) / eval_gegenbauer(k, a, 1.0)


def lam_formula(k, n):
    if k % 2:
        return 0.0
    from fractions import Fraction
    from math import prod
    num = prod([2 * j - 1 for j in range(1, k // 2 + 1)])
    den = prod([n - 1 + 2 * j for j in range(0, k // 2)])
    return float((-1) ** (k // 2) * Fraction(num, den))


print("Part 1: Funk-Hecke multipliers lam_k = P_k^{(n)}(0)")
worst = 0
for n in range(3, 11):
    for k in range(0, 41, 2):
        l1, l2 = lam(k, n), lam_formula(k, n)
        assert abs(l1 - l2) < 1e-12 * max(1, abs(l2)), (n, k, l1, l2)
        if k >= 4:
            worst = max(worst, (n - 1) * abs(l1))
    print(f"  n={n}: (n-1)lam_0..8 =", " ".join(f"{(n-1)*lam(k,n):+.4f}" for k in range(0, 9, 2)),
          f"; max_(k>=4) (n-1)|lam_k| = {max((n-1)*abs(lam(k,n)) for k in range(4,41,2)):.4f} (= 3/(n+1) = {3/(n+1):.4f})")
print("  overall max over n in [3,10], even k in [4,40]: %.4f < 1" % worst)

# Part 2: n = 3, bodies of revolution
xg, wg = leggauss(400)


def gl(f, a, b):
    t = 0.5 * (b - a) * xg + 0.5 * (b + a)
    return 0.5 * (b - a) * np.sum(wg * f(t))


def support(rho, al):
    res = minimize_scalar(lambda p: -rho(p) * np.cos(p - al), bounds=(al - 0.6, al + 0.6), method='bounded',
                          options={'xatol': 1e-13})
    return -res.fun


def psi_ratio(rho):
    vol = gl(lambda p: rho(p) ** 3 * np.sin(p), 0, np.pi) / 2.0
    hv = np.vectorize(lambda a: support(rho, a))
    volp = gl(lambda a: hv(a) ** (-3.0) * np.sin(a), 0, np.pi) / 2.0
    return vol * volp


def intersection_rho(rho):
    tt, wt = leggauss(200)

    def rI(al):
        al = np.atleast_1d(al)
        out = []
        for a in al:
            t = np.pi * (tt + 1)          # [0, 2pi]
            z = np.clip(np.sin(a) * np.cos(t), -1, 1)
            out.append(0.5 * np.pi * np.sum(wt * rho(np.arccos(z)) ** 2) / np.pi)   # normalized: ball -> 1
        return np.array(out)
    # tabulate on a fine grid and interpolate with a cosine series (rho_IK is even about 0 and pi/2, smooth)
    grid = np.linspace(0, np.pi, 801)
    vals = rI(grid)
    coef = np.polynomial.chebyshev.chebfit(np.cos(grid), vals, 40)
    return lambda p: np.polynomial.chebyshev.chebval(np.cos(p), coef)


print("Part 2: R^3, rho = 1 + eps P_k(cos psi); coefficient c = lim (Psi/Psi(B) - 1)/eps^2 (symmetrized in eps)")
n = 3
for k in [2, 4, 6]:
    qk = n / 2 * (k * (k + n - 2) - 2 * n)
    mean_sq = 1.0 / (2 * k + 1)
    predK = -qk * mean_sq
    predI = -qk * ((n - 1) * lam(k, n)) ** 2 * mean_sq
    for eps in [0.02, 0.01]:
        cK, cI = [], []
        for e in [eps, -eps]:
            rho = lambda p, e=e: 1 + e * eval_legendre(k, np.cos(p))
            cK.append(psi_ratio(rho))
            cI.append(psi_ratio(intersection_rho(rho)))
        estK = (cK[0] + cK[1] - 2) / (2 * eps ** 2)
        estI = (cI[0] + cI[1] - 2) / (2 * eps ** 2)
        print(f"  k={k} eps={eps}: Psi(K): {estK:+.5f} (pred {predK:+.5f}) | Psi(IK): {estI:+.5f} (pred {predI:+.5f})"
              f" | Psi(IK)-Psi(K) ~ {estI - estK:+.5f} eps^2")
