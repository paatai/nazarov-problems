# Curated by Paata Ivanisvili
"""Section 25.1: tail kernels, in exact rational arithmetic.
(a) Delta^2 of sum a_j t^j; (b) coefficient comparison for the basic kernel, k=10,12,14; (c) the corrected kernels N0=126, 155."""
import sys
from fractions import Fraction as Fr
from math import comb, factorial
import sympy as sp
n, j = sp.symbols('n j')
l = lambda m: m * (m + n - 2)
# a_{j+2}/a_j=(j+1)/(j+2), a_{j+4}/a_j=(j+1)(j+3)/((j+2)(j+4))
coef = l(j) ** 2 - (j + 1) / (j + 2) * (j + 2) * (j + 1) * (l(j) + l(j + 2)) + (j + 1) * (j + 3) / ((j + 2) * (j + 4)) * (j + 4) * (j + 3) * (j + 2) * (j + 1)
assert sp.simplify(coef - ((1 - (n - 4) * j) ** 2 - 2 * (n - 4) * (j + 1) ** 2)) == 0
N, J = sp.symbols('N J', positive=True)        # N=n-4
assert sp.expand((1 - N * J) ** 2 - 2 * N * (J + 1) ** 2 - N * (N - 2) * J ** 2) == sp.expand(-6 * N * J + 1 - 2 * N)
# nonnegativity for J>=10, N>=86:  (NJ-1)^2 >= 2N(J+1)^2
assert all((M * k - 1) ** 2 >= 2 * M * (k + 1) ** 2 for M in range(86, 400) for k in range(10, 80, 2))
print("ok: coefficient {(1-(n-4)j)^2-2(n-4)(j+1)^2}, and 0<=.. <=(n-4)(n-6)j^2 (difference -6(n-4)j+1-2(n-4)<0)")
wp = lambda k: Fr(k * k * comb(k, k // 2), 2 ** k)


def poch(a, i):
    r = Fr(1)
    for m in range(i):
        r *= a + m
    return r


for k in (10, 12, 14):
    # induction: c_i=(5/2)_{i-1}/i! (i/4+3/2); c_{i+1}/c_i >= w'_{k+2i+2}/w'_{k+2i}=(1+2/m)(1+1/m)|_{m=k+2i}
    i = sp.symbols('i', nonnegative=True)
    r1 = (i + sp.Rational(3, 2)) / (i + 1) * ((i + 1) / 4 + sp.Rational(3, 2)) / (i / 4 + sp.Rational(3, 2))
    m = k + 2 * i
    diff = sp.fraction(sp.together(r1 - (1 + 2 / m) * (1 + 1 / m)))
    assert all(c >= 0 for c in sp.Poly(sp.expand(diff[0]), i).all_coeffs()) and all(c >= 0 for c in sp.Poly(sp.expand(diff[1]), i).all_coeffs())
print("ok: coefficients of (1-3s/4)(1-s)^{-5/2} dominate w'_{k+2i}/w'_k for all i (k=10,12,14, by induction)")

# (c) N0=126
i = sp.symbols('i')
for ii in range(0, 60):
    d = poch(Fr(3, 2), ii) / factorial(ii) * (1 + Fr(13 * ii, 150) - Fr(3 * ii, 10 * ii + 5))
    # series coefficient of (1-1.17 s+.30 s^2)(1-s)^{-5/2}
    c = lambda q: poch(Fr(5, 2), q) / factorial(q) if q >= 0 else Fr(0)
    assert d == c(ii) - Fr(117, 100) * c(ii - 1) + Fr(30, 100) * c(ii - 2)
    diff = (d - wp(10 + 2 * ii) / wp(10)) / Fr(comb(2 * ii, ii), 4 ** ii)
    q = Fr(ii * (34 * ii ** 5 + 1183 * ii ** 4 + 7650 * ii ** 3 + 14705 * ii ** 2 - 544 * ii - 15468), 3150 * (ii + 1) * (ii + 2) * (ii + 3) * (ii + 4))
    assert diff == q and q >= 0
print("ok: d_i and the closed form of d_i - w'_{10+2i}/w'_10; nonnegative (i<60 checked, polynomial has positive leading part)")


def multipliers(N0, c, dcoef, top=20):
    """normalized multiplier in degree 2i of N0^-5 sum_{j<=top} b_j (N0 s)^j, s=t^2 (formula of the text, re-derived below)"""
    b = [Fr(x) for x in c] + [dcoef(q) * Fr(1, N0 ** q) for q in range(0, top - 4)]
    out = []
    for ii in range(5):
        tot = Fr(0)
        for jj in range(ii, top + 1):
            pr = Fr(factorial(2 * jj), factorial(2 * ii) * 2 ** (jj - ii) * factorial(jj - ii))
            for ll in range(2 * ii, ii + jj):
                pr *= Fr(N0, N0 + 2 * ll)
            tot += b[jj] * pr
        out.append(tot)
    return out


# independent check of the multiplier formula: projection of t^{2j} on degree 2i relative to that of t^{2i}
def zonal_ratio(N0, jj, ii):
    """coefficient of the degree-2i Gegenbauer component of t^{2jj} divided by that of t^{2ii}, by the recurrence from Delta"""
    # t^m component c_{m,k}: Delta t^m = m(m-1)t^{m-2}-m(m+N0-2)t^m => c_{m,k}(m(m+N0-2)-k(k+N0-2)) = m(m-1)c_{m-2,k}
    k = 2 * ii; val = Fr(1)
    for m in range(k + 2, 2 * jj + 1, 2):
        val *= Fr(m * (m - 1), m * (m + N0 - 2) - k * (k + N0 - 2))
    return val


for N0 in (126, 155):
    for ii in range(5):
        for jj in range(ii, 12):
            pr = Fr(factorial(2 * jj), factorial(2 * ii) * 2 ** (jj - ii) * factorial(jj - ii))
            for ll in range(2 * ii, ii + jj):
                pr *= Fr(N0, N0 + 2 * ll)
            assert pr == zonal_ratio(N0, jj, ii) * Fr(N0) ** (jj - ii), (N0, ii, jj)
print("ok: multiplier formula agrees with the recurrence from the Laplacian")
c126 = [Fr(x, 10 ** 7) for x in (-2611183890, 30288395446, -25522178147, 6125890545, -494390536)]
m126 = multipliers(126, c126, lambda q: poch(Fr(3, 2), q) / factorial(q) * (1 + Fr(13 * q, 150) - Fr(3 * q, 10 * q + 5)))
print("N0=126 multipliers (degrees 0,2,4,6,8):", [float(x) for x in m126])
assert all(a > b for a, b in zip(m126, (178, 1, 22, 1, 7)))
c155 = [Fr(x, 10 ** 3) for x in (-230045, 3015950, -2604016, 628559, -50478)]
dc = lambda q: poch(Fr(5, 2), q) / factorial(q) - (Fr(3, 4) * poch(Fr(5, 2), q - 1) / factorial(q - 1) if q else 0)
for q in range(20):
    assert dc(q) == poch(Fr(3, 2), q) / factorial(q) * Fr(q + 6, 6)       # b_j = (3/2)_{j-5}/(j-5)! (j+1)/6
m155 = multipliers(155, c155, dc)
print("N0=155 multipliers:", [float(x) for x in m155])
assert all(a > b for a, b in zip(m155, (178, Fr(452, 1000), 30, Fr(1438, 1000), Fr(825, 100))))
# absolute bounds: polynomials in z=sqrt(1-s) on [0,1]
z = sp.symbols('z')


def positive(P):
    P = sp.Poly(sp.expand(P), z)
    while P.eval(1) == 0:
        P = sp.Poly(sp.quo(P, sp.Poly(1 - z, z)), z)
    while P.eval(0) == 0:
        P = sp.Poly(sp.quo(P, sp.Poly(z, z)), z)
    return P.eval(sp.Rational(1, 2)) > 0 and sp.count_roots(P, 0, 1) == 0


for N0, c, F5, e, aff in ((126, c126, lambda s: 1 - sp.Rational(117, 100) * s + sp.Rational(30, 100) * s ** 2, 4, (280, 900)), (155, c155, lambda s: 1 - sp.Rational(3, 4) * s, 5, (300, 1100))):
    s = 1 - z ** 2
    cc = sum(sp.Rational(x.numerator, x.denominator) * (N0 * s) ** q for q, x in enumerate(c))
    for sg in (1, -1):
        # N0^5 z^5 [ F (1-(1-s)^e)^3 + aff - sg*(F + corr) ] >= 0
        P = (aff[0] + aff[1] * N0 * s - sg * cc) * z ** 5 + (N0 * s) ** 5 * F5(s) * ((1 - z ** (2 * e)) ** 3 - sg)
        assert positive(P), (N0, sg)
print("ok: |F_c| <= F[1-(1-s)^e]^3+affine for both corrected kernels (no root of the four polynomials in [0,1])")
