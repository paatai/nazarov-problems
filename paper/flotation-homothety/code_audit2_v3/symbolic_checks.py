"""Audit 2 (v3): independent symbolic checks of formulas printed in main.tex (version 3).

(1) The three displayed expressions for d_theta Xi, d_u^2 Xi, d_theta^2 Xi (Section 5.5), transcribed from
    the LaTeX source, against D_theta / D_u applied to Xi = -1/(P S^3) with the derivative rules of
    Section 5.2 (own implementation, chain rule through beta = beta_+(theta, u)).
(2) The derivative rules themselves, from the implicit equation u = h(beta) cos(beta-theta) - h'(beta) sin(beta-theta)
    for a concrete polynomial h (exact symbolic implicit differentiation).
(3) The algebra in the proof of Lemma 5.5: h^4 (g^2 + 2 g'^2 - g g'') = F^2 h r + h (2 h F'^2 - h F F'' - 2 h' F F')
    with g = F/h, r = h + h'', and q o psi = F^4/(q (1 + e_1)).
(4) The disc values: (Xi^B)'' = -3 (1 + 4u^2)(1 - u^2)^(-7/2).
(5) sigma_0^2, sigma_1^2, sigma_a^2, sigma_b^2 closed forms (exact partial fractions).
"""
import sympy as sp

P, P1, P2, S, C, U, V = sp.symbols('P P1 P2 S C U V', real=True)

bth = 1 + U / (P * S)
bu = -1 / (P * S)


def Dth(ex):
    return (sp.diff(ex, P) * P1 * bth + sp.diff(ex, P1) * P2 * bth + sp.diff(ex, S) * C * (bth - 1)
            - sp.diff(ex, C) * S * (bth - 1) + sp.diff(ex, U) * (V - P1 * bth * S))


def Du(ex):
    # along beta_u only; U and V are not needed for d_u^2 Xi (Xi depends on P, S only, P on beta)
    return (sp.diff(ex, P) * P1 * bu + sp.diff(ex, P1) * P2 * bu + sp.diff(ex, S) * C * bu
            - sp.diff(ex, C) * S * bu)


Xi = -1 / (P * S ** 3)
paper_t = P1 / (P ** 2 * S ** 3) + P1 * U / (P ** 3 * S ** 4) + 3 * C * U / (P ** 2 * S ** 5)
paper_uu = (P * S ** 2 * P2 - 3 * S ** 2 * P1 ** 2 - 10 * P * C * S * P1 - 3 * P ** 2 * (S ** 2 + 5 * C ** 2)) / (P ** 5 * S ** 7)
paper_tt = (-3 * S ** 2 * P1 ** 2 * U ** 2 - 6 * P * S ** 3 * P1 ** 2 * U - 3 * P ** 2 * S ** 4 * P1 ** 2
            - 10 * P * C * S * P1 * U ** 2 - 12 * P ** 2 * C * S ** 2 * P1 * U + P ** 2 * S ** 3 * P1 * V
            - 3 * P ** 3 * C * S ** 3 * P1
            + P * S ** 2 * P2 * U ** 2 + 2 * P ** 2 * S ** 3 * P2 * U + P ** 3 * S ** 4 * P2
            - 3 * P ** 2 * (5 * C ** 2 + S ** 2) * U ** 2 + 3 * P ** 3 * C * S ** 2 * V) / (P ** 5 * S ** 7)

# S^2 + C^2 = 1 is NOT used by the paper's formulas; check both the literal identity and modulo S^2+C^2=1
r1 = sp.simplify(Dth(Xi) - paper_t)
r2 = sp.simplify(Du(Du(Xi)) - paper_uu)
r3 = sp.simplify(Dth(Dth(Xi)) - paper_tt)
print("(1) d_theta Xi    printed formula minus D_theta Xi           :", r1)
print("    d_u^2 Xi      printed formula minus D_u D_u Xi           :", r2)
print("    d_theta^2 Xi  printed formula minus D_theta D_theta Xi   :", r3)
assert r1 == 0 and r2 == 0 and r3 == 0
u = sp.symbols('u', real=True)
disc = {P: 1, P1: 0, P2: 0, U: 0, V: 0, S: sp.sqrt(1 - u ** 2), C: u}
assert sp.simplify(paper_t.subs(disc)) == 0 and sp.simplify(paper_tt.subs(disc)) == 0
XiB = -(1 - u ** 2) ** sp.Rational(-3, 2)
assert sp.simplify(paper_uu.subs(disc) - sp.diff(XiB, u, 2)) == 0
assert sp.simplify(sp.diff(XiB, u, 2) + 3 * (1 + 4 * u ** 2) * (1 - u ** 2) ** sp.Rational(-7, 2)) == 0
print("(4) disc values: d_theta Xi = d_theta^2 Xi = 0, d_u^2 Xi = (Xi^B)'' = -3(1+4u^2)(1-u^2)^(-7/2): ok")

# (2) derivative rules from the implicit equation, for a concrete h with symbolic coefficients
th, be = sp.symbols('theta beta', real=True)
a4, a6 = sp.symbols('a4 a6', real=True)
hfun = lambda x: 1 + a4 * sp.cos(4 * x) + a6 * sp.sin(6 * x)
h = hfun(be)
hp, hpp, hppp = sp.diff(h, be), sp.diff(h, be, 2), sp.diff(h, be, 3)
G = h * sp.cos(be - th) - hp * sp.sin(be - th)          # = u along beta_+(theta, u)
Gb, Gt = sp.diff(G, be), sp.diff(G, th)
beta_theta = -Gt / Gb
beta_u = 1 / Gb
r = h + hpp
Sx, Cx = sp.sin(be - th), sp.cos(be - th)
Ux = hp * Cx - hpp * Sx
Vx = hpp * Cx + hp * Sx
bt = h * Sx + hp * Cx
assert sp.simplify(Gb + r * Sx) == 0
assert sp.simplify(beta_theta - bt / (r * Sx)) == 0
assert sp.simplify(beta_theta - (1 + Ux / (r * Sx))) == 0
assert sp.simplify(beta_u + 1 / (r * Sx)) == 0
# total theta-derivative of a function phi(beta, theta) along beta(theta): phi_beta beta_theta + phi_theta
Dt = lambda ex: sp.diff(ex, be) * beta_theta + sp.diff(ex, th)
assert sp.simplify(Dt(Ux) - (Vx - (hp + hppp) * beta_theta * Sx)) == 0
assert sp.simplify(Dt(Sx) - Cx * (beta_theta - 1)) == 0
assert sp.simplify(Dt(Cx) + Sx * (beta_theta - 1)) == 0
# the two expressions for U and V (with u = h C - h' S and b = h S + h' C)
uu_ = h * Cx - hp * Sx
assert sp.simplify(bt - r * Sx - Ux) == 0 and sp.simplify(r * Cx - uu_ - Vx) == 0
print("(2) derivative rules beta_theta = b/(PS) = 1 + U/(PS), beta_u = -1/(PS), D_theta U = V - P_1 beta_theta S,"
      " D_theta S, D_theta C, U and V expressions: ok")

# (3) Lemma 5.5 algebra, with F, h arbitrary functions
x = sp.symbols('x', real=True)
Ff, hf = sp.Function('F')(x), sp.Function('h')(x)
g = Ff / hf
lhs = hf ** 4 * (g ** 2 + 2 * sp.diff(g, x) ** 2 - g * sp.diff(g, x, 2))
rr = hf + sp.diff(hf, x, 2)
rhs = Ff ** 2 * hf * rr + hf * (2 * hf * sp.diff(Ff, x) ** 2 - hf * Ff * sp.diff(Ff, x, 2) - 2 * sp.diff(hf, x) * Ff * sp.diff(Ff, x))
assert sp.simplify(sp.expand(lhs - rhs)) == 0
gp_paper = (hf * sp.diff(Ff, x) - sp.diff(hf, x) * Ff) / hf ** 2
gpp_paper = (hf * sp.diff(Ff, x, 2) - sp.diff(hf, x, 2) * Ff) / hf ** 2 - 2 * sp.diff(hf, x) * (hf * sp.diff(Ff, x) - sp.diff(hf, x) * Ff) / hf ** 3
assert sp.simplify(sp.diff(g, x) - gp_paper) == 0 and sp.simplify(sp.diff(g, x, 2) - gpp_paper) == 0
e1 = (2 * hf * sp.diff(Ff, x) ** 2 - hf * Ff * sp.diff(Ff, x, 2) - 2 * sp.diff(hf, x) * Ff * sp.diff(Ff, x)) / (Ff ** 2 * rr)
q = rr * hf ** 3
qpsi = g ** 6 / (g ** 2 + 2 * sp.diff(g, x) ** 2 - g * sp.diff(g, x, 2))   # 1/kappa[y]
assert sp.simplify(qpsi - Ff ** 4 / (q * (1 + e1))) == 0
print("(3) Lemma 5.5: h^4(g^2+2g'^2-gg'') = F^2 h r (1+e_1), g', g'' formulas, q o psi = F^4/(q(1+e_1)): ok")
# kappa for the curve y = g e' (e(t) = (cos t, sin t), e' = (-sin t, cos t))
t = sp.symbols('t', real=True)
gg = sp.Function('g')(t)
y = sp.Matrix([-gg * sp.sin(t), gg * sp.cos(t)])
yp, ypp = y.diff(t), y.diff(t, 2)
det = lambda a, b: a[0] * b[1] - a[1] * b[0]
assert sp.simplify(det(y, yp) - gg ** 2) == 0
assert sp.simplify(det(yp, ypp) - (gg ** 2 + 2 * sp.diff(gg, t) ** 2 - gg * sp.diff(gg, t, 2))) == 0
# kappa[x] for x = h e + h' e': det(x,x') = r h, det(x',x'') = r^2
hh = sp.Function('h')(t)
X = sp.Matrix([hh * sp.cos(t) - sp.diff(hh, t) * sp.sin(t), hh * sp.sin(t) + sp.diff(hh, t) * sp.cos(t)])
Xp, Xpp = X.diff(t), X.diff(t, 2)
rt = hh + sp.diff(hh, t, 2)
assert sp.simplify(det(X, Xp) - rt * hh) == 0 and sp.simplify(det(Xp, Xpp) - rt ** 2) == 0
print("    det(y,y') = g^2, det(y',y'') = g^2+2g'^2-gg'', det(x,x') = r h, det(x',x'') = r^2: ok")

# (5) sigma closed forms
n = sp.symbols('n', integer=True, positive=True)
s0 = 2 * sp.summation(1 / (4 * n ** 2 - 4) ** 2, (n, 2, sp.oo))
s1 = 2 * sp.summation((4 * n ** 2) / (4 * n ** 2 - 4) ** 2, (n, 2, sp.oo))
sa = 2 * sp.summation(1 / ((4 * n + 2) ** 2 - 4) ** 2, (n, 1, sp.oo))     # k = 6, 10, 14, ...
sb = 2 * sp.summation((4 * n + 2) ** 2 / ((4 * n + 2) ** 2 - 4) ** 2, (n, 1, sp.oo))
s0p = sp.Rational(1, 8) * (sp.pi ** 2 / 12 - sp.Rational(11, 16))
print("(5) sigma_0^2 =", sp.nsimplify(sp.simplify(s0)), "; paper:", s0p, "; diff:", sp.simplify(s0 - s0p))
print("    sigma_1^2 - (3/8 + 4 sigma_0^2) =", sp.simplify(s1 - (sp.Rational(3, 8) + 4 * s0p)))
sap = (sp.pi ** 2 / 3 - 3) / 128
print("    sigma_a^2 =", sp.simplify(sa), "; paper (pi^2/3-3)/128 diff:", sp.simplify(sa - sap), " numeric", sp.N(sa))
print("    sigma_b^2 - (1/8 + 4 sigma_a^2) =", sp.simplify(sb - (sp.Rational(1, 8) + 4 * sap)), " numeric", sp.N(sb))
print("    numeric: sigma_0^2 =", sp.N(s0), " sigma_1^2 =", sp.N(s1))
