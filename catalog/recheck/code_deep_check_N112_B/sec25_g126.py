# Curated by Paata Ivanisvili
"""Section 25.2: the three functions g are increasing and convex in y>=0; for N0=126: y(log g)'>=.8+4.2/(1+y) and g(y)/y^8 decreasing."""
import sympy as sp
y = sp.symbols('y', nonnegative=True)
u = sp.symbols('u', nonnegative=True)


def nonneg(expr):
    """rational expression >=0 for y>=0: factor powers of y, count positive roots"""
    num, den = sp.fraction(sp.together(sp.factor(expr)))
    num, den = sp.Poly(sp.expand(num), y), sp.Poly(sp.expand(den), y)
    assert all(c >= 0 for c in den.all_coeffs()) or all(c <= 0 for c in den.all_coeffs())
    if den.LC() < 0:
        num = -num
    if num.is_zero:
        return True
    while num.eval(0) == 0:
        num = sp.Poly(sp.quo(num, sp.Poly(y, y)), y)
    return num.LC() > 0 and num.eval(0) > 0 and sp.count_roots(num, 0, None) == 0


g126 = y ** 5 * (100 + 83 * y + 13 * y ** 2) / (100 * (1 + y) ** 5) * (1 - (1 + y) ** -4) ** 3
g155 = y ** 5 * (1 + y / 4) / (1 + y) ** 4 * (1 - (1 + y) ** -5) ** 3
for name, g in (("126", g126), ("155", g155)) + tuple(("k=%d" % k, y ** (k // 2) * (1 + y / 4) / (1 + y) ** (k // 2 - 1)) for k in (10, 12, 14)):
    assert nonneg(sp.diff(g, y)) and nonneg(sp.diff(g, y, 2)), name
    print("g for", name, "increasing and convex")
ld = lambda g: sp.together(y * sp.diff(g, y) / g)
assert nonneg(sp.simplify(ld(g126) - sp.Rational(8, 10) - sp.Rational(42, 10) / (1 + y))); print("N0=126: y(log g)' >= .8+4.2/(1+y)")
assert nonneg(sp.simplify(8 - ld(g126))) and nonneg(sp.simplify(8 - ld(g155))); print("g/y^8 decreasing for both corrected kernels")
for k in (10, 12, 14):
    gb = y ** (k // 2) * (1 + y / 4) / (1 + y) ** (k // 2 - 1)
    assert nonneg(sp.simplify(ld(gb) - 1 - sp.Rational(k // 2 - 1) / (1 + y))) and nonneg(sp.simplify(sp.Rational(k, 2) - ld(gb)))
print("basic kernels: y(log g)' >= 1+(k/2-1)/(1+y) and g/y^{k/2} decreasing")
assert sp.sqrt(sp.Rational(26, 10) * 84 / 10) * 2 + 11 > 3 * (1 + sp.Rational(529, 100))
