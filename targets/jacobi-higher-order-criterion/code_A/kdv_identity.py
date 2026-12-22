# Curated by Paata Ivanisvili
# Exact checks (sympy, rational arithmetic):
#  (1) H(V) = int [V4^2 - 18 V V3^2 + 20 V2^3 + 126 V^2 V2^2 - 35 V1^4 - 420 V^3 V1^2 + 42 V^6]
#      is conserved by V_t + V_xxx + 6 V V_x = 0: the Euler operator of (dH/dV)*(V_xxx + 6 V V_x)
#      vanishes identically, so this density is a total derivative.
#  (2) F(u) := E(u) - 1/8 int u1^4 equals 2 H(u/2) modulo total derivatives, where E is the slow
#      energy of A = (2-x)^4 in the canonical form produced by canonical_form.py.
import sympy as sp

x = sp.symbols("x")
V = sp.Function("V")(x)
d = lambda f, k=1: sp.diff(f, x, k)

def euler(L, f, order=12):
    return sp.simplify(sum((-1) ** k * d(sp.diff(L, d(f, k)), k) for k in range(order + 1)))

rhoH = d(V, 4) ** 2 - 18 * V * d(V, 3) ** 2 + 20 * d(V, 2) ** 3 + 126 * V ** 2 * d(V, 2) ** 2 \
    - 35 * d(V, 1) ** 4 - 420 * V ** 3 * d(V, 1) ** 2 + 42 * V ** 6
gradH = euler(rhoH, V)
flux = sp.expand(gradH * (d(V, 3) + 6 * V * d(V)))
print("(1) Euler operator of grad H * (V_xxx + 6 V V_x):", sp.expand(euler(flux, V, 16)))

u = sp.Function("u")(x)
# E in canonical form (canonical_form.py; the free parameter b2 multiplies the null combination
# 3 u u1^2 u2 + u1^4, which is a total derivative: (u u1^3)' = u1^4 + 3 u u1^2 u2):
b2 = sp.symbols("b2")
rhoE = sp.Rational(1, 2) * d(u, 4) ** 2 - sp.Rational(9, 2) * u * d(u, 3) ** 2 + 5 * d(u, 2) ** 3 \
    + sp.Rational(63, 4) * u ** 2 * d(u, 2) ** 2 + (3 * b2 + sp.Rational(51, 4)) * u * d(u) ** 2 * d(u, 2) \
    + b2 * d(u) ** 4 - sp.Rational(105, 4) * u ** 3 * d(u) ** 2 + sp.Rational(21, 16) * u ** 6
rhoF = rhoE - d(u) ** 4 / 8
rho2H = 2 * rhoH.subs(V, u / 2).doit()
diff = sp.expand(rhoF - rho2H)
print("(2) Euler operator of F - 2H(u/2):", sp.simplify(euler(diff, u)))
