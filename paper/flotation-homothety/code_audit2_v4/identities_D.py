"""Paper audit 2 (version 4): independent checks of the identities of Section 6.

Part 1 (symbolic): Lemma 6.2(a), (b) and Lemma 6.5(b) from the derivative rules of Section 5.1 of main.tex
(beta_u = -1/(PS), beta_theta = 1 + U/(PS), D P = P1 beta, D S = C (beta - 1 or beta_u), ...).
Part 2 (numerical, double precision with mpmath at 30 digits): on a test body, the chord identities of Lemma 6.1
(i)-(iii), the formula of Lemma 6.1(iv) for Phi_lambda', and the formula of Lemma 6.2(d) for M' = lambda^2 E'',
by finite differences.  Not imported from code/ or the target folders.

Run: python3 identities_D.py   (about a minute; writes identities_D_output.txt)
"""
import sympy as sp
import mpmath as mpm

OUT = []


def out(s=""):
    OUT.append(s)
    print(s)


# ---------------------------------------------------------------- Part 1: symbolic
P, P1, P2, S, C, U, V, hp1, hp3 = sp.symbols('P P1 P2 S C U V hp1 hp3')   # hp1 = h'(beta), hp3 = h'''(beta)
bu = -1 / (P * S)                  # beta_u
bt = 1 + U / (P * S)               # beta_theta


def Du(e):
    # u-derivative along beta_+ : D_u P = P1 bu, D_u P1 = P2 bu, D_u S = C bu, D_u C = -S bu,
    # D_u U = -P1 S bu  (U = h' C - h'' S), D_u V = P1 C bu - P S bu - 1  (V = P C - u)
    return (sp.diff(e, P) * P1 * bu + sp.diff(e, P1) * P2 * bu + sp.diff(e, S) * C * bu - sp.diff(e, C) * S * bu
            + sp.diff(e, U) * (-P1 * S * bu) + sp.diff(e, V) * (P1 * C * bu - P * S * bu - 1))


def Dt(e):
    # theta-derivative along beta_+ : D_t S = C (bt - 1), D_t C = -S (bt - 1), D_t U = V - P1 bt S, D_t P = P1 bt
    return (sp.diff(e, P) * P1 * bt + sp.diff(e, S) * C * (bt - 1) - sp.diff(e, C) * S * (bt - 1)
            + sp.diff(e, U) * (V - P1 * bt * S))


def simp(e):
    e = sp.together(sp.expand(e))
    n, d = sp.fraction(e)
    n = sp.expand(n).subs(C ** 2, 1 - S ** 2)
    n = sp.expand(sp.expand(n).subs(C ** 3, C * (1 - S ** 2)).subs(C ** 4, (1 - S ** 2) ** 2))
    return sp.simplify(n / d)


b = P * S + U
u = P * C - V
bu_ = -C / S                     # d_u b = -cot
assert simp(Du(b) - bu_) == 0, "d_u b"
b2 = Du(bu_)
assert simp(b2 + 1 / (P * S ** 3)) == 0, "d_u^2 b"
Y = Du(b * bu_)
ok_a = simp(Y + 1 + U / (P * S ** 3)) == 0
out(f"Lemma 6.2(a): Y + 1 = -U/(P S^3): {ok_a}")
b3 = Du(b2)
ok_b3 = simp(b3 + (P1 * S + 3 * P * C) / (P ** 3 * S ** 5)) == 0
out(f"Lemma 6.2(b): d_u^3 b = -(P1 S + 3 P C)/(P^3 S^5): {ok_b3}")
W = Du(Du(b ** 2 * bu_)) + 2 * bu_ + u * b2
Wpaper = -P1 / (P * S ** 2) + V / (P * S ** 3) - 2 * U * P1 / (P ** 2 * S ** 3) - U ** 2 * (P1 * S + 3 * P * C) / (P ** 3 * S ** 5)
ok_W = simp(W - Wpaper) == 0
out(f"Lemma 6.2(b): W formula: {ok_W};  W at the disc (P=1, P1=U=V=0): {sp.simplify(Wpaper.subs({P: 1, P1: 0, U: 0, V: 0}))}")
Z = C / S
ok_Zu = simp(Du(Z) - 1 / (P * S ** 3)) == 0
ok_Zt = simp(Dt(Z) + U / (P * S ** 3)) == 0
Ztt = Dt(Dt(Z))
# V = h'' C + h' S and P1 = h' + h''' with h'' = (V - h' S)/C ... use the paper's final form with f'' C/S rewritten:
# (f''' - f'' C/S)/(P S^2) = (P1 S - V)/(P S^3), since V = f'' C + f' S and P1 = f' + f'''.
Ztt_paper = (P1 * S - V) / (P * S ** 3) + 2 * P1 * U / (P ** 2 * S ** 3) + P1 * U ** 2 / (P ** 3 * S ** 4) + 3 * C * U ** 2 / (P ** 2 * S ** 5)
ok_Ztt = simp(Ztt - Ztt_paper) == 0
out(f"Lemma 6.5(a),(b): d_u Z = 1/(P S^3): {ok_Zu}; d_theta Z = -U/(P S^3): {ok_Zt}; d_theta^2 Z formula: {ok_Ztt}")
g = -(P1 * S + 3 * P * C) / (P ** 3 * S ** 5)
al = sp.symbols('alpha')
gal = g.subs({S: sp.sin(al), C: sp.cos(al)})
ok_gP = sp.simplify(sp.diff(g, P) - (3 * P1 * S + 6 * P * C) / (P ** 4 * S ** 5)) == 0
ok_gP1 = sp.simplify(sp.diff(g, P1) + 1 / (P ** 3 * S ** 4)) == 0
ok_ga = sp.simplify(sp.diff(gal, al) - ((4 * P1 * S * C + 3 * P * S ** 2 + 15 * P * C ** 2) / (P ** 3 * S ** 6)).subs({S: sp.sin(al), C: sp.cos(al)})) == 0
out(f"Lemma 6.4 proof: partial derivatives of g: d_P {ok_gP}, d_P1 {ok_gP1}, d_alpha {ok_ga}")

# ---------------------------------------------------------------- Part 2: numerical, test body
mpm.mp.dps = 30
eps = mpm.mpf('0.004')


def h(t):
    return 1 + eps * (mpm.cos(4 * t) + mpm.mpf('0.6') * mpm.sin(6 * t) - mpm.mpf('0.3') * mpm.cos(8 * t + 1))


def hd(t, k=1):
    return mpm.diff(h, t, k)


def beta_plus(th, uu):
    # solve <x(beta), e(theta)> = u for beta in (theta, theta + pi); x = h e + h' e'
    G = lambda be: h(be) * mpm.cos(be - th) - hd(be) * mpm.sin(be - th) - uu
    return mpm.findroot(G, th + mpm.acos(uu))


def bfun(th, uu):
    be = beta_plus(th, uu)
    return h(be) * mpm.sin(be - th) + hd(be) * mpm.cos(be - th)


def ell(th, uu):
    return bfun(th, uu) + bfun(th, -uu)


def Gf(th, uu):
    return (bfun(th, uu) ** 2 - bfun(th, -uu) ** 2) / 2


def Hf(th, uu):
    return (bfun(th, uu) ** 3 + bfun(th, -uu) ** 3) / 3


def Phi(th, lam):
    return mpm.quad(lambda uu: ell(th, uu), [0, lam * h(th)]) / (2 * lam)


th0, u0_, lam = mpm.mpf('0.37'), mpm.mpf('0.23'), mpm.mpf('0.3')
hstep = mpm.mpf('1e-8')
d_t = lambda F, a, c: (F(a + hstep, c) - F(a - hstep, c)) / (2 * hstep)
d_u = lambda F, a, c: (F(a, c + hstep) - F(a, c - hstep)) / (2 * hstep)
be = beta_plus(th0, u0_)
e1 = d_u(bfun, th0, u0_) + mpm.cot(be - th0)
e2 = d_t(bfun, th0, u0_) + bfun(th0, u0_) * d_u(bfun, th0, u0_) + u0_
e3 = d_t(ell, th0, u0_) + d_u(Gf, th0, u0_)
e4 = d_t(Gf, th0, u0_) + d_u(Hf, th0, u0_) + u0_ * ell(th0, u0_)
out(f"Lemma 6.1 (i)-(iii) residuals at theta=0.37, u=0.23: {float(e1):.2e}, {float(e2):.2e}, {float(e3):.2e}, {float(e4):.2e}")
u1 = lam * h(th0)
lhs = (Phi(th0 + hstep, lam) - Phi(th0 - hstep, lam)) / (2 * hstep)
rhs = hd(th0) / 2 * ell(th0, u1) - Gf(th0, u1) / (2 * lam)
out(f"Lemma 6.1(iv): Phi_lambda' by finite differences {float(lhs):.12e}, formula {float(rhs):.12e}, diff {float(lhs - rhs):.2e}")


# Lemma 6.2(d): M' = lambda^2 E'' with E = (Phi_lambda - Phi_0)/lambda^2 ; Phi_0 = h ell(.,0)/2
def Mfun(th):
    uu1 = lam * h(th)
    return hd(th) / 2 * (ell(th, uu1) - ell(th, 0)) - (Gf(th, uu1) - uu1 * d_u(Gf, th, 0)) / (2 * lam)


hs2 = mpm.mpf('1e-5')
Mp_fd = (Mfun(th0 + hs2) - Mfun(th0 - hs2)) / (2 * hs2)


def Wfun(th, s):
    be_ = beta_plus(th, s)
    Pv = h(be_) + hd(be_, 2); P1v = hd(be_, 1) + hd(be_, 3)
    Sv, Cv = mpm.sin(be_ - th), mpm.cos(be_ - th)
    Uv = hd(be_) * Cv - hd(be_, 2) * Sv; Vv = hd(be_, 2) * Cv + hd(be_) * Sv
    return -P1v / (Pv * Sv ** 2) + Vv / (Pv * Sv ** 3) - 2 * Uv * P1v / (Pv ** 2 * Sv ** 3) - Uv ** 2 * (P1v * Sv + 3 * Pv * Cv) / (Pv ** 3 * Sv ** 5)


Rv = mpm.quad(lambda s: (u1 - s) * (Wfun(th0, s) - Wfun(th0, -s)), [0, u1]) / (2 * lam)
dGu = lambda th, c: d_u(Gf, th, c)
Mp_formula = hd(th0, 2) / 2 * (ell(th0, u1) - ell(th0, 0)) - hd(th0) * (dGu(th0, u1) - dGu(th0, 0)) \
    + lam * hd(th0) ** 2 / 2 * d_u(ell, th0, u1) + Rv
out(f"Lemma 6.2(d): M' by finite differences {float(Mp_fd):.10e}, formula {float(Mp_formula):.10e}, "
    f"relative diff {float(abs(Mp_fd - Mp_formula) / abs(Mp_formula)):.2e}")
allok = ok_a and ok_b3 and ok_W and ok_Zu and ok_Zt and ok_Ztt and ok_gP and ok_gP1 and ok_ga
out(f"symbolic checks all true: {allok}")
with open('identities_D_output.txt', 'w') as fh:
    fh.write("\n".join(OUT) + "\n")
