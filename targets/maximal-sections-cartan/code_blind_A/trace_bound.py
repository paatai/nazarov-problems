# Curated by Paata Ivanisvili
# The constant theta_m in  L(phi) <= theta_m * E|grad phi|^2 / n  for odd invariant phi = sum_{j odd} a_j Q_j(s) (exact rational arithmetic).
#   Q_j = C_j^(m/2)/C_j^(m/2)(1) (harmonic of degree 3j on S^n, n = 3m+1; also the zonal harmonic of degree j on S^(m+1)),
#   beta_j = P'_{3j}(0), P_k the Legendre polynomial of S^n,  nu_j = E Q_j^2 = 1/dim H_j(R^(m+2)),
#   E|grad Q_j|^2/n = 9 j (j+m) nu_j/n =: e_j,   psi = m_phi = sum a_j beta_j Q_j = sum psi_i s^i,
#   L(phi) = E psi^2 - l_m(psi^2),   l_m(w) = sum_k g_k w_{2k},  g_k = (-m/2)_k/(1/2)_k,  w = sum w_{2k} s^(2k).
# |psi_i|^2 <= A_i * E|grad phi|^2/n with A_i = sum_j beta_j^2 q_{j,i}^2/e_j, q_{j,i} = coefficient of s^i in Q_j.
from fractions import Fraction as Fr
from math import comb, factorial, sqrt, pi
import sympy as sp


def poch(a, k):
    r = Fr(1)
    for i in range(k):
        r *= a + i
    return r


def beta2(m, j):
    k = 3 * j
    if m == 1:                                   # P'_k(0) = -2 P^Leg_{k+1}(0)
        M = (k + 1) // 2
        return 4 * Fr(comb(2 * M, M), 4 ** M) ** 2
    lam = 3 * m // 2
    num = 1
    for i in range(1, 2 * lam, 2):
        num *= i
    den = 1
    for r in range(1, lam):
        den *= k + 2 * r
    return Fr(num, den) ** 2


def nu(m, j):
    return Fr(factorial(j) * factorial(m), (2 * j + m) * factorial(j + m - 1))


def q(m, j, i):
    if i > j or (i + j) % 2:
        return Fr(0)
    l = (j - i) // 2
    return (-1) ** l * 2 ** i * poch(Fr(m, 2), j - l) / (factorial(l) * factorial(i)) * factorial(j) / poch(Fr(m), j)


def e(m, j):
    return Fr(9 * j * (j + m), 3 * m + 1) * nu(m, j)


# consistency: beta_j from the Gegenbauer polynomial itself
for m in (1, 2, 4, 8):
    x = sp.symbols('x')
    for j in (1, 3):
        P = sp.gegenbauer(3 * j, sp.Rational(3 * m, 2), x)
        b = sp.diff(P, x).subs(x, 0) / P.subs(x, 1)
        assert sp.Rational(beta2(m, j).numerator, beta2(m, j).denominator) == b ** 2
        Q = sp.Poly(sp.gegenbauer(j, sp.Rational(m, 2), x) / sp.gegenbauer(j, sp.Rational(m, 2), 1), x)
        for i in (1, 3):
            assert sp.Rational(q(m, j, i).numerator, q(m, j, i).denominator) == Q.coeff_monomial(x ** i)

g = {m: [poch(Fr(-m, 2), k) / poch(Fr(1, 2), k) for k in range(m // 2 + 1)] for m in (2, 4, 8)}
print('g_k:', {m: [str(v) for v in g[m]] for m in g})

# m = 1: int_0^1 (P_j/s)^2 ds = 1, so L <= trace: theta_1 = sum beta_j^2 (1 + nu_j)/e_j = (8/9) sum beta_j^2/j,
# beta_j^2 < 8/(pi (3j+1)) (central binomial coefficient), sum over odd j >= J of 1/j^2 < 1/J^2 + 1/(2J)
J = 201
s = sum(beta2(1, j) * (1 + nu(1, j)) / e(1, j) for j in range(1, J, 2))
tail = 8 / 9 * 8 / (3 * pi) * (1 / J ** 2 + 1 / (2 * J))
print('m = 1: theta <= %.6f (partial sum %.6f, tail %.1e)' % (float(s) + tail, float(s), tail))

# m even: t_j^(i) = beta_j^2 q_{j,i}^2/e_j is a rational function of j; j^2 t_j is decreasing for j >= J (checked: the polynomial
# numerator of j^2 t_j - (j+2)^2 t_{j+2}, written in x = j - J, has only non-negative coefficients), so the tail is < J^2 t_J (1/J^2 + 1/(2J))
X = sp.symbols('X', nonnegative=True)


def t_sym(m, i, jj):
    lam = 3 * m // 2
    num = sp.Integer(1)
    for r in range(1, 2 * lam, 2):
        num *= r
    b = num / sp.prod([3 * jj + 2 * r for r in range(1, lam)])
    h = m // 2
    qq = 2 ** i * sp.prod([(jj - i) / 2 + r for r in range(1, i + h)]) / sp.factorial(h - 1) / sp.factorial(i) \
        * sp.factorial(m - 1) / sp.prod([jj + r for r in range(1, m)])
    N = (2 * jj + m) * sp.prod([jj + r for r in range(1, m)]) / sp.factorial(m)
    return b ** 2 * qq ** 2 * N * (3 * m + 1) / (9 * jj * (jj + m))


for m in (2, 4, 8):
    A = {}
    J = 41
    for i in range(1, m, 2):
        for j in (J, J + 2):
            v = t_sym(m, i, sp.Integer(j))
            w = beta2(m, j) * q(m, j, i) ** 2 / e(m, j)
            assert sp.Rational(w.numerator, w.denominator) == v
        f = sp.together((X + J) ** 2 * t_sym(m, i, X + J) - (X + J + 2) ** 2 * t_sym(m, i, X + J + 2))
        nume, deno = sp.fraction(f)
        assert all(c >= 0 for c in sp.Poly(nume, X).all_coeffs()) and all(c >= 0 for c in sp.Poly(deno, X).all_coeffs())
        part = sum(beta2(m, j) * q(m, j, i) ** 2 / e(m, j) for j in range(1, J, 2))
        tJ = beta2(m, J) * q(m, J, i) ** 2 / e(m, J)
        A[i] = float(part) + float(tJ) * J ** 2 * (1 / J ** 2 + 1 / (2 * J))
    A0 = float(max(beta2(m, j) * nu(m, j) / e(m, j) for j in range(1, J, 2)))      # = max n beta_j^2/(9 j (j+m)), decreasing in j
    # -l_m(psi^2) = -sum_k g_k sum_{a+b=2k} psi_a psi_b <= sum_k |g_k| sum sqrt(A_a A_b); the term with g_1 < 0 is |g_1| psi_1^2
    B = sum(abs(float(g[m][k])) * sum(sqrt(A[a] * A[2 * k - a]) for a in range(1, 2 * k, 2)) for k in range(1, m // 2 + 1))
    print('m = %d: A_i = %s,  E psi^2 part %.6f,  theta <= %.6f' % (m, {i: float('%.3e' % A[i]) for i in A}, A0, A0 + B))
