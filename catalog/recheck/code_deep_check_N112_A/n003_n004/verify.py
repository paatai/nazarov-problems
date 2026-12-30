# Curated by Paata Ivanisvili
"""
RIGOROUS verification of one box certificate for n = 3 (exact rationals + ball arithmetic with 200 bits, python-flint):
conditions (A)-(E) of Section 1.3 of PROOF_n3_n4.md.
Claim proved by a passing file:  there is no origin symmetric convex body K in R^3 in covariance position with
   h * Funk(rho^2) = 1,   L1 <= min rho <= L2,   max rho <= H     [optional: max rho >= HH1, k in [k1,k2]; no file of this folder uses this].

Notation: x=1/rho, y=1/h=Funk(x^-2), a=grad x, q=grad y, 1/H<=y<=x<=1/L1, g=1/L1-1.
F = (1,X,U,G,T,Z), X=x^-2-1, U=x-3/2+x^-2/2, G=x^-5-1-5X/2, T=1/y-2+y, Z=y-1.
Quantities with mean >= 0 over the sphere:
 - F^T M F + grad F^T M' grad F                    if (A),(B),(C) hold (spectral conditions, incl. the shortest direction)
 - 2 x f1(x,y) - d_x f1 |a|^2 - d_y f1 a.q          for f1 >= 0 (nonnegative Bernstein coefficients on the triangle)
 - p0(x)+p1(x)|a|^2/g^2+q0(y)+q1(y)|q|^2/g^2 + c1/g^2(2x^2-2y^2-|a|^2-|q|^2)+c2/g^2(2/y^2-2/x^2-|a|^2/x^4-|q|^2/y^4)
      if (D) holds: C_a,C_g,S1,S2 > 0 on the triangle
 - nu_i times linear constraints on <rho^3>,<rho^5>    (only with k-information; not used here)
(E): the sum is  W + A|a|^2 + B a.q + D|q|^2  and is shown to be < 0 for all x,y in the triangle and all a,q with a.q >= y(x-y).
Usage: python3 verify.py cert.json [...]      prints PASS/FAIL per file; exit code 0 only if every file passes
"""
import sys, json, time
from math import comb, factorial
from fractions import Fraction
from flint import fmpq, fmpq_mat, arb, arb_mat, ctx
ctx.prec = 200
def Q(v, digits=11):
    """float -> nearby rational with a short decimal expansion"""
    fr = Fraction('%.*e' % (digits - 1, float(v)))
    return fmpq(fr.numerator, fr.denominator)
def Qd(v):
    fr = Fraction(repr(v)) if not isinstance(v, str) else Fraction(v)
    return fmpq(fr.numerator, fr.denominator)
Z0 = fmpq(0)
# ---------- Laurent polynomials in two variables: dict (i,j)->fmpq
def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        s = r.get(k, Z0) + c * v
        if s == 0: r.pop(k, None)
        else: r[k] = s
    return r
def mul(p, q):
    r = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            r[i + k, j + l] = r.get((i + k, j + l), Z0) + v * w
    return {k: v for k, v in r.items() if v != 0}
def scal(p, c): return {k: v * c for k, v in p.items()} if c != 0 else {}
def powr(p, n):
    r = {(0, 0): fmpq(1)}
    for _ in range(n): r = mul(r, p)
    return r
def dif(p, var):
    r = {}
    for (i, j), v in p.items():
        e = (i, j)[var]
        if e: r[(i - 1, j) if var == 0 else (i, j - 1)] = v * e
    return r
def shift(p, a, b): return {(i + a, j + b): v for (i, j), v in p.items()}
def one(c=1): return {(0, 0): fmpq(c)}
def lin(c0, cx, cy):
    r = {}
    if c0 != 0: r[0, 0] = fmpq(c0)
    if cx != 0: r[1, 0] = fmpq(cx)
    if cy != 0: r[0, 1] = fmpq(cy)
    return r
def cheb1(coefs, L):
    """sum coefs[k] T_k(L) for a linear polynomial L"""
    T = [one(), L]; r = {}
    for k, c in enumerate(coefs):
        if k >= 2: T.append(add(scal(mul(L, T[-1]), fmpq(2)), T[-2], -1))
        r = add(r, T[k], c)
    return r
# ---------- to the unit square: big = a+b t, small = a+b t s ; polynomial in (first,second)
class Square:
    def __init__(s, poly, first_big, a, b):
        """poly: dict in (v0,v1) with exponents >=0; if first_big then v0=a+bt, v1=a+bts else swapped"""
        if not first_big: poly = {(j, i): v for (i, j), v in poly.items()}
        d0 = max([i for i, j in poly] + [0]); d1 = max([j for i, j in poly] + [0])
        C = fmpq_mat(d0 + 1, d1 + 1)
        for (i, j), v in poly.items():
            assert i >= 0 and j >= 0
            C[i, j] = v
        # v1^j = sum_k comb(j,k) a^(j-k) b^k t^k s^k
        E = fmpq_mat(d1 + 1, d1 + 1)
        for j in range(d1 + 1):
            for k in range(j + 1): E[j, k] = comb(j, k) * a ** (j - k) * b ** k
        C2 = C * E                        # coefficient of v0^i (t s)^k
        E0 = fmpq_mat(d0 + 1, d0 + 1)
        for i in range(d0 + 1):
            for m in range(i + 1): E0[i, m] = comb(i, m) * a ** (i - m) * b ** m
        C3 = E0.transpose() * C2          # coefficient t^m (ts)^k
        dt = d0 + d1
        R = fmpq_mat(dt + 1, d1 + 1)
        for m in range(d0 + 1):
            for k in range(d1 + 1): R[m + k, k] = C3[m, k]
        while dt > 0 and all(R[dt, k] == 0 for k in range(d1 + 1)): dt -= 1
        s.R = R; s.dt = dt; s.ds = d1
    def matrix(s, nt, ns):
        M = arb_mat(nt + 1, ns + 1)
        for i in range(min(s.R.nrows(), nt + 1)):
            for j in range(s.R.ncols()):
                if s.R[i, j] != 0: M[i, j] = arb(s.R[i, j])
        for i in range(nt + 1, s.R.nrows()):
            for j in range(s.R.ncols()): assert s.R[i, j] == 0
        return M
_V = {}
def Vmat(n, lo, hi):
    """monomials t^m (m=0..n) -> Bernstein coefficients of degree n on [lo,hi] (rational dyadic)"""
    key = (n, lo, hi)
    if key not in _V:
        l0 = fmpq(lo.numerator, lo.denominator); d = fmpq(hi.numerator, hi.denominator) - l0
        U = fmpq_mat(n + 1, n + 1); B = fmpq_mat(n + 1, n + 1)
        for m in range(n + 1):
            for l in range(m + 1): U[m, l] = comb(m, l) * l0 ** (m - l) * d ** l
        for l in range(n + 1):
            for i in range(l, n + 1): B[l, i] = fmpq(comb(i, l), comb(n, l))
        _V[key] = arb_mat(U * B)
    return _V[key]
def cells(polys, test, nt, ns, maxcells=200000, start=2):
    """adaptive subdivision; test(list of coefficient matrices)->bool ; returns number of cells or None"""
    Ms = [p.matrix(nt, ns) for p in polys]
    F = Fraction; st = []
    for i in range(start):
        for j in range(start): st.append((F(i, start), F(i + 1, start), F(j, start), F(j + 1, start)))
    n = 0; mind = F(1)
    while st:
        t0, t1, s0, s1 = st.pop(); n += 1
        if n > maxcells: return None, (t0, t1, s0, s1)
        Vt = Vmat(nt, t0, t1).transpose(); Vs = Vmat(ns, s0, s1)
        B = [Vt * M * Vs for M in Ms]
        if test(B): continue
        if t1 - t0 < F(1, 2 ** 11): return None, (t0, t1, s0, s1)
        # split the longer side (s-direction measured with the size t of the triangle)
        if (t1 - t0) >= (s1 - s0) * max(t1, F(1, 8)): tm = (t0 + t1) / 2; st += [(t0, tm, s0, s1), (tm, t1, s0, s1)]
        else: sm = (s0 + s1) / 2; st += [(t0, t1, s0, sm), (t0, t1, sm, s1)]
    return n, None
def pos(B):
    return all(e > 0 for M in B for e in M.entries())
EPS = arb(10) ** -40; SL = arb(10) ** -9; BIG = arb(10) ** 16
def main_test(B):
    """Bernstein coefficients on a cell of v=-(W+B kap), p=-A, k=-B, d=-D, f=p kap, g=d kap (all times the same positive monomial).
    Sufficient for  v + ... > 0 on the cell:  p,d>0 ; k+2 sqrt(pd)>0 ; v+2 sqrt(f g)>SL.  Pointwise -S >= v + 2 sqrt(f g) because a.q >= kap >= 0.
    f,g >= 0 pointwise; coefficients in [-EPS,0) are replaced by 0, which changes v+2 sqrt(fg) by less than 1e-11 when all are < BIG (SL = 1e-9 absorbs it)."""
    v, p, k, d, f, g = [M.entries() for M in B]
    for z in p:
        if not z > 0: return False
    for z in d:
        if not z > 0: return False
    for pp, kk, dd in zip(p, k, d):
        if not kk > 0 and not kk + 2 * (pp * dd).sqrt() > 0: return False
    for z in f:
        if not (z > -EPS and z < BIG): return False
    for z in g:
        if not (z > -EPS and z < BIG): return False
    for vv, ff, gg in zip(v, f, g):
        if vv > SL: continue
        fl = ff.lower(); gl = gg.lower()
        if not (fl > 0 and gl > 0): return False
        if not vv + 2 * (fl * gl).sqrt() > SL: return False
    return True
def posdef(M):
    """LDL^T of an arb_mat, returns pivots or None"""
    n = M.nrows(); A = [[M[i, j] for j in range(n)] for i in range(n)]; piv = []
    for k in range(n):
        d = A[k][k]
        if not d > 0: return None
        piv.append(d)
        for i in range(k + 1, n):
            c = A[i][k] / d
            for j in range(k + 1, n): A[i][j] = A[i][j] - c * A[k][j]
    return piv
def report(ok, fn, C, out, names):
    """one short line per file"""
    s = '%s %s  L in [%s,%s], H*=%s' % ('PASS' if ok else 'FAIL', fn, C['L1'], C['L2'], C['H'])
    if ok: s += '; cells (E) %d, (D) %s; sum t_j %.4f, tail %.4f, last pivot of (C) %.4f' % (out['main cells'], '/'.join(str(out[k]) for k in names), out['t_j sum'], out['tail'], out['deg0 pivot'])
    else: s += '; ' + str(out)
    print(s + (' (k-information used)' if C['opts']['k2'] > 0 else ''), flush=True)
def verify(fn, verbose=True):
    t0 = time.time(); C = json.load(open(fn)); o = C['opts']; V = C['v']
    L1, L2, H = Qd(C['L1']), Qd(C['L2']), Qd(C['H'])
    a = 1 / H; b = 1 / L1 - a; g = 1 / L1 - 1; g2 = g * g
    assert L1 <= L2 and b > 0 and g > 0 and C['kap'] > 0 and o['J'] >= 2 and o['J'] % 2 == 0
    out = {}
    # ------------------------------------------------ multipliers as rationals
    iu = [(i, j) for i in range(6) for j in range(i, 6)]; iu1 = [(i, j) for i in range(5) for j in range(i, 5)]
    dg = [0, 1, 2, 2, 2, 1]
    M = [[Z0] * 6 for _ in range(6)]; M1 = [[Z0] * 6 for _ in range(6)]
    for (i, j), v in zip(iu, V['M']): M[i][j] = M[j][i] = Q(v) / g ** (dg[i] + dg[j])
    for (i, j), v in zip(iu1, V['M1']): M1[i + 1][j + 1] = M1[j + 1][i + 1] = Q(v) / g ** (dg[i + 1] + dg[j + 1])
    nu = [max(Z0, Q(v)) for v in V['nu']]; c1, c2 = [Q(v) for v in V['cc']]
    f1 = [max(Z0, Q(v)) for v in V['f1']]; ph = [Q(v) for v in V['phi']]; ps = [Q(v) for v in V['psi']]
    p0, p1, q0, q1 = [[Q(v) for v in V[k]] for k in ('p0', 'p1', 'q0', 'q1')]
    ax = C['ax']; w = [max(Z0, Q(v)) for v in C['w']]; kap = Q(C['kap'] * 0.999)
    # ------------------------------------------------ pointwise functions (variables 0:x, 1:y)
    X = {(-2, 0): fmpq(1), (0, 0): fmpq(-1)}
    U = {(1, 0): fmpq(1), (0, 0): fmpq(-3, 2), (-2, 0): fmpq(1, 2)}
    G = add({(-5, 0): fmpq(1), (0, 0): fmpq(-1)}, X, fmpq(-5, 2))
    T = {(0, -1): fmpq(1), (0, 0): fmpq(-2), (0, 1): fmpq(1)}
    Zf = {(0, 1): fmpq(1), (0, 0): fmpq(-1)}
    F = [one(), X, U, G, T, Zf]; Fx = [dif(f, 0) for f in F]; Fy = [dif(f, 1) for f in F]
    W = {}; A = {}; B = {}; D = {}
    for i in range(6):
        for j in range(6):
            if M[i][j] != 0: W = add(W, mul(F[i], F[j]), M[i][j])
            if M1[i][j] != 0:
                A = add(A, mul(Fx[i], Fx[j]), M1[i][j]); D = add(D, mul(Fy[i], Fy[j]), M1[i][j])
                B = add(B, add(mul(Fx[i], Fy[j]), mul(Fx[j], Fy[i])), M1[i][j])
    # f1
    P_ = lin((1 / L1) / b, -1 / b, 0); Q_ = lin(0, 1 / b, -1 / b); R_ = lin(-a / b, 0, 1 / b); D1 = o['D1']
    pP = [powr(P_, k) for k in range(D1 + 1)]; pQ = [powr(Q_, k) for k in range(D1 + 1)]; pR = [powr(R_, k) for k in range(D1 + 1)]
    phi1 = {}
    for (i, j, k), cf in zip([(i, j, D1 - i - j) for i in range(D1 + 1) for j in range(D1 + 1 - i)], f1):
        if cf != 0: phi1 = add(phi1, mul(mul(pP[i], pQ[j]), pR[k]), cf * factorial(D1) / (factorial(i) * factorial(j) * factorial(k)))
    W = add(W, shift(phi1, 1, 0), 2); A = add(A, dif(phi1, 0), -1); B = add(B, dif(phi1, 1), -1)
    # linear constraints
    if o['k2'] > 0:
        k1, k2, HH1 = Qd(o['k1']), Qd(o['k2']), Qd(o['HH1'])
        I0 = lambda k: 1 - k + k * k / 3
        l2 = lambda k: I0(k) / (5 * (fmpq(1, 3) - k / 2 + k * k / 5))
        def H02(k):
            bb = (3 * I0(k) - 1) / 2
            return I0(k) / (5 * (bb ** 3 / 3 + (1 - bb) * (bb * bb / 3 + bb * (1 - bb) / 6 + (1 - bb) ** 2 / 30)))
        A1, A2, s1, s2 = I0(k2) * 3 / 2, I0(k1) * 3 / 2, HH1 ** 2 / H02(k2), L2 ** 2 / l2(k1)
        W = add(W, {(-3, 0): fmpq(1), (0, 0): -A1}, nu[0] / g2); W = add(W, {(-3, 0): fmpq(-1), (0, 0): A2}, nu[1] / g2)
        W = add(W, {(-5, 0): fmpq(1), (-3, 0): -s1}, nu[2] / g2); W = add(W, {(-3, 0): s2, (-5, 0): fmpq(-1)}, nu[3] / g2)
    else: nu = [Z0] * 4          # without k-information the linear constraints are not used
    # area identities and p,q
    W = add(W, {(2, 0): fmpq(2), (0, 2): fmpq(-2)}, c1 / g2); A = add(A, one(), -c1 / g2); D = add(D, one(), -c1 / g2)
    W = add(W, {(0, -2): fmpq(2), (-2, 0): fmpq(-2)}, c2 / g2); A = add(A, {(-4, 0): fmpq(1)}, -c2 / g2); D = add(D, {(0, -4): fmpq(1)}, -c2 / g2)
    lx = lin(-2 * a / b - 1, 2 / b, 0); ly = lin(-2 * a / b - 1, 0, 2 / b)       # 2t-1 as functions of x, y
    W = add(W, cheb1(p0, lx)); W = add(W, cheb1(q0, ly)); A = add(A, cheb1(p1, lx), 1 / g2); D = add(D, cheb1(q1, ly), 1 / g2)
    kapp = {(1, 1): fmpq(1), (0, 2): fmpq(-1)}
    neg = lambda p: scal(shift(p, 12, 4), fmpq(-1))
    pv = neg(add(W, mul(B, kapp))); pp, pk, pd = neg(A), neg(B), neg(D)
    pols = [Square(q, True, a, b) for q in (pv, pp, pk, pd, mul(pp, kapp), mul(pd, kapp))]
    nt = max(q.dt for q in pols); ns = max(q.ds for q in pols)
    r, bad = cells(pols, main_test, nt, ns); out['main cells'] = r; out['deg'] = (nt, ns)
    if r is None: out['bad main'] = [float(q) for q in bad]
    ok = r is not None
    # ------------------------------------------------ side conditions (variables 0:R big, 1:x small)
    lR = lin(-2 * a / b - 1, 2 / b, 0); lX = lin(-2 * a / b - 1, 0, 2 / b); D2 = o['D2']
    TR = [cheb1([0] * k + [fmpq(1)], lR) for k in range(D2 + 1)]; TX = [cheb1([0] * k + [fmpq(1)], lX) for k in range(D2 + 1)]
    fi = {}; se = {}
    for (i, j), u, v in zip([(i, j) for i in range(D2 + 1) for j in range(D2 + 1 - i)], ph, ps):
        m = mul(TR[i], TX[j]); fi = add(fi, m, u); se = add(se, m, v)
    ww = {(2, 0): fmpq(1), (0, 2): fmpq(-1)}
    Ca = add(add(shift(fi, 2, 0), shift(mul(dif(fi, 0), ww), 1, 0)), se)                                   # * R^2
    Cg = add(add(shift(fi, 2, 2), shift(se, 2, 0)), shift(mul(dif(se, 1), ww), 0, 1), -1)                  # * x^2 R^2
    S1 = add(add(cheb1(p0, lX), mul(cheb1(p1, lX), ww), 1 / g2), add(shift(fi, 0, 1), {}, 0), -2)
    S1 = add(S1, mul(dif(fi, 1), ww)); dRx = {(1, 0): fmpq(1), (0, 1): fmpq(-1)}
    S1 = add(shift(S1, 0, 4), mul(dRx, dRx), -c2 / g2)                                                     # * x^4
    S2 = add(shift(cheb1(q0, lR), 1, 2), shift(mul(cheb1(q1, lR), ww), 3, 0), 1 / g2)
    S2 = add(add(S2, shift(se, 0, 2), -2), shift(mul(dif(se, 0), ww), 1, 0), -1)
    S2 = add(S2, shift(mul(dRx, dRx), 3, 0), -c1 / g2)                                                     # * x^2 R
    for nm, q in (('Ca', Ca), ('Cg', Cg), ('S1', S1), ('S2', S2)):
        sq = Square(q, True, a, b); r, bad = cells([sq], pos, sq.dt, sq.ds); out[nm] = r
        if r is None: out['bad ' + nm] = [float(z) for z in bad]; ok = False
    # ------------------------------------------------ spectral conditions
    J = o['J']; r_ = [fmpq(1)]
    for j in range(0, J + 2, 2): r_.append(-r_[-1] * fmpq(j + 1, j + 2))
    vs = [Qd(c[1]) for c in ax]; PJ = {}
    def leg(v):
        P = [fmpq(1), v]
        for n in range(1, J + 2): P.append(((2 * n + 1) * v * P[-1] - n * P[-2]) / (n + 1))
        return P
    PL = [leg(v) if c[0] == 'X' and w[i] != 0 else None for i, (c, v) in enumerate(zip(ax, vs))]
    def form(j, r):
        """matrix of the form on (X_j,U_j,G_j,T_j), Z_j = r X_j"""
        lam = j * (j + 1); K = [[M[i][k] + lam * M1[i][k] for k in range(6)] for i in range(6)]
        N = [[K[i][k] for k in range(1, 5)] for i in range(1, 5)]
        N[0][0] = K[1][1] + 2 * r * K[1][5] + r * r * K[5][5]
        for k in range(1, 4): N[0][k] = N[k][0] = K[1][k + 1] + r * K[5][k + 1]
        return N
    tsum = arb(0)
    for j in range(2, J + 1, 2):
        r = r_[j // 2]; N = form(j, r)
        if j == 2:   # G_2 = -5/2 X_2
            E = [[1, 0, fmpq(-5, 2), 0], [0, 1, 0, 0], [0, 0, 0, 1]]
            N = [[sum((fmpq(E[p][i]) * N[i][k] * E[q][k] for i in range(4) for k in range(4)), Z0) for q in range(3)] for p in range(3)]
        m = len(N); perm = list(range(1, m)) + [0]
        piv = posdef(arb_mat([[arb(N[p][q]) for q in perm] for p in perm]))
        if piv is None: ok = False; out['bad N'] = j; break
        cj = Z0
        for i, c in enumerate(ax):
            if w[i] != 0: cj += w[i] * (r if c[0] == 'Ze' else (-r * r if c[0] == 'RZe' else -PL[i][j]))
        tsum += arb((2 * j + 1) * cj * cj / 4) / piv[-1]
    # tail
    rJ = abs(r_[(J + 2) // 2]); lJ = (J + 2) * (J + 3)
    for sg in (1, -1):
        for t in (Z0, fmpq(1, lJ)):
            for (r1, r2) in ((Z0, Z0), (rJ / 2, Z0), (rJ, rJ * rJ)):
                K = [[M1[i][k] + t * M[i][k] for k in range(6)] for i in range(6)]
                N = [[K[i][k] for k in range(1, 5)] for i in range(1, 5)]
                N[0][0] = K[1][1] + 2 * sg * r1 * K[1][5] + r2 * K[5][5] - kap / g2
                for k in range(1, 4): N[0][k] = N[k][0] = K[1][k + 1] + sg * r1 * K[5][k + 1]
                if posdef(arb_mat([[arb(z) for z in row] for row in N])) is None: ok = False; out['bad tail'] = (sg, float(t), float(r1))
    cb = arb(0)
    for i, c in enumerate(ax):
        if w[i] == 0: continue
        if c[0] == 'Ze': cb += arb(w[i])
        elif c[0] == 'RZe': cb += arb(w[i] * rJ)
        else: cb += arb(w[i]) / (1 - arb(vs[i]) ** 2).sqrt().sqrt()
    tail = cb * cb * arb(g2) / (2 * arb.pi() * J * arb(kap))
    out['t_j sum'] = float(tsum.mid()); out['tail'] = float(tail.mid())
    # degree 0
    rhs = arb(0); lin0 = Z0
    for i, c in enumerate(ax):
        if c[0] == 'Ze': rhs += arb(w[i] * (1 / L2 - 1)); lin0 += w[i]
        elif c[0] == 'RZe': rhs += arb(w[i]) * (1 - arb(L2).sqrt()); lin0 -= w[i]
        else: rhs += arb(w[i] * (1 - L2 * L2 / (vs[i] * vs[i]))); lin0 -= w[i]
    N = [[arb(M[i][k]) for k in range(5)] for i in range(5)]
    N[0][0] = N[0][0] + rhs - tsum - tail
    N[1][1] = arb(M[1][1] + 2 * M[1][5] + M[5][5])
    for k in (0, 2, 3, 4): N[1][k] = N[k][1] = arb(M[1][k] + M[5][k])
    N[0][1] = N[1][0] = N[0][1] - arb(lin0) / 2
    pv0 = posdef(arb_mat([[N[i][k] for k in (4, 3, 2, 1, 0)] for i in (4, 3, 2, 1, 0)]))
    if pv0 is None: ok = False; out['bad j=0'] = True
    else: out['deg0 pivot'] = float(pv0[-1].mid())
    out['time'] = round(time.time() - t0, 1)
    if verbose: report(ok, fn, C, out, ('Ca', 'Cg', 'S1', 'S2'))
    return ok, out
if __name__ == '__main__':
    bad = 0
    for fn in sys.argv[1:]:
        ok, _ = verify(fn); bad += (not ok)
    print('files', len(sys.argv) - 1, 'failed', bad)
    sys.exit(0 if bad == 0 and len(sys.argv) > 1 else 1)
