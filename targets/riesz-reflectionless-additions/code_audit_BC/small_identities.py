# Curated by Paata Ivanisvili
# (a) sigma = 2: -Im A_l/xi = 2(d-4)[xi^2 + l(l+d-2) + (d-2)];  (b) P_l ~ sigma tau/eta;
# (c) constant field of t_+^{beta/2}: Gamma identity;  (d) algebra of Step 2.
import sympy as sp, numpy as np
xi, l, d = sp.symbols('xi l d', real=True)
A = (l-sp.I*xi)*(l+2-sp.I*xi)*(l+d-2+sp.I*xi)*(l+d-4+sp.I*xi)
print("(a)", sp.simplify(-sp.im(sp.expand(A))/xi - 2*(d-4)*(xi**2+l*(l+d-2)+d-2)))
from phase_checks import P
for (s, dd, L) in ((3.7, 9, 0), (6.2, 14, 1), (11, 20, 2)):
    sg, ta = (dd+1-s)/2, (s-1)/2
    print("(b)", [float(P(L/2, sg, ta, e)*e/(sg*ta)) for e in (1e2, 1e3, 1e4)])
from mpmath import gamma, mpf
for b in (mpf('0.1'), mpf('0.37'), mpf('0.9')):
    g = b/2
    print("(c)", gamma(g+1)/gamma(g+2-b) - gamma(b-g-1)/gamma(-g))
rng = np.random.default_rng(0)
X, Y, K = rng.normal(size=3), rng.normal(size=3), rng.normal(size=3); a, b = rng.random(2)
lhs = (a*b*(X-Y)-a*a*X+b*b*Y)@K; rhs = (b-a)*(a*X+b*Y)@K
print("(d)", abs(lhs-rhs))
