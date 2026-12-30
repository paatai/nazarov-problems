# Curated by Paata Ivanisvili
"""
RIGOROUS verification of one box certificate for n = 4 (exact rationals + ball arithmetic with 200 bits, python-flint): conditions (A)-(E) of
Section 2.3 of PROOF_n3_n4.md.  (Formulas are written for general n >= 4; the bound of the spectral tail is implemented for n = 4 only, and asserted.)
Claim proved by a passing file: there is no origin symmetric convex body K in R^n with rho^(n+2) free of harmonics of degree 2 and
   h * Funk(rho^m) = 1 (m=n-1),   L1 <= min rho <= L2,   max rho <= H     [optional: max rho >= HH1, k in [k1,k2]].
The files of this folder use only (Q), (L) without beta, and (C); the other multipliers are absent there.
x=1/rho, y=1/h=Funk(x^-m), a=grad x, q=grad y, 1/H<=y<=x<=1/L1.
F=(1,X,U,G,T,Z), X=x^-m-1, U=x-1+X/m, G=x^-(n+2)-1-(n+2)/m X, T=1/y-2+y, Z=y-1;  Z_j=r_j X_j, G_2=-(n+2)/m X_2.
Valid quantities (mean >= 0):  (Q) spectral form with the shortest direction;  (T1) m x f1 - a.grad f1, f1=f1(x,y)>=0;
 (T2) m f2/y + q.grad f2 / y^2, f2>=0;  (G) al (1/L1^2-x^2-|a|^2) + be (H^2y^4-y^2-|q|^2), al,be>=0;  (N) k-information;
 (L) optional, t = Laplacian of y (an L^2 function for n>=4, t_j = -lambda_j r_j X_j):  Psi t + Psi_x a.q + Psi_y |q|^2 (mean 0), beta (m y + 2|q|^2/y - t) (beta>=0,
     from Delta h + m h >= 0), and -Ft t^2 in the spectral form (Q);
 (C) optional, n = 4, chain of polar charts: phi0,phi1,psi polynomials on T={(R,x): 1/H<=x<=R<=1/L1}, w=R^2-x^2, with
     C_al=phi0+phi0_R w/R-2x phi1, C_ga=phi0-2x phi1+phi1_x w, C_D=2phi1+psi/(R x^2)-psi_x w/(x R^3), C_E=2phi1+phi1_R w/R+psi/R^3  >= 0 on T, and
     S1=p0(x)+p1(x) w/g^2-3x phi0+phi0_x w >= 0, S2=q0(R)+q1(R)(R^4/x^2-R^2)/g^2-3psi/R-psi_R w/x^2 >= 0; then p0(x)+p1(x)|a|^2/g^2+q0(y)+q1(y)|q|^2/g^2 has mean >= 0;
     ca_1 (6x^2-2|a|^2-6y^2+4|q|^2) + ca_2 (6/y^2-2|q|^2/y^4-6/x^2+4|a|^2/x^4), ca>=0 (special case phi1=1, phi0=2x, psi=-2R x^2 and its dual).
Pointwise the sum is < 0 for all a,q with a.q >= y(x-y).     Usage: python3 verifyn.py cert.json [...]     (exit code 0 only if every file passes)
"""
import sys, json, time
from math import comb, factorial
from flint import fmpq, fmpq_mat, arb, arb_mat, ctx
from verify import cheb1, Q, Qd, Z0, add, mul, scal, powr, dif, shift, one, lin, Square, cells, main_test, posdef, pos, report
PIlo, PIhi = fmpq(3141592653589793, 10 ** 15), fmpq(3141592653589794, 10 ** 15)
def marg(k, n):
    m = n - 1
    I0 = sum((comb(m, i) * (-k) ** i / (i + 1) for i in range(m + 1)), Z0); I2 = sum((comb(m, i) * (-k) ** i / (i + 3) for i in range(m + 1)), Z0)
    b = (n * I0 - 1) / m
    J2 = b ** 3 / 3 + (1 - b) * (b * b / n + 2 * b * (1 - b) / (n * (n + 1)) + 2 * (1 - b) ** 2 / (n * (n + 1) * (n + 2)))
    return I0, I2, J2
def dimj(j, n): return (2 * j + n - 2) * comb(j + n - 3, n - 3) // (n - 2)
def bern(co, D, P, QQ, R):
    pP = [powr(P, k) for k in range(D + 1)]; pQ = [powr(QQ, k) for k in range(D + 1)]; pR = [powr(R, k) for k in range(D + 1)]; r = {}
    for (i, j, k), cf in zip([(i, j, D - i - j) for i in range(D + 1) for j in range(D + 1 - i)], co):
        if cf != 0: r = add(r, mul(mul(pP[i], pQ[j]), pR[k]), cf * factorial(D) / (factorial(i) * factorial(j) * factorial(k)))
    return r
def verify(fn, verbose=True):
    t0 = time.time(); C = json.load(open(fn)); o = C['opts']; V = C['v']; n = o['n']; m = n - 1
    L1, L2, H = Qd(C['L1']), Qd(C['L2']), Qd(C['H']); a = 1 / H; b = 1 / L1 - a; g = 1 / L1 - 1; g2 = g * g; out = {}; ok = True
    assert L1 <= L2 < 1 and b > 0 and C['kap'] > 0 and o['J'] >= 2 and o['J'] % 2 == 0
    iu = [(i, j) for i in range(6) for j in range(i, 6)]; iu1 = [(i, j) for i in range(5) for j in range(i, 5)]; dg = [0, 1, 2, 2, 2, 1]
    M = [[Z0] * 6 for _ in range(6)]; M1 = [[Z0] * 6 for _ in range(6)]
    for (i, j), v in zip(iu, V['M']): M[i][j] = M[j][i] = Q(v) / g ** (dg[i] + dg[j])
    for (i, j), v in zip(iu1, V['M1']): M1[i + 1][j + 1] = M1[j + 1][i + 1] = Q(v) / g ** (dg[i + 1] + dg[j + 1])
    nn = lambda key: [max(Z0, Q(v)) for v in V[key]]
    nu, f1, f2, al, be = nn('nu'), nn('f1'), nn('f2'), nn('al'), nn('be')
    ax = C['ax']; w = [max(Z0, Q(v)) for v in C['w']]; kap = Q(C['kap'] * 0.999)
    # pointwise functions
    p0 = fmpq(n + 2, m); X = {(-m, 0): fmpq(1), (0, 0): fmpq(-1)}
    U = add({(1, 0): fmpq(1), (0, 0): fmpq(-1)}, X, fmpq(1, m)); G = add({(-n - 2, 0): fmpq(1), (0, 0): fmpq(-1)}, X, -p0)
    T = {(0, -1): fmpq(1), (0, 0): fmpq(-2), (0, 1): fmpq(1)}; Zf = {(0, 1): fmpq(1), (0, 0): fmpq(-1)}
    F = [one(), X, U, G, T, Zf]; Fx = [dif(f, 0) for f in F]; Fy = [dif(f, 1) for f in F]; W = {}; A = {}; B = {}; D = {}
    for i in range(6):
        for j in range(6):
            if M[i][j] != 0: W = add(W, mul(F[i], F[j]), M[i][j])
            if M1[i][j] != 0:
                A = add(A, mul(Fx[i], Fx[j]), M1[i][j]); D = add(D, mul(Fy[i], Fy[j]), M1[i][j]); B = add(B, add(mul(Fx[i], Fy[j]), mul(Fx[j], Fy[i])), M1[i][j])
    P_ = lin((1 / L1) / b, -1 / b, 0); Q_ = lin(0, 1 / b, -1 / b); R_ = lin(-a / b, 0, 1 / b)
    ph = bern(f1, o['D1'], P_, Q_, R_) if f1 else {}; W = add(W, shift(ph, 1, 0), m); A = add(A, dif(ph, 0), -1); B = add(B, dif(ph, 1), -1)
    if f2: ph = bern(f2, o['D2'], P_, Q_, R_); W = add(W, shift(ph, 0, -1), m); B = add(B, shift(dif(ph, 0), 0, -2)); D = add(D, shift(dif(ph, 1), 0, -2))
    if al:
        ph = bern(al, o['Dab'], P_, Q_, R_); W = add(W, mul(ph, {(0, 0): 1 / L1 ** 2, (2, 0): fmpq(-1)}), 1 / g); A = add(A, ph, -1 / g)
        ph = bern(be, o['Dab'], P_, Q_, R_); W = add(W, mul(ph, {(0, 4): H * H, (0, 2): fmpq(-1)}), 1 / g); D = add(D, ph, -1 / g)
    if o['k2'] > 0:
        k1, k2, HH1 = Qd(o['k1']), Qd(o['k2']), Qd(o['HH1'])
        # kappa_n/(2 kappa_m): n=4: 3 pi/16
        assert n == 4; A1 = marg(k2, n)[0] * 16 / (3 * PIhi); A2 = marg(k1, n)[0] * 16 / (3 * PIlo)
        I0, I2, J2 = marg(k2, n); s1 = HH1 ** 2 / (I0 / ((n + 2) * J2))
        iso = arb(A1).sqrt().lower(); iso = Q(float(iso) * (1 - 1e-12), 14); assert arb(iso) ** 2 < arb(A1); s1 = max(s1, iso)          # s_K^n >= <rho^n> (n=4: s_K^2 >= A^(1/2))
        I0, I2, J2 = marg(k1, n); s2 = L2 ** 2 / (I0 / ((n + 2) * I2))
        W = add(W, {(-n, 0): fmpq(1), (0, 0): -A1}, nu[0] / g2); W = add(W, {(-n, 0): fmpq(-1), (0, 0): A2}, nu[1] / g2)
        W = add(W, {(-n - 2, 0): fmpq(1), (-n, 0): -s1}, nu[2] / g2); W = add(W, {(-n, 0): s2, (-n - 2, 0): fmpq(-1)}, nu[3] / g2)
    if 'ph0' in V:
        assert n == 4; p0_, p1_, q0_, q1_ = [[Q(v) for v in V[k]] for k in ('p0', 'p1', 'q0', 'q1')]; ca = nn('ca')
        lx = lin(-2 * a / b - 1, 2 / b, 0); ly = lin(-2 * a / b - 1, 0, 2 / b)
        W = add(W, cheb1(p0_, lx)); W = add(W, cheb1(q0_, ly)); A = add(A, cheb1(p1_, lx), 1 / g2); D = add(D, cheb1(q1_, ly), 1 / g2)
        W = add(W, {(2, 0): fmpq(6), (0, 2): fmpq(-6)}, ca[0] / g2); A = add(A, one(), -2 * ca[0] / g2); D = add(D, one(), 4 * ca[0] / g2)
        W = add(W, {(0, -2): fmpq(6), (-2, 0): fmpq(-6)}, ca[1] / g2); D = add(D, {(0, -4): fmpq(1)}, -2 * ca[1] / g2); A = add(A, {(-4, 0): fmpq(1)}, 4 * ca[1] / g2)
        # side conditions, variables 0:R (big), 1:x (small)
        lR = lin(-2 * a / b - 1, 2 / b, 0); lX = lin(-2 * a / b - 1, 0, 2 / b); Dc = o['Dc']
        TR = [cheb1([0] * k + [fmpq(1)], lR) for k in range(Dc + 1)]; TXs = [cheb1([0] * k + [fmpq(1)], lX) for k in range(Dc + 1)]; f0 = {}; f1_ = {}; se = {}
        for (i, j), u0, u1, u2 in zip([(i, j) for i in range(Dc + 1) for j in range(Dc + 1 - i)], V['ph0'], V['ph1'], V['psi']):
            mm_ = mul(TR[i], TXs[j]); f0 = add(f0, mm_, Q(u0)); f1_ = add(f1_, mm_, Q(u1)); se = add(se, mm_, Q(u2))
        ww = {(2, 0): fmpq(1), (0, 2): fmpq(-1)}
        Cal = add(add(shift(f0, 2, 0), shift(mul(dif(f0, 0), ww), 1, 0)), shift(f1_, 2, 1), -2)                               # * R^2
        Cga = add(add(f0, shift(f1_, 0, 1), -2), mul(dif(f1_, 1), ww))
        CD = add(add(scal(shift(f1_, 3, 2), fmpq(2)), shift(se, 2, 0)), shift(mul(dif(se, 1), ww), 0, 1), -1)                 # * x^2 R^3
        CE = add(add(scal(shift(f1_, 3, 0), fmpq(2)), shift(mul(dif(f1_, 0), ww), 2, 0)), se)                                # * R^3
        S1 = add(add(add(cheb1(p0_, lX), mul(cheb1(p1_, lX), ww), 1 / g2), shift(f0, 0, 1), -3), mul(dif(f0, 1), ww))
        S2 = add(add(add(shift(cheb1(q0_, lR), 1, 2), shift(mul(cheb1(q1_, lR), ww), 3, 0), 1 / g2), shift(se, 0, 2), -3), shift(mul(dif(se, 0), ww), 1, 0), -1)   # * x^2 R
        for nm, q in (('Cal', Cal), ('Cga', Cga), ('CD', CD), ('CE', CE), ('S1', S1), ('S2', S2)):
            sq = Square(q, True, a, b); r, bad = cells([sq], pos, sq.dt, sq.ds, maxcells=6000); out[nm] = r
            if r is None: ok = False; out['bad ' + nm] = [float(z) for z in bad]
    Ft = Z0; Et = {}
    if 'Ft' in V:
        Ft = Q(V['Ft'][0]) / g2; assert Ft > 0
        lx = lin(-2 * a / b - 1, 2 / b, 0); ly = lin(-2 * a / b - 1, 0, 2 / b); Dp = o['Dpsi']
        TX = [cheb1([0] * k + [fmpq(1)], lx) for k in range(Dp + 1)]; TY = [cheb1([0] * k + [fmpq(1)], ly) for k in range(Dp + 1)]; Ps = {}
        for (i, j), v in zip([(i, j) for i in range(Dp + 1) for j in range(Dp + 1 - i)], V['Psi']): Ps = add(Ps, mul(TX[i], TY[j]), Q(v) / g)
        be_ = scal(bern([max(Z0, Q(v)) for v in V['beta']], o['Dbe'], P_, Q_, R_), 1 / g) if V['beta'] else {}
        W = add(W, shift(be_, 0, 1), m); D = add(D, shift(be_, 0, -1), 2); D = add(D, dif(Ps, 1)); B = add(B, dif(Ps, 0)); Et = add(Ps, be_, -1)
    kapp = {(1, 1): fmpq(1), (0, 2): fmpq(-1)}; neg = lambda p: scal(shift(p, 2 * n + 6, 4), fmpq(-1))
    pv = neg(add(W, mul(B, kapp))); pp, pk, pd = neg(A), neg(B), neg(D); pf, pg = mul(pp, kapp), mul(pd, kapp)
    if Ft > 0:  # minimize over t: -Et t + Ft t^2 >= -Et^2/(4 Ft); multiply the scalar inequality by 4 Ft
        pv = add(scal(pv, 4 * Ft), shift(mul(Et, Et), 2 * n + 6, 4), -1); pf = scal(pf, 4 * Ft); pg = scal(pg, 4 * Ft)
    pols = [Square(q, True, a, b) for q in (pv, pp, pk, pd, pf, pg)]
    nt = max(q.dt for q in pols); ns = max(q.ds for q in pols); r, bad = cells(pols, main_test, nt, ns, maxcells=6000); out['main cells'] = r; out['deg'] = (nt, ns)
    if r is None: ok = False; out['bad main'] = [float(q) for q in bad]
    # spectral part
    J = o['J']; r_ = [fmpq(1)]
    for j in range(0, J + 2, 2): r_.append(-r_[-1] * fmpq(j + 1, j + n - 1))
    vs = [Qd(c[1]) for c in ax]
    def zon(v):
        P = [fmpq(1), v]
        for j in range(1, J + 2): P.append(((2 * j + n - 2) * v * P[-1] - j * P[-2]) / (j + n - 2))
        return P
    PL = [zon(v) if c[0] not in ('Ze', 'RZe') and w[i] != 0 else None for i, (c, v) in enumerate(zip(ax, vs))]
    tsum = arb(0)
    for j in range(2, J + 1, 2):
        r = r_[j // 2]; lam = j * (j + n - 2); K = [[M[i][k] + lam * M1[i][k] for k in range(6)] for i in range(6)]
        N = [[K[i][k] for k in range(1, 5)] for i in range(1, 5)]; N[0][0] = K[1][1] + 2 * r * K[1][5] + r * r * K[5][5]
        for k in range(1, 4): N[0][k] = N[k][0] = K[1][k + 1] + r * K[5][k + 1]
        N[0][0] -= Ft * (lam * r) ** 2
        if j == 2:
            E = [[fmpq(1), Z0, -p0, Z0], [Z0, fmpq(1), Z0, Z0], [Z0, Z0, Z0, fmpq(1)]]
            N = [[sum((E[p][i] * N[i][k] * E[q][k] for i in range(4) for k in range(4)), Z0) for q in range(3)] for p in range(3)]
        mm = len(N); perm = list(range(1, mm)) + [0]; piv = posdef(arb_mat([[arb(N[p][q]) for q in perm] for p in perm]))
        if piv is None: ok = False; out['bad N'] = j; break
        cj = Z0
        for i, c in enumerate(ax):
            if w[i] != 0:
                if c[0] == 'Ze': cj += w[i] * r
                elif c[0] == 'RZe': cj -= w[i] * r * r
                else: cj += w[i] * PL[i][j] * {'X': fmpq(-1), 'Xl': fmpq(1), 'Y': r, 'Yu': -r}[c[0]]
        tsum += arb(dimj(j, n) * cj * cj / 4) / piv[-1]
    rJ = abs(r_[(J + 2) // 2]); lJ = (J + 2) * (J + n)
    for sg in (1, -1):
        for t in (Z0, fmpq(1, lJ)):
            for (r1, r2) in ((Z0, Z0), (rJ / 2, Z0), (rJ, rJ * rJ)):
                K = [[M1[i][k] + t * M[i][k] for k in range(6)] for i in range(6)]; N = [[K[i][k] for k in range(1, 5)] for i in range(1, 5)]
                N[0][0] = K[1][1] + 2 * sg * r1 * K[1][5] + r2 * K[5][5] - kap / g2
                for k in range(1, 4): N[0][k] = N[k][0] = K[1][k + 1] + sg * r1 * K[5][k + 1]
                N[0][0] -= Ft * (1 - r2)                          # n = 4: lambda_j r_j^2 = 1 - r_j^2
                if posdef(arb_mat([[arb(z) for z in row] for row in N])) is None: ok = False; out['bad tail'] = (sg, float(t.p) / float(t.q), float(r1.p) / float(r1.q))
    # tail, n=4: |r_j| = 1/(j+1), |P_j(v)| <= 1/((j+1) sqrt(1-v^2)), dim (j+1)^2, sum_{j>J even} 1/(j(j+2)) = 1/(2(J+2))
    assert n == 4 and rJ == fmpq(1, J + 3); cb = arb(0)
    for i, c in enumerate(ax):
        if w[i] == 0: continue
        cb += arb(w[i]) if c[0] == 'Ze' else (arb(w[i] * rJ) if c[0] == 'RZe' else arb(w[i] * (rJ if c[0] in ('Y', 'Yu') else 1)) / (1 - arb(vs[i]) ** 2).sqrt())
    tail = cb * cb * arb(g2) / (8 * (J + 2) * arb(kap)); out['t_j sum'] = float(tsum.mid()); out['tail'] = float(tail.mid())
    rhs = arb(0); lin0 = Z0
    for i, c in enumerate(ax):
        if c[0] == 'Ze': rhs += arb(w[i] * (1 / L2 - 1)); lin0 += w[i]
        elif c[0] == 'RZe': rhs += arb(w[i]) * (1 - arb(L2) ** (arb(1) / m)); lin0 -= w[i]
        elif c[0] == 'X': rhs += arb(w[i] * (1 - (L2 / vs[i]) ** m)); lin0 -= w[i]            # rho |u.e| <= L
        elif c[0] == 'Xl': rhs += arb(w[i] * (L1 ** m - 1)); lin0 += w[i]                         # rho >= L1
        elif c[0] == 'Yu': rhs += arb(w[i] * (1 - 1 / L1)); lin0 -= w[i]                          # y <= 1/L1
        elif c[0] == 'Y':                                                                          # h <= support function of {|z.e|<=L2, |z|<=H}
            v = vs[i]; Gv = arb(H) if v * H <= L2 else arb(L2 * v) + arb((H * H - L2 * L2) * (1 - v * v)).sqrt()
            rhs += arb(w[i]) * (1 / Gv - 1); lin0 += w[i]
        else: raise ValueError(c)
    N = [[arb(M[i][k]) for k in range(5)] for i in range(5)]; N[0][0] = N[0][0] + rhs - tsum - tail; N[1][1] = arb(M[1][1] + 2 * M[1][5] + M[5][5])
    for k in (0, 2, 3, 4): N[1][k] = N[k][1] = arb(M[1][k] + M[5][k])
    N[0][1] = N[1][0] = N[0][1] - arb(lin0) / 2
    pv0 = posdef(arb_mat([[N[i][k] for k in (4, 3, 2, 1, 0)] for i in (4, 3, 2, 1, 0)]))
    if pv0 is None: ok = False; out['bad j=0'] = True
    else: out['deg0 pivot'] = float(pv0[-1].mid())
    out['time'] = round(time.time() - t0, 1)
    if verbose: report(ok, fn, C, out, ('Cal', 'Cga', 'CD', 'CE', 'S1', 'S2'))
    return ok, out
if __name__ == '__main__':
    bad = 0
    for fn in sys.argv[1:]: ok, _ = verify(fn); bad += (not ok)
    print('files', len(sys.argv) - 1, 'failed', bad)
    sys.exit(0 if bad == 0 and len(sys.argv) > 1 else 1)
