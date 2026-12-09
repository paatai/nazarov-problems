"""Paper audit 1 (version 3): independent symbolic checks.

(1) The expressions for d_theta Xi, d_theta^2 Xi, d_u^2 Xi printed in Section 5.5 of main.tex are re-derived from
    scratch: beta = beta_+(theta,u) is defined implicitly by h(b)cos(b-theta) - h'(b)sin(b-theta) = u, and the jets
    h_j = h^(j)(beta) are differentiated along beta(theta,u).  No use is made of the paper's derivative rules or code.
(2) The disc values quoted after the display.
(3) Lemma 5.5: the polynomial identity h^4(g^2+2g'^2-gg'') = F^2 h r + h(2hF'^2 - hFF'' - 2h'FF') with g = F/h,
    and the reparametrisation invariance of det(z',z'')/det(z,z')^3.
(4) Lemma 5.3: d_t b_t = f(beta)/sin(beta-theta) by implicit differentiation in t.
"""
import sympy as sp

h = sp.symbols('h0:7')            # h_j = h^(j)(beta)
al = sp.symbols('alpha')          # alpha = beta - theta
S, C = sp.sin(al), sp.cos(al)

# implicit function: G(beta, theta, u) = h0 C - h1 S - u = 0
dG_db = sp.diff(h[0] * C - h[1] * S, al) + (h[1] * C - h[2] * S)   # d/dbeta acting on alpha and on the jets
dG_db = sp.simplify(dG_db)
assert sp.simplify(dG_db + (h[0] + h[2]) * S) == 0
dG_dth = h[0] * S + h[1] * C       # d/dtheta at fixed beta (alpha = beta - theta)
dG_du = -1
b_th = sp.simplify(-dG_dth / dG_db)
b_u = sp.simplify(-dG_du / dG_db)


def Dtot(expr, which):
    """total derivative along beta(theta,u): which in {'theta','u'}"""
    bd = b_th if which == 'theta' else b_u
    out = 0
    for j in range(6):
        out += sp.diff(expr, h[j]) * h[j + 1] * bd
    dal = (bd - 1) if which == 'theta' else bd
    out += sp.diff(expr, al) * dal
    return out


P = h[0] + h[2]
Xi = -1 / (P * S ** 3)
Xi_t = Dtot(Xi, 'theta')
Xi_tt = Dtot(Xi_t, 'theta')
Xi_uu = Dtot(Dtot(Xi, 'u'), 'u')

# paper's expressions, transcribed from main.tex Section 5.5
P1, P2 = h[1] + h[3], h[2] + h[4]
U = h[1] * C - h[2] * S
V = h[2] * C + h[1] * S
paper_t = P1 / (P ** 2 * S ** 3) + P1 * U / (P ** 3 * S ** 4) + 3 * C * U / (P ** 2 * S ** 5)
paper_uu = (P * S ** 2 * P2 - 3 * S ** 2 * P1 ** 2 - 10 * P * C * S * P1 - 3 * P ** 2 * (S ** 2 + 5 * C ** 2)) / (P ** 5 * S ** 7)
paper_tt = (-3 * S ** 2 * P1 ** 2 * U ** 2 - 6 * P * S ** 3 * P1 ** 2 * U - 3 * P ** 2 * S ** 4 * P1 ** 2
            - 10 * P * C * S * P1 * U ** 2 - 12 * P ** 2 * C * S ** 2 * P1 * U + P ** 2 * S ** 3 * P1 * V
            - 3 * P ** 3 * C * S ** 3 * P1 + P * S ** 2 * P2 * U ** 2 + 2 * P ** 2 * S ** 3 * P2 * U + P ** 3 * S ** 4 * P2
            - 3 * P ** 2 * (5 * C ** 2 + S ** 2) * U ** 2 + 3 * P ** 3 * C * S ** 2 * V) / (P ** 5 * S ** 7)


def same(a, b):
    d = sp.simplify(sp.together(sp.expand_trig(a - b)))
    if d == 0:
        return True
    # numeric fallback at random rational points
    import random
    random.seed(1)
    for _ in range(20):
        sub = {hh: sp.Rational(random.randint(-50, 50), 97) for hh in h}
        sub[h[0]] = sp.Rational(random.randint(80, 120), 100)
        sub[h[2]] = sp.Rational(random.randint(-10, 10), 100)
        sub[al] = sp.Rational(random.randint(30, 280), 100)
        if abs(sp.N((a - b).subs(sub), 30)) > 1e-25:
            return False
    return True


print("(1) d_theta Xi    matches the paper:", same(Xi_t, paper_t))
print("(1) d_theta^2 Xi  matches the paper:", same(Xi_tt, paper_tt))
print("(1) d_u^2 Xi      matches the paper:", same(Xi_uu, paper_uu))

# (2) disc values: h0 = 1, h_j = 0 (j >= 1), C = u
disc = {h[0]: 1, h[1]: 0, h[2]: 0, h[3]: 0, h[4]: 0, h[5]: 0, h[6]: 0}
uu = sp.symbols('u')
print("(2) disc: d_theta Xi =", sp.simplify(Xi_t.subs(disc)), "; d_theta^2 Xi =", sp.simplify(Xi_tt.subs(disc)))
XiB = -(1 - uu ** 2) ** sp.Rational(-3, 2)
lhs = sp.simplify(Xi_uu.subs(disc).subs(al, sp.acos(uu)))
print("(2) disc: d_u^2 Xi - (Xi^B)'' =", sp.simplify(lhs - sp.diff(XiB, uu, 2)),
      "; (Xi^B)'' + 3(1+4u^2)(1-u^2)^(-7/2) =", sp.simplify(sp.diff(XiB, uu, 2) + 3 * (1 + 4 * uu ** 2) * (1 - uu ** 2) ** sp.Rational(-7, 2)))

# (3) Lemma 5.5 polynomial identity
F0, F1, F2, H0, H1, H2 = sp.symbols('F0 F1 F2 H0 H1 H2')
g0 = F0 / H0
g1 = (H0 * F1 - H1 * F0) / H0 ** 2
g2 = (H0 * F2 - H2 * F0) / H0 ** 2 - 2 * H1 * (H0 * F1 - H1 * F0) / H0 ** 3
# g1, g2 are the derivatives of F/h: check them first
t = sp.symbols('t')
Ff, Hf = sp.Function('F')(t), sp.Function('H')(t)
gg = Ff / Hf
rep = {sp.Derivative(Ff, (t, 2)): F2, sp.Derivative(Hf, (t, 2)): H2, sp.Derivative(Ff, t): F1, sp.Derivative(Hf, t): H1, Ff: F0, Hf: H0}
ok_g1 = sp.simplify(sp.diff(gg, t).subs(rep) - g1) == 0
ok_g2 = sp.simplify(sp.diff(gg, t, 2).subs(rep) - g2) == 0
r = H0 + H2
lhs = H0 ** 4 * (g0 ** 2 + 2 * g1 ** 2 - g0 * g2)
rhs = F0 ** 2 * H0 * r + H0 * (2 * H0 * F1 ** 2 - H0 * F0 * F2 - 2 * H1 * F0 * F1)
print("(3) g', g'' formulas:", ok_g1, ok_g2, "; h^4(g^2+2g'^2-gg'') = F^2hr + h(2hF'^2-hFF''-2h'FF'):", sp.simplify(lhs - rhs) == 0)
# centro-affine curvature: det(x,x') = r h, det(x',x'') = r^2 for x = h e + h' e'
th = sp.symbols('theta')
hf = sp.Function('h')(th)
e = sp.Matrix([sp.cos(th), sp.sin(th)]); ep = sp.Matrix([-sp.sin(th), sp.cos(th)])
x = hf * e + sp.diff(hf, th) * ep
det = lambda a, b: a[0] * b[1] - a[1] * b[0]
xp, xpp = sp.diff(x, th), sp.diff(x, th, 2)
rr = hf + sp.diff(hf, th, 2)
print("(3) det(x,x') - r h =", sp.simplify(det(x, xp) - rr * hf), "; det(x',x'') - r^2 =", sp.simplify(det(xp, xpp) - rr ** 2))
gf = sp.Function('g')(th)
y = gf * ep
yp, ypp = sp.diff(y, th), sp.diff(y, th, 2)
print("(3) det(y,y') - g^2 =", sp.simplify(det(y, yp) - gf ** 2), "; det(y',y'') - (g^2+2g'^2-gg'') =",
      sp.simplify(det(yp, ypp) - (gf ** 2 + 2 * sp.diff(gf, th) ** 2 - gf * sp.diff(gf, th, 2))))
# reparametrisation: z(chi(s))
s_ = sp.symbols('s')
chi = sp.Function('chi')(s_)
z1, z2 = sp.Function('z1'), sp.Function('z2')
Z = sp.Matrix([z1(chi), z2(chi)])
Zp, Zpp = sp.diff(Z, s_), sp.diff(Z, s_, 2)
kap = sp.simplify(det(Zp, Zpp) / det(Z, Zp) ** 3)
w = sp.symbols('w')
Zw = sp.Matrix([z1(w), z2(w)])
kap0 = (det(sp.diff(Zw, w), sp.diff(Zw, w, 2)) / det(Zw, sp.diff(Zw, w)) ** 3).subs(w, chi)
print("(3) kappa[z o chi] - kappa[z] o chi =", sp.simplify(sp.expand(kap - kap0.doit())))

# (4) Lemma 5.3: d_t b_t = f(beta)/S for h_t = 1 + t f
tt = sp.symbols('t')
f0, f1, f2 = sp.symbols('f0 f1 f2')       # f, f', f'' at beta
ht0, ht1, ht2 = 1 + tt * f0, tt * f1, tt * f2
Gt = ht0 * C - ht1 * S        # = u
dGb = -(ht0 + ht2) * S        # d/dbeta (uses h_t'' = t f'')
dGt = f0 * C - f1 * S         # d/dt at fixed beta
beta_t = -dGt / dGb
b = ht0 * S + ht1 * C
db_dbeta = (ht0 + ht2) * C    # d/dbeta of h_t(beta)S + h_t'(beta)C
db_dt = f0 * S + f1 * C
print("(4) d_t b_t - f(beta)/S =", sp.simplify(db_dt + db_dbeta * beta_t - f0 / S))
