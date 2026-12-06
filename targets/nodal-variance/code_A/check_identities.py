"""Symbolic checks used in constructor_A.md.
(a) heat identity d/dt gamma_t = d^2/dx dy gamma_t for the bivariate standard Gaussian with correlation t (D=1; the D-dim
    density is a product over coordinates, so the identity sums over i);
(b) int_0^1 (a(1-t^2) + s t^2)^{-3/2} dt = 1/(a sqrt(s));
(c) Taylor coefficients of P_n(cos theta) up to theta^6 and the spectral moments m2, m4, m6, D4;
(d) Gegenbauer constants: 3 C^{5/2}_{n-2}(1)/C^{3/2}_{n-1}(1) = (nu^2-2)/4 and 5 C^{7/2}_{n-3}(1)/C^{5/2}_{n-2}(1) = (nu^2-6)/6.
"""
import sympy as sp

t, x, y = sp.symbols('t x y', real=True)
g = sp.exp(-(x**2 - 2*t*x*y + y**2) / (2*(1 - t**2))) / (2*sp.pi*sp.sqrt(1 - t**2))
print("(a) d_t g - d_x d_y g =", sp.simplify(sp.diff(g, t) - sp.diff(g, x, y)))

a, s = sp.symbols('a s', positive=True)
F = t / (a*sp.sqrt(a - (a - s)*t**2))
print("(b) d/dt antiderivative - integrand =", sp.simplify(sp.diff(F, t) - (a*(1 - t**2) + s*t**2)**sp.Rational(-3, 2)),
      "; value at 1:", sp.simplify(F.subs(t, 1)))

n, th, rho, lam = sp.symbols('n theta rho lambda', positive=True)
for nn in [3, 4, 7, 12]:
    P = sp.legendre(nn, sp.cos(th))
    ser = sp.series(P, th, 0, 8).removeO()
    L = nn*(nn + 1)
    a1 = -sp.Rational(L, 4)
    a2 = sp.Rational(L*(3*L - 2), 192)
    a3 = -sp.Rational(L*(5*L**2 - 10*L + 8), 11520)
    diff = sp.expand(ser - (1 + a1*th**2 + a2*th**4 + a3*th**6))
    print(f"(c) n={nn}: Taylor(P_n(cos th)) - (1 + a1 th^2 + a2 th^4 + a3 th^6) = {diff}")
lam = sp.symbols('lambda', positive=True)
m2 = sp.Rational(1, 2)
m4 = (3*lam - 2)/(8*lam)
m6 = (5*lam**2 - 10*lam + 8)/(16*lam**2)
print("    m0 m4 - m2^2 =", sp.factor(m4 - m2**2), "; m2 m6 - m4^2 =", sp.factor(m2*m6 - m4**2),
      "; D4 =", sp.factor((m4 - m2**2)*(m2*m6 - m4**2)))

nn = sp.symbols('n', positive=True, integer=True)
C = lambda lamb, m: sp.binomial(m + 2*lamb - 1, m)   # C^lambda_m(1)
r1 = sp.simplify(sp.expand_func(3*C(sp.Rational(5, 2), nn - 2)/C(sp.Rational(3, 2), nn - 1)))
r2 = sp.simplify(sp.expand_func(5*C(sp.Rational(7, 2), nn - 3)/C(sp.Rational(5, 2), nn - 2)))
print("(d)", sp.factor(r1), " vs (nu^2-2)/4 =", sp.factor((nn*(nn + 1) - 2)/4), ";", sp.factor(r2), " vs (nu^2-6)/6 =",
      sp.factor((nn*(nn + 1) - 6)/6))
for m in [5, 9]:
    print("    check d/dx C^{3/2}_m = 3 C^{5/2}_{m-1}:",
          sp.simplify(sp.diff(sp.gegenbauer(m, sp.Rational(3, 2), x), x) - 3*sp.gegenbauer(m - 1, sp.Rational(5, 2), x)),
          "; P_n' = C^{3/2}_{n-1}:", sp.simplify(sp.diff(sp.legendre(m + 1, x), x) - sp.gegenbauer(m, sp.Rational(3, 2), x)))
