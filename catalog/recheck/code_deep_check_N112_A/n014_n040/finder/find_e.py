# Curated by Paata Ivanisvili
# Finder (floating point SDP, Clarabel) for ONE parameter box [L,H] x [u,v] of (C,s) in covariance position.
# Normalisation:  h * Funk(rho^m) = 1.  So  y := 1/h = Funk(f),  f = rho^m,  <f> = <y> = iota,  <rho^n> = 1/C,  <rho^(n+2)> = s^2/C.
# The excluded range is c >= theta, i.e. iota = c^(-m/n) <= theta^(-m/n).
import numpy as np, scipy.sparse as sp, clarabel, time, json, sys
from flint import fmpq, arb
import rig
from rig import Q, rup, rdown
from geom import r_mult, lam, P_gegen
SQ2 = np.sqrt(2.0)


def fl(q): return float(int(q.p)) / float(int(q.q)) if isinstance(q, fmpq) else float(q)


def tri(i, j):
    if i > j: i, j = j, i
    return j * (j + 1) // 2 + i


def dec(q, nd=7):
    """fmpq with denominator dividing 10^nd -> decimal string"""
    k = q * 10 ** nd
    assert k.q == 1, q
    v = int(k.p); s = '-' if v < 0 else ''; v = abs(v)
    t = '%s%d.%0*d' % (s, v // 10 ** nd, nd, v % 10 ** nd)
    return t.rstrip('0').rstrip('.') if '.' in t else t


def geometry(n, L, H, u, v, theta):
    """rigorous outward constants of a box (rationals); returns None/'empty reason' if the box contains no nonball"""
    m = n - 1
    # iota range
    il = 1 / (H * v)
    ih = rup(arb(theta) ** fmpq(-m, n))
    ih = min(ih, rup(arb(L) ** fmpq(-m, n)), rup(arb(H) ** fmpq(1, n)))
    il = rdown(arb(il))
    if il > ih: return 'iota'
    y0 = rig.a0(n) / arb(L)
    if not (y0 > fmpq(1, n)): return 'cone'
    if n >= 18 and arb(u) * arb(L) ** fmpq(1, n) > arb(rig.Sn_up(n)) ** fmpq(m, n): return 'entropy'
    l0 = rig.L0_low(n, L)
    r = rdown(arb(u) * arb(l0))
    if arb(r) ** m >= arb(ih): return 'r'
    h0 = rig.H0_up(n, H)
    if h0 <= 1: return 'H0'
    R = rup(arb(v) * arb(h0))
    if arb(R) ** m <= arb(il): return 'R'
    lamn = min(fmpq(n + 4, n + 2), fmpq(n + 1, n + 3))
    lg, hg = u * u / H, v * v / L
    Dlo = u ** 4 / (H * v * v)
    Dhi = lamn * fmpq(n + 8, n + 2) * v * v / L
    return dict(il=il, ih=ih, r=r, R=R, lg=lg, hg=hg, Dlo=Dlo, Dhi=Dhi, lamn=lamn)


def global_knots(r, R, h, near=()):
    """knots exp(k h), k integer, inside (1/R,1/r) plus the two end points: neighbouring boxes share almost all segments (caching in the verifier)"""
    a, b = np.log(1 / fl(R)), np.log(1 / fl(r)); ks_ = range(int(np.ceil(a / h + 0.25)), int(np.floor(b / h - 0.25)) + 1)
    kn = [rdown(1 / arb(R), 10 ** 5)] + [fmpq(1) if k == 0 else Q('%.4f' % np.exp(k * h)) for k in ks_] + [rup(1 / arb(r), 10 ** 5)]
    ex = [1 + Q(z) for z in near] + [1 - Q(z) for z in near]
    return sorted(set(kn + [z for z in ex if kn[0] < z < kn[-1]]), key=fl)


def make_knots(r, R, N, near=()):
    a, b = np.log(1 / fl(R)), np.log(1 / fl(r))
    i0 = int(round(N * (-a) / (b - a))); i0 = min(max(i0, 1), N - 1)
    lk = np.concatenate([np.linspace(a, 0, i0 + 1), np.linspace(0, b, N - i0 + 1)[1:]])
    kn = [Q('%.5f' % x) for x in np.exp(lk)]
    kn[0] = rdown(1 / arb(R), 10 ** 5); kn[-1] = rup(1 / arb(r), 10 ** 5); kn[i0] = fmpq(1)
    ex = [1 + Q(z) for z in near] + [1 - Q(z) for z in near]
    kn = sorted(set(kn + [z for z in ex if kn[0] < z < kn[-1]]), key=fl)
    return kn


FAM_T = ('0.95', '1', '1.05')


def scales(n):
    """natural sizes of d, t, Y and the resulting scaling p = scale * p_hat of the multipliers"""
    SD, ST, SY = 0.12 * 16 / n, 0.5, 0.5
    V_ = {'k': 1 / SD, 'l': 1 / ST, 'P0': 1 / SY, 'J': 1 / SY, 'P': 1 / SY, 'a2': 1 / SD, 'a3': 1 / ST, 'a4': 1 / SD ** 2, 'a5': 1 / (SD * ST), 'a6': 1 / ST ** 2, 'G': 1 / SY ** 2,
          'Qd': 1 / (SD * SY), 'Qt': 1 / (ST * SY), 'Ud': 1 / SD, 'Ut': 1 / ST, 'Dd': 1 / SD, 'Dt': 1 / ST, 'DY': 1 / SY, 'p12': 1 / SY, 'p22': 1 / SY ** 2, 'N': 1 / (SD * ST),
          'psi': 1 / ST, 'eta': 1 / SD ** 2, 'la': 1 / SD, 'ga': 1 / SD ** 2, 'be': 1 / ST}
    return SD, ST, SY, V_


class SDP:
    def __init__(self):
        self.names = []; self.lo = []; self.hi = []; self.rows = []; self.cols = []; self.vals = []
        self.bs = []; self.cones = []; self.nrow = 0; self.obj = {}; self.sc = []

    def var(self, name, lo, hi, scale=1.0):
        i = len(self.names); sc = self.scale_of(name) * scale; self.sc.append(sc)
        self.names.append(name); self.lo.append(lo); self.hi.append(hi); return i

    def scale_of(self, name):
        """p = scale * p_hat ; the solver works with p_hat of size O(1)"""
        return self.vsc.get(name.split(':')[0], 1.0)

    def cone(self, k, c, b=None):
        r = self.nrow; self.nrow += k; self.cones.append(c); self.bs.append(np.zeros(k) if b is None else np.asarray(b, float)); return r

    def put(self, rows, col, vals):
        rows = np.asarray(rows); vals = np.asarray(vals, float)
        if rows.ndim == 0:
            if vals != 0: self.rows.append(rows.reshape(1)); self.cols.append(np.array([col])); self.vals.append(np.array([-float(vals) * self.sc[col]]))
            return
        if vals.shape != rows.shape: vals = np.broadcast_to(vals, rows.shape)
        nz = np.flatnonzero(vals)
        if len(nz): self.rows.append(rows[nz]); self.cols.append(np.full(len(nz), col)); self.vals.append(-vals[nz] * self.sc[col])

    def solve(self, maxit=120, tol=1e-8, verbose=False, **opt):
        nv = len(self.names)
        lo = np.array(self.lo); hi = np.array(self.hi)
        il = np.where(lo > -np.inf)[0]; ih = np.where(hi < np.inf)[0]
        k = len(il) + len(ih)
        R = np.concatenate([np.arange(k)] + [r + k for r in self.rows]); C = np.concatenate([il, ih] + self.cols)
        V = np.concatenate([-np.ones(len(il)), np.ones(len(ih))] + self.vals)
        A = sp.csc_matrix((V, (R, C)), shape=(k + self.nrow, nv))
        b = np.concatenate([-lo[il], hi[ih]] + self.bs)
        q = np.zeros(nv)
        for i, x in self.obj.items(): q[i] = x
        st = clarabel.DefaultSettings(); st.verbose = verbose; st.max_iter = maxit; st.direct_solve_method = getattr(self, 'slv', None) or st.direct_solve_method; st.max_threads = 1
        st.tol_gap_abs = tol; st.tol_gap_rel = tol; st.tol_feas = tol
        for k_, v_ in opt.items(): setattr(st, k_, v_)
        t = time.time(); fx = np.where(hi - lo < 1e-7)[0]                  # fixed variables are eliminated
        if len(fx):
            z = np.zeros(nv); z[fx] = lo[fx]; b = b - A @ z; fr_ = np.setdiff1d(np.arange(nv), fx)
            keep = np.ones(k + self.nrow, bool); keep[:k] = ~np.isin(np.concatenate([il, ih]), fx); A = A[keep][:, fr_].tocsc(); b = b[keep]; k = int(keep[:k].sum())
            s = clarabel.DefaultSolver(sp.csc_matrix((len(fr_), len(fr_))), q[fr_], A, b, [clarabel.NonnegativeConeT(k)] + self.cones, st).solve()
            z[fr_] = np.array(s.x); xs = z
        else: s = clarabel.DefaultSolver(sp.csc_matrix((nv, nv)), q, A, b, [clarabel.NonnegativeConeT(k)] + self.cones, st).solve(); xs = np.array(s.x)
        self.time = time.time() - t; self.x = xs * np.array(self.sc); self.status = str(s.status); self.shape = A.shape
        return self


def build(n, box, theta, N=None, sub=7, near=(), xis=None, Jmax=34, bound=None, V0=0.05, eps=None, epsc=1e-6, wm=0.03, wq=0.01, ws=0.004, afix=None, rR=None, ks=None, tr=None, pb=None, zl=None, caps=None, V1=None, V1ap=False, vmode=False, irange=None, mu=0.01, pairs=None, knots=None, D=True, amar=None, wc=1e-2, lob=None, vtar=None, big_=None, apr=True, vr=None, epow=0.5, gam=0.5, wsj=2e-4, gs=None, d4=True, epso=1e-5, kp=None, kS=0, mur=None, t2=False, ext=(), ph=False, sp=0.2, thin=0, slv='faer', aup=1.0, far=None, mvc=1.0, ce='5.568', fine=None, wo=None, cjs=False, ulin=False):
    gs = (0.5 if n >= 20 else 1.0) if gs is None else gs           # scaling (1+f)^gs of N and of the gradient blocks (N is small where f is huge)
    big_ = (n >= 27 or (n >= 20 and afix is None)) if big_ is None else big_          # large family set (iota intervals, caps, transport, parallel body, K_3, K_4, ..., a priori bounds)
    L, H, u, v = box; N = N or (20 if big_ else 14); bound = bound or (1000.0 if big_ else 10.0); eps = eps or (1e-8 if big_ else 1e-6); epsc = max(epsc, 1e-5) if big_ and afix is None else epsc; xis = XIS(n, big_) if xis is None else xis
    geo = geometry(n, L, H, u, v, theta)
    if isinstance(geo, str): return geo
    geo['Dhi'] = geo['lamn'] * (n + Q(ce)) / (n + 2) * v * v / L; cef = fl(Q(ce))
    if irange is not None:                                          # sub-interval of iota (third box parameter)
        geo['il'] = max(geo['il'], irange[0]); geo['ih'] = min(geo['ih'], irange[1])
        if geo['il'] > geo['ih']: return 'iota'
    m = n - 1
    if rR is not None: geo['r'], geo['R'] = max(geo['r'], rR[0]), min(geo['R'], rR[1])
    r, R = geo['r'], geo['R']
    hk = 0.72 / N; kn = (global_knots(r, R, hk, near) if N else make_knots(r, R, N, near)) if knots is None else knots
    if thin and knots is None:                                      # coarser grid for x>exp(2 hk): only every thin-th knot
        kn = [z for i_, z in enumerate(kn) if i_ in (0, len(kn) - 1) or fl(z) <= np.exp(2.5 * hk) or (int(round(np.log(fl(z)) / hk)) - 2) % thin == 0]
    if far and knots is None:                                       # half steps for x<=far: there f is huge and the interpolation error of E/(1+f) matters
        kn = sorted(kn + [Q('%.4f' % np.sqrt(fl(p_) * fl(q_))) for p_, q_ in zip(kn, kn[1:]) if fl(q_) <= far and fl(q_) / fl(p_) > 1.01], key=fl)
    if fine and knots is None:                                      # half steps on the interval fine=(xa,xb), except on the segments of the step functions
        kn = sorted(kn + [Q('%.4f' % np.sqrt(fl(p_) * fl(q_))) for p_, q_ in zip(kn, kn[1:]) if fine[0] - 1e-3 <= fl(p_) and fl(q_) <= fine[1] + 1e-3 and fl(q_) / fl(p_) > 1.012 and not any(not isinstance(k0_, (tuple, list)) and abs(np.log(fl(p_)) + (k0_ + 1) * hk) < 1e-3 for k0_ in ext)], key=fl)
    N = len(kn) - 1
    F2 = rig.Fk_up(n, 2, H, v, kn[1:]) if D else None
    iota0 = Q('%.4f' % (0.5 * (fl(geo['il']) + fl(geo['ih'])))) if fl(geo['ih']) < 0.999 else fmpq(1)
    # floats
    Lf, Hf, uf, vf, rf, Rf, i0 = map(fl, (L, H, u, v, r, R, iota0))
    lg, hg, Dlo, Dhi, lamn = (fl(geo[k]) for k in ('lg', 'hg', 'Dlo', 'Dhi', 'lamn'))
    knf = np.array([fl(q) for q in kn]); h = np.diff(knf)
    # nodes on every segment and the matrix from node values to Bernstein coefficients (degree sub-1)
    dg_ = sub - 1
    lob = big_ if lob is None else lob                           # nodes: end points included (then the end coefficients are exact) or Chebyshev points
    fr = 0.5 - 0.5 * np.cos(np.pi * np.arange(sub) / (sub - 1)) if lob else 0.5 - 0.5 * np.cos(np.pi * (2 * np.arange(sub) + 1) / (2 * sub))
    from math import comb
    VB = np.array([[comb(dg_, k_) * t_ ** k_ * (1 - t_) ** (dg_ - k_) for k_ in range(sub)] for t_ in fr])
    BT = np.linalg.inv(VB)
    seg = np.repeat(np.arange(N), sub); tau = np.tile(fr, N)
    x = knf[seg] + tau * h[seg]; K = len(x); one = np.ones(K)
    xc = np.repeat(np.sqrt(knf[1:] * knf[:-1]), sub)
    rho = 1 / x; f = rho ** m; X = f - i0; q = rho ** n; g = rho ** (n + 2); r4 = rho ** (n + 4); D4 = r4 / vf ** 2
    gc = fl(gcD(v)[0]); Dc = fl(gcD(v)[1]); G_ = g - gc; Del = D4 - Dc
    P = SDP()
    sd, st, sY, P.vsc = scales(n)
    Xc = xc ** (-m) - i0
    # congruence as in the verifier: row 1 times x^(n+4), row Y times x^kY (normalised at the centre of the segment)
    fc = xc ** (-m); sf = 1 / np.sqrt(1 + fc)                       # E is measured relative to 1+f
    scal = [(x / xc) ** (n + 4) * sf, sd * sf, st * sf, sY * (x / xc) ** ((n + 5) // 2) * sf]
    if big_: sx = 1 / np.sqrt(1 + f); sy = sx ** float(gam); scal = [sx, sd * sy, st * sy, sY * sy]      # smooth normalisation E/(1+f(x)): better polynomial approximation for large n
    fseg = 1 + np.sqrt(knf[1:] * knf[:-1]) ** (-m); fkn = 1 + knf ** (-m); phi = 1 + Rf ** m
    kp = (big_ and afix is None) if kp is None else kp; ph = bool(ph and kp and D); np_ = 4 + bool(kp) + ph; nr = np_ * (np_ + 1) // 2; wk = max(1e-6, 0.5 * (fl(geo['ih']) - fl(geo['il'])))
    if kp: scal.append(wk * sx)                                     # fifth coordinate kappa = iota-i0 (a constant function): multipliers which depend on iota
    if ph: scal.append(sp * sy)                                     # sixth coordinate phi = K_2 D - Dc
    epsv = np.zeros(nr * K)
    for i_ in range(np_): epsv[nr * np.arange(K) + tri(i_, i_)] = (-eps if not big_ else -max(eps, epso)) if i_ == 0 else -eps if not big_ else -eps * (1 + f) ** (1 - float(epow) - float(gam))      # the d,t,Y margins must not grow with f (they would cost a multiple of q at the far end)
    r0 = P.cone(nr * K, None, epsv); P.cones.pop(); P.cones += [clarabel.PSDTriangleConeT(np_)] * K
    IDX = {'o': (0, 0), 'd': (0, 1), 't': (0, 2), 'Y': (0, 3), 'dd': (1, 1), 'dt': (1, 2), 'tt': (2, 2), 'dY': (1, 3), 'tY': (2, 3), 'YY': (3, 3), 'k': (0, 4), 'dk': (1, 4), 'tk': (2, 4), 'Yk': (3, 4), 'kk': (4, 4), 'p': (0, 5), 'dp': (1, 5), 'tp': (2, 5), 'Yp': (3, 5), 'kp': (4, 5), 'pp': (5, 5)}
    base = r0 + nr * np.arange(K)

    def pt(col, **co):
        for key, val in co.items():
            i, j = IDX[key]; w = scal[i] * scal[j]
            z = np.broadcast_to(val * w * (1 if i == j else 0.5 * SQ2), (K,)).reshape(N, sub)
            z = z @ BT.T
            z[np.abs(z) * P.sc[col] < 1e-14] = 0                    # relative to the scale of the variable (an absolute threshold removed the kappa-entries where f>1e7)
            P.put(base + tri(i, j), col, z.ravel())
    # spectral blocks, order (f,g,D); j=2: (f,D)
    js = list(range(2, Jmax + 1, 2)) + [None]
    rj = r_mult(n, Jmax); tj = {j: -lam(n, j) * rj[j] for j in rj}
    R_ = lambda j: 0.0 if j is None else rj[j]
    T_ = lambda j: 0.0 if j is None else tj[j]
    # extra radial functions: ext = list of integers k: E = f*theta(x), theta=1 for x<=xa=exp(-(k+1)hk), 0 for x>=xb=exp(-k hk), linear between (both are knots)
    EX = []; XF = []; EXc = []; EXm = []                             # functions, types, centring constants, intervals of the means
    for k0_ in ext:
        if isinstance(k0_, (tuple, list)):                          # ('D',k): mean >= s^(2k)/(C v^(2k-2)) (Jensen), mean <= max K_k D_k <= hg max F_k
            k0_ = k0_[1]; XF.append(['D', k0_]); EX.append(rho ** (n + 2 * k0_) / vf ** (2 * k0_ - 2)); EXc.append(fmpq((10 ** 6 / v ** (2 * k0_ - 2)).floor(), 10 ** 6))
            EXm.append((fl(u ** (2 * k0_) / v ** (2 * k0_ - 2) / H), hg * max(fl(z) for z in rig.Fk_up(n, k0_, H, v, kn[1:])))); continue
        qa, qb = Q('%.4f' % np.exp(-(k0_ + 1) * hk)), Q('%.4f' % np.exp(-k0_ * hk))
        if qa not in kn or qb not in kn: continue
        XF.append(['s', kn.index(qa), kn.index(qb)]); EX.append(f * np.clip((fl(qb) - x) / (fl(qb) - fl(qa)), 0, 1)); EXc.append(fmpq(0)); EXm.append((0.0, fl(geo['ih'])))
    M_x = len(EX); nsp = 3 + M_x; nV = 3 + M_x; LET = 'abcd'[:M_x]; assert M_x == len(LET)
    srow = {}; kst = list(ks if ks is not None else KS(n, big_)) if D else []; kmax = max([2] + kst) if D else 1
    fac = {j: (phi if (j is None or j > 2 * kmax) else 1 / lam_k(n, kmax).get(j, 1.0)) if big_ else 1.0 for j in js}
    P.fac = fac
    for j in js:
        dim = nsp - (j == 2); e0 = np.zeros(dim * (dim + 1) // 2)
        for i_ in range(dim): e0[tri(i_, i_)] = -eps
        srow[j] = P.cone(len(e0), clarabel.PSDTriangleConeT(dim), e0)
    pos = {'f': 0, 'g': 1, 'D': 2, 'a': 3, 'b': 4, 'c': 5, 'd': 6}
    hat = hat_ = D and big_                                      # orthonormalised radial bases (conditioning only)
    if hat:
        def orth(V_, wt):
            """T with V_*T orthonormal for the weight wt (mean over the nodes)"""
            _, Rm = np.linalg.qr(V_ * np.sqrt(wt / len(wt))[:, None]); Rm = Rm * np.sign(np.diag(Rm))[:, None]; return np.linalg.inv(Rm)
        r9 = lambda T_: np.array([[float('%.9g' % z) for z in rw] for rw in T_])
        Fv = np.stack([one, X, G_, Del] + [E_ - fl(c_) for E_, c_ in zip(EX, EXc)], 1); wt_ = 1 / (1 + f) * (np.minimum(1.0, (x / wo[0]) ** wo[1]) if wo else 1.0); Ts = P.Ts = r9(orth(Fv, wt_)); Cs_ = np.linalg.inv(Ts[1:, 1:]); P.EXc = EXc
        kl = [2] + kst; P.Tk = {}
        for k_ in kl:
            Uk0 = hg * np.array([fl(z) for z in rig.Fk_up(n, k_, H, v, kn[1:])])[seg]; Dk0 = rho ** (n + 2 * k_) / vf ** (2 * k_ - 2)
            P.Tk[k_] = r9(orth(np.stack([f, g, D4] + EX, 1), Uk0 / Dk0 * wt_))
        Cj = {}
        for j in js:
            if j is None or j > 2 * kmax: Cj[j] = Cs_
            else:
                kj = min(k_ for k_ in kl if 2 * k_ >= j); C_ = np.linalg.inv(P.Tk[kj]) / np.sqrt(lam_k(n, kj)[j])
                if j == 2: ix = [0] + list(range(2, nV)); C_ = np.linalg.inv(np.linalg.cholesky((P.Tk[kj] @ P.Tk[kj].T)[np.ix_(ix, ix)])) / np.sqrt(lam_k(n, kj)[j])          # g_2=0: orthonormalise the other functions separately
                if cjs:                                             # scale of S_j: all kernels with 2k>=j together
                    ix = [0] + list(range(2, nV)) if j == 2 else list(range(nV)); Mj = sum(lam_k(n, k_)[j] * (P.Tk[k_] @ P.Tk[k_].T) for k_ in kl if 2 * k_ >= j); C_ = np.linalg.inv(np.linalg.cholesky(Mj[np.ix_(ix, ix)]))
                Cj[j] = C_
    assert hat; P.Cj = Cj

    nj = len(js); Cf = np.zeros((nj, nsp, nsp)); ir = []; ii_ = []
    for q_, j in enumerate(js):
        dm = nsp - (j == 2); ix = [0, 2] + list(range(3, nsp)) if j == 2 else list(range(nsp))
        C_ = Cj[j]
        for a in range(dm):
            for b in range(dm): Cf[q_, ix[a], ix[b]] = C_[a, b]
        for a in range(dm):
            for b in range(a, dm): ir.append(srow[j] + tri(a, b)); ii_.append((q_, ix[a], ix[b], 1.0 if a == b else SQ2))
    P.Cf_ = Cf
    ir = np.array(ir); iq, ia, ib = (np.array([z[k_] for z in ii_]) for k_ in range(3)); iw = np.array([z[3] for z in ii_])
    Rv = np.array([R_(j) for j in js]); Tv = np.array([T_(j) for j in js]); is2 = np.array([1.0 * (j == 2) for j in js])

    def spec(col, **e):
        """coefficients of |f_j|^2 (ff), 2<f_j,g_j> (fg), ... for all degrees at once (arrays over js or numbers)"""
        M_ = np.zeros((nj, nsp, nsp))
        for key, val in e.items():
            a, b = pos[key[0]], pos[key[1]]
            if max(a, b) >= nsp: continue
            M_[:, a, b] = val; M_[:, b, a] = val
        M_ = np.einsum('jab,jbc,jdc->jad', Cf, M_, Cf); P.put(ir, col, M_[iq, ia, ib] * iw)
    def specM(col, M0, fac_):
        """matrix M0 (in the order f,g,D,E..) times the numbers fac_[j]"""
        M_ = np.einsum('jab,bc,jdc->jad', Cf, M0, Cf) * np.broadcast_to(np.asarray(fac_, float), (nj,))[:, None, None]; P.put(ir, col, M_[iq, ia, ib] * iw)
    # constant block in (1, kappa, gc, Dc):  kappa = iota-iota0, gc = gbar-g0, Dc = Dbar-D0
    g0 = 0.5 * (lg + hg); D0 = 0.5 * (Dlo + Dhi)
    nb = 4 + M_x
    # basis vectors of the means as linear forms in omega
    # (g - gc and D - Dc are used instead of g and D in all products, to avoid cancellation near the ball)
    ex_ = lambda a_: np.array(list(a_) + [0.0] * M_x); ihf_ = fl(geo['ih'])
    m1 = ex_([1.0, 0, 0, 0]); mk = ex_([0, 1.0, 0, 0]); mi = ex_([i0, 1.0, 0, 0]); mg = ex_([g0, 0, 1.0, 0]); mD = ex_([D0, 0, 0, 1.0]); MP = []
    for a_ in range(M_x): z_ = np.zeros(nb); z_[4 + a_] = 1.0; z_[0] = 0.5 * sum(EXm[a_]); MP.append(z_)                                            # means of the extra functions
    mG = mg - gc * m1; mDe = mD - Dc * m1; P.g0_, P.D0_, P.EXm_ = g0, D0, EXm
    wd = lambda A, B_: max(1e-6 if big_ else 1e-3, 0.5 * (B_ - A))
    cs = np.array([1.0, wd(fl(geo['il']), fl(geo['ih'])), wd(lg, hg), wd(Dlo, Dhi)] + [wd(*EXm[a_]) for a_ in range(M_x)])  # scaling by the half widths
    P.cs_ = cs; eb = np.zeros(nb * (nb + 1) // 2)
    for i_ in range(nb): eb[tri(i_, i_)] = -max(eps, epsc)
    crow = P.cone(len(eb), clarabel.PSDTriangleConeT(nb), eb)

    c_iu, c_ju = (np.array(z) for z in zip(*[(i, j) for i in range(nb) for j in range(i, nb)])); c_rows = crow + np.array([tri(i, j) for i, j in zip(c_iu, c_ju)]); c_wt = np.where(c_iu == c_ju, 1.0, SQ2); cs2 = np.outer(cs, cs)

    def const(col, A, B=None, w=1.0):
        """add w * A(omega)*B(omega) to the constant block"""
        B = m1 if B is None else B
        S = 0.5 * w * (np.outer(A, B) + np.outer(B, A)) * cs2; P.put(c_rows, col, S[c_iu, c_ju] * c_wt)
    big = bound; bl = 100 * bound; inf = np.inf; tl = phi if big_ else 1.0      # natural size of the f^2 multipliers is 1/max f
    if vmode:                  # V-mode: maximise a (either sign) for a fixed coefficient q of <(y-iota)^2>; constant margins with mu
        a = P.var('a', -100.0, aup) if vtar is None else P.var('a', -vtar * fl(V1) / SD0(n) ** 2, -vtar * fl(V1) / SD0(n) ** 2)
        const(a, m1, w=-1.0); wm = wm * mu; ws = ws * mu; mv = P.var('mv', 1.0 if vtar is None else 0.0, 1.0); P.obj[a if vtar is None else mv] = -1.0   # vtar: feasibility of the bound vtar*V1, margin maximised
        for i_ in range(nb if vtar is not None else 0): P.put(crow + tri(i_, i_), mv, -wc)
        pt(mv, o=-wm * (1 + g), dd=-wm / sd ** 2 * one, tt=-wm / st ** 2 * one, YY=-wm / sY ** 2 * one, **(dict(kk=-wm / wk ** 2 * one) if kp else {}), **(dict(pp=-wm / sp ** 2 * one) if ph else {}))
        for j_ in js:                                              # margin in every spectral block
            for i_ in range(nsp - (j_ == 2)): P.put(srow[j_] + tri(i_, i_), mv, -max(ws, wsj))
        wm = 0.0; ws = 0.0
    elif afix is not None and amar is not None:                      # ball box in margin mode: a=-afix and q=amar fixed, common margin maximised
        a = P.var('a', 1.0, 1.0); const(a, m1, w=float(afix)); mv = P.var('mv', 0.0, 1.0); P.obj[mv] = -1.0; V0 = 0.0; wm = wm * float(afix); ws = ws * float(afix)
        pt(mv, o=-wm * (1 + g), dd=-wm / sd ** 2 * one, tt=-wm / st ** 2 * one, YY=-wm / sY ** 2 * one, **(dict(kk=-wm / wk ** 2 * one) if kp else {}), **(dict(pp=-wm / sp ** 2 * one) if ph else {}))
        for j_ in js:
            for i_ in range(nsp - (j_ == 2)): P.put(srow[j_] + tri(i_, i_), mv, -ws)
        for i_ in range(nb): P.put(crow + tri(i_, i_), mv, -0.1 * float(afix))
        wm = 0.0; ws = 0.0
    elif amar is not None:     # margin mode: a fixed, the common margin mv in [0,1] of all blocks is maximised (well centred solution)
        a = P.var('a', amar, amar); const(a, m1, w=-1.0); mv = P.var('mv', 0.0, mvc); P.obj[mv] = -1.0; wm = wm * mu; ws = ws * mu
        pt(mv, o=-wm * (1 + g), dd=-wm / sd ** 2 * one, tt=-wm / st ** 2 * one, YY=-wm / sY ** 2 * one, **(dict(kk=-wm / wk ** 2 * one) if kp else {}), **(dict(pp=-wm / sp ** 2 * one) if ph else {}))
        for j_ in js:                                              # margin in every spectral block
            for i_ in range(nsp - (j_ == 2)): P.put(srow[j_] + tri(i_, i_), mv, -max(ws, wsj))
        for i_ in range(nb): P.put(crow + tri(i_, i_), mv, -wc)
        wm = 0.0; ws = 0.0
    elif afix is None:
        a = P.var('a', 0, 1.0); const(a, m1, w=-1.0); P.obj[a] = -1.0
    else:                      # a = -afix*s, margin variable s=1
        a = P.var('a', 1.0, 1.0 + 1e-9); const(a, m1, w=float(afix))
        V0 = 1.0; wm = wm * float(afix)
    if wm: pt(a, o=-wm * (1 + g), dd=-wm / sd ** 2 * one, tt=-wm / st ** 2 * one, YY=-wm / sY ** 2 * one, **(dict(kk=-wm / wk ** 2 * one) if kp else {}), **(dict(pp=-wm / sp ** 2 * one) if ph else {}))   # pointwise margin, cheap in the mean
    for i_ in range(nsp): P.put(srow[None] + tri(i_, i_), a, -ws * (1.0 if afix is None else float(afix)))   # room for the tail j>Jmax
    gm = afix is not None and n >= 27 and not vmode                   # ball mode for large n: bound <G> instead of the variance
    if vmode:                                                         # a = -eps, result <(y-iota)^2> = sum r_j^2|f_j|^2 <= eps/q
        qv = P.var('q', 1.0, 1.0 + 1e-9, 1 / SD0(n) ** 2); spec(qv, ff=-Rv ** 2)
    elif gm:
        qv = P.var('q', 0 if amar is None else float(amar), 4.0 if amar is None else float(amar)); P.obj[qv] = -V0                          # H_f <= a/q <= 1e-4 is enough for the local criterion; larger q only spoils the accuracy
        Gx = np.where((knf[:-1] ** (-m) <= 2)[seg], (f - 1) ** 2, 0.5 * m * m * q * (1 - x) ** 2); pt(qv, o=-(1 + wq) * Gx)
    else:
        qv = P.var('q', 0, (0.0 if amar is not None else 1.0) if afix is None else 100.0)
        pt(qv, o=-wq * X * X, dd=-wq / sd ** 2 * one, tt=-wq / st ** 2 * one, YY=-wq / sY ** 2 * one)
        spec(qv, ff=-1.0); P.obj[qv] = -V0
    # S-procedure on the means
    lin = {'1': m1, 'k-': mk - m1 * (fl(geo['il']) - i0), 'k+': m1 * (fl(geo['ih']) - i0) - mk, 'g-': mg - m1 * lg, 'g+': m1 * hg - mg}
    if D: lin.update({'D-': mD - m1 * Dlo, 'D+': m1 * Dhi - mD})
    for a_ in range(M_x): lin.update({LET[a_] + '-': MP[a_] - EXm[a_][0] * m1, LET[a_] + '+': mi - MP[a_] if XF[a_][0] == 's' else EXm[a_][1] * m1 - MP[a_]})
    keys = list(lin); wh = {'1': 1.0, 'k': cs[1], 'g': cs[2]}
    for a_ in range(M_x): wh[LET[a_]] = cs[4 + a_]
    if D: wh['D'] = cs[3]
    for ii, k1 in enumerate(keys):
        for k2 in keys[ii + 1:]:
            i = P.var('sg:%s:%s' % (k1, k2), 0, bl, 1 / (wh[k1[0]] * wh[k2[0]]) if big_ else 1.0); const(i, lin[k1], lin[k2], -1.0)
    # --- Q terms
    # products with the radial functions, orthonormal basis Ph_i=sum_a F_a Ts_ai, F=(1,X,g-gc,D-Dc,E_a-c_a):  <Ph_i Ph_j>, <Ph_i r> for r=d,t,Y,kappa,phi
    Ph = Fv @ Ts; Mb = [m1, mk, mG, mDe] + [MP[a_] - fl(EXc[a_]) * m1 for a_ in range(M_x)]; Pb = [sum(Ts[a_, i_] * Mb[a_] for a_ in range(nV + 1)) for i_ in range(nV + 1)]; T1 = Ts[1:]; bx = 1e2 * big
    for i_ in range(nV + 1):
        for j_ in range(i_, nV + 1):
            i = P.var('Sh:%d:%d' % (i_, j_), -bx, bx); w_ = 1.0 if i_ == j_ else 2.0; pt(i, o=-w_ * Ph[:, i_] * Ph[:, j_]); const(i, Pb[i_], Pb[j_], w_)
            if i_: specM(i, 0.5 * w_ * (np.outer(T1[:, i_], T1[:, j_]) + np.outer(T1[:, j_], T1[:, i_])), 1.0)
    l2v = np.array([0.0 if j is None else {2: 4 / (n + 4), 4: 8 / ((n + 4) * (n + 6))}.get(j, 0.0) for j in js]); ef = np.eye(nV)[0]; eD_ = np.eye(nV)[2]; z0_ = np.zeros(nb)
    for nm_, key, sr, mr, vr_, fac_ in (('d', 'd', sd, mk, ef, Rv), ('t', 't', st, z0_, ef, Tv), ('Y', 'Y', sY, z0_, ef, is2)) + ((('k', 'k', wk, mk, None, None),) if kp else ()) + ((('p', 'p', sp, mDe, eD_, l2v),) if ph else ()):
        for i_ in range(nV + 1):
            i = P.var('r%s:%d' % (nm_, i_), -bx, bx, 1 / sr); pt(i, **{key: -2 * Ph[:, i_]}); const(i, Pb[i_], mr, 2.0)
            if i_ and vr_ is not None: specM(i, np.outer(T1[:, i_], vr_) + np.outer(vr_, T1[:, i_]), fac_)
    i = P.var('a4', -big, 1e4 * big if big_ else big); pt(i, dd=one); const(i, mk, mk, -1.0); spec(i, ff=-Rv ** 2)
    i = P.var('a5', -big, big); pt(i, dt=-one); spec(i, ff=Rv * Tv)
    i = P.var('a6', -big, big); pt(i, tt=one); spec(i, ff=-Tv ** 2)
    i = P.var('tau', 0, big); spec(i, ff=-Tv)
    i = P.var('G', -big, big); pt(i, YY=one); spec(i, ff=-is2)
    i = P.var('Qd', -big, big); pt(i, dY=-2 * one); spec(i, ff=2 * is2 * Rv)
    i = P.var('Qt', -big, big); pt(i, tY=-2 * one); spec(i, ff=2 * is2 * Tv)
    for nm, val in (('W1', q - 1 / Hf), ('W2', 1 / Lf - q), ('W3', g - uf ** 2 * q), ('W4', vf ** 2 * q - g)):
        i = P.var(nm, 0, big); pt(i, o=-val)
    # transport (T') and parallel body (P') : pointwise expressions with nonnegative mean
    trl = tr if tr is not None else TR(n, big_); pbl = pb if pb is not None else PB(n, big_); P.tr = []; P.pb = []
    beta0 = fl(rig.transport_const(n, L, H, u, v, R, iota0, kn)[1]) if trl else 1.0
    ilf, ihf = fl(geo['il']), fl(geo['ih']); yT = max(ilf, min(ihf, 1.0 / beta0)); refs = {'T': yT, 'm': 0.5 * (ilf + yT), 'i': i0, 'M': 0.5 * (ilf + ihf)}     # reference values y0 near iota
    for z in trl:
        y0 = iota0 if z == 'i' else Q('%.4f' % refs[z])
        if str(y0) in P.tr: continue
        k_, be_, Ls = rig.transport_const(n, L, H, u, v, R, y0, kn); P.tr.append(str(y0)); a_ = 1 / fl(y0); p0 = a_ * i0 - 1; kf = fl(k_)
        i = P.var('tT:%s' % y0, 0, big); pt(i, o=-(2 - 2 * p0 + kf * p0 * p0 - Lf * q * np.array([fl(w) for w in Ls])[seg] - 2 * fl(be_) * fl(y0)), d=-(-2 * a_ + 2 * kf * p0 * a_) * one, dd=-kf * a_ * a_ * one)
    if big_ and t2:                                                 # transport (T2)
        for k_ in range(1, N):
            tk = 1 / kn[k_]
            if not (0.93 / fl(geo['ih']) <= fl(tk) <= 1.06 / fl(geo['il'])): continue
            for dy in ('0.012', '0.025', '0.05', '0.1'):
                ys_ = Q('%.4f' % (1 / fl(tk))) + Q(dy); c2 = rig.T2_const(n, L, H, u, v, R, tk, ys_)
                if c2 is None: continue
                be_, k2_ = fl(c2[0]), fl(c2[1]) / Lf; z_ = i0 - fl(ys_); i = P.var('t2:%d:%s' % (k_, dec(ys_, 4)), 0, big)
                pt(i, o=-(q * (np.where(seg < k_, 1.0, rho ** 2 / fl(tk) ** 2) - 2 * be_ / fl(tk) + 1) + k2_ * z_ ** 2), d=-2 * k2_ * z_ * one, dd=-k2_ * one)
    lim = fl(L) ** (1.0 / n); done = set()
    for z in pbl:                                                   # (eps, reference y0 or None = L^(1/n), alpha)
        ep, al = Q(z[0]), Q(z[2]); yy = None if z[1] is None or refs[z[1]] >= lim else Q('%.4f' % refs[z[1]])
        if yy is None: al = Q('0.1')
        ke = (z[0], 'L' if yy is None else dec(yy, 4), str(al))
        if ke in done: continue
        done.add(ke)
        pc = rig.parallel_const(n, L, R, ep, yy, al)
        if pc is None: continue
        y0, Psi, k2_, lin_, c0_ = pc; a_ = 1 / fl(y0); p0 = a_ * i0 - 1; Ps, k2f, ef, lf = fl(Psi), fl(k2_), fl(ep), fl(lin_); cz = (n - 2) * Ps - 1
        i = P.var('pb:%s:%s:%s' % (z[0], ke[1], dec(al, 4)), 0, big)
        pt(i, o=-(k2f * p0 * p0 + lf * p0 + n * ef * (a_ * x - 1) / (1 + ef) - fl(c0_)), d=-(2 * k2f * p0 * a_ + lf * a_) * one, dd=-k2f * a_ * a_ * one,
           t=-cz * a_ * p0 * one, dt=-cz * a_ * a_ * one, tt=-Ps * a_ * a_ * one)
    i = P.var('taug', 0, big); spec(i, fg=-Tv / 2)
    # Letwin block
    pr = P.cone(3, clarabel.PSDTriangleConeT(2), [-eps, 0, -eps])
    i = P.var('p11', 0, big); P.put(pr, i, 1.0); pt(i, o=r4 - lamn * (n + 8) / (n + 2) * ((uf ** 2 + vf ** 2) * g - uf ** 2 * vf ** 2 * q))
    i = P.var('pe', 0, big); pt(i, o=r4 - lamn * (n + cef) / (n + 2) * ((uf ** 2 + vf ** 2) * g - uf ** 2 * vf ** 2 * q))          # Var|X|^2 <= ce n (even laws), scalar
    i = P.var('p12', -big, big); P.put(pr + 1, i, SQ2); pt(i, Y=2 * r4)
    i = P.var('p22', 0, big); P.put(pr + 2, i, 1.0); pt(i, YY=r4); spec(i, ff=-4 * lamn * vf ** 4 / Lf * is2)
    mean = {'f': mi, 'g': mg, 'D': mD, '1': m1}
    if D:
        U = hg * np.array([fl(z) for z in F2])[seg]
        if ulin: c0_, c1_ = rig.Fk_lin(n, 2, H, v, kn); U = hg * (np.array([fl(z) for z in c0_])[seg] + np.array([fl(z) for z in c1_])[seg] * x)
        l2 = {2: 4 / (n + 4), 4: 8 / ((n + 4) * (n + 6))}
        l2v = np.array([0.0 if j is None else l2.get(j, 0.0) for j in js])
        Vv = {'f': f, 'g': g, 'D': D4}
        for k_ in [2] + list(ks if ks is not None else KS(n, big_)):           # kernels K_k on the vector (f,g,D)
            Fk = F2 if k_ == 2 else rig.Fk_up(n, k_, H, v, kn[1:]); Uk = hg * np.array([fl(z) for z in Fk])[seg]
            if ulin: c0_, c1_ = rig.Fk_lin(n, k_, H, v, kn); Uk = hg * (np.array([fl(z) for z in c0_])[seg] + np.array([fl(z) for z in c1_])[seg] * x)
            Dk = rho ** (n + 2 * k_) / vf ** (2 * k_ - 2)
            lk_ = lam_k(n, k_); lkv = np.array([0.0 if j is None else lk_.get(j, 0.0) for j in js])
            T4 = P.Tk[k_]; tn = nV * (nV + 1) // 2; ez = np.zeros(tn)
            for i_ in range(nV): ez[tri(i_, i_)] = -eps
            Ps_ = np.stack([f, g, D4] + EX, 1) @ T4; Mb = [mi, mg, mD] + MP; Pb = [sum(T4[a_, i_] * Mb[a_] for a_ in range(nV)) for i_ in range(nV)]
            for vn in ['Bh%d' % k_] + (['Bp2'] if k_ == 2 and ph else []):        # Bh: <V'B K_k V> <= <(U_k/D_k) V'BV>;  Bp2: the same for K_2 with K_2D=Dc+phi instead of its bound U_2
                pr = P.cone(tn, clarabel.PSDTriangleConeT(nV), ez)
                for i_ in range(nV):
                    for j_ in range(i_, nV):
                        i = P.var('%s:%d:%d' % (vn, i_, j_), -10 * big, 10 * big); w_ = 1.0 if i_ == j_ else 2.0; pq_ = w_ * Ps_[:, i_] * Ps_[:, j_] / (D4 if vn == 'Bp2' else Dk)
                        P.put(pr + tri(i_, j_), i, 1.0 if i_ == j_ else SQ2); const(i, Pb[i_], Pb[j_], w_)
                        if vn == 'Bp2': pt(i, o=-Dc * pq_, p=-pq_)
                        else: pt(i, o=-Uk * pq_)
                        specM(i, 0.5 * w_ * (np.outer(T4[:, i_], T4[:, j_]) + np.outer(T4[:, j_], T4[:, i_])), lkv)
        for nm, (af, ag, ac) in WU_FAM(n, r, R).items():
            af, ag, ac = map(fl, (af, ag, ac)); sc = 1.0
            i = P.var('WU:' + nm, 0, big); pt(i, o=-(af * f + ag * g + ac) * U); const(i, af * mi + ag * mg + ac * m1, mD)
            spec(i, fD=0.5 * af * l2v, gD=0.5 * ag * l2v)
        i = P.var('tauD', 0, big); spec(i, fD=-Tv / 2)
    for a_ in range(M_x):
        if XF[a_][0] != 's': continue
        E_, c_, mp = EX[a_], LET[a_], MP[a_]
        i = P.var('wu:e%d' % a_, 0, 100 * big); pt(i, o=-E_ * U); const(i, mp, mD); spec(i, **{'D' + c_: 0.5 * l2v})                       # <W U_2> >= <W K_2 D> for W = E, f-E >= 0
        i = P.var('wu:r%d' % a_, 0, 100 * big); pt(i, o=-(f - E_) * U); const(i, mi - mp, mD); spec(i, fD=0.5 * l2v, **{'D' + c_: -0.5 * l2v})
        for xi in xis:                                              # latitude products of E, f-E >= 0
            Pjx = P_gegen(n, Jmax, float(xi)); pv = np.array([0.0 if j is None else Pjx[j] for j in js])
            i = P.var('lt:e%d:e%d:%s' % (a_, a_, xi), 0, 100 * big); const(i, mp, mp, -1.0); spec(i, **{c_ + c_: -pv})
            i = P.var('lt:e%d:r%d:%s' % (a_, a_, xi), 0, 100 * big); const(i, mp, mi - mp, -1.0); spec(i, **{'f' + c_: -0.5 * pv, c_ + c_: pv})
            i = P.var('lt:r%d:r%d:%s' % (a_, a_, xi), 0, 100 * big); const(i, mi - mp, mi - mp, -1.0); spec(i, ff=-pv, **{'f' + c_: pv, c_ + c_: -pv})
    if kp:                                                          # exact identities <kappa F> = kappa <F>
        bk = 1e2 * big
        i = P.var('kk', -bk, bk, 1 / sd ** 2); pt(i, kk=-one); const(i, mk, mk)
        i = P.var('kd', -bk, bk, 1 / sd ** 2); pt(i, dk=-2 * one); const(i, mk, mk, 2.0)
        i = P.var('kt', -bk, bk, 1 / (sd * st)); pt(i, tk=-2 * one)
        i = P.var('kY', -bk, bk, 1 / (sd * sY)); pt(i, Yk=-2 * one)
        k1_, k2_ = fl(geo['il']) - i0, fl(geo['ih']) - i0
        for i_ in range(N):                                         # pointwise products: (kappa-k1)(k2-kappa)>=0, (x-y)(kappa-k1), (x-y)(k2-kappa), (y-1/R)(kappa-k1), (y-1/R)(k2-kappa)
            s_ = (seg == i_) * 1.0
            for e in range(2):
                wt = s_ * ((1 - tau) if e == 0 else tau); i = P.var('ks:%d:%d' % (i_, e), 0, bl, fseg[i_] / wk ** 2); pt(i, o=wt * k1_ * k2_, k=-wt * (k1_ + k2_), kk=wt)
                if kS >= 1:
                    i = P.var('l-:%d:%d' % (i_, e), 0, bl, fseg[i_] / wk); pt(i, o=wt * k1_ * (x - i0), d=-wt * k1_, k=-wt * (x - i0), dk=wt)
                    i = P.var('l+:%d:%d' % (i_, e), 0, bl, fseg[i_] / wk); pt(i, o=-wt * k2_ * (x - i0), d=wt * k2_, k=wt * (x - i0), dk=-wt)
                if kS >= 2:
                    y_ = i0 - 1 / Rf
                    i = P.var('g-:%d:%d' % (i_, e), 0, bl, fseg[i_] / wk); pt(i, o=wt * k1_ * y_, d=wt * k1_, k=-wt * y_, dk=-wt)
                    i = P.var('g+:%d:%d' % (i_, e), 0, bl, fseg[i_] / wk); pt(i, o=-wt * k2_ * y_, d=-wt * k2_, k=wt * y_, dk=wt)
    if ph:                                                          # phi=K_2D-Dc: mean Dbar-Dc, harmonics l2_j D_j (j=2,4); 0<=Dc+phi<=U_2(x)
        bp = 1e2 * big; mDe_ = mDe
        i = P.var('phpp', -bp, bp, 1 / sp ** 2); pt(i, pp=one); const(i, mDe_, mDe_, -1.0); spec(i, DD=-l2v ** 2)
        i = P.var('phd', -bp, bp, 1 / (sp * sd)); pt(i, dp=-2 * one); const(i, mDe_, mk, 2.0); spec(i, fD=l2v * Rv)
        i = P.var('pht', -bp, bp, 1 / (sp * st)); pt(i, tp=-2 * one); spec(i, fD=l2v * Tv)
        i = P.var('phY', -bp, bp, 1 / (sp * sY)); pt(i, Yp=-2 * one); spec(i, fD=l2v * is2)
        i = P.var('phk', -bp, bp, 1 / (sp * wk)); pt(i, kp=-2 * one); const(i, mDe_, mk, 2.0)
        for i_ in range(N):
            s_ = (seg == i_) * 1.0; Up = hg * fl(F2[i_])
            for e in range(2):
                wt = s_ * ((1 - tau) if e == 0 else tau)
                i = P.var('pu:%d:%d' % (i_, e), 0, bl, fseg[i_] / max(Up, 1.0)); pt(i, o=-wt * (Up - Dc), p=wt)                       # U_2-Dc-phi>=0
                i = P.var('pl:%d:%d' % (i_, e), 0, bl, fseg[i_]); pt(i, o=-wt * Dc, p=-wt)                                            # Dc+phi>=0
                i = P.var('pq:%d:%d' % (i_, e), 0, bl, fseg[i_] / max(Up, 1.0)); pt(i, o=-wt * (Up - Dc) * Dc, p=-wt * (Up - 2 * Dc), pp=wt)      # (U_2-Dc-phi)(Dc+phi)>=0
    if mur is not None:                                             # slab in mu = <m(x)>, m = f (rho/s0-1)^2 (rho/s0+2)/2 = f-(3/2)rho^n/s0+(1/2)rho^(n+2)/s0^3 >= 0  (mu = iota-1/(Cs) up to second order in s-s0)
        s0_ = fl(mur[2]); mx = f * (rho / s0_ - 1) ** 2 * (rho / s0_ + 2) / 2; k1_, k2_ = fl(geo['il']) - i0, fl(geo['ih']) - i0
        for nm, val in (('m-', mx - fl(mur[0])), ('m+', fl(mur[1]) - mx))[:2 if mur[1] < 9 else 1]:
            i = P.var(nm, 0, 1e2 * big); pt(i, o=-val)
            if kp: i = P.var(nm + 'a', 0, 1e2 * big, 1 / wk); pt(i, o=val * k1_, k=-val); i = P.var(nm + 'b', 0, 1e2 * big, 1 / wk); pt(i, o=-val * k2_, k=val)
    if big_ and d4:                                                 # fourth cumulant bound |Pi_4 D|^2 <= Q4
        Q4 = fl(rig.D4_bound(n, L, v)); is4 = np.array([1.0 * (j == 4) for j in js]); i = P.var('vD', 0, 1e4 * big, 1 / Q4); const(i, m1, w=-Q4); spec(i, DD=is4)
    if V1 is not None:                                              # a-priori bound sum r_j^2|f_j|^2 <= V1 as a constraint: S_j gets +w r_j^2, Omega gets -w V1
        i = P.var('vV', 0, 1e3 * big, 1 / SD0(n) ** 2); const(i, m1, w=-fl(V1)); spec(i, ff=Rv ** 2)
    if big_ and apr:                                                # a-priori bounds of <|grad y|^2> = sum -t_j r_j |f_j|^2 and of |f_2|^2
        ap_ = rig.apriori(n, L, v, geo['il'], geo['ih'])
        if ap_ is not None:
            i = P.var('vG', 0, 1e3 * big, 1 / max(fl(ap_[1]), 1e-4)); const(i, m1, w=-fl(ap_[1])); spec(i, ff=-Tv * Rv)
            i = P.var('vY', 0, 1e3 * big, 1 / max(fl(ap_[2]), 1e-4)); const(i, m1, w=-fl(ap_[2])); spec(i, ff=is2)
    # caps: <(y-i0)^2> >= <(y-iota)^2> >= kappa_k sigma(x<=x_k)
    if caps if caps is not None else big_:
        for k_ in range(1, N + 1):
            if fl(kn[k_]) >= fl(geo['il']) * (1 - 1e-6): continue
            b1 = cap_search(n, 1 / kn[k_], geo['il'], geo['ih'], V1); kap = rig.cap_kappa(n, 1 / kn[k_], geo['il'], geo['ih'], V1, b1)
            if kap <= 0: continue
            i = P.var('cap:%d:%s' % (k_, dec(b1, 5)), 0, 1e4 * big, min(fkn[k_] / fl(kap), 10 / sd ** 2)); pt(i, o=fl(kap) * (seg < k_), dd=-one)          # (a larger scale would make the solver tolerance visible in the entry dd)
    # volume ratios (Brunn-Minkowski for K cap tB): with A(t)=t^n sigma(rho>t), L(t)=<rho^n;rho<=t>, the quotient A/(tL) is nonincreasing.  vr=(x*,Ra,Rb): Ra<=A/L<=Rb at t*=1/x* is a further box parameter.
    # t<=t*: A(t)>=(t/t*)Ra L(t);  t>=t*: A(t)<=(t/t*)Rb L(t) and -t dsigma(rho>t) >= kappa(t) sigma(rho>t) dt, kappa=(n-1)/(1+(t/t*)Rb)
    if vr is not None:
        xs_, Ra, Rb = fl(vr[0]), fl(vr[1]), None if vr[2] is None else fl(vr[2])
        for k_ in range(1, N):
            xk = knf[k_]; up = (seg < k_) * 1.0; vol = xk ** n * q * (seg >= k_) * xs_ / xk
            if xk >= xs_ - 1e-12 and Ra > 0: i = P.var('vl:%d' % k_, 0, 1e2 * big, fkn[k_]); pt(i, o=-(up - Ra * vol))
            if xk <= xs_ + 1e-12 and Rb is not None: i = P.var('vu:%d' % k_, 0, 1e2 * big, fkn[k_]); pt(i, o=-(Rb * vol - up))
        if Rb is not None:
            for i_ in range(N):
                if knf[i_ + 1] > xs_ + 1e-12: break
                thi, tlo = 1 / knf[i_], 1 / knf[i_ + 1]; kap = (n - 1) / (1 + thi * xs_ * Rb)
                i = P.var('vh:%d' % i_, 0, 1e2 * big, fseg[i_]); pt(i, o=-(np.where(seg == i_, rho - kap * (rho - tlo), 0) - (seg < i_) * kap * (thi - tlo)))
    # latitude products
    fam = LAT_FAM(n, r, R, v)
    # support comparison at two directions: <W M_xi y> <= <W min(x/xi, 1/r)> for W>=0 (h(u')>=xi rho(u), h>=r)
    for nm, xi in (zl if zl is not None else ZL(n)):
        A1 = [fl(z) for z in fam[nm]]
        if not D and A1[2]: continue
        W_ = A1[0] * f + A1[1] * g + A1[2] * D4 + A1[3]; xf = float(xi); lin_ = (knf[:-1] / xf < 1 / rf)[seg]
        Pjx = P_gegen(n, Jmax, xf); i = P.var('zl:%s:%s' % (nm, xi), 0, big); pt(i, o=-W_ * np.where(lin_, x / xf, 1 / rf))
        const(i, A1[0] * mi + A1[1] * mg + A1[3] * m1 + (A1[2] * mD if D else 0), mi)
        pv = np.array([0.0 if j is None else Pjx[j] for j in js]); spec(i, ff=Rv * pv * A1[0], fg=0.5 * Rv * pv * A1[1], fD=0.5 * Rv * pv * A1[2])
    prs = pairs if pairs is not None else LAT_PAIRS(D, n, big_)
    for xi in xis:
        Pjx = P_gegen(n, Jmax, float(xi)); pv = np.array([0.0 if j is None else Pjx[j] for j in js])
        for p1, p2 in prs:
            A1 = [fl(z) for z in fam[p1]]; A2 = [fl(z) for z in fam[p2]]   # (f,g,D,1)
            if not D and (A1[2] or A2[2]): continue
            i = P.var('lat:%s:%s:%s' % (p1, p2, xi), 0, big)
            M1 = A1[0] * mi + A1[1] * mg + A1[3] * m1 + (A1[2] * mD if D else 0); M2 = A2[0] * mi + A2[1] * mg + A2[3] * m1 + (A2[2] * mD if D else 0)
            const(i, M1, M2, -1.0)
            e = {}
            for a_ in range(3):
                for b_ in range(a_, 3):
                    val = A1[a_] * A2[b_] if a_ == b_ else 0.5 * (A1[a_] * A2[b_] + A1[b_] * A2[a_])
                    if val: e['fgD'[a_] + 'fgD'[b_]] = -pv * val
            spec(i, **e)
    # --- differential part
    hat = lambda i: np.where(seg == i, 1 - tau, 0) + np.where(seg == i - 1, tau, 0)
    psi = []; yv = []; Nv = []
    for i_ in range(N + 1):
        i = P.var('N:%d' % i_, 1e-8 if big_ else 0, bl, fkn[i_] ** (gs if big_ else 1.0)); Nv.append(i); pt(i, dt=hat(i_))
    for i_ in range(N + 1):
        i = P.var('psi:%d' % i_, -big, big, fkn[i_]); psi.append(i); pt(i, t=hat(i_))
    bb = P.var('bb', 0, big); pt(bb, o=-m * x * (x - i0), d=m * x)
    for i_ in range(N + 1):
        i = P.var('y1:%d' % i_, 0, big, fkn[i_] / n); yv.append(i); pt(i, o=-m * x * hat(i_))
    S1 = (n - 3) + 2 * Rf ** 2 * x * x
    for i_ in range(N):
        s_ = (seg == i_) * 1.0
        eta = P.var('eta:%d' % i_, 0, bl, fseg[i_]); pt(eta, o=s_ * i0 * (x - i0), d=s_ * (x - 2 * i0), dd=-s_)
        Hx = P.var('H:%d' % i_, 0, bl, fseg[i_]); pt(Hx, o=-s_ * (rf ** -2 - x * x))
        F_ = fseg[i_] ** (gs if big_ else 1.0); hi_ = h[i_]                                      # gradient block at the 4 vertices of {x0<=x<=x1, 1/R<=y<=x}, scaled by 1/(1+f)
        for k_, dv in ((i_, 1 / Rf - i0), (i_, knf[i_] - i0), (i_ + 1, 1 / Rf - i0), (i_ + 1, knf[i_ + 1] - i0)):
            q2 = P.cone(3, clarabel.PSDTriangleConeT(2), [-eps, 0, -eps * (fseg[i_] ** (1 - float(epow) - gs) if big_ else 1.0)])
            for col, val in ((Hx, 1.0), (bb, 1.0), (yv[i_ + 1], 1 / hi_), (yv[i_], -1 / hi_)): P.put(q2, col, val / F_)
            for col, val in ((eta, 1.0), (bb, 1.0), (psi[i_ + 1], -1 / hi_), (psi[i_], 1 / hi_), (Nv[i_ + 1], -dv / hi_), (Nv[i_], dv / hi_)): P.put(q2 + 1, col, 0.5 * SQ2 * val / F_)
            P.put(q2 + 2, Nv[k_], 1.0 / F_)
        for e in range(2):
            wt = s_ * ((1 - tau) if e == 0 else tau)
            i = P.var('la:%d:%d' % (i_, e), 0, bl, fseg[i_]); pt(i, o=-wt * (x - i0), d=wt)
            # gamma (y-1/R)(x-y) , y=i0+d
            i = P.var('ga:%d:%d' % (i_, e), 0, bl, fseg[i_]); pt(i, o=-wt * (i0 - 1 / Rf) * (x - i0), d=-wt * ((x - i0) - (i0 - 1 / Rf)), dd=wt)
            i = P.var('be:%d:%d' % (i_, e), 0, bl, fseg[i_]); pt(i, o=-wt * S1 * i0, d=-wt * S1, t=wt)
    assert not M_x or (kp and hat_ and not zl)
    P.slv = slv; P.meta = dict(ul=bool(ulin), ce=ce, ph=ph, XF=XF, mur=mur, kp=bool(kp), kS=kS, d4=bool(big_ and d4), gs=gs, vr=vr, big_=big_, amar=amar, vtar=vtar, irange=irange, gm=gm, vm=vmode, V1=V1, V1ap=V1ap, n=n, box=[L, H, u, v], theta=theta, geo=geo, knots=kn, iota0=iota0, F2=F2, afix=None if afix is None else '-' + str(afix), rR=rR, xis=list(xis), D=D)
    return P


def gcD(v):
    """centering constants for g and D (exact rationals)"""
    return fmpq(1), fmpq((10 ** 6 / (v * v)).floor(), 10 ** 6)


def TR(n, big_=True):
    """reference values y0 of the transport inequality ('i' = iota0)"""
    return ('T', 'm', 'i') if big_ else ()


def PB(n, big_=True):
    """values (eps, reference, alpha) in the parallel body inequality"""
    return ()                                                       # tested at n=30, 36, 40: no gain in the V-mode optimum


def ZL(n):
    """(function W, xi) of the two-direction support comparison"""
    return ()                                                       # tested: no gain once the caps are used


def XIS(n, big_=True):
    """latitudes: P_4, P_6, ... are negative near xi = z/sqrt(n), z about 1.4 ... 2.8"""
    return ['%.2f' % (z / np.sqrt(n)) for z in ((1.1, 1.5, 1.9, 2.2, 2.5, 2.8, 3.2) if big_ else (1.4, 2.0, 2.4, 2.8))]


def cap_search(n, r, il, ih, V1):
    """floating point choice of the cap radius b1 (no proof needed here: cap_kappa checks it)"""
    from scipy.special import betainc
    S = fl(ih) * fl(r) ** (-(n - 1.0)); V1 = None if V1 is None else fl(V1)
    bs = np.linspace(1e-3, 3.1, 3000); C = 0.5 * betainc((n - 1) / 2, 0.5, np.sin(bs) ** 2); C = np.where(bs <= np.pi / 2, C, 1 - C)
    b = bs[min(np.searchsorted(C, S), len(bs) - 1)] + 2e-3
    if V1 is not None:
        rf, ilf = fl(r), fl(il); d0 = np.arccos(1 / (rf * ilf)); d = np.linspace(0, d0, 31); psi = np.maximum(ilf - 1 / (rf * np.cos(d)), 0) ** 2
        Ph = sum((psi[i] - psi[i + 1]) * np.interp(bs + d[i], bs, C) for i in range(30)); k = np.searchsorted(Ph, V1 * 1.003)
        if k < len(bs): b = min(b, bs[k] + 1.5e-3)
    return fmpq(int(b * 10 ** 5) + 1, 10 ** 5)


def SD0(n): return 0.12 * 16 / n


def KS(n, big_=True):
    """kernels K_k used in addition to K_2: up to the order kmax with max f * |r_(2 kmax+2)| < 1 (max f about 1.36^m), so that the tail degrees are harmless"""
    if not big_: return (3, 4) if n == 26 else ()
    if n <= 30: return (3, 4)
    r = r_mult(n, 80); k = 4
    while 1.36 ** (n - 1) * abs(r[2 * k + 2]) > 1 and k < 30: k += 1
    out = [3, 4]; q = 5
    while q <= k: out.append(q); q += 1 if q < 6 else 2
    if out[-1] < k: out.append(k)
    return tuple(out)


def lam_k(n, k):
    """multipliers of the kernel (e.w)^(2k), normalised: degree 2i -> prod_{p<i} (2k-2p)/(n+2k+2p)"""
    d = {}; l = 1.0
    for i in range(1, k + 1): l *= (2 * k - 2 * (i - 1)) / (n + 2 * k + 2 * (i - 1)); d[2 * i] = l
    return d


def WU_FAM(n, r, R):
    m = n - 1
    d = {'f': (fmpq(1), fmpq(0), fmpq(0)), 'gr': (-r ** 3, fmpq(1), fmpq(0)), 'fR': (fmpq(1), -1 / R ** 3, fmpq(0))}
    for hh in ('1',):
        hq = Q(hh); d['T' + hh] = (-fmpq(n + 2, m) * hq ** 3, fmpq(1), fmpq(3, m) * hq ** (n + 2))
    return d


def LAT_FAM(n, r, R, v):
    """nonnegative functions a f + b g + c D + e : name -> (a,b,c,e);  D = rho^(n+4)/v^2"""
    m = n - 1; z = fmpq(0); o = fmpq(1)
    d = {'f': (o, z, z, z), 'g': (z, o, z, z), 'gr': (-r ** 3, o, z, z), 'fR': (o, -1 / R ** 3, z, z), 'D': (z, z, o, z)}
    for hh in ('0.9', '0.95', '1', '1.05', '1.1', '1.2'):
        hq = Q(hh); d['T' + hh] = (-fmpq(n + 2, m) * hq ** 3, o, z, fmpq(3, m) * hq ** (n + 2))
    # D - r^2 g/v^2 >= 0 , g - v^2 D / R^2 >= 0
    d['Dr'] = (z, -r * r / (v * v), o, z); d['gR'] = (z, o, -v * v / (R * R), z)
    return d


def LAT_PAIRS(D, n=16, big_=False):
    if big_: return [('T1', 'T1'), ('T1.1', 'T1.1'), ('gr', 'gr'), ('g', 'g')]
    p = [('T1', 'T1'), ('T0.9', 'T0.9'), ('T1.1', 'T1.1'), ('gr', 'gr'), ('fR', 'fR'), ('gr', 'fR'), ('g', 'g'), ('gr', 'T1'), ('fR', 'T1')]
    return p


def run(n, box, theta, **kw):
    t = time.time(); P = build(n, box, theta, **kw)
    if isinstance(P, str): return P
    P.tb = time.time() - t
    P.solve(); return P


if __name__ == "__main__":
    def show(n, box, th, **kw):
        P = run(n, [Q(b) for b in box], Q(th), **kw)
        if isinstance(P, str): print(n, box, 'EMPTY', P, flush=True); return
        gm = P.meta['geo']
        print(n, box, P.status, 'a', round(P.x[0], 6), 'q', round(P.x[1], 6), 'iota', round(fl(gm['il']), 4), round(fl(gm['ih']), 4), 'rR', round(fl(gm['r']), 3), round(fl(gm['R']), 3), P.shape, 'tb', round(P.tb, 2), 'ts', round(P.time, 2), flush=True)
        return P
    print('ball inside (theta=1): must give a=q=0')
    show(16, ('0.99', '1.01', '0.99', '1.01'), '1')
    show(25, ('0.999', '1.001', '0.999', '1.001'), '1')
    print('n=16 theta 1.075')
    for w in (0.02, 0.04, 0.08):
        for C, s in ((1.0, 1.08), (0.96, 1.13), (1.05, 1.03), (1.1, 1.0), (1.0, 1.2), (1.2, 1.05), (0.85, 1.3), (1.0, 1.4)):
            show(16, ('%.3f' % C, '%.3f' % (C + w), '%.3f' % s, '%.3f' % (s + w)), '1.075')
    print('n=25 theta 1.00004')
    for w in (0.001, 0.004, 0.02):
        for C, s in ((1.0, 1.0), (1.0 - w, 1.0), (1.0, 1.0 + w), (1.0 - w, 1.0 + w), (1.0 - 2 * w, 1 + 2 * w), (0.95, 1.05), (1.0, 1.05)):
            show(25, ('%.4f' % C, '%.4f' % (C + w), '%.4f' % s, '%.4f' % (s + w)), '1.00004')
