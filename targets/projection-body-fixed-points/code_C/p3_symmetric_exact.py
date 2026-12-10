"""Exact sign analysis of the S_3-symmetric finite (P_3) system (s_i = 1).
After (A) and (L), the (D) residual  Dres = c z - RHS_D  becomes a rational function of (w, a, d); we expand
A^2 * 4 * Dres (z eliminated through (L)) as a polynomial and inspect coefficient signs.
"""
import sympy as sp

w, a, d = sp.symbols('w a d', positive=True)
zeta = a + d
A = a + 8 * w + 4
z = (4 * w ** 2 + a * w + 4 * zeta * w / A - d) / 4
nu = z + w
sigma = 4 * zeta / A + 8 * nu + A
Dres = 4 * A * sigma * z - (sigma ** 2 * a - 16 * zeta + 32 * sigma * nu * w + 64 * nu ** 2)
P = sp.expand(sp.cancel(Dres * A ** 2 * 16))
poly = sp.Poly(P, w, a, d)
pos = [(m, c) for m, c in zip(poly.monoms(), poly.coeffs()) if c > 0]
neg = [(m, c) for m, c in zip(poly.monoms(), poly.coeffs()) if c < 0]
print("number of monomials", len(poly.monoms()), "positive", len(pos), "negative", len(neg))
print("positive monomials (w,a,d exponents):", pos)
print("total degree", poly.total_degree())
# Substitute z as a free variable via d = 4w^2 + a w + 4 zeta w/A - 4z  is implicit; instead use (w, a, z) with d eliminated
zz = sp.symbols('z', positive=True)
# (L): 4 z = 4 w^2 + a w + 4 (a + d) w / A - d   ->  d (1 - 4w/A) = 4w^2 + a w + 4 a w / A - 4 z
dsol = sp.solve(sp.Eq(4 * zz, 4 * w ** 2 + a * w + 4 * (a + d) * w / A - d), d)[0]
print("d in terms of (w,a,z):", sp.simplify(dsol))
nu2 = zz + w
zeta2 = a + dsol
sigma2 = 4 * zeta2 / A + 8 * nu2 + A
Dres2 = 4 * A * sigma2 * zz - (sigma2 ** 2 * a - 16 * zeta2 + 32 * sigma2 * nu2 * w + 64 * nu2 ** 2)
P2 = sp.factor(sp.cancel(Dres2))
print("Dres in (w,a,z):", P2)
num, den = sp.fraction(sp.cancel(Dres2))
numP = sp.Poly(sp.expand(num), w, a, zz)
print("den:", sp.factor(den))
print("numerator monomials:", len(numP.monoms()), "positive coeffs:",
      [(m, c) for m, c in zip(numP.monoms(), numP.coeffs()) if c > 0])
