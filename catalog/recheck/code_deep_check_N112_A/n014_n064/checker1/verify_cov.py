# Curated by Paata Ivanisvili
"""
Exact verifier of ONE certificate (one parameter box) in covariance position.   usage: see check_cover.py

SETTING.  K=-K convex in R^n, m=n-1, h=support, rho=radial function, linear image and dilation chosen such that
    C_K=(n+2)Cov(K)=s^2 Id   and   h(u) * Funk(rho^m)(u) = 1.
Write x=1/rho, f=rho^m, y=1/h=Funk(f), g=rho^(n+2), q=rho^n, D=rho^(n+4)/v^2, t=Laplacian(y), Y=degree 2 part of f.
Means: <f>=<y>=iota, <q>=1/C, <g>=s^2/C, degree 2 part of g = 0, <t>=<Y>=<gY>=0.
BOX: L<=C<=H, u<=s<=v.   Constants (outward):  r<=min rho=min h, R>=max rho=max h (r=u*l(L), R=v*H0(H));
    il<=iota<=ih, il=1/(Hv), ih>=min(L^(-m/n), H^(1/n), theta^(-m/n));  lg=u^2/H<=<g><=hg=v^2/L;  Dlo<=<D><=Dhi.

CERTIFICATE = multipliers.  Put X=f-i0, d=y-i0.  E = B - Q - S, a quadratic form in (1,d,t,Y) for each x:
  B = eta y(x-y) + psi t + N(x) d t - H (r^-2-x^2) - m x (y1 + b (x-y))                                   mean <= 0
      because grad x.grad y>=y(x-y), |grad x|^2<=r^-2-x^2, Lap x+m x>=0 (tested with y1(x)+b(x-y)>=0) and, on every segment,
      ( b+y1'+H , (eta+b-psi'-N' d)/2 ; . , N ) >= 0 for 1/R<=y=i0+d<=x;   eta,H,b,y1,N>=0, psi,y1,N continuous piecewise linear
      (<N d t> = -<N|grad y|^2>-<N' d grad x.grad y>).
  S = la (x-y) + ga (y-1/R)(x-y) + be ((n-3+2R^2x^2) y - t) >= 0 pointwise   (la,ga,be>=0, linear on each segment)
  Optional for larger n (multipliers zl, tr, pb, Bk): <W min(x/xi,1/r)> >= <W M_xi y> for W>=0 (M_xi = latitude average; h(u')>=xi rho(u)), transport (T') and parallel body (P') inequalities, see rig.transport_const / parallel_const,
  and the kernels K_k, k>=3, acting on (f,g,D).
  Q = k0+h1 X+k d+l t+a1 X^2+a2 X d+a3 X t-a4 d^2+a5 d t-a6 t^2-G Y^2+2Y(P0+J g+P X+Qd d+Qt t-DY... )+ ...  (see code),
      <Q> >= Omega(iota,<g>,<D>) + sum_{j>=2 even} tr(S_j G_j),  G_j>=0 Gram matrix of the degree j parts of (f,g,D).
  Hence 0<=<E><=-Omega-sum tr(S_j G_j).   If Omega>=a on the admissible range of the means and S_j>=q e_f e_f^T:  a+q*sum_j|f_j|^2<=0.
VERIFIED HERE, exactly (rationals/integers; arb only for r,R,ih and the majorant F_2):
  signs, gradient blocks, S_j>=q for all even j (finite list + tail), Omega>=a, and E>=0 for all x in [1/R,1/r].
A-priori bounds (cert['V1'],['vV'],['vG'],['vY']): <(y-iota)^2><=V1, <|grad y|^2>=sum -t_j r_j|f_j|^2<=G1, |f_2|^2<=Y1, see rig.apriori.
G-mode (cert['gm'], used for the ball box when n>=27): E-q G>=0 pointwise with G>=f log f-f+1, so a+q<G><=0 and <f log f-f+1> <= -a/q.
V-mode (cert['vm']): S_j>=q r_j^2 e_f e_f^T, so a+q <(y-iota)^2> <= 0.   Caps (cert['cap']): <(y-i0)^2> >= kappa_k sigma(rho>=1/x_k), rig.cap_kappa.
Result: (a,q) proven.  a>0,q>=0 : the box is excluded.  a<0<q : <X^2>-<X>^2 = sum_j |f_j|^2 <= -a/q for every solution in the box.
"""
import json, sys
from functools import lru_cache
from flint import fmpq, fmpz, arb, arb_mat, arb_poly
import rig
from rig import Q, rup, rdown

ONE, ZERO = fmpq(1), fmpq(0)


def lam_kj(n, k, j):
    """multiplier in degree j=2i of the kernel proportional to (e.w)^(2k) with row integral one"""
    if j is None or j > 2 * k: return ZERO
    l = ONE
    for p in range(j // 2): l *= fmpq(2 * k - 2 * p, n + 2 * k + 2 * p)
    return l


class Fail(Exception):
    pass


def Q_(z):
    """rational given as 'a/b' or decimal"""
    return Q(z.split('/')[0]) / Q(z.split('/')[1]) if '/' in z else Q(z)


def need(cond, msg):
    if not cond: raise Fail(msg)


def box_constants(n, L, H, u, v, theta, ce=fmpq(8)):
    """returns ('empty', why) or dict of rational constants"""
    m = n - 1
    need(L > 0 and L <= H and 0 < u <= v, 'box')
    il = 1 / (H * v)                                             # iota >= 1/(C s)
    ih = min(rup(arb(theta) ** fmpq(-m, n)), rup(arb(L) ** fmpq(-m, n)), rup(arb(H) ** fmpq(1, n)))
    if il > ih: return ('empty', 'iota')
    if not (rig.a0(n) / arb(L) > fmpq(1, n)): return ('empty', 'cone')  # a0/C>=1/n always
    if n >= 18 and arb(u) * arb(L) ** fmpq(1, n) > arb(rig.Sn_up(n)) ** fmpq(m, n): return ('empty', 'entropy')   # (snbox) l.2016: s C^(1/n)=exp(a(K)/n)
    r = rdown(arb(u) * arb(rig.L0_low(n, L)))
    if arb(r) ** m >= arb(ih): return ('empty', 'min rho^m >= iota')
    h0 = rig.H0_up(n, H)
    if h0 <= 1: return ('empty', 'max rho <= s')
    R = rup(arb(v) * arb(h0))
    if arb(R) ** m <= arb(il): return ('empty', 'max rho^m <= iota')
    lam_n = min(fmpq(n + 4, n + 2), fmpq(n + 1, n + 3))          # fourth moments (Letwin), l.2184-2189
    return ('ok', dict(il=il, ih=ih, r=r, R=R, lg=u * u / H, hg=v * v / L, Dlo=u ** 4 / (H * v * v),
                       Dhi=lam_n * (n + ce) / (n + 2) * v * v / L, lam_n=lam_n))


def psd(M):
    """exact test of positive semidefiniteness by LDL^T for a symmetric matrix of fmpq (list of lists)"""
    k = len(M); A = [list(r) for r in M]
    for i in range(k):
        p = A[i][i]
        if p < 0: return False
        if p == 0:
            if any(A[i][j] != 0 for j in range(i + 1, k)): return False
            continue
        for a in range(i + 1, k):
            c = A[a][i] / p
            if c != 0:
                for b in range(a, k): A[b][a] = A[a][b] = A[a][b] - c * A[i][b]
    return True


def families(n, r, R, v):
    """nonnegative radial functions a f + b g + c D + e, as (a,b,c,e)"""
    m = n - 1; z, o = ZERO, ONE
    T = lambda h: (-fmpq(n + 2, m) * h ** 3, o, z, fmpq(3, m) * h ** (n + 2))      # tangent of g=f^((n+2)/m) at f=h^m
    d = {'f': (o, z, z, z), 'g': (z, o, z, z), 'D': (z, z, o, z), 'gr': (-r ** 3, o, z, z), 'fR': (o, -1 / R ** 3, z, z),
         'Dr': (z, -r * r / (v * v), o, z), 'gR': (z, o, -v * v / (R * R), z)}
    for h in ('0.9', '0.95', '1', '1.05', '1.1', '1.2'): d['T' + h] = T(Q(h))
    return d


LETTERS = 'abcdhijlmnopq'                                                                # names of the extra radial functions E_0, E_1, .. in the field sg


def verify(cert, theta, maxdepth=6, stats=None, J0=None, hook=None, V1=None):
    """the test with the smallest J0 of the list for which the tail j > J0 is settled by the bounds of |r_j|, |t_j|, |P_j(xi)| (all even degrees j <= J0 are tested one by one)"""
    if J0 is not None: return verify_J(cert, theta, maxdepth, stats, J0, hook, V1)
    for J in (60, 100, 160, 220):
        try: return verify_J(cert, theta, maxdepth, stats, J, hook, V1)
        except Fail as e:
            if 'spectral tail' not in str(e) or J == 220: raise


def verify_J(cert, theta, maxdepth=6, stats=None, J0=60, hook=None, V1=None):
    n = cert['n']; m = n - 1
    L, H, u, v = [Q(b) for b in cert['box']]
    ce = Q(cert.get('ce', '8')); need(ce == 8 or ce == fmpq(5568, 1000), 'ce')       # Var|X|^2 <= ce n for even isotropic log-concave X: 8 (Letwin) or 5.568 >= 4+28.223/18 (H^{-1}-inequality and Stein kernel, PROOF 6.6)
    st, K = box_constants(n, L, H, u, v, theta, ce)
    if st == 'empty': return ('empty', K)
    if 'iota' in cert:                                            # third box parameter: only iota in this interval is treated
        K['il'] = max(K['il'], Q(cert['iota'][0])); K['ih'] = min(K['ih'], Q(cert['iota'][1]))
        if K['il'] > K['ih']: return ('empty', 'iota')
    if 'rR' in cert:                                              # improved radii, justified by the caller (local bootstrap)
        K['r'], K['R'] = max(K['r'], Q(cert['rR'][0])), min(K['R'], Q(cert['rR'][1]))
    r, R, il, ih, lg, hg, lam_n = (K[k] for k in ('r', 'R', 'il', 'ih', 'lg', 'hg', 'lam_n'))
    p = {k: ([Q(x) for x in w] if isinstance(w, list) else Q(w)) for k, w in cert['p'].items()}
    lat = [(a, b, Q(xi), Q(w)) for a, b, xi, w in cert['lat']]
    wu = [(nm, Q(w)) for nm, w in cert['wu']]
    zl = [(a, Q(xi), Q(w)) for a, xi, w in cert.get('zl', [])]                    # support comparison at two directions (l.1910-1915)
    need(all(w >= 0 and 0 < xi < 1 for a, xi, w in zl), 'sign zl')
    trv = [(Q_(z), Q(w)) for z, w in cert.get('tr', [])]; pbv = [(Q(e_), None if yy == 'L' else Q(yy), Q(al), Q(w)) for e_, yy, al, w in cert.get('pb', [])]
    need(all(y0 > 0 and w >= 0 for y0, w in trv) and all(e_ > 0 and 0 < al < 1 and w >= 0 and (yy is None or yy > 0) for e_, yy, al, w in pbv), 'sign tr/pb')
    i0 = Q(cert['i0']); a = Q(cert['a']); qq = Q(cert['q'])
    kn = [Q(x) for x in cert['kn']]; N = len(kn) - 1
    gmode = bool(cert.get('gm')); vm = bool(cert.get('vm')); qS = ZERO if gmode or vm else qq                       # G-mode: a + q <G> <= 0 instead of a + q sum|f_j|^2 <= 0
    g_ = p.get
    fam = families(n, r, R, v)
    # ---- 1. signs and multiplier blocks
    for nm in ('tau', 'taug', 'tauD', 'W1', 'W2', 'W3', 'W4', 'bb', 'p11', 'p22'): need(p[nm] >= 0, 'sign ' + nm)
    for nm in ('eta', 'H'): need(len(p[nm]) == N and all(z >= 0 for z in p[nm]), 'sign ' + nm)
    for nm in ('la', 'ga', 'be'): need(len(p[nm]) == 2 * N and all(z >= 0 for z in p[nm]), 'sign ' + nm)
    need(len(p['y1']) == N + 1 and all(z >= 0 for z in p['y1']) and len(p['psi']) == N + 1, 'y1/psi')
    need(all(w >= 0 and 0 < xi < 1 for *_, xi, w in lat) and all(w >= 0 for _, w in wu), 'sign lat/wu')
    need(psd([[p['p11'], p['p12']], [p['p12'], p['p22']]]), 'p block')
    pe = Q(cert.get('pe', '0')); need(pe >= 0, 'sign pe')                      # scalar multiplier of <rho^(n+4)> <= lam_n (n+ce)/(n+2) s^4/C; ce must NOT be used in the matrix block p11,p12,p22 (it bounds only the entry E|X|^4)
    B = [[p['Bff'], p['Bfg'], p['BfD']], [p['Bfg'], p['Bgg'], p['BgD']], [p['BfD'], p['BgD'], p['BDD']]]
    need(psd(B), 'B block')
    # the same with the kernels K_k, k>=3 (l.1868-1928): Bk[k] acts on the same vector (f,g,D)
    BK = {}
    for k_, z in cert.get('Bk', {}).items():
        z = [Q(w) for w in z]; k_ = int(k_); need(k_ >= 3 and 2 * k_ + 2 < n, 'k'); BK[k_] = [[z[0], z[1], z[3]], [z[1], z[2], z[4]], [z[3], z[4], z[5]]]; need(psd(BK[k_]), 'B block k=%d' % k_)
    Nx = p['N'] if 'N' in p else [p['M']] * (N + 1)                                # weight N(x) of d t (constant M in the older certificates)
    need(len(Nx) == N + 1 and all(z >= 0 for z in Nx), 'sign N')
    # ---- 2. grid and gradient blocks
    need(kn[0] * R <= 1 and kn[-1] * r >= 1 and all(kn[i] < kn[i + 1] for i in range(N)), 'grid')
    for i in range(N):
        h = kn[i + 1] - kn[i]
        A = p['bb'] + (p['y1'][i + 1] - p['y1'][i]) / h + p['H'][i]
        c_ = p['eta'][i] + p['bb'] - (p['psi'][i + 1] - p['psi'][i]) / h; dN = (Nx[i + 1] - Nx[i]) / h
        # ( A , (c_-N' d)/2 ; . , N(x) ) >= 0 for x in the segment and 1/R<=y<=x, d=y-i0: concave in (x,d), so the 4 vertices suffice
        need(A >= 0 and all(4 * A * Nx[k] >= (c_ - dN * d_) ** 2 for k in (i, i + 1) for d_ in (1 / R - i0, kn[k] - i0)), 'gradient block %d' % i)
    t2v = [(int(k_), Q(ys), Q(w)) for k_, ys, w in cert.get('t2', [])]                         # second transport inequality (rig.T2_const) with t=1/kn[k_], ys>kn[k_]: <rho^n (min(rho^2/t^2,1)-2 beta/t+1)+(k2/L)(y-ys)^2> >= 0
    need(all(1 <= k_ <= N - 1 and w >= 0 and ys > kn[k_] for k_, ys, w in t2v), 'sign t2')
    caps = [(int(k_), Q(b1), Q(w)) for k_, b1, w in cert.get('cap', [])]                      # <(y-i0)^2> >= kappa sigma(x<=x_k), see rig.cap_kappa; V1: proved bound of <(y-iota)^2>
    need(all(1 <= k_ <= N and w >= 0 and 0 < b1 <= 3 for k_, b1, w in caps), 'sign cap')
    if 'V1' in cert: need((V1 is not None and V1 <= Q(cert['V1'])) or (cert.get('V1ap') and rig.V1_apriori(n, L, v, il, ih) <= Q(cert['V1'])), 'V1 not justified')
    vV = Q(cert.get('vV', '0')); need(vV >= 0 and (vV == 0 or 'V1' in cert), 'vV')       # multiplier of V1 - sum r_j^2 |f_j|^2 >= 0
    vG, vY = Q(cert.get('vG', '0')), Q(cert.get('vY', '0')); need(vG >= 0 and vY >= 0, 'vG/vY')      # multipliers of the a-priori bounds G1 - sum -t_j r_j|f_j|^2 >= 0, Y1 - |f_2|^2 >= 0 (rig.apriori)
    APR = rig.apriori(n, L, v, il, ih) if vG > 0 or vY > 0 else None; need(APR is not None or (vG == 0 and vY == 0), 'a priori')
    vD = Q(cert.get('vD', '0')); need(vD >= 0, 'vD'); QD = rig.D4_bound(n, L, v) if vD > 0 else ZERO                          # multiplier of QD - |Pi_4 D|^2 >= 0 (fourth cumulant bound)
    # kappa=iota-i0 as fifth pointwise variable (a constant function): free multipliers of the identities <kappa F>=kappa <F>, F=kappa,1,X,g,D,d,t,Y, and pointwise products with kappa-k1>=0, k2-kappa>=0
    KAP = {k_: Q(w) for k_, w in cert['kap'].items()} if 'kap' in cert else None; kpr = {}
    for nm in ('ks', 'l-', 'l+', 'g-', 'g+'):
        if nm in cert: kpr[nm] = [Q(w) for w in cert[nm]]; need(KAP is not None and len(kpr[nm]) == 2 * N and all(w >= 0 for w in kpr[nm]), 'sign ' + nm)
    ka1, ka2 = il - i0, ih - i0
    # slab in mubar=<m(x)>, m=f(rho/s0-1)^2(rho/s0+2)/2=f-(3/2)rho^n/s0+(1/2)rho^(n+2)/s0^3>=0: only solutions with mu1<=mubar<=mu2 are treated (mu2>=9: no upper bound)
    MU = [Q(z) for z in cert['mu']] if 'mu' in cert else None; mm = {k_: Q(w) for k_, w in cert.get('mm', {}).items()}
    need(all(w >= 0 for w in mm.values()) and (not mm or (MU is not None and KAP is not None and MU[2] > 0)) and (MU is None or MU[1] < 9 or all(mm.get(z, ZERO) == 0 for z in ('m+', 'm+a', 'm+b'))), 'mu slab')
    # extra radial functions E_a, xf[a]=['s',ia,ib]: E_a=theta(x) f, theta=1 for x<=kn[ia], 0 for x>=kn[ib], linear between (0<=E_a<=f);  xf[a]=['D',k]: E_a=rho^(n+2k)/v^(2k-2), k>=3.
    # The vector (f,g,D) is replaced by (f,g,D,E_0,..); xm[a]: free multipliers of the exact identities for E_a F, F=E_a,1,X,g,D,d,t,Y,kappa,phi;  BE[k]: PSD matrices of the kernels K_k, k>=2, on the long vector (then B=BK=0)
    # phi=K_2D-Dc as sixth pointwise variable (field phi): mean Dbar-Dc, harmonics l2_j D_j (j=2,4);  0<=Dc+phi<=U_2(x);  BP: PSD matrix of the kernel K_2 with K_2D/D=(Dc+phi)/D instead of its bound U_2/D
    XF = cert.get('xf', []); M_ = len(XF); need(M_ <= len(LETTERS), 'number of extra functions'); XM = [{k_: Q(w) for k_, w in z.items()} for z in cert.get('xm', [])]; BE = {}; d3 = 3 + M_
    if M_:
        need(len(XM) == M_ and KAP is not None and not BK and all(w == 0 for rw in B for w in rw) and not zl and all(isinstance(w, int) for z in XF for w in z[1:]) and all((z[0] == 's' and 0 <= z[1] < z[2] <= N) or (z[0] == 'D' and 3 <= z[1] and 2 * z[1] + 2 < n) for z in XF), 'xf')
        for k_, z in cert['BE'].items():
            k_ = int(k_); z = [[Q(w) for w in rw] for rw in z]; need(k_ >= 2 and 2 * k_ + 2 < n and len(z) == d3 and all(len(rw) == d3 for rw in z) and all(z[i][j] == z[j][i] for i in range(d3) for j in range(d3)), 'BE'); need(psd(z), 'B block k=%d' % k_); BE[k_] = z
        fam = {nm: w + (ZERO,) * M_ for nm, w in fam.items()}
        for a_ in range(M_):
            un = tuple(ONE if b_ == a_ else ZERO for b_ in range(M_)); fam['e%d' % a_] = (ZERO, ZERO, ZERO, ZERO) + un; 
            if XF[a_][0] == 's': fam['r%d' % a_] = (ONE, ZERO, ZERO, ZERO) + tuple(-z for z in un)                       # E_a>=0, f-E_a>=0
    PH = cert.get('phi'); BP = None
    if PH is not None:
        need(KAP is not None and M_ > 0, 'phi'); PH = {k_: ([Q(z) for z in w] if isinstance(w, list) and k_ != 'BP' else w if k_ == 'BP' else Q(w)) for k_, w in PH.items()}; BP = [[Q(z) for z in rw] for rw in PH['BP']]; Dc = PH['Dc']
        need(len(BP) == d3 and all(len(rw) == d3 for rw in BP) and all(BP[i][j] == BP[j][i] for i in range(d3) for j in range(d3)) and psd(BP), 'BP'); need(all(len(PH[z]) == 2 * N and all(w >= 0 for w in PH[z]) for z in ('pu', 'pl', 'pq')), 'sign phi')
    vc = lambda A_: (A_[0], A_[1], A_[2]) + tuple(A_[4:])                                                            # coefficients in (f,g,D,E..), A_[3] is the constant
    CAP = [(k_, w, rig.cap_kappa(n, 1 / kn[k_], il, ih, Q(cert['V1']) if 'V1' in cert else None, b1)) for k_, b1, w in caps]
    # ---- 3. spectral blocks S_j
    l2 = {2: fmpq(4, n + 4), 4: fmpq(8, (n + 4) * (n + 6))}      # multipliers of the kernel n(n+2)(e.w)^4/3
    rj = rig.rj(n, J0 + 2)
    tj = {j: -j * (j + n - 2) * rj[j] for j in rj}
    WUv = [(fam[nm], w) for nm, w in wu]
    assert all(A_[2] == 0 for A_, w in WUv)           # W in <W U_2> has no D-component

    def S(j, rr, tt, PP):
        """matrix of degree j in (f,g,D); PP: xi -> P_j(xi)"""
        F = p['a1'] + p['a2'] * rr + (p['a3'] - p['tau']) * tt - p['a4'] * rr * rr + p['a5'] * rr * tt - p['a6'] * tt * tt
        fg = p['U0'] + p['Ud'] * rr + (p['Ut'] - p['taug'] / 2) * tt
        fD = p['DX'] + p['Dd'] * rr + (p['Dt'] - p['tauD'] / 2) * tt
        S_ = [[F, fg, fD], [fg, p['Bg'], p['Dg']], [fD, p['Dg'], p['DD']]]
        if j == 2:
            S_[0][0] += -p['G'] + 2 * (p['P'] + p['Qd'] * rr + p['Qt'] * tt) - 4 * lam_n * v ** 4 / L * p['p22']
            S_[0][2] += p['DY']; S_[2][0] = S_[0][2]
        if M_:
            for rw in S_: rw += [ZERO] * M_
            S_ += [[ZERO] * d3 for _ in range(M_)]
            for a_, z in enumerate(XM):
                c_ = z['eX'] + z['ed'] * rr + z['et'] * tt + (z['eY'] if j == 2 else ZERO)
                for b_, w in ((0, c_), (1, z['eG']), (2, z['eD'])): S_[b_][3 + a_] += w; S_[3 + a_][b_] += w
                S_[3 + a_][3 + a_] += z['ee']
                for b_ in range(a_): w = z['x%d' % b_]; S_[3 + a_][3 + b_] += w; S_[3 + b_][3 + a_] += w
            for k_, Bm in BE.items():
                lk = lam_kj(n, k_, j)
                if lk != 0:
                    for a_ in range(d3):
                        for b_ in range(d3): S_[a_][b_] += lk * Bm[a_][b_]
        l = l2.get(j, ZERO)
        if PH is not None and l != 0:
            for b_, w in enumerate([PH['pX'], PH['pG'], PH['pD']] + [z['ep'] for z in XM]): S_[b_][2] += l * w; S_[2][b_] += l * w
            w = l * (PH['pd'] * rr + PH['pt'] * tt + (PH['pY'] if j == 2 else ZERO)); S_[0][2] += w; S_[2][0] += w; S_[2][2] -= PH['pp'] * l * l
            for a_ in range(d3):
                for b_ in range(d3): S_[a_][b_] += l * BP[a_][b_]
        if l != 0:
            for a_ in range(3):
                for b_ in range(3): S_[a_][b_] += l * B[a_][b_]
            for A_, w in WUv:                                                 # A_[2]=0
                for b_, z in enumerate(vc(A_)):
                    if z != 0: S_[b_][2] += l * w * z / 2; S_[2][b_] += l * w * z / 2
        for k_, Bm in BK.items():
            lk = lam_kj(n, k_, j)
            if lk != 0:
                for a_ in range(3):
                    for b_ in range(3): S_[a_][b_] += lk * Bm[a_][b_]
        if rr != 0:
            for nm, xi, w in zl:                                             # <W min(x/xi,1/r)> >= <W M_xi y> = Wbar iota + sum r_j P_j(xi) <W_j,f_j>
                A1 = fam[nm]; c_ = w * rr * PP(xi)
                S_[0][0] += c_ * A1[0]
                for b_ in (1, 2): S_[0][b_] += c_ * A1[b_] / 2; S_[b_][0] = S_[0][b_]
        for n1, n2, xi, w in lat:
            P_ = PP(xi)
            if P_ == 0: continue
            A1, A2 = vc(fam[n1]), vc(fam[n2])
            for a_ in range(d3):
                for b_ in range(d3): S_[a_][b_] -= w * P_ * (A1[a_] * A2[b_] + A1[b_] * A2[a_]) / 2
        return S_
    xis = sorted(set([xi for *_, xi, w in lat] + [xi for _, xi, w in zl]), key=lambda z: float(int(z.p)) / float(int(z.q)))
    Pt = {xi: rig.Pj(n, J0 + 2, xi) for xi in xis}
    for j in range(2, J0 + 1, 2):
        S_ = S(j, rj[j], tj[j], lambda xi: Pt[xi][j])
        S_[0][0] -= qS if not vm else qq * rj[j] * rj[j]
        S_[0][0] += vV * rj[j] * rj[j] - vG * tj[j] * rj[j] + (vY if j == 2 else ZERO)      # (dropped in the tail, where they are >=0)
        if j == 4: S_[2][2] += vD
        if j == 2: S_ = [[S_[a_][b_] for b_ in range(d3) if b_ != 1] for a_ in range(d3) if a_ != 1]       # degree two part of g vanishes
        need(psd(S_), 'spectral j=%d' % j)
    # tail j>=J0+2: |r_j|<=rb, |t_j|<=tb (decreasing for n>=7, l.1706), |P_j(xi)|<=Pb
    need(n >= 7, 'n'); rb, tb = abs(rj[J0 + 2]), abs(tj[J0 + 2])
    Sinf = S(None, ZERO, ZERO, lambda xi: ZERO); Sinf[0][0] -= qS
    dev = [[ZERO] * d3 for _ in range(d3)]
    if vm: dev[0][0] += qq * rb * rb
    dev[0][0] += abs(p['a2']) * rb + abs(p['a3'] - p['tau']) * tb + abs(p['a4']) * rb * rb + abs(p['a5']) * rb * tb + abs(p['a6']) * tb * tb
    dev[0][1] += abs(p['Ud']) * rb + abs(p['Ut'] - p['taug'] / 2) * tb
    dev[0][2] += abs(p['Dd']) * rb + abs(p['Dt'] - p['tauD'] / 2) * tb
    for a_, z in enumerate(XM): dev[0][3 + a_] += abs(z['ed']) * rb + abs(z['et']) * tb
    for nm, xi, w in zl:                                                     # |P_j|<=1
        A1 = fam[nm]; dev[0][0] += w * rb * abs(A1[0]); dev[0][1] += w * rb * abs(A1[1]) / 2; dev[0][2] += w * rb * abs(A1[2]) / 2
    for n1, n2, xi, w in lat:
        Pb = rig.P_tail(n, xi, (J0 + 2) // 2); A1, A2 = vc(fam[n1]), vc(fam[n2])
        for a_ in range(d3):
            for b_ in range(a_, d3): dev[a_][b_] += w * Pb * abs(A1[a_] * A2[b_] + A1[b_] * A2[a_]) / 2
    # Sinf - (sum of |deviations| on the diagonal) >= 0 ; scaled 2|v_i v_j| <= s v_i^2 + v_j^2/s with s=1
    for a_ in range(d3):
        for b_ in range(a_ + 1, d3): dev[a_][a_] += dev[a_][b_]; dev[b_][b_] += dev[a_][b_]
    for a_ in range(d3): Sinf[a_][a_] -= dev[a_][a_]
    need(psd(Sinf), 'spectral tail')
    # ---- 4. constant harmonics: Omega(iota,gbar,Dbar) >= a on the box of the means, coordinates omega=(1,iota-i0,gbar,Dbar)
    e1 = [ONE, ZERO, ZERO, ZERO]; ek = [ZERO, ONE, ZERO, ZERO]; ei = [i0, ONE, ZERO, ZERO]; eg = [ZERO, ZERO, ONE, ZERO]; eD = [ZERO, ZERO, ZERO, ONE]
    d4_ = 4 + M_; e1, ek, ei, eg, eD = (z + [ZERO] * M_ for z in (e1, ek, ei, eg, eD)); eE = [[ONE if b_ == 4 + a_ else ZERO for b_ in range(d4_)] for a_ in range(M_)]        # coordinates (1,iota-i0,gbar,Dbar,Ebar_0,..)
    Om = [[ZERO] * d4_ for _ in range(d4_)]

    def add(w, A, B_):
        if w == 0: return
        for a_ in range(d4_):
            for b_ in range(d4_): Om[a_][b_] += w * (A[a_] * B_[b_] + A[b_] * B_[a_]) / 2
    comb_ = lambda t: [t[0] * ei[i] + t[1] * eg[i] + t[2] * eD[i] + t[3] * e1[i] + sum((w * eE[a_][i] for a_, w in enumerate(t[4:])), ZERO) for i in range(d4_)]
    if vV > 0: add(-vV * Q(cert['V1']), e1, e1)
    if APR is not None: add(-vG * APR[1] - vY * APR[2], e1, e1)
    if vD > 0: add(-vD * QD, e1, e1)
    if KAP is not None:
        add(KAP['k1'], e1, ek); add(KAP['kk'] + 2 * KAP['kX'] + 2 * KAP['kd'], ek, ek); add(2 * KAP['kG'], ek, eg); add(2 * KAP['kD'], ek, eD)
    add(p['k0'] - a, e1, e1); add(p['h1'] + p['k'], e1, ek); add(p['a1'] + p['a2'] - p['a4'], ek, ek)
    add(2 * (p['U0'] + p['Ud']), eg, ek); add(p['Bg'], eg, eg); add(p['bg'], e1, eg)
    add(2 * (p['DX'] + p['Dd']), eD, ek); add(p['DD'], eD, eD); add(2 * p['Dg'], eD, eg); add(p['bD'], e1, eD)
    tr3 = [ei, eg, eD]
    for a_ in range(3):
        for b_ in range(3):
            add(B[a_][b_], tr3[a_], tr3[b_])
            for Bm in BK.values(): add(Bm[a_][b_], tr3[a_], tr3[b_])
    for a_, z in enumerate(XM):                                                   # <E F>=Ebar Fbar+sum_j <E_j F_j>
        add(z['ee'], eE[a_], eE[a_]); add(z['e1'], e1, eE[a_]); add(2 * (z['eX'] + z['ed'] + z['ek']), ek, eE[a_]); add(2 * z['eG'], eg, eE[a_]); add(2 * z['eD'], eD, eE[a_])
        for b_ in range(a_): add(2 * z['x%d' % b_], eE[a_], eE[b_])
    tr4 = [ei, eg, eD] + eE
    for Bm in BE.values():
        for a_ in range(d3):
            for b_ in range(d3): add(Bm[a_][b_], tr4[a_], tr4[b_])
    if PH is not None:
        eDc = [eD[i] - Dc * e1[i] for i in range(d4_)]; add(-PH['pp'], eDc, eDc); add(2 * (PH['pd'] + PH['pk'] + PH['pX']), ek, eDc); add(2 * PH['p1'], e1, eDc); add(2 * PH['pG'], eg, eDc); add(2 * PH['pD'], eD, eDc)
        for a_, z in enumerate(XM): add(2 * z['ep'], eE[a_], eDc)
        for a_ in range(d3):
            for b_ in range(d3): add(BP[a_][b_], tr4[a_], tr4[b_])
    for A_, w in WUv: add(w, comb_(A_), eD)
    for n1, n2, xi, w in lat: add(-w, comb_(fam[n1]), comb_(fam[n2]))
    for nm, xi, w in zl: add(w, comb_(fam[nm]), ei)
    if hook is not None: hook.update(Nx=Nx, CAP=CAP, gm=gmode, q=qq, zl=zl, S=S, Om=[list(r_) for r_ in Om], a=a, i0=i0, p=p, lat=lat, wu=wu, fam=fam, K=K, Pt=Pt, kn=kn, polys=[], F2=None)
    lin = {'1': e1, 'k-': [i0 - il, ONE, ZERO, ZERO], 'k+': [ih - i0, -ONE, ZERO, ZERO], 'g-': [-lg, ZERO, ONE, ZERO], 'g+': [hg, ZERO, -ONE, ZERO],
           'D-': [-K['Dlo'], ZERO, ZERO, ONE], 'D+': [K['Dhi'], ZERO, ZERO, -ONE]}
    if M_:
        lin = {k_: (w + [ZERO] * d4_)[:d4_] for k_, w in lin.items()}
        for a_ in range(M_):
            if XF[a_][0] == 's': lin[LETTERS[a_] + '-'] = eE[a_]; lin[LETTERS[a_] + '+'] = [ei[i] - eE[a_][i] for i in range(d4_)]                     # 0<=Ebar<=iota
            else:                                                     # s^(2k)/(C v^(2k-2)) <= <D_k> = <K_k D_k> <= max U_k  (Jensen for the probability measure C rho^n; row integrals one)
                k_ = XF[a_][1]; lo_ = u ** (2 * k_) / (v ** (2 * k_ - 2) * H); hi_ = hg * max(rig.Fk_up(n, k_, H, v, kn[1:])); lin[LETTERS[a_] + '-'] = [eE[a_][i] - lo_ * e1[i] for i in range(d4_)]; lin[LETTERS[a_] + '+'] = [hi_ * e1[i] - eE[a_][i] for i in range(d4_)]
    for k1, k2, w in cert['sg']:
        w = Q(w); need(w >= 0, 'sign sg'); add(-w, lin[k1], lin[k2])
    need(psd(Om), 'constant block')
    # ---- 5. pointwise matrix on every segment
    F2 = rig.Fk_up(n, 2, H, v, kn[1:]); FK = {k_: rig.Fk_up(n, k_, H, v, kn[1:]) for k_ in list(BK) + list(BE)}
    # field ul: linear majorants F_k(x)<=c0+c1 x on every segment (rig.Fk_lin) instead of the constant F_k(right end)
    LIN = {k_: rig.Fk_lin(n, k_, H, v, kn) for k_ in set([2] + list(BK) + list(BE))} if cert.get('ul') else None; need(LIN is None or PH is None, 'ul with phi')
    TRC = [(y0, w, rig.transport_const(n, L, H, u, v, R, y0, kn)) for y0, w in trv if w > 0]
    T2C = [(k_, ys, w, rig.T2_const(n, L, H, u, v, R, 1 / kn[k_], ys)) for k_, ys, w in t2v if w > 0]; need(all(z[3] is not None for z in T2C), 't2 reference')
    PBC = [(e_, w, rig.parallel_const(n, L, R, e_, yy, al)) for e_, yy, al, w in pbv if w > 0]; need(all(z[2] is not None for z in PBC), 'pb reference')
    kD_ = max([2] + [z[1] for z in XF if z[0] == 'D']); n4 = n + 4; n1 = n + 2 * kD_; deg = 2 * n1 + 3; kY = (n + 5) // 2; big = 2 * n1; kF = 2 * kD_ - 4          # row factors x^n1, 1, 1, x^kY, 1, x^kF
    v2 = v * v; Lam = lam_n * fmpq(n + 8, n + 2)

    class Poly(dict):
        def a(s_, k, c):
            if c != 0: s_[k] = s_.get(k, ZERO) + c
    npieces = 0; depthmax = 0
    for i in range(N):
        x0, x1 = kn[i], kn[i + 1]; h = x1 - x0
        def line(A, B_): return ((A * x1 - B_ * x0) / h, (B_ - A) / h)      # c0 + c1 x
        psi = line(p['psi'][i], p['psi'][i + 1]); y1 = line(p['y1'][i], p['y1'][i + 1])
        la = line(p['la'][2 * i], p['la'][2 * i + 1]); ga = line(p['ga'][2 * i], p['ga'][2 * i + 1]); be = line(p['be'][2 * i], p['be'][2 * i + 1])
        eta, Hx, bb = p['eta'][i], p['H'][i], p['bb']
        U = hg * F2[i]; iR = 1 / R; UkL = (lambda k_: ((0, hg * F2[i] if k_ == 2 else hg * FK[k_][i]),)) if LIN is None else (lambda k_: ((0, hg * LIN[k_][0][i]), (1, hg * LIN[k_][1][i])))
        # entries as Laurent polynomials in x: exponent -> coefficient
        o = Poly(); d = Poly(); t = Poly(); Yy = Poly(); dd = Poly(); YY = Poly()
        # B
        o.a(1, eta * i0); o.a(0, -eta * i0 * i0); d.a(1, eta); d.a(0, -2 * eta * i0); dd.a(0, -eta)
        t.a(0, psi[0]); t.a(1, psi[1])
        o.a(0, -Hx / (r * r)); o.a(2, Hx)
        o.a(1, -m * y1[0]); o.a(2, -m * y1[1]); o.a(2, -m * bb); o.a(1, m * bb * i0); d.a(1, m * bb)
        # -S
        for c, e in ((la[0], 0), (la[1], 1)):
            o.a(e + 1, -c); o.a(e, c * i0); d.a(e, c)
        for c, e in ((ga[0], 0), (ga[1], 1)):                                 # -(y-iR)(x-y), y=i0+d
            o.a(e + 1, -c * (i0 - iR)); o.a(e, c * (i0 - iR) * i0); d.a(e + 1, -c); d.a(e, c * (2 * i0 - iR)); dd.a(e, c)
        for c, e in ((be[0], 0), (be[1], 1)):                                 # -((n-3+2R^2x^2)(i0+d)-t)
            o.a(e, -c * (n - 3) * i0); o.a(e + 2, -c * 2 * R * R * i0); d.a(e, -c * (n - 3)); d.a(e + 2, -c * 2 * R * R); t.a(e, c)
        # -Q ; rho^k = x^(-k)
        fX = {-m: ONE, 0: -i0}; dt0 = tt0 = ZERO
        o.a(0, -p['k0'])
        for e, c in fX.items():
            o.a(e, -p['h1'] * c); d.a(e, -p['a2'] * c); t.a(e, -p['a3'] * c); Yy.a(e, -2 * p['P'] * c)
            o.a(e - (n + 2), -2 * p['U0'] * c); o.a(e - n4, -2 * p['DX'] * c / v2)
            for e2, c2 in fX.items(): o.a(e + e2, -p['a1'] * c * c2)
        d.a(0, -p['k']); t.a(0, -p['l']); dd.a(0, p['a4']); Yy.a(0, -2 * p['P0']); Yy.a(-(n + 2), -2 * p['J'])
        o.a(-n, -p['W1']); o.a(0, p['W1'] / H); o.a(0, -p['W2'] / L); o.a(-n, p['W2'])
        o.a(-(n + 2), -p['W3']); o.a(-n, p['W3'] * u * u); o.a(-n, -p['W4'] * v2); o.a(-(n + 2), p['W4'])
        for k_, w, kap in CAP:                                                 # -w ((y-i0)^2 - kappa 1_{x<=x_k})
            dd.a(0, -w)
            if i < k_: o.a(0, w * kap)
        if gmode:                                                              # -q G ; G=(f-1)^2 where f<=2, else m^2 rho^n (1-x)^2/2 : G >= f log f-f+1
            if x0 ** (-m) <= 2: o.a(-2 * m, -qq); o.a(-m, 2 * qq); o.a(0, -qq)
            else:
                need(x1 <= 1, 'G-mode needs the knot 1')                       # this minorant is valid for x<=1 only
                o.a(-n, -qq * m * m / 2); o.a(1 - n, qq * m * m); o.a(2 - n, -qq * m * m / 2)
        for nm, xi, w in zl:                                                    # -w W min(x/xi,1/r)
            A1 = fam[nm]; sh, cf = (1, 1 / xi) if x0 / xi < 1 / r else (0, 1 / r)
            for c_, e in ((A1[0], m), (A1[1], n + 2), (A1[2] / v2, n4), (A1[3], 0)): o.a(sh - e, -w * c_ * cf)
        for y0, w, (k_, beta, Ls) in TRC:                                       # -(D(y/y0)+1-L rho^n L_*-2 beta y0), y/y0-1=p0+d/y0
            p0 = i0 / y0 - 1; o.a(0, -w * (2 - 2 * p0 + k_ * p0 * p0 - 2 * beta * y0)); o.a(-n, w * L * Ls[i])
            d.a(0, -w * (2 * k_ * p0 - 2) / y0); dd.a(0, -w * k_ / (y0 * y0))
        for k_, ys, w, (beta, k2) in T2C:                                        # -(rho^n (psi-2 beta x_k+1)+(k2/L)(z+d)^2), z=i0-ys, psi=1 for x<=x_k (rho>=t), rho^2/t^2=x_k^2/x^2 for x>=x_k
            xk = kn[k_]; z_ = i0 - ys; kl = k2 / L; o.a(-n, -w * (1 - 2 * beta * xk + (1 if i < k_ else 0)))
            if i >= k_: o.a(-(n + 2), -w * xk * xk)
            o.a(0, -w * kl * z_ * z_); d.a(0, -2 * w * kl * z_); dd.a(0, -w * kl)
        for e_, w, (y0, Psi, k2, lin_, c0_) in PBC:                              # -(Psi t^2/y0^2+cz z' t/y0+k2 z'^2+lin z'+n eps(x/y0-1)/(1+eps)-c0), z'=y/y0-1=p0+d/y0
            p0 = i0 / y0 - 1; cz = (n - 2) * Psi - 1; ie = n / (1 + e_)
            o.a(0, -w * (k2 * p0 * p0 + lin_ * p0 - ie * e_ - c0_)); o.a(1, -w * ie * e_ / y0); d.a(0, -w * (2 * k2 * p0 + lin_) / y0); dd.a(0, -w * k2 / (y0 * y0))
            t.a(0, -w * cz * p0 / y0); dt0 += -w * cz / (y0 * y0); tt0 += -w * Psi / (y0 * y0)
        d.a(-(n + 2), -2 * p['Ud']); t.a(-(n + 2), -2 * p['Ut']); o.a(-2 * (n + 2), -p['Bg']); o.a(-(n + 2), -p['bg'])
        o.a(-(n + 2), -p['p11'] * Lam * (u * u + v2)); o.a(-n, p['p11'] * Lam * u * u * v2); o.a(-n4, p['p11'])
        LamE = lam_n * (n + ce) / (n + 2); o.a(-(n + 2), -pe * LamE * (u * u + v2)); o.a(-n, pe * LamE * u * u * v2); o.a(-n4, pe)
        Yy.a(-n4, 2 * p['p12']); YY.a(-n4, p['p22']); YY.a(0, p['G'])
        ex = [m, n + 2, n4]; sc = [ONE, ONE, 1 / v2]                          # f,g,D as c*rho^e
        for a_ in range(3):
            for b_ in range(3):
                for s_, c_ in UkL(2): o.a(n4 - ex[a_] - ex[b_] + s_, -c_ * v2 * B[a_][b_] * sc[a_] * sc[b_])
            for k_, Bm in BK.items():                                          # -(U_k/D_k) V^T B_k V, D_k=rho^(n+2k)/v^(2k-2)
                for b_ in range(3):
                    for s_, c_ in UkL(k_): o.a(n + 2 * k_ - ex[a_] - ex[b_] + s_, -c_ * v2 ** (k_ - 1) * Bm[a_][b_] * sc[a_] * sc[b_])
        thE = []                                                                 # theta_a=c0+c1 x on this segment
        for z in XF:
            if z[0] == 's': ia, ib = z[1:]; c0, c1 = (ONE, ZERO) if i < ia else (ZERO, ZERO) if i >= ib else (kn[ib] / (kn[ib] - kn[ia]), -1 / (kn[ib] - kn[ia])); thE.append({-m: c0, 1 - m: c1})
            else: thE.append({-(n + 2 * z[1]): 1 / v2 ** (z[1] - 1)})
        for A_, w in WUv:
            for s_, c_ in UkL(2): o.a(s_ - m, -w * A_[0] * c_); o.a(s_ - (n + 2), -w * A_[1] * c_); o.a(s_, -w * A_[3] * c_)
            for E_, z in zip(thE, A_[4:]):
                for e, c in E_.items():
                    for s_, c_ in UkL(2): o.a(e + s_, -w * z * c_ * c)
        if M_:
            FV = [{-m: ONE}, {-(n + 2): ONE}, {-n4: 1 / v2}] + thE                                                   # f,g,D,E_a as Laurent polynomials
            for k_, Bm in BE.items():                                          # -(U_k/D_k) V^T B_k V, D_k=rho^(n+2k)/v^(2k-2)
                for s_, c_ in UkL(k_):
                    w = -c_ * v2 ** (k_ - 1)
                    for a_ in range(d3):
                        for b_ in range(d3):
                            if Bm[a_][b_] == 0: continue
                            for e, c in FV[a_].items():
                                for e2, c2 in FV[b_].items(): o.a(n + 2 * k_ + e + e2 + s_, w * Bm[a_][b_] * c * c2)
            for a_, z in enumerate(XM):
                for e, c in FV[3 + a_].items():
                    o.a(e, -z['e1'] * c); d.a(e, -2 * z['ed'] * c); t.a(e, -2 * z['et'] * c); Yy.a(e, -2 * z['eY'] * c)
                    for e2, c2 in FV[3 + a_].items(): o.a(e + e2, -z['ee'] * c * c2)
                    for e2, c2 in fX.items(): o.a(e + e2, -2 * z['eX'] * c * c2)
                    o.a(e - (n + 2), -2 * z['eG'] * c); o.a(e - n4, -2 * z['eD'] * c / v2)
                    for b_ in range(a_):
                        for e2, c2 in FV[3 + b_].items(): o.a(e + e2, -2 * z['x%d' % b_] * c * c2)
        d.a(-n4, -2 * p['Dd'] / v2); t.a(-n4, -2 * p['Dt'] / v2); Yy.a(-n4, -2 * p['DY'] / v2)
        o.a(-2 * n4, -p['DD'] / (v2 * v2)); o.a(-n4 - n - 2, -2 * p['Dg'] / v2); o.a(-n4, -p['bD'] / v2)
        dt = Poly(); Nl = line(Nx[i], Nx[i + 1]); dt.a(0, Nl[0] - p['a5'] + dt0); dt.a(1, Nl[1]); tt = Poly(); tt.a(0, p['a6'] + tt0); dY = Poly(); dY.a(0, -2 * p['Qd']); tY = Poly(); tY.a(0, -2 * p['Qt'])
        ok = Poly(); dk = Poly(); tk = Poly(); Yk = Poly(); kk = Poly(); op = Poly(); dp_ = Poly(); tp = Poly(); Yp = Poly(); kp_ = Poly(); pp = Poly()
        if PH is not None:
            op.a(0, -2 * PH['p1']); op.a(-(n + 2), -2 * PH['pG']); op.a(-n4, -2 * PH['pD'] / v2); dp_.a(0, -2 * PH['pd']); tp.a(0, -2 * PH['pt']); Yp.a(0, -2 * PH['pY']); kp_.a(0, -2 * PH['pk']); pp.a(0, PH['pp'])
            for e, c in fX.items(): op.a(e, -2 * PH['pX'] * c)
            for a_, z in enumerate(XM):
                for e, c in FV[3 + a_].items(): op.a(e, -2 * z['ep'] * c)
            for c, e in zip(line(PH['pu'][2 * i], PH['pu'][2 * i + 1]), (0, 1)): o.a(e, -c * (U - Dc)); op.a(e, c)
            for c, e in zip(line(PH['pl'][2 * i], PH['pl'][2 * i + 1]), (0, 1)): o.a(e, -c * Dc); op.a(e, -c)
            for c, e in zip(line(PH['pq'][2 * i], PH['pq'][2 * i + 1]), (0, 1)): o.a(e, -c * (U - Dc) * Dc); op.a(e, -c * (U - 2 * Dc)); pp.a(e, c)
            for a_ in range(d3):                                                # -(Dc+phi)/D V^T BP V, 1/D=v^2 x^(n+4)
                for b_ in range(d3):
                    w = -v2 * BP[a_][b_]
                    if w == 0: continue
                    for e, c in FV[a_].items():
                        for e2, c2 in FV[b_].items(): o.a(n4 + e + e2, w * Dc * c * c2); op.a(n4 + e + e2, w * c * c2)
        if KAP is not None:
            ok.a(0, -KAP['k1']); ok.a(-(n + 2), -2 * KAP['kG']); ok.a(-n4, -2 * KAP['kD'] / v2); dk.a(0, -2 * KAP['kd']); tk.a(0, -2 * KAP['kt']); Yk.a(0, -2 * KAP['kY']); kk.a(0, -KAP['kk'])
            for e, c in fX.items(): ok.a(e, -2 * KAP['kX'] * c)
            for a_, z in enumerate(XM):
                for e, c in FV[3 + a_].items(): ok.a(e, -2 * z['ek'] * c)
            y_ = i0 - iR
            for nm, w2 in kpr.items():
                for c, e in zip(line(w2[2 * i], w2[2 * i + 1]), (0, 1)):
                    if nm == 'ks': o.a(e, c * ka1 * ka2); ok.a(e, -c * (ka1 + ka2)); kk.a(e, c)                                        # -(kappa-k1)(k2-kappa)
                    elif nm == 'l-': o.a(e + 1, c * ka1); o.a(e, -c * ka1 * i0); d.a(e, -c * ka1); ok.a(e + 1, -c); ok.a(e, c * i0); dk.a(e, c)     # -(x-y)(kappa-k1)
                    elif nm == 'l+': o.a(e + 1, -c * ka2); o.a(e, c * ka2 * i0); d.a(e, c * ka2); ok.a(e + 1, c); ok.a(e, -c * i0); dk.a(e, -c)    # -(x-y)(k2-kappa)
                    elif nm == 'g-': o.a(e, c * ka1 * y_); d.a(e, c * ka1); ok.a(e, -c * y_); dk.a(e, -c)                            # -(y-1/R)(kappa-k1)
                    else: o.a(e, -c * ka2 * y_); d.a(e, -c * ka2); ok.a(e, c * y_); dk.a(e, c)                                      # -(y-1/R)(k2-kappa)
            for nm, w in mm.items():                                       # -w val, -w val (kappa-ka1), -w val (ka2-kappa), val=m(x)-mu1 resp. mu2-m(x)
                sg = 1 if nm[1] == '-' else -1; val = {-m: ONE, -n: -fmpq(3, 2) / MU[2], -(n + 2): fmpq(1, 2) / MU[2] ** 3, 0: -(MU[0] if sg == 1 else MU[1])}
                for e, c in val.items():
                    c = c * sg * w
                    if len(nm) == 2: o.a(e, -c)
                    elif nm[2] == 'a': o.a(e, c * ka1); ok.a(e, -c)
                    else: o.a(e, -c * ka2); ok.a(e, c)
        if hook is not None:
            hook['F2'] = F2; hook['TRC'] = TRC; hook['PBC'] = PBC; hook['FK'] = FK; hook['BK'] = BK; hook['polys'].append(dict(o=o, d=d, t=t, Y=Yy, dd=dd, dt=dt, tt=tt, dY=dY, tY=tY, YY=YY))
        # congruence by diag(x^n1,1,1,x^kY) (n1=n+4 without extra functions D_k) -> polynomial matrix 2*M(x) (off diagonal entries e/2 *2 = e)
        ent = [(o, big, 2), (d, n1, 1), (t, n1, 1), (Yy, n1 + kY, 1), (dd, 0, 2), (dt, 0, 1), (dY, kY, 1), (tt, 0, 2), (tY, kY, 1), (YY, 2 * kY, 2)]
        if KAP is not None: ent += [(ok, n1, 1), (dk, 0, 1), (tk, 0, 1), (Yk, kY, 1), (kk, 0, 2)]                                 # fifth row kappa (factor 1)
        if PH is not None: ent += [(op, n1 + kF, 1), (dp_, kF, 1), (tp, kF, 1), (Yp, kY + kF, 1), (kp_, kF, 1), (pp, 2 * kF, 2)]              # sixth row phi (factor x^kF)
        rows = []
        for pol, sh, fac in ent:
            cc = [ZERO] * (deg + 1)
            for e, c in pol.items():
                need(0 <= e + sh <= deg, 'degree'); cc[e + sh] += fac * c
            rows.append(cc)
        CM = arb_mat([[arb(c) for c in cc] for cc in rows])
        k_, dp = check_piece(CM, x0, x1, deg, maxdepth)
        npieces += k_; depthmax = max(depthmax, dp)
    if stats is not None: stats['pieces'] = stats.get('pieces', 0) + npieces; stats['depth'] = max(stats.get('depth', 0), depthmax); stats['boxes'] = stats.get('boxes', 0) + 1
    return ('ok', a, qq)


@lru_cache(maxsize=1500)
def transfer(x0, x1, deg):
    """T[i][k] = coefficient of s^k in (x0+x1 s)^i (1+s)^(deg-i) (balls)"""
    A = arb_poly([arb(x0), arb(x1)]); B = arb_poly([1, 1]); pa = [arb_poly([1])]; pb = [arb_poly([1])]
    for _ in range(deg): pa.append(pa[-1] * A); pb.append(pb[-1] * B)
    return arb_mat([[c[k] for k in range(deg + 1)] for c in (pa[i] * pb[deg - i] for i in range(deg + 1))])


def posdef4(a, b, c, d, e, f, g, h, i, j):
    """symmetric matrix of balls [[a,b,c,d],[.,e,f,g],[.,.,h,i],[.,.,.,j]] positive definite (Sylvester, pivot order t,d,Y,1)"""
    # order (t,d,Y,1): entries h ; e f ; ...
    if not h > 0: return False
    m2 = h * e - f * f
    if not m2 > 0: return False
    # 3x3 with rows t,d,Y  (fraction free)
    A11 = m2; A12 = h * g - f * i; A22 = h * j - i * i
    m3 = A11 * A22 - A12 * A12            # = h * det3
    if not m3 > 0: return False
    A13 = h * b - f * c; A23 = h * d - i * c; A33 = h * a - c * c
    # det of [[A11,A12,A13],[A12,A22,A23],[A13,A23,A33]] = h^2 * det4
    det = A11 * (A22 * A33 - A23 * A23) - A12 * (A12 * A33 - A23 * A13) + A13 * (A12 * A23 - A22 * A13)
    return bool(det > 0)


def posdef5(a, b, c, d, e, f, g, h, i, j, ak, dk, tk, Yk, kk):
    """order (1,d,t,Y,kappa): the 4x4 block as in posdef4, last column (ak,dk,tk,Yk), corner kk.  LDL^T with positive pivots, order t,d,Y,kappa,1"""
    M = [[h, f, i, tk, c], [f, e, g, dk, b], [i, g, j, Yk, d], [tk, dk, Yk, kk, ak], [c, b, d, ak, a]]
    for p in range(5):
        r = M[p]; q = r[p]
        if not q > 0: return False
        for u in range(p + 1, 5):
            w = r[u] / q; R_ = M[u]
            for v in range(u, 5): R_[v] = R_[v] - w * r[v]
    return True


def posdefn(E):
    """entries of a symmetric matrix column by column of the upper triangle, order (1,d,t,Y,kappa,phi); LDL^T with positive pivots, order t,d,Y,kappa,phi,1"""
    a, b, c, d, e, f, g, h, i, j = E[:10]; ak, dk, tk, Yk, kk = E[10:15]; ap, dp, tp, Yp, kp, pp = E[15:]
    M = [[h, f, i, tk, tp, c], [f, e, g, dk, dp, b], [i, g, j, Yk, Yp, d], [tk, dk, Yk, kk, kp, ak], [tp, dp, Yp, kp, pp, ap], [c, b, d, ak, ap, a]]
    for p in range(6):
        r = M[p]; q = r[p]
        if not q > 0: return False
        for u in range(p + 1, 6):
            w = r[u] / q; R_ = M[u]
            for v in range(u, 6): R_[v] = R_[v] - w * r[v]
    return True


def check_piece(CM, x0, x1, deg, maxdepth):
    """positivity of the matrix polynomial on [x0,x1] by the substitution x=(x0+x1 s)/(1+s), s>=0; bisection"""
    stack = [(x0, x1, 0)]; cnt = 0; dm = 0
    while stack:
        a, b, dp = stack.pop()
        V = CM * transfer(a, b, deg)
        E_ = V.entries(); w = deg + 1
        ok = all(posdef4(*E_[k::w]) for k in range(w)) if len(E_) == 10 * w else all(posdef5(*E_[k::w]) for k in range(w)) if len(E_) == 15 * w else all(posdefn(E_[k::w]) for k in range(w))
        if ok: cnt += 1; dm = max(dm, dp); continue
        if dp >= maxdepth: raise Fail('pointwise [%s,%s]' % (a, b))
        c = (a + b) / 2; stack.append((a, c, dp + 1)); stack.append((c, b, dp + 1))
    return cnt, dm
