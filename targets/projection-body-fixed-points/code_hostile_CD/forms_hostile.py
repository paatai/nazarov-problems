#!/usr/bin/env python3
"""Hostile audit CD: symbolic checks (sympy), written independently of code_C/ and code_D/.

1. D section 1: cancellation-free (D''_i) == C's (D_i); (L_ij) rewriting; (Ev_i) form; a_i < 4.
2. C Remark (a): Ev_i = (D_i)+(A_i)+4A_j[(L_ji)-(L_ij)]+4A_k[(L_ki)-(L_ik)]  (general s).
3. C Prop. 2.2: the algebraic expansion S_k - A_k - 4 s_j nu_ji = d_k + 4 w^j_i nu_kj + 4 s_i z_j + 4 H_i w^i_j (general s).
4. C symmetric form: tau_i w^i_j - 4 s_i z_j = h_W(e_k), Lambda_k identity (general s).
5. C Prop. 2.3: kappa_i first order; E_ij leading term 128 w^j_i w^k_j.
6. C Prop. 2.4: exact factorization; domination argument; Cor. 2.5 subtraction.
7. A sympy cross-check of the certificate identity (second CAS path).
"""
import json, os, itertools
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def rep(name, ok, extra=''):
    out.append('%-70s %s %s' % (name, 'OK' if ok else 'FAIL', extra))
    return ok


allok = True
c = sp.Symbol('c', positive=True)
s = sp.symbols('s0:3', positive=True)
a = sp.symbols('a0:3', positive=True)
z = sp.symbols('z0:3', positive=True)
d = sp.symbols('d0:3', positive=True)
kap = sp.symbols('k0:3', positive=True)
w = [[None] * 3 for _ in range(3)]
for i in range(3):
    for j in range(3):
        if i != j:
            w[i][j] = sp.Symbol('w%d%d' % (i, j), positive=True)


def oth(i):
    return (i + 1) % 3, (i + 2) % 3


def third(i, j):
    return 3 - i - j


def build(sv):
    """finite data of a normalized (P_3) body with segment masses sv"""
    A, H, S, nu = [None] * 3, [None] * 3, [None] * 3, [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i != j:
                nu[i][j] = z[j] + w[i][j]
    zeta = [a[i] + d[i] for i in range(3)]
    for i in range(3):
        j, k = oth(i)
        A[i] = a[i] + 4 * sv[j] * w[i][k] + 4 * sv[k] * w[i][j] + 4 * sv[j] * sv[k]
        H[i] = z[i] + w[j][i] + w[k][i] + sv[i]
        tij = sv[j] + w[k][j]
        tik = sv[k] + w[j][k]
        S[i] = zeta[i] + 4 * tij * nu[i][k] + 4 * tik * nu[i][j] + 4 * tij * tik   # |K|E_i|
    return A, H, S, nu, zeta


# ---------- general s: C's conditions as "LHS - RHS", c free, sigma_i = c/(4A_i) ----------
A, H, S, nu, zeta = build(s)
sig = [c / (4 * A[i]) for i in range(3)]
kp = [sig[i] - 4 * H[i] for i in range(3)]
condA, condL, condD = {}, {}, {}
for i in range(3):
    j, k = oth(i)
    condA[i] = c * s[i] - (16 * s[i] ** 2 * zeta[i] + 16 * s[i] * (A[j] * nu[i][j] + A[k] * nu[i][k]) + 4 * A[j] * A[k])
    condD[i] = c * z[i] - (sig[i] ** 2 * a[i] - 16 * s[i] ** 2 * zeta[i]
                           + 16 * sig[i] * (s[k] * nu[k][i] * w[i][j] + s[j] * nu[j][i] * w[i][k])
                           + 64 * s[j] * s[k] * nu[k][i] * nu[j][i])
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            condL[(i, j)] = kp[i] * w[i][j] - (d[k] + 4 * w[j][i] * nu[k][j] + 4 * s[i] * z[j])

# 3. expansion used for (L_ij)
ok3 = True
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            lhs = S[k] - A[k] - 4 * s[j] * nu[j][i]
            rhs = d[k] + 4 * w[j][i] * nu[k][j] + 4 * s[i] * z[j] + 4 * H[i] * w[i][j]
            ok3 &= sp.expand(lhs - rhs) == 0
allok &= rep('C Prop2.2: S_k-A_k-4s_j nu_ji = d_k+4w^j_i nu_kj+4s_i z_j+4H_i w^i_j', ok3)

# 2. C Remark (a): Ev_i := c H_i - |Pi K|E_i| with |Pi K|E_i| from (lines)
ok2 = True
for i in range(3):
    j, k = oth(i)
    Tj = A[j] + 4 * s[k] * nu[k][i]      # atomic half-length along e_j in Pi K|E_i
    Tk = A[k] + 4 * s[j] * nu[j][i]      # along e_k
    area = sig[i] ** 2 * a[i] + 4 * Tj * sig[i] * w[i][j] + 4 * Tk * (sig[i] * w[i][k] + Tj)
    Ev = c * H[i] - area
    comb = condD[i] + condA[i] + 4 * A[j] * (condL[(j, i)] - condL[(i, j)]) + 4 * A[k] * (condL[(k, i)] - condL[(i, k)])
    ok2 &= sp.simplify(sp.together(Ev - comb)) == 0
allok &= rep('C Remark (a): Ev_i = (D_i)+(A_i)+4A_j[(L_ji)-(L_ij)]+4A_k[(L_ki)-(L_ik)]', ok2)

# 4. symmetric form tau_i w^i_j - 4 s_i z_j = h_W(e_k)  <=> (L_ij);  Lambda_k identity
ok4 = True
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            tau = sig[i] - 4 * s[i]
            hk = d[k] + 4 * w[i][j] * nu[k][i] + 4 * w[j][i] * nu[k][j] + 4 * w[i][j] * w[j][i]
            # (L_ij) as kappa form minus symmetric form should vanish identically (with s general?)
            ok4 &= sp.simplify((tau * w[i][j] - 4 * s[i] * z[j] - hk) - condL[(i, j)]) == 0
            Lam = S[k] - A[k]
            ok4 &= sp.expand(Lam - (4 * s[i] * nu[i][j] + 4 * s[j] * nu[j][i] + hk)) == 0
allok &= rep('C symmetric form (general s): tau_i w^i_j - 4 s_i z_j - h_W(e_k) == (L_ij)', ok4,
             '(h_W(e_k) formula as printed; see note if FAIL)')
# same with s = 1
s1 = (1, 1, 1)
A1, H1, S1, nu1, zeta1 = build(s1)
sig1 = [c / (4 * A1[i]) for i in range(3)]
ok4b = True
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            tau = sig1[i] - 4
            hk = d[k] + 4 * w[i][j] * nu1[k][i] + 4 * w[j][i] * nu1[k][j] + 4 * w[i][j] * w[j][i]
            Lij = (sig1[i] - 4 * H1[i]) * w[i][j] - (d[k] + 4 * w[j][i] * nu1[k][j] + 4 * z[j])
            ok4b &= sp.simplify((tau * w[i][j] - 4 * z[j] - hk) - Lij) == 0
            ok4b &= sp.expand(S1[k] - A1[k] - (4 * nu1[i][j] + 4 * nu1[j][i] + hk)) == 0
allok &= rep('C symmetric form (s = 1)', ok4b)
# direct check: h_W(e_k) = S_k - A_k - h_{G_i}(e_k) - h_{G_j}(e_k), h_{G_i}(e_k) = 4 s_i nu_ij
ok4c = True
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            hk_def = S[k] - A[k] - 4 * s[i] * nu[i][j] - 4 * s[j] * nu[j][i]
            hk_pr = d[k] + 4 * w[i][j] * nu[k][i] + 4 * w[j][i] * nu[k][j] + 4 * w[i][j] * w[j][i]
            ok4c &= sp.expand(hk_def - hk_pr) == 0
allok &= rep('h_W(e_k) printed formula == S_k - A_k - h_Gi(e_k) - h_Gj(e_k) (general s)', ok4c)

# ---------- kappa form (s = 1), D section 1 ----------
A, H, S, nu, zeta = A1, H1, S1, nu1, zeta1
sg = [kap[i] + 4 * H[i] for i in range(3)]          # sigma as polynomial
ok1 = True
for i in range(3):
    j, k = oth(i)
    Dorig = (sg[i] ** 2 * a[i] - 16 * zeta[i] + 16 * sg[i] * (nu[k][i] * w[i][j] + nu[j][i] * w[i][k])
             + 64 * nu[k][i] * nu[j][i] - 4 * A[i] * sg[i] * z[i])
    Dpp = (a[i] * (sg[i] ** 2 - 16) + 16 * sg[i] * (w[k][i] * w[i][j] + w[j][i] * w[i][k]) + 64 * w[k][i] * w[j][i]
           - 16 * d[i] - z[i] * (16 * kap[i] + 64 + 4 * a[i] * sg[i]))
    ok1 &= sp.expand(Dorig - Dpp) == 0
allok &= rep("D sec.1: (D''_i) == C's (D_i) with c=4A_i sigma_i (as polynomials)", ok1)
okL = True
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            okL &= sp.expand(4 * w[j][i] * nu[k][j] + 4 * z[j] - (4 * z[j] * (1 + w[j][i]) + 4 * w[j][i] * w[k][j])) == 0
allok &= rep('D sec.1: (L_ij) rewriting', okL)

# (Ev_i): find the relation between Ev_i (c = 4 A_i sigma_i) and kappa_i X_i - RHS_i
okE = True
rels = []
for i in range(3):
    j, k = oth(i)
    cc = 4 * A[i] * sg[i]
    Tj = A[j] + 4 * nu[k][i]
    Tk = A[k] + 4 * nu[j][i]
    area = sg[i] ** 2 * a[i] + 4 * Tj * sg[i] * w[i][j] + 4 * Tk * (sg[i] * w[i][k] + Tj)
    Ev = sp.expand(cc * H[i] - area)
    p_i = a[j] + 4 * w[j][k]
    q_i = a[k] + 4 * w[k][j]
    X = 16 * H[i] - sg[i] * a[i] - 4 * (w[i][k] * q_i + w[i][j] * p_i)
    R = 16 * H[i] * (p_i + q_i) + 4 * p_i * q_i + 16 * H[i] * (w[i][k] * q_i + w[i][j] * p_i)
    target = sp.expand(kap[i] * X - R)
    ratio = sp.cancel(Ev / target)
    rels.append(ratio)
    okE &= (ratio.free_symbols == set()) and ratio != 0
    # d-free?
    okE &= not any(sym in Ev.free_symbols for sym in d)
allok &= rep('D sec.1: Ev_i (c=4A_i sigma_i) = const * (kappa_i X_i - RHS_i), d-free', okE,
             'constants: %s' % rels)

# ---------- C Prop. 2.3 expansions (s = 1) ----------
eps = sp.Symbol('eps', positive=True)
sub = {}
for i in range(3):
    sub[z[i]] = eps ** 2 * z[i]
    sub[a[i]] = eps ** 2 * a[i]
    sub[d[i]] = eps ** 3 * d[i]
    for j in range(3):
        if i != j:
            sub[w[i][j]] = eps * w[i][j]
csym = sp.Symbol('cc')
ok5 = True
for i in range(3):
    j, k = oth(i)
    cA = 16 * zeta[i] + 16 * (A[j] * nu[i][j] + A[k] * nu[i][k]) + 4 * A[j] * A[k]
    kap_i = cA / (4 * A[i]) - 4 * H[i]
    ser = sp.series(kap_i.subs(sub, simultaneous=True), eps, 0, 2).removeO()
    ok5 &= sp.expand(ser - 4 * eps * (w[j][k] + w[k][j])) == 0
allok &= rep('C Prop2.3(iv): kappa_i = 4(w^j_k+w^k_j) + O(eps^2)', ok5)
# E_ij leading order with c eliminated by (A_i) [any i: use c from (A_0)]; z=O(eps^2), a=O(eps^2), d=O(eps^3)
ok6 = True
cval = 16 * zeta[0] + 16 * (A[1] * nu[0][1] + A[2] * nu[0][2]) + 4 * A[1] * A[2]
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            # E_ij = [RHS(D_j) - c z_j] - c/4 [kappa_i w^i_j - d_k - 4 w^j_i nu_kj - 4 z_j], sigma from (A): c/(4A)
            jj, kk2 = oth(j)
            sj = cval / (4 * A[j])
            si = cval / (4 * A[i])
            RHSDj = (sj ** 2 * a[j] - 16 * zeta[j] + 16 * sj * (nu[kk2][j] * w[j][jj] + nu[jj][j] * w[j][kk2])
                     + 64 * nu[kk2][j] * nu[jj][j])
            Eij = (RHSDj - cval * z[j]) - cval / 4 * ((si - 4 * H[i]) * w[i][j] - d[k] - 4 * w[j][i] * nu[k][j] - 4 * z[j])
            ser = sp.series(Eij.subs(sub, simultaneous=True), eps, 0, 3).removeO()
            ok6 &= sp.expand(ser - 128 * eps ** 2 * w[j][i] * w[k][j]) == 0
allok &= rep('C Prop2.3(v): E_ij = 128 w^j_i w^k_j eps^2 + O(eps^3) (c from (A_0))', ok6)

# ---------- C Prop. 2.4: exact factorization ----------
aa, ww, zz, dd = sp.symbols('a w z d', positive=True)
AA = aa + 8 * ww + 4
HH = zz + 2 * ww + 1
nn = zz + ww
zet = aa + dd
cS = 16 * zet + 32 * AA * nn + 4 * AA ** 2
sS = cS / (4 * AA)
kS = sS - 4 * HH
Lsym = kS * ww - (dd + 4 * ww * nn + 4 * zz)
dsol = sp.solve(sp.Eq(Lsym, 0), dd)
assert len(dsol) == 1
dsol = sp.simplify(dsol[0])
dprinted = (aa ** 2 * ww + 12 * aa * ww ** 2 + 8 * aa * ww - 4 * aa * zz + 32 * ww ** 3 + 16 * ww ** 2 - 32 * ww * zz - 16 * zz) / (aa + 4 * ww + 4)
ok7 = sp.simplify(dsol - dprinted) == 0
allok &= rep('C Prop2.4: d solved from (L) equals printed formula', ok7)
Dres = 4 * AA * sS * zz - (sS ** 2 * aa - 16 * zet + 32 * sS * nn * ww + 64 * nn ** 2)
Dres = sp.factor(sp.together(Dres.subs(dd, dsol)))
Qp = (aa ** 4 + 44 * aa ** 3 * ww + 12 * aa ** 3 * zz + 24 * aa ** 3 + 592 * aa ** 2 * ww ** 2 + 288 * aa ** 2 * ww * zz
      + 624 * aa ** 2 * ww + 32 * aa ** 2 * zz ** 2 + 144 * aa ** 2 * zz + 160 * aa ** 2 + 2368 * aa * ww ** 3
      + 1216 * aa * ww ** 2 * zz + 3584 * aa * ww ** 2 + 128 * aa * ww * zz ** 2 + 1024 * aa * ww * zz + 1728 * aa * ww
      + 192 * aa * zz + 256 * aa + 2560 * ww ** 4 + 1024 * ww ** 3 * zz + 4864 * ww ** 3 + 768 * ww ** 2 * zz
      + 2816 * ww ** 2 + 512 * ww - 256 * ww * zz ** 2 - 512 * ww * zz - 256 * zz ** 2 - 256 * zz)
ok8 = sp.simplify(Dres + (aa + 4 * ww) * Qp / (aa + 4 * ww + 4) ** 2) == 0
allok &= rep('C Prop2.4: (D)-residual = -(a+4w) Q /(a+4w+4)^2 with printed Q', ok8)
# (dagger) from (L) and d>0: 4z = 4w^2+aw+4aw/A - d(1-4w/A)
ok9 = sp.simplify(sp.solve(sp.Eq(Lsym, 0), zz)[0] - (4 * ww ** 2 + aa * ww + 4 * aa * ww / AA - dd * (1 - 4 * ww / AA)) / 4) == 0
allok &= rep('C Prop2.4: (L) <=> 4z = 4w^2 + aw + 4aw/A - d(1-4w/A)', ok9)
# domination: substitute z = t*(w^2 + a w/2), 0<t<1, and check Q>0 termwise after the 4 dominations
t = sp.Symbol('t', positive=True)
Qt = sp.expand(Qp.subs(zz, t * (ww ** 2 + aa * ww / 2)))
# check Q>0 for 0<t<=1 by writing as polynomial in (a,w) with coefficients polynomials in t, and testing them on [0,1]
polyQ = sp.Poly(Qt, aa, ww)
neg = []
for mon, coef in polyQ.terms():
    cpoly = sp.Poly(coef, t)
    # minimum on [0,1]
    crit = [r for r in sp.real_roots(cpoly.diff(t)) if 0 <= r <= 1] if cpoly.degree() > 1 else []
    vals = [coef.subs(t, 0), coef.subs(t, 1)] + [coef.subs(t, r) for r in crit]
    if min(vals) < 0:
        neg.append((mon, coef))
allok &= rep('C Prop2.4: with z = t(w^2+aw/2), t in [0,1], every (a,w)-coefficient of Q is >= 0', len(neg) == 0,
             'negative coefficients: %s' % neg[:5])

# Cor 2.5 subtraction identity
kk_, wp, wm = sp.symbols('kappa wp wm')
L12 = kk_ * wp - (dd + 4 * wm * (zz + wm) + 4 * zz)
L21 = kk_ * wm - (dd + 4 * wp * (zz + wp) + 4 * zz)
ok10 = sp.expand((L12 - L21) - (wp - wm) * (kk_ + 4 * zz + 4 * wp + 4 * wm)) == 0
allok &= rep('C Cor2.5: (L12)-(L21) = (w+ - w-)(kappa+4z+4w+ +4w-)', ok10)

# ---------- 7. sympy cross-check of the certificate identity ----------
cert = json.load(open(os.path.join(HERE, '..', 'code_D', 'cert_F3.json')))
V = {nm: sp.Symbol(nm) for nm in cert['variables']}
loc = dict(V)
mult = {nm: sp.sympify(st, locals=loc) for nm, st in cert['multipliers'].items()}
# rebuild residuals in plain symbols matching JSON names
K_ = [V['k%d' % i] for i in range(3)]
a_ = [V['a%d' % i] for i in range(3)]
z_ = [V['z%d' % i] for i in range(3)]
d_ = [V['d%d' % i] for i in range(3)]
w_ = [[V.get('w%d%d' % (i, j)) for j in range(3)] for i in range(3)]
A_ = [a_[i] + 4 * w_[i][(i + 1) % 3] + 4 * w_[i][(i + 2) % 3] + 4 for i in range(3)]
H_ = [z_[i] + w_[(i + 1) % 3][i] + w_[(i + 2) % 3][i] + 1 for i in range(3)]
nu_ = [[(z_[j] + w_[i][j]) if i != j else None for j in range(3)] for i in range(3)]
sg_ = [K_[i] + 4 * H_[i] for i in range(3)]
ze_ = [a_[i] + d_[i] for i in range(3)]
tot = 0
for i in range(3):
    j, k = oth(i)
    tot += mult['K%d' % i] * (16 * ze_[i] + 16 * (A_[j] * nu_[i][j] + A_[k] * nu_[i][k]) + 4 * A_[j] * A_[k] - 4 * A_[i] * sg_[i])
    tot += mult['D%d' % i] * (sg_[i] ** 2 * a_[i] - 16 * ze_[i] + 16 * sg_[i] * (nu_[k][i] * w_[i][j] + nu_[j][i] * w_[i][k])
                              + 64 * nu_[k][i] * nu_[j][i] - 4 * A_[i] * sg_[i] * z_[i])
for i in range(3):
    for j in range(3):
        if i != j:
            k = third(i, j)
            tot += mult['L%d%d' % (i, j)] * (K_[i] * w_[i][j] - d_[k] - 4 * w_[j][i] * nu_[k][j] - 4 * z_[j])
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    tot += mult['C%d%d' % (i, j)] * (A_[i] * sg_[i] - A_[j] * sg_[j])
Qpoly = sp.Poly(sp.expand(tot), *[V[n] for n in cert['variables']])
stored = {tuple(e): sp.Rational(cf) for e, cf in cert['Q_terms']}
mine = {m: cf for m, cf in Qpoly.terms()}
allok &= rep('sympy path: sum lambda_r P_r == stored Q (677 terms, all > 0)',
             mine == stored and all(v > 0 for v in mine.values()), 'n=%d' % len(mine))

out.append('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')
print('\n'.join(out))
