# Curated by Paata Ivanisvili
# Exact check of Lemma 1 (Part B): Re N(eta), the decomposition, the discriminant, the case d = 20.
from fractions import Fraction as F
import sympy as sp

eta, t = sp.symbols('eta t', real=True)

def reN(c):
    """Re of prod_{k=1}^4 (k+i eta) * prod_{k=0}^4 (k+c-i eta), as a polynomial in t = eta^2."""
    N = sp.Integer(1)
    for k in range(1, 5):
        N *= (k + sp.I*eta)
    for k in range(0, 5):
        N *= (k + c - sp.I*eta)
    N = sp.expand(N)
    re = sp.expand(sp.re(N))
    im = sp.expand(sp.im(N))
    p = sp.Poly(re, eta)
    assert all(m[0] % 2 == 0 for m in p.monoms())
    re_t = sum(c_*t**(m[0]//2) for m, c_ in zip(p.monoms(), p.coeffs()))
    return sp.expand(re_t), im

c = sp.Rational(19, 4)
r, im = reN(c)
print("1024*Re N (c = 19/4) =", sp.expand(1024*r))
claimed = 24320*t**4 + 410400*t**3 - 2175405*t**2 - 24507625*t + 307245960
print("difference with the claimed polynomial:", sp.expand(1024*r - claimed))
dec = 24320*(t**2-49)**2 + 410400*t*(t-7)**2 + (5953555*t**2 - 44617225*t + 248853640)
print("difference with the decomposition     :", sp.expand(claimed - dec))
b2 = 44617225**2; ac4 = 4*5953555*248853640
print("b^2 =", b2, " 4ac =", ac4, " disc<0:", b2 < ac4)
print("b^2 < 2e15:", b2 < 2*10**15, "   5.9e15 < 4ac:", 59*10**14 < ac4)
print("Sturm: number of real roots on [0,oo):", sp.Poly(claimed, t).count_roots(0, sp.oo))
r5, _ = reN(sp.Integer(5))
print("Re N for c = 5:", r5, "  at t = 8:", r5.subs(t, 8))
print("real roots t>=0 for c=5:", [sp.N(z, 12) for z in sp.Poly(r5, t).real_roots()])
