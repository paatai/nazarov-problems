# Curated by Paata Ivanisvili
# Checks for the boundary formulas of constructor_A2.md (triangles near collinear ones).
# (1) With Lam = log|x-y|, (z-x)/(y-x) = xi + i eta, zeta = eta^2, the operators of (2.1) act on eta^s a(Lam, xi, zeta) by
#     E   : (1/2) a_Lam
#     L_v : v a_xi + (s - (1/2) d_Lam) v' a + zeta (2 v' a_zeta - (1/2) v'' a_xi),   v_x = -xi, v_y = xi - 1, v_z = xi - xi^2
#     (times eta^s).  Exact derivatives of a concrete function, evaluated with 40 digits.
# (2) int_1^2 u^{w-1}[(u-1) b' + w b] du = (w-1) int_1^2 u^{w-2} b du  for b vanishing at u = 1, 2.
import sympy as sp, mpmath as mp
mp.mp.dps = 40
P, Q, R, A, X, Z = sp.symbols('P Q R A X Z', positive=True)
s = sp.Rational(17, 10)
conc = sp.exp(A / 3) * (1 + A * X) * (2 + Z * X**2 + Z**2 / 3)
sub = {A: sp.log(P) / 2, X: (P + Q - R) / (2 * P), Z: Q / P - ((P + Q - R) / (2 * P))**2}
expr = sub[Z]**(s / 2) * conc.subs(sub, simultaneous=True)
d = {v: sp.diff(expr, v) for v in (P, Q, R)}
ops = {'x': P*d[P] - Q*d[Q] + (P - Q)*d[R], 'y': R*d[R] - P*d[P] + (R - P)*d[Q],
       'z': Q*d[Q] - R*d[R] + (Q - R)*d[P], 'E': P*d[P] + Q*d[Q] + R*d[R]}
vf = {'x': -X, 'y': X - 1, 'z': X - X**2}
def sharp(v):
    v1, v2 = sp.diff(v, X), sp.diff(v, X, 2)
    return (v*sp.diff(conc, X) + s*v1*conc - v1*sp.diff(conc, A)/2
            + Z*(2*v1*sp.diff(conc, Z) - v2*sp.diff(conc, X)/2))
pts = [(1.7, 2.3, 0.9), (0.8, 1.9, 1.4), (3.1, 0.7, 2.6)]
for name in 'xyzE':
    rhs = sub[Z]**(s / 2) * (sp.diff(conc, A)/2 if name == 'E' else sharp(vf[name])).subs(sub, simultaneous=True)
    worst = 0
    for p in pts:
        vals = {P: mp.mpf(p[0]), Q: mp.mpf(p[1]), R: mp.mpf(p[2])}
        l = ops[name].evalf(40, subs=vals); r = rhs.evalf(40, subs=vals)
        worst = max(worst, abs(mp.mpf(str(l)) - mp.mpf(str(r))) / (1 + abs(mp.mpf(str(r)))))
    print(f"operator {name}: relative difference {mp.nstr(worst, 3)}")
bb = lambda u: (u - 1)**3 * (2 - u)**3
db = lambda u: 3*(u - 1)**2*(2 - u)**3 - 3*(u - 1)**3*(2 - u)**2
for wv in (mp.mpf(3)/2, mp.mpc(2.5, -0.75), mp.mpc(mp.mpf(7)/3, 2)):
    L = mp.quad(lambda u: u**(wv - 1) * ((u - 1)*db(u) + wv*bb(u)), [1, 2])
    Rr = (wv - 1) * mp.quad(lambda u: u**(wv - 2) * bb(u), [1, 2])
    print("identity (2), w =", mp.nstr(wv, 5), ": difference", mp.nstr(abs(L - Rr), 3))
