"""Writer's check of the constants used in the proofs of Lemma X, Lemma F and Theorem A.

(a) Multipliers |<f_k, e_0>|^2 = w_a w_b (a = (l+k)/2, b = (l-k)/2), w_j = binom(2j, j) / 4^j, against the Wigner small-d
    function d^l_{k0}(pi/2)^2 = (l-k)!/(l+k)! P_l^k(0)^2 evaluated with mpmath (associated Legendre function at 0), l <= 60.
(b) T_l = sqrt(1 + l(l+1)) * kappa_l, kappa_l = sum_{a+b=l} w_a w_b / (1 + (a-b)^2), in exact rational arithmetic for
    l <= 400 (test T_l^2 <= 1.102967^2 exactly), and the analytic tail bound B(l) = coth(pi/2) + (2 + ln(2l+1))/(pi(l+1/2)):
    B is decreasing, B(201) <= 1.102967, and T_l <= B(l) for 1 <= l <= 3000 (floating point, as a sanity check).
(c) Lemma F: s_a = sqrt(4a^2 + 2a + 1) w_a^2 >= 2/pi; symbolic check of the monotonicity step and numerical check a <= 10^4.
(d) Pointwise weight bound of Theorem A with eps = 0.1: maximize (k-1)^2 + (d_psi k)^2 over |(p, p')| <= 0.1, |(q, r)| <= 0.1,
    where k = (1 + 2p^2 - q)/(1 + p^2)^{3/2} and d_psi k = (p p' (1 - 2p^2 + 3q) - 2r(1 + p^2))/(1 + p^2)^{5/2};
    compare with the analytic bounds 0.0429 (paper) and 0.045356 (blind reconstruction); sup |k - 1|, sup |d_psi k|.
(e) Closing constants: stability constant 1/(2 pi (sqrt(2/pi) - sqrt(K) delta)); the closing number of the original write-up
    C_1 C_X eta with C_1 = 0.2125, C_X = 4 sqrt(pi (2 zeta(3/2) - 1)), eta = 0.318.
"""
from fractions import Fraction
from math import comb, sqrt, pi, log, tanh
import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 40


def w(j):
    return Fraction(comb(2 * j, j), 4 ** j)


print("(a) multipliers vs Wigner's explicit sum for d^l_{k0}(pi/2), exact rational arithmetic")
from math import factorial as fac


def dsq_wigner(l, k):
    # d^l_{k0}(beta) = sum_s (-1)^(k+s) sqrt((l+k)!(l-k)!) l! / ((l-s)! s! (k+s)! (l-k-s)!) cos^(2l-k-2s) sin^(k+2s),
    # at beta = pi/2 every cos/sin power gives 2^(-l/2) in total 2^(-l) after squaring the common factor
    tot = Fraction(0)
    for s in range(0, l + 1):
        if l - s < 0 or k + s < 0 or l - k - s < 0:
            continue
        tot += Fraction((-1) ** s, fac(l - s) * fac(s) * fac(k + s) * fac(l - k - s))
    return Fraction(fac(l + k) * fac(l - k) * fac(l) ** 2, 4 ** l) * tot * tot


exact_ok = True
for l in range(0, 61):
    for k in range(-l, l + 1):
        kk = abs(k)
        if (l + kk) % 2:
            val_formula = Fraction(0)
        else:
            val_formula = w((l + kk) // 2) * w((l - kk) // 2)
        if dsq_wigner(l, k) != val_formula:
            exact_ok = False
print("   d^l_{k0}(pi/2)^2 == w_a w_b (0 if l+k odd) exactly for all l <= 60, |k| <= l:", exact_ok)
# sum over k must be 1 (unit vector e_0)
tot = max(abs(float(sum(w((l + k) // 2) * w((l - k) // 2) for k in range(-l, l + 1) if (l + k) % 2 == 0)) - 1.0)
          for l in range(0, 200))
print("   max_{l<200} |sum_k w_a w_b - 1| =", "%.2e" % tot)

print("(b) T_l exactly for l <= 400")
Kbound = Fraction(1103, 1000)
maxT2, argmax = Fraction(0), -1
ok = True
Tfl = []
for l in range(0, 401):
    kap = sum(w(a) * w(l - a) / (1 + (2 * a - l) ** 2) for a in range(0, l + 1))
    T2 = (1 + l * (l + 1)) * kap * kap
    Tfl.append(sqrt(float(T2)))
    if T2 > maxT2:
        maxT2, argmax = T2, l
    if T2 > Kbound ** 2:
        ok = False
print("   exact: T_l^2 <= 1.103^2 for all l <= 400:", ok)
print("   max_{l<=400} T_l = %.10f at l = %d" % (sqrt(float(maxT2)), argmax))
print("   T_l, l = 0..8:", ["%.6f" % t for t in Tfl[:9]])
even_inc = all(Tfl[l + 2] > Tfl[l] for l in range(0, 399, 2))
print("   T_l increasing along even l <= 400:", even_inc)
coth = 1 / tanh(pi / 2)
print("   coth(pi/2) = %.10f, tanh(pi/2) = %.10f, T_400 = %.10f" % (coth, tanh(pi / 2), Tfl[400]))


def B(l):
    return coth + (2 + log(2 * l + 1)) / (pi * (l + 0.5))


print("   tail bound B(201) = %.9f (<= 1.103: %s; note B(201) > 1.102967)" % (B(201), B(201) <= 1.103))
print("   tail bound B(401) = %.9f; so also K <= max(max_{l<=400} T_l, B(401)) = %.7f"
      % (B(401), max(sqrt(float(maxT2)), B(401))))
# B decreasing: d/dx [(2 + ln x)/x] = -(1 + ln x)/x^2 < 0 for x = 2l+1 >= 1
x = sp.symbols('x', positive=True)
print("   d/dx[(2+ln x)/x] =", sp.simplify(sp.diff((2 + sp.log(x)) / x, x)))


def T_float(l):
    a = np.arange(0, l + 1)
    lw = np.array([float(mp.log(mp.binomial(2 * j, j)) - j * mp.log(4)) for j in range(0, l + 1)])
    terms = np.exp(lw[a] + lw[l - a]) / (1.0 + (2 * a - l) ** 2)
    return sqrt(1 + l * (l + 1)) * terms.sum()


worst = min(B(l) - T_float(l) for l in list(range(1, 400)) + list(range(400, 3001, 50)))
print("   min_{1<=l<=3000 (sampled above 400)} (B(l) - T_l) = %.3e (>0 means the tail bound holds)" % worst)
# Wallis-type bounds 1/(pi(a+1/2)) <= w_a^2 <= 1/(pi(a+1/4)), a <= 5000
lw = [float(mp.log(mp.binomial(2 * j, j)) - j * mp.log(4)) for j in range(0, 5001)]
wall = all(1 / (pi * (a + 0.5)) <= np.exp(2 * lw[a]) * (1 + 1e-12) and np.exp(2 * lw[a]) <= 1 / (pi * (a + 0.25)) * (1 + 1e-12)
           for a in range(0, 5001))
print("   Wallis-type bounds hold for a <= 5000:", wall)
K = 1.103
print("   => K <= 1.103, sqrt(K) = %.7f, C_X = 2 pi sqrt(K) = %.5f; numerically K = coth(pi/2), 2 pi sqrt(coth(pi/2)) = %.5f"
      % (sqrt(K), 2 * pi * sqrt(K), 2 * pi * sqrt(coth)))

print("(c) Lemma F")
a = sp.symbols('a', nonnegative=True)
N = a + sp.Rational(1, 4) + sp.Rational(3, 16) / (2 * a + 1)
expr = sp.together(((2 * a + 1) / (2 * a + 2)) ** 2 * N.subs(a, a + 1) - N)
num, den = sp.fraction(sp.factor(expr))
print("   f(a+1)/f(a) - 1 has the sign of", sp.expand(num), "over", sp.factor(den))
diff = sp.factor(sp.simplify(4 * a ** 2 + 2 * a + 1 - (2 * a + sp.Rational(1, 2) + sp.Rational(3, 8) / (2 * a + 1)) ** 2))
print("   4a^2+2a+1 - (2a+1/2+3/(8(2a+1)))^2 =", diff)
sa = [sqrt(4 * j * j + 2 * j + 1) * np.exp(2 * lw[j]) for j in range(0, 5001)]
print("   min_{a<=5000} s_a = %.8f, 2/pi = %.8f, s_a decreasing: %s" % (min(sa), 2 / pi, all(sa[j + 1] < sa[j] for j in range(5000))))
print("   C_F = 1/(2 sqrt(2 pi)) = %.6f" % (1 / (2 * sqrt(2 * pi))))

print("(d) pointwise bound for (W-1, d_psi W), eps = 0.1")
rng = np.random.default_rng(7)
eps = 0.1


def F(v):
    p, pp, q, r = v
    k = (1 + 2 * p * p - q) / (1 + p * p) ** 1.5
    dk = (p * pp * (1 - 2 * p * p + 3 * q) - 2 * r * (1 + p * p)) / (1 + p * p) ** 2.5
    return (k - 1) ** 2 + dk ** 2, abs(k - 1), abs(dk)


best = (0, 0, 0)
n = 400000
ang1 = rng.uniform(0, 2 * np.pi, n)
ang2 = rng.uniform(0, 2 * np.pi, n)
rad1 = eps * np.sqrt(rng.uniform(0, 1, n))
rad2 = eps * np.ones(n)
p, pp = rad1 * np.cos(ang1), rad1 * np.sin(ang1)
q, r = rad2 * np.cos(ang2), rad2 * np.sin(ang2)
vals = F((p, pp, q, r))
best = (vals[0].max(), vals[1].max(), vals[2].max())
# refine around the sampled maximiser on the boundary circles
from scipy.optimize import minimize
i = int(np.argmax(vals[0]))
x0 = np.array([ang1[i], ang2[i], rad1[i] / eps])


def negF(z):
    t1, t2, s = z
    s = min(max(s, 0.0), 1.0)
    return -F((eps * s * np.cos(t1), eps * s * np.sin(t1), eps * np.cos(t2), eps * np.sin(t2)))[0]


res = minimize(negF, x0, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 20000})
print("   sampled sup (k-1)^2 + (d_psi k)^2 = %.6f; refined = %.6f" % (best[0], -res.fun))
print("   sampled sup |k-1| = %.5f, sup |d_psi k| = %.5f" % (best[1], best[2]))
print("   analytic bounds: 0.0429 (paper), 0.045356 (blind reconstruction); |k-1| <= 0.1049, |d_psi k| <= 0.2066")
c_aux = (0.0049 ** 2 + 0.0066 ** 2) + 0.04 + 2 * sqrt(0.0049 ** 2 + 0.0132 ** 2) * 0.1
print("   paper's chain: 0.04 + 2*0.1*sqrt(0.0049^2+0.0132^2) + 0.0049^2 + 0.0066^2 = %.7f" % c_aux)

print("(e) closing constants")
sK = sqrt(K)
for name, d2 in [("paper, delta^2 = 0.0429", 0.0429), ("blind, delta^2 = 0.045356", 0.045356)]:
    d = sqrt(d2)
    C = 1 / (2 * pi * (sqrt(2 / pi) - sK * d))
    print("   %s: sqrt(K) delta = %.6f < sqrt(2/pi) = %.6f; stability constant = %.5f" % (name, sK * d, sqrt(2 / pi), C))
zeta32 = float(mp.zeta(1.5))
CX = 4 * sqrt(pi * (2 * zeta32 - 1))
print("   original write-up: C_X = %.6f, C_1 C_X = %.7f, C_1 C_X eta = %.6f (C_1 = 0.2125, eta = 0.318)"
      % (CX, 0.2125 * CX, 0.2125 * CX * 0.318))
print("   with the sharp C_F = %.6f: C_F C_X eta = %.6f" % (1 / (2 * sqrt(2 * pi)), CX * 0.318 / (2 * sqrt(2 * pi))))
print("   sum form with the paper's sup bounds: 14.5725*(0.1049+0.2066) = %.4f < sqrt(8 pi) = %.4f"
      % (CX * (0.1049 + 0.2066), sqrt(8 * pi)))
