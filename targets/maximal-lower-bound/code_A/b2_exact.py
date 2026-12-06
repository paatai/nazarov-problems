"""Exact values of B_2(p) = 1 + int_0^1 s^(p-2) ((3-2s)/(2-s))^p ds for integer p (sympy),
written as A - C log 2 with rational A, C, and compared with (p/(p-1))^2 (50-digit evaluation of
the exact expression).  Used in constructor_A.md, Corollary II.6."""
import sympy as sp

s = sp.symbols('s', positive=True)
for p in range(2, 8):
    val = sp.expand(sp.expand_log(1 + sp.integrate(s ** (p - 2) * ((3 - 2 * s) / (2 - s)) ** p, (s, 0, 1)),
                                  force=True))
    C = -val.coeff(sp.log(2))
    A = sp.simplify(val + C * sp.log(2))
    assert A.is_Rational and C.is_Rational
    prod = sp.Rational(p, p - 1) ** 2
    diff = sp.N(A - C * sp.log(2) - prod, 50)
    print('p=%d  B2 = %s - %s*log(2) = %.12f   (p/(p-1))^2 = %.12f   B2 - (p/(p-1))^2 = %.3e'
          % (p, A, C, float(sp.N(A - C * sp.log(2), 50)), float(prod), float(diff)))
