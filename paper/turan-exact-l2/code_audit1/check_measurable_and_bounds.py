# Curated by Paata Ivanisvili
# Paper audit 1 of turan-exact-l2: Lemma 6.1 (convexity, f'), Theorem 1.6 (b) and Corollary 1.7 (sublevel sets), the constants
# of (1.10) and (1.11), and the better upper bounds for A_4, A_5, A_6 in Section 7. Evidence only, except the last block, which
# is exact (polynomials in k with rational coefficients). Run time: a few seconds.
import numpy as np
from math import comb, factorial, sqrt
from mpmath import mp, mpf, legendre
mp.dps = 40
rng = np.random.default_rng(3)

def phi(n, d, T):
    if d == 0: return mpf(0)
    x = 2 * mpf(T) / mpf(d) - 1
    return mpf(d) / sum((2 * k + 1) * legendre(k, x) ** 2 for k in range(n))

print("Lemma 6.1: convexity of f(d)=phi(d,1), and f'(d) = (S1/S2)^2")
for n in range(1, 9):
    ds = [mpf(i) / 200 for i in range(0, 201)]
    f = [phi(n, d, 1) for d in ds]
    sec = min(f[i - 1] - 2 * f[i] + f[i + 1] for i in range(1, 200))
    d = mpf('0.37'); h = mpf(10) ** (-12)
    num = (phi(n, d + h, 1) - phi(n, d - h, 1)) / (2 * h)
    R = 2 / d - 1
    S1 = sum((2 * k + 1) * legendre(k, R) for k in range(n)); S2 = sum((2 * k + 1) * legendre(k, R) ** 2 for k in range(n))
    print("  n", n, "min second difference", mp.nstr(sec, 5), " f' error", mp.nstr(abs(num - (S1 / S2) ** 2), 3))

print("Theorem 1.6(b): min over sublevel sets of int_E|p|^2/(phi_2(|E|,T) max|p|^2); Corollary 1.7")
P2 = lambda x: 1 + 3 * x * x
worst = 10; worstc = 10
for trial in range(3000):
    T = 1.0
    y = 10 ** rng.uniform(-2, 1.5)
    t = np.linspace(0, T, 20001)
    beta = (rng.normal() + 1j * rng.normal() * (10 ** rng.uniform(-3, 0.5))) * 10 ** rng.uniform(-1.5, 1.5)
    p = np.cos(y * t) + beta * np.sin(y * t)
    a2 = np.abs(p) ** 2
    mx = a2.max()
    s = np.sort(a2)
    # smallest integral over sets of measure d: the bathtub principle
    cum = np.cumsum(s) * (T / len(t))
    idx = np.unique((np.array([0.002, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 0.99]) * len(t)).astype(int))
    for i in idx:
        d = (i + 1) * T / len(t)
        ph = d / P2(2 * T / d - 1)
        r = cum[i] / (ph * mx)
        worst = min(worst, r)
        sup_E = sqrt(s[i])
        if sup_E > 0:
            rc = (2 * T / d - 1) * sup_E / sqrt(mx)
            worstc = min(worstc, rc)
print("  min ratio (should be >= 1 up to the grid error):", worst, " Corollary 1.7:", worstc)

print("constants: c_k, 49/60")
for k in range(0, 8):
    print("  c_%d = %.6f" % (k, (2 * k + 1) * comb(2 * k, k) ** 2 / 16 ** k), end="")
print()
print("bounds for A_n: lower 4*2^(-1/(n-1)); upper (1.11); exact L2 function sup_r; factor of Makai and de Bruijn with (A.3) of [P]")
def Pmn(m, n): return sum(2 ** j * comb(m + j, j) for j in range(n))
for n in range(2, 13):
    low = 4 * 2 ** (-1 / (n - 1)); up = 4 * (49 / 60) ** (1 / (2 * (n - 1)))
    rs = [1 + 10 ** (i / 40) - 1 for i in range(0, 240)]
    L2 = max(float(sum((2 * k + 1) * legendre(k, 2 * mpf(r) - 1) ** 2 for k in range(n))) ** (1 / (2 * (n - 1))) / r for r in rs)
    # factor of Makai and de Bruijn: r in (1+(k-1)/(n-1), 1+k/(n-1)], m = k-1, sup at the left end
    cl = max(Pmn(k - 1, n) ** (1 / (n - 1)) / (1 + (k - 1) / (n - 1)) for k in range(1, 3000))
    cl_lim = 2 * (n - 1) / factorial(n - 1) ** (1 / (n - 1))
    print("  n=%2d  lower %.4f  (1.11) %.4f  L2 %.4f  classical %.4f (limit %.4f)" % (n, low, up, L2, cl, cl_lim))

print("exact: 2^(n-1)(k+n-2)^(n-1)/(n-1)! - P_{k-1,n} as a polynomial in k, smallest coefficient")
import sympy as sp
k = sp.symbols('k')
for n in range(3, 13):
    P = sum(2 ** j * sp.prod([k - 1 + i for i in range(1, j + 1)]) / sp.factorial(j) for j in range(n))
    R = sp.Rational(2 ** (n - 1), factorial(n - 1)) * (k + n - 2) ** (n - 1)
    print("  n=%2d  %s" % (n, min(sp.Poly(sp.expand(R - P), k).all_coeffs())))
