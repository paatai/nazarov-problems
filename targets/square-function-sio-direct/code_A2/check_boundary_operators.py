# Curated by Paata Ivanisvili
# Checks for Section 9 of constructor_A2.md.
# (1) In the coordinates Lam = log|x-y|, w = (z-x)/(y-x) = xi + i eta, zeta = eta^2, the operators act on eta^s a(Lam, xi, zeta) by
#     E (eta^s a) = eta^s (1/2) a_Lam,
#     L_v(eta^s a) = eta^s [ v a_xi + (s - (1/2) d_Lam) v' a + zeta (2 v' a_zeta - (1/2) v'' a_xi) ],
#     v_x = -xi, v_y = xi - 1, v_z = xi - xi^2.
# (2) The boundary identity  int u^{w-1} [ (u-1) b' + w b ] du = (w-1) int u^{w-2} b du.
import sympy as sp
P, Q, R, s = sp.symbols('P Q R s', positive=True)
Lam = sp.log(P) / 2
xi = (P + Q - R) / (2 * P)
zeta = Q / P - xi**2
eta = sp.sqrt(zeta)
A, X, Z = sp.symbols('A X Z')
a = sp.Function('a')
expr = eta**s * a(Lam, xi, zeta)
ops = {
 'x': lambda g: P*sp.diff(g, P) - Q*sp.diff(g, Q) + (P - Q)*sp.diff(g, R),
 'y': lambda g: R*sp.diff(g, R) - P*sp.diff(g, P) + (R - P)*sp.diff(g, Q),
 'z': lambda g: Q*sp.diff(g, Q) - R*sp.diff(g, R) + (Q - R)*sp.diff(g, P),
 'E': lambda g: P*sp.diff(g, P) + Q*sp.diff(g, Q) + R*sp.diff(g, R)}
vfun = {'x': -X, 'y': X - 1, 'z': X - X**2}
aa = a(A, X, Z)
def sharp(v):
    vp, vpp = sp.diff(v, X), sp.diff(v, X, 2)
    return (v*sp.diff(aa, X) + s*vp*aa - sp.Rational(1, 2)*vp*sp.diff(aa, A)
            + Z*(2*vp*sp.diff(aa, Z) - sp.Rational(1, 2)*vpp*sp.diff(aa, X)))
subsd = {A: Lam, X: xi, Z: zeta}
import random
random.seed(3)
pts = [{P: sp.Rational(random.randint(5, 20), 7), Q: sp.Rational(random.randint(5, 20), 7)} for _ in range(3)]
for p in pts:  # choose R inside the triangle inequality range
    p[R] = ((sp.sqrt(p[P]) + sp.sqrt(p[Q]))**2 + (sp.sqrt(p[P]) - sp.sqrt(p[Q]))**2) / 2
for name in 'xyzE':
    lhs = ops[name](expr)
    rhs = eta**s * (sp.Rational(1, 2)*sp.diff(aa, A) if name == 'E' else sharp(vfun[name]))
    rhs = rhs.subs(subsd)
    diff = sp.simplify((lhs - rhs).doit())
    ok = diff == 0
    if not ok:  # numerical check with a concrete function a
        test = {a: sp.Lambda((A, X, Z), sp.exp(A/3 + X**2/5 - Z/7) * (1 + A*X*Z))}
        vals = [sp.N((lhs - rhs).subs(test).doit().subs(p).subs(s, sp.Rational(17, 10)), 30) for p in pts]
        ok = all(abs(v) < 1e-20 for v in vals)
    print(f"operator {name}: formula verified: {ok}")
u, w = sp.symbols('u w')
b = sp.Function('b')
lhs = sp.integrate(u**(w - 1) * ((u - 1)*sp.diff(b(u), u) + w*b(u)), (u, 1, 2))
# integrate by parts symbolically with a concrete compactly supported-like b: use b = (u-1)^3 (2-u)^3
bb = (u - 1)**3 * (2 - u)**3
for wv in (sp.Rational(3, 2), sp.Rational(5, 2) - sp.I*sp.Rational(3, 4), sp.Rational(7, 3) + 2*sp.I):
    L = sp.integrate(sp.expand(u**(wv - 1) * ((u - 1)*sp.diff(bb, u) + wv*bb)), (u, 1, 2))
    Rr = (wv - 1) * sp.integrate(sp.expand(u**(wv - 2) * bb), (u, 1, 2))
    print("boundary identity, w =", wv, ":", abs(sp.N(L - Rr, 30)) < 1e-25)
