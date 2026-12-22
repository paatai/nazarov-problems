# Curated by Paata Ivanisvili
"""Explicit counterexamples to |I_kK| <= |I_kB_K| for k > n/2 (the question of [KPZ11] as printed for 1 <= k <= n-1).

(n,k) = (3,2), n-k divides n (Theorem 1(b)):   t = theta.e,
     rho_L^2 = 1 - 3 t^2 + (7/2) t^4 ,     rho_K = (pi/2) (1 - (3/2) v + (21/16) v^2),  v = 1 - t^2 ,   L = I_2K, K = I_1L.
     ratio = |I_2K|/|I_2B_K| = int_0^1 (1-3t^2+7/2 t^4)^{3/2} dt / ( int_0^1 (1-3/2 v+21/16 v^2)^3 dt )^{1/2}.
(n,k) = (5,3), n-k = 2 does not divide 5 (covered by Yaskin's local theorem near the ball, not by Theorem 1(b)):
     rho_L^3 = h(t) and rho_K^2 = f(t) are computed exactly from the definition (see check_revolution.py).
1. The definition |L cap H| = |K cap H^perp| is tested on random subspaces H in random position (general quadrature, no zonal formula).
2. The ratio is enclosed with interval arithmetic: a lower bound > 1 proves the counterexample.
"""
import numpy as np
from math import lgamma, pi, exp, log, comb
from fractions import Fraction as Fr
from mpmath import iv, mpf
rng = np.random.default_rng(32)
iv.dps = 25
kap = lambda d: exp(0.5 * d * log(pi) - lgamma(d / 2 + 1))


def M(d, i):
    r = Fr(1)
    for j in range(i):
        r *= (Fr(1, 2) + j) / (Fr(d, 2) + j)
    return r


def dual(coef, a, b):
    """rho_X^a = sum coef_i t^{2i} on the a-dimensional side; returns c with rho_Y^b = (kappa_a/kappa_b) sum c_i t^{2i},
    Y = I_bX, a+b=n   (|Y cap H| = |X cap H^perp| for all H of dimension b)"""
    m = len(coef); g = [Fr(0)] * m
    for j in range(m):
        for i in range(j + 1):
            g[i] += coef[j] * M(a, j) * comb(j, i) * (-1) ** i
    return [g[i] / M(b, i) for i in range(m)]


def sphere_int(fun, basis, q=64):
    """integral of fun over the unit sphere of span(basis), dim 1, 2, 3"""
    d = len(basis)
    if d == 1:
        return fun(basis[0][None])[0] + fun(-basis[0][None])[0]
    p = 2 * pi * np.arange(q) / q
    if d == 2:
        return fun(np.outer(np.cos(p), basis[0]) + np.outer(np.sin(p), basis[1])).mean() * 2 * pi
    x, w = np.polynomial.legendre.leggauss(24)
    s = 0
    for xi, wi in zip(x, w):
        r = np.sqrt(1 - xi * xi)
        s += wi * fun(xi * basis[2] + r * (np.outer(np.cos(p), basis[0]) + np.outer(np.sin(p), basis[1]))).mean() * 2 * pi
    return s


def ivpoly(c, x):
    r = iv.mpf(0)
    for a in reversed(c):
        r = r * x + iv.mpf(a.numerator) / a.denominator
    return r


def iv_integral(c, power_num, power_den, n, N):
    """enclosure of int_0^1 P(t^2)^{power} (1-t^2)^{(n-3)/2} dt, n odd, by the midpoint-free box rule on N cells"""
    s = iv.mpf(0)
    for i in range(N):
        t = iv.mpf([mpf(i) / N, mpf(i + 1) / N])
        # second order: value at the midpoint + derivative range * offset integrates to midpoint value + second derivative term;
        # the plain box enclosure is enough here if P is evaluated in centred form
        tm = iv.mpf(2 * i + 1) / (2 * N)
        def G(x):
            return iv.exp(iv.log(ivpoly(c, x * x)) * power_num / power_den) * (1 - x * x) ** ((n - 3) // 2)
        dP = [Fr(j) * c[j] for j in range(1, len(c))]
        P = ivpoly(c, t * t); lam = iv.mpf(power_num) / power_den
        dG = lam * iv.exp(iv.log(P) * (lam - 1)) * ivpoly(dP, t * t) * 2 * t * (1 - t * t) ** ((n - 3) // 2)
        if n > 3:
            dG = dG - iv.exp(iv.log(P) * lam) * (n - 3) * t * (1 - t * t) ** ((n - 5) // 2)
        rad = (dG.b - dG.a) / 2                       # |G - G(tm) - const*(x-tm)| <= rad*|x-tm|; the linear term integrates to 0
        s += (G(tm) + iv.mpf([-rad, rad]) / (4 * N)) / N
    return s


def example(n, k, hL, N):
    a, b = k, n - k                                    # rho_L^k = hL ; K = I_{n-k}L
    fK = dual(hL, a, b)
    tt = np.linspace(0, 1, 100001) ** 2
    hf = np.array([float(x) for x in hL]); ff = np.array([float(x) for x in fK])
    val = lambda c, u: np.polynomial.polynomial.polyval(u, c)
    print(f"(n,k)=({n},{k}):  rho_L^{k} = " + " + ".join(f"({x})t^{2 * i}" for i, x in enumerate(hL)) +
          f";  rho_K^{n - k} = kappa_{k}/kappa_{n - k} * [" + " + ".join(f"({x})t^{2 * i}" for i, x in enumerate(fK)) + "]")
    print(f"   min rho_L^{k} = {val(hf, tt).min():.4f} > 0,  min [..] = {val(ff, tt).min():.4f} > 0")
    e = rng.normal(size=n); e /= np.linalg.norm(e); err = 0
    for _ in range(50):
        Q = np.linalg.qr(rng.normal(size=(n, n)))[0].T
        L = sphere_int(lambda x: val(hf, (x @ e) ** 2), Q[:k]) / k
        K = sphere_int(lambda x: kap(k) / kap(n - k) * val(ff, (x @ e) ** 2), Q[k:]) / (n - k)
        err = max(err, abs(L / K - 1))
    print(f"   definition on 50 random subspaces: max relative error {err:.1e}")
    # ratio = <h^{n/k}> / <f^{n/(n-k)}>^{(n-k)/k}, normalised means with density (1-t^2)^{(n-3)/2}
    Z = iv.mpf(1)
    if n == 5:
        Z = iv.mpf(2) / 3
    A = iv_integral(hL, n, k, n, N) / Z
    Bv = iv_integral(fK, n, n - k, n, N) / Z
    r = A / iv.exp(iv.log(Bv) * (n - k) / k)
    print(f"   |I_kK|/|I_kB_K| in [{float(r.a):.8f}, {float(r.b):.8f}]   -> {'COUNTEREXAMPLE PROVED' if r.a > 1 else 'not decided'}")


example(3, 2, [Fr(1), Fr(-3), Fr(7, 2)], 3000)
example(5, 3, [Fr(1), Fr(-3), Fr(7, 2)], 3000)
# ellipsoid control: rho_L^{-2} linear in t^2 gives ratio 1; here only a sanity check with a constant function
example(3, 2, [Fr(1), Fr(0)], 50)
