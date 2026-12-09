"""R1 / R2 constants.

(a) Check |<e_0, f_k>|^2 = w_a w_b  (a=(l+k)/2, b=(l-k)/2, w_a = binom(2a,a)/4^a), where f_k are the
    eigenvectors of J_1 in V_l, by building J_1 = (J_+ + J_-)/2 in the J_3 basis.
(b) kappa_l = <e_0,(1+J_1^2)^{-1} e_0> = sum_{a+b=l} w_a w_b/(1+(a-b)^2); T_l = sqrt(1+l(l+1)) kappa_l.
    Exact rational values for l <= LMAX, analytic tail bound for l > LMAX.
(c) Funk constant c0 = inf_{l even} sqrt(1+l(l+1)) P_l(0)^2 = 2/pi (symbolic monotonicity proof).
"""
from fractions import Fraction
from math import comb, sqrt, pi, log, tanh, cosh, sinh
import numpy as np
import sympy as sp

LMAX = 200


def w(a):
    return Fraction(comb(2 * a, a), 4 ** a)


def kappa_exact(l):
    s = Fraction(0)
    for a in range(l + 1):
        b = l - a
        s += w(a) * w(b) / (1 + (a - b) ** 2)
    return s


def J1_matrix(l):
    ms = np.arange(-l, l + 1)
    n = 2 * l + 1
    Jp = np.zeros((n, n))
    for i, m in enumerate(ms[:-1]):
        Jp[i + 1, i] = sqrt(l * (l + 1) - m * (m + 1))
    return (Jp + Jp.T) / 2.0


print("(a) eigenvector overlaps vs w_a w_b")
maxerr = 0.0
for l in range(0, 31):
    J1 = J1_matrix(l)
    ev, V = np.linalg.eigh(J1)
    e0 = np.zeros(2 * l + 1); e0[l] = 1.0
    ov = (V.T @ e0) ** 2
    for k, val in zip(np.rint(ev).astype(int), ov):
        if (l + k) % 2 == 0:
            pred = float(w((l + k) // 2) * w((l - k) // 2))
        else:
            pred = 0.0
        maxerr = max(maxerr, abs(val - pred))
    kap_mat = e0 @ np.linalg.solve(np.eye(2 * l + 1) + J1 @ J1, e0)
    maxerr = max(maxerr, abs(kap_mat - float(kappa_exact(l))))
print("   max |overlap - w_a w_b| and |kappa(matrix) - kappa(formula)| over l<=30:", maxerr)

print("(b) T_l = sqrt(1+l(l+1)) kappa_l, exact for l <=", LMAX)
coth = cosh(pi / 2) / sinh(pi / 2)
best = (0, 0.0)
T = []
for l in range(LMAX + 1):
    k = kappa_exact(l)
    T2 = (1 + l * (l + 1)) * k * k  # exact rational T_l^2
    t = sqrt(float(T2))
    T.append(t)
    if t > best[1]:
        best = (l, t)
print("   max_{l<=%d} T_l = %.10f at l=%d" % (LMAX, best[1], best[0]))
print("   T_l for l=0..10:", ["%.6f" % x for x in T[:11]])
print("   T_l even l=50,100,150,200:", ["%.6f" % T[l] for l in (50, 100, 150, 200)])
print("   T_l odd  l=51,101,151,199:", ["%.6f" % T[l] for l in (51, 101, 151, 199)])
print("   coth(pi/2) = %.10f, tanh(pi/2) = %.10f" % (coth, tanh(pi / 2)))
bound = Fraction(11030, 10000)
ok = all((1 + l * (l + 1)) * kappa_exact(l) ** 2 <= bound ** 2 for l in range(LMAX + 1))
print("   exact check T_l <= 1.1030 for all l<=%d:" % LMAX, ok)
# even-l monotonicity (numerical, informative only)
ev_inc = all(T[l + 2] > T[l] for l in range(0, LMAX - 1, 2))
print("   T_l increasing along even l (l<=%d):" % LMAX, ev_inc)

tail = coth + (2 + log(2 * (LMAX + 1) + 1)) / (pi * (LMAX + 1 + 0.5))
print("   tail bound for l>%d: coth(pi/2) + (2+ln(2l+1))/(pi(l+1/2)) <= %.6f" % (LMAX, tail))
# sanity: tail-bound formula vs true T_l for some l (float)
for l in (300, 1000, 3000):
    kap = 0.0
    lw = [1.0]
    for a in range(1, l + 1):
        lw.append(lw[-1] * (2 * a - 1) / (2 * a))
    for a in range(l + 1):
        kap += lw[a] * lw[l - a] / (1 + (2 * a - l) ** 2)
    Tl = sqrt(1 + l * (l + 1)) * kap
    tb = coth + (2 + log(2 * l + 1)) / (pi * (l + 0.5))
    print("   l=%d: T_l=%.8f  tail-bound=%.8f  ok=%s" % (l, Tl, tb, Tl <= tb))
K = max(best[1], tail)
print("   => K := sup_l T_l <= %.6f ; sharp R1 constant 2*pi*sqrt(K) <= %.6f ; claimed C_X = %.6f" %
      (K, 2 * pi * sqrt(K), 4 * sqrt(pi * (2 * 2.6123753486854883 - 1))))

print("(c) Funk constant")
vals = []
for a in range(0, 400):
    l = 2 * a
    vals.append(sqrt(1 + l * (l + 1)) * float(w(a)) ** 2)
print("   s_a = sqrt(1+l(l+1)) P_l(0)^2, l=2a: first values", ["%.6f" % v for v in vals[:6]])
print("   min over a<400: %.8f ; 2/pi = %.8f ; decreasing: %s" %
      (min(vals), 2 / pi, all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))))
a = sp.symbols('a', nonnegative=True)
# f(a) = pi w_a^2 (a + 1/4 + 3/(32a+16)); f(a+1)/f(a) = ((2a+1)/(2a+2))^2 * N/D
N = a + sp.Rational(5, 4) + sp.Rational(3, 1) / (32 * a + 48)
D = a + sp.Rational(1, 4) + sp.Rational(3, 1) / (32 * a + 16)
expr = sp.together((2 * a + 1) ** 2 * N - (2 * a + 2) ** 2 * D)
num, den = sp.fraction(sp.factor(expr))
print("   f(a+1)/f(a) < 1  <=>  numerator < 0 (den>0). numerator =", sp.expand(num), "; den =", sp.factor(den))
poly = sp.Poly(sp.expand(-num), a)
print("   -numerator coefficients (all >= 0 => numerator<0 for a>=0):", poly.all_coeffs())
# sqrt(4a^2+2a+1) >= 2a + 1/2 + 3/(8(2a+1))
lhs = 4 * a ** 2 + 2 * a + 1 - (2 * a + sp.Rational(1, 2) + sp.Rational(3, 8) / (2 * a + 1)) ** 2
n2, d2 = sp.fraction(sp.factor(sp.together(lhs)))
print("   4a^2+2a+1 - (2a+1/2+3/(8(2a+1)))^2 =", sp.factor(n2), "/", sp.factor(d2))
print("   f(0) =", sp.pi * (sp.Rational(1, 4) + sp.Rational(3, 16)), "; lim f = 1 (Wallis) => f(a) >= 1 => s_a >= 2/pi")
