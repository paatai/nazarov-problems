# Curated by Paata Ivanisvili
"""All affine matrix inequalities for one dimension n and one interval Q<=a<=P (SYSTEM.md, Sections 8-12).
Every coefficient is an exact rational or an arb enclosure. A block is a symmetric matrix of linear forms, required to be positive semidefinite.
Linear forms: dict {coordinate: arb/fmpq}; the constant term has the key 1. The labels of the blocks are the names of the rows in SYSTEM.md."""
import math, itertools
from flint import arb, fmpq
from entry import up, lo, amin, amax, Q as D, refine, interior
import algebra as al
from algebra import add, Dcoef, Dat1, trace_form, quad, tri, rho, ell, dj, rj
from slices import Heat, slice_bounds, w_over_e, b1, Uw, weight_B, weight_P, ratio_to_V
from tail import T_bounds, psi_ud

def A_(x): return x if isinstance(x, arb) else arb(x)

class Data:
    """all scalar constants for (n,Q,P)"""
    def __init__(self, n, Q, P, heat=None, passes=6):
        self.n = n
        self.Q, self.P = D(str(Q)), D(str(P))
        self.ent = refine(n, r_plus=self.P/n, start=interior(n))
        self.heat = heat or Heat(n)
        sb = slice_bounds(n, self.P, self.ent, self.heat, passes=passes)
        self.AA = {k: [up(x) for x in v] for k, v in sb['A'].items()}; self.A = self.AA[4]; self.e = {k: up(v) for k, v in sb['e'].items()}
        self.e0 = dict(self.e); self.Ke, self.Ko = sb['Ke'], sb['Ko']; self.off = sb['off']; self.op4, self.op6 = sb['op4'], sb['op6']; self.T4, self.c4, self.E2, self.E4 = sb['T4'], sb['c4'], sb['E2'], sb['E4']
        self.e[4] = amin(self.e[4], self.T4**2/self.Q) if bool(self.Q > 0) else self.e[4]
        self.T = T_bounds(n, self.ent)
        N = arb(n)
        self.q = sb['q']
        r = rj(n, 20)
        self.om = {k: up(arb((fmpq(ell(k, n))*r[k])**2)) for k in (8, 10, 12, 14)}
        self.tail = {}
        for k in (10, 12, 14):
            om = arb((fmpq(ell(k, n))*r[k])**2)
            c = [up((d*self.T[k]+(u-arb(i).exp()*d)*om)/u**2) for i in range(0, 34) for u, d in [psi_ud(i)] if bool(u-arb(i).exp()*d >= 0) and bool(d > 0)]
            if bool(self.Q > 0): c.append(up(self.T[k]/self.Q))
            self.tail[k] = amin(*c)
        self.woe = {j: w_over_e(n, j) for j in (4, 6, 8, 10, 12)}
        self.w = {j: up(self.e[j]*self.woe[j]) for j in self.e}
        self.w[10] = amin(self.w[10], self.tail[10]); self.w[12] = amin(self.w[12], self.tail[12]); self.w[14] = self.tail[14]
        self.e[10] = amin(self.e[10], self.w[10]/self.woe[10]); self.e[12] = amin(self.e[12], self.w[12]/self.woe[12])
        # H_f-proportional versions (heat and entropy tests are linear in H_f/a)
        self.eh = dict(self.e0); self.tailh = {}
        for k in (10, 12, 14):
            om = arb((fmpq(ell(k, n))*r[k])**2)
            self.tailh[k] = amin(*[up((d*self.T[k]+(u-arb(i).exp()*d)*om)/u**2) for i in range(0, 34) for u, d in [psi_ud(i)] if bool(u-arb(i).exp()*d >= 0) and bool(d > 0)])
        self.op = {4: self.op4, 6: self.op6, 8: [up((self.P*self.e0[8]).sqrt())]*9}
        kr = ((N/2+1).lgamma()-((N+1)/2).lgamma()).exp()   # Gamma(n/2+1)/Gamma((n+1)/2)
        kap2 = arb.pi()/kr**2                               # (kappa_n/kappa_{n-1})^2
        self.Z = up(N**2/(2*(N+1))*kap2*(3*self.P/(N-1)).exp())
        self.Z0 = up(N**2/(2*(N+1))*kap2); self.smin = lo((-3*self.P/(N-1)).exp()); self.cz = {}
        self.eps = up(D('.75')**(n-1)/self.ent['L']**n)
        if FOURTH2(n): self.cbar, self.omega_, self.sq2 = fourth2_constants(n, self.ent, self.eps)

    def weightB(self, K, l):
        return weight_B(self.n, K, l, self.ent['Rmax'])

    def weightP(self, K, l):
        w = weight_P(self.n, K, l, self.ent['Rmax'])
        return w, w.DWof(self.n, self.ent['L'], self.ent['VQ'], self.ent['alpha'])

class Model:
    def __init__(self, data):
        self.d = data; self.n = data.n
        self.var = {}      # name -> bound (arb)
        self.blocks = []   # (label, matrix)
        self.obj = None
    # ---- coordinates -----
    def bound(self, name):
        d = self.d
        if name in self.var: return self.var[name]
        if name[0] == 'e': b = d.e[name[1]]
        elif name[0] == 't':
            p = arb(1)
            for j in name[1]: p = p*(d.e[j] if j in d.e else d.tail[14]/arb(w_over_e(self.n, j)))
            b = (d.P*p).sqrt()
        elif name[0] == 'q':
            p = arb(1)
            for j in name[1][0]: p = p*d.e[j]
            b = d.P*p.sqrt()
        else: raise KeyError(name)
        self.var[name] = up(b)
        return self.var[name]
    def setvar(self, name, b): self.var[name] = up(A_(b))
    def block(self, label, M):
        for row in M:
            for lf in row:
                for k in lf:
                    if k != 1: self.bound(k)
        self.blocks.append((label, M))
    def scalar(self, label, lf): self.block(label, [[lf]])

def lf(*pairs):
    d = {}
    for k, c in pairs: d[k] = d.get(k, 0)+c
    return d
def scale(f_, c): return {k: v*c for k, v in f_.items()}
def comb(*tm):
    out = {}
    for c, g in tm:
        for k, v in g.items(): out[k] = out.get(k, 0)+v*c
    return out

def powint(p, xl, xr):
    """int_{xl}^{xr} x^p dx/x (p>0 or xl>0), xl,xr fmpq"""
    if xl == 0:
        assert p > 0
        return (arb(p)*arb(xr).log()).exp()/arb(p)
    if p == 0: return arb(xr).log()-arb(xl).log()
    return ((arb(p)*arb(xr).log()).exp()-(arb(p)*arb(xl).log()).exp())/arb(p)

_CB = {}
def cblock(M_, k, ty, withT):
    key = (M_, k, tuple(ty), withT)
    if key not in _CB: _CB[key] = al.contraction_block(M_, k, ty, withT=withT)
    t, B = _CB[key]
    return t, [[dict(e) for e in r] for r in B]

def LINforms(ids, n):
    """pairings <M_i(x),M_j(x)>/a of M_i=E T_i[X^{i-1}]X^T = x^{rho_i} T_i:_{i-1}T_i + c_i x^{rho_{i-2}} T_i:_{i-2}T_{i-2}, c_i=(i-1)n/(n+2(i-2)); list of ((r,s),form)"""
    out = {}
    def parts(i):
        p = [(i, 0, fmpq(1))]
        if i >= 6: p.append((i-2, 1, fmpq((i-1)*n, n+2*(i-2))))
        return p
    for i in ids:
        for j in ids:
            L = []
            for r, a_, ca in parts(i):
                for s_, b_, cb in parts(j):
                    if a_ == 0 and b_ == 0: qd = quad((i, i, j, j), (i-1, 1, 0, 0, 1, j-1))
                    elif a_ == 0 and b_ == 1: qd = quad((i, i, j, j-2), (i-1, 1, 0, 1, 0, j-2))
                    elif a_ == 1 and b_ == 0: qd = quad((j, j, i, i-2), (j-1, 1, 0, 1, 0, i-2))
                    else: qd = quad((i, i-2, j, j-2), (i-2, 2, 0, 0, 0, j-2))
                    L.append(((r, s_), {qd: ca*cb}))
            out[(i, j)] = L
    return out

def LinK(i, j, k, n):
    """<E T_i[X^{i-k}]X^T,E T_j[X^{j-k}]X^T>/a (k odd) at time zero"""
    if i-k == 1 or j-k == 1: return Dat1(i, j, k, n)
    def parts(i):
        Nn = i-k+1; p = [(Nn, 0, fmpq(1))]
        if Nn >= 6: p.append((Nn-2, 1, fmpq((i-k)*n, n+2*(Nn-2))))
        return p
    out = {}
    for a_, r, ca in parts(i):
        for b_, s_, cb in parts(j):
            if (r, s_) == (0, 0): qd = quad((i, a_, j, b_), (i-k, k, 0, 0, 1, j-k))
            elif (r, s_) == (0, 1): qd = quad((i, a_, j, b_), (i-k, k, 0, 1, 0, j-k-1))
            elif (r, s_) == (1, 0): qd = quad((i, a_, j, b_), (i-k-1, k, 1, 0, 0, j-k))
            else: qd = quad((i, a_, j, b_), (i-k-1, k+1, 0, 0, 0, j-k-1))
            add(out, {qd: fmpq(1)}, ca*cb)
    return out

THETA = (.3, 1)      # weights in Young's inequality for the projected slices
CELLS = 5            # Fisher cells
def build(data, ids=(4, 6, 8)):
    d = data; n = d.n; N = arb(n); m = Model(d); m.ids = ids
    zeta = {'zeta': arb(1)} if bool(d.Q > 0) else None
    e = lambda j: {('e', j): fmpq(1)}
    w = lambda j: ({('e', j): d.woe[j]} if j <= 12 else {'w14': fmpq(1)})
    if zeta: m.setvar('zeta', 1/d.Q); m.scalar('zeta<', lf((1, 1/d.Q), ('zeta', arb(-1)))); m.scalar('zeta>', lf((1, -1/d.P), ('zeta', arb(1))))
    m.setvar('w14', d.w[14])
    # entropy: sum F <= 2 H_f/a <= 2
    C = CELLS; Fs = m.Fs = ['F%d' % c for c in range(C)]
    for F in Fs: m.setvar(F, arb(2)); m.scalar(F+'>=0', {F: arb(1)})
    ent = {F: arb(-1) for F in Fs}; ent[1] = arb(2); m.scalar('entropy', ent)
    hf = {F: arb(1)/2 for F in Fs}     # sum F/2 = H_f/a
    for j in (4, 6, 8, 10, 12):
        m.bound(('e', j)); m.scalar('e%d>=0' % j, e(j)); m.scalar('e%d<=' % j, comb((1, {1: d.e[j]}), (-1, e(j))))
        m.scalar('e%d<=hf' % j, comb((d.eh[j], hf), (-1, e(j))))
    m.scalar('w14>=0', w(14))
    for k, js in ((10, (10, 12, 14)), (12, (12, 14)), (14, (14,))):
        S = comb(*[(1, w(j)) for j in js])
        m.scalar('tail%d' % k, comb((1, {1: d.tail[k]}), (-1, S)))
        m.scalar('tail%dh' % k, comb((d.tailh[k], hf), (-1, S)))
        if zeta: m.scalar('tail%dz' % k, comb((d.T[k], zeta), (-1, S)))
    q = d.q
    # ---- contractions ------
    types = [(i, j, c) for i in ids for j in ids if i <= j for c in range(0, i+1)]
    for M_ in range(2, 13, 2):
        ty = [t for t in types if t[0]+t[1]-2*t[2] == M_ and not (t[0] == t[1] and t[2] >= t[0])]
        if not ty: continue
        for k in range(0, M_//2+1):
            t, B = cblock(M_, k, ty, M_ >= 4)
            if not t: continue
            if M_ == 2 and k == 0 and zeta:
                row = [scale(e(tt[0]), 2) if tt[0] == tt[1] else {} for tt in t]
                for x, r_ in enumerate(B): r_.append(row[x])
                B.append(row+[scale(zeta, N)])
            m.block('contr m=%d k=%d' % (M_, k), B)
    EE = {(i, j): {quad((i, i, j, j), (i, 0, 0, 0, 0, j)): fmpq(1)} for i in ids for j in ids}
    if zeta:
        m.block('contr m=0', [[zeta]+[e(j) for j in ids]]+[[e(i)]+[EE[(i, j)] for j in ids] for i in ids])
    # ---- operator norms of flattenings -----
    op = {j: d.op[j] for j in ids}
    for i, j, c in types:
        if c == 0 or (c == i == j): continue
        Q4 = quad((i, j, i, j), (c, i-c, 0, 0, j-c, c))
        m.scalar('flat %d%d%d a' % (i, j, c), comb((op[i][c]**2, e(j)), (-1, {Q4: fmpq(1)})))
        if i != j: m.scalar('flat %d%d%d b' % (i, j, c), comb((op[j][c]**2, e(i)), (-1, {Q4: fmpq(1)})))
    # spectrum of T_4 (2|2) in [-2,q]: tested on two-index slices of T_j
    for j in ids:
        t3 = tri(4, 4, 4) if j == 4 else tri(4, j, j)
        q4 = quad((4,)*4, (2, 2, 0, 0, 2, 2)) if j == 4 else quad((j, 4, 4, j), (2, 0, j-2, 2, 0, 2))
        m.scalar('spec4%d' % j, comb((q-2, t3), (2*q, e(j)), (-1, {q4: fmpq(1)})))
        m.scalar('spec4%d+' % j, comb((q, e(j)), (-1, t3))); m.scalar('spec4%d-' % j, comb((2, e(j)), (1, t3)))
    for (a_, b_, c_), nm in (((4, 4, 6), 4), ((6, 6, 6), 6)):
        if max(a_, b_, c_) in ids:
            # T_6 as 3|3 operator tested on three-index slices of T_{a}
            cc = N/(N+8)
            m.scalar('tri%d%d%d+' % (a_, b_, c_), comb((up(d.A[3]+18*cc), e(nm)), (-1, tri(a_, b_, c_)))); m.scalar('tri%d%d%d-' % (a_, b_, c_), comb((up(6+9*cc*q), e(nm)), (1, tri(a_, b_, c_))))
    # ---- slices at time zero ------
    LINexp = LINforms(ids, n)
    def Lin1(i, j): return comb(*[(1, g) for _, g in LINexp[(i, j)]])
    Dk = lambda k: {(i, j): Dat1(i, j, k, n) for i in ids for j in ids}
    def mean(i, j, k):
        """<E T_i[X^{i-k}],E T_j[X^{j-k}]>/a for even k"""
        a_, b_ = i-k, j-k
        if a_ == 0 or b_ == 0 or a_ == 2 or b_ == 2: return {}
        return {quad((i, a_, j, b_), (a_, k, 0, 0, 0, b_)): fmpq(1)}
    L = d.ent['L']; ball = up((N/(N+2))**(N/2)); Rm = d.ent['Rmax']
    def qfac(j):
        z = arb(math.factorial(j-1))*fmpq(n+j-2, n+2*j-2)
        for s in range(j-1): z = z/(1+arb(2*s)/N)
        return z
    zero = arb(10)**-5
    H_ = up(d.Ke/(1+D('3.3')/N*d.Ke))
    for k in range(0, max(ids)-1):
        idx = [i for i in ids if i-k >= (1 if k % 2 else 2)]
        if not idx or max(idx)-k < 2 or (k > 0 and max(idx)-k < 3 and k % 2 == 0): continue
        D0, D1 = Dk(k), Dk(k+1); odd = k % 2 == 1
        offs = set()
        for i in idx:
            j = i-k
            if j >= 3: offs.add(d.off.get((i, j), d.off.get(j)))
            elif j == 2: offs.add(math.ceil(float(L)*250*math.exp(2/n)))
        vers = [(d.Ko if odd else d.Ke, None, '')]
        if odd: vers += [(H_, th, 'p%s' % th) for th in THETA]
        offs = sorted(offs)
        if len(offs) > 2: offs = [offs[0], offs[len(offs)//2], offs[-1]]
        for ofi in offs:
            l = arb(fmpq(ofi, 250)); of = N*(l/L).log(); assert bool(of > 0)
            for K, proj, tag in vers:
                if proj is None: B = d.weightB(K, l)
                else:
                    wp, DW = d.weightP(K, l); B = wp.B
                beta = 1-K*B/N; g = K/l**2
                M = []
                for i in idx:
                    row = []
                    for j in idx:
                        u, v = i-k, j-k
                        t = comb((g*(u*v), D1[(i, j)]), (-(g*(u*v)/N+beta), D0[(i, j)]))
                        if not odd: t = comb((1, t), (beta, mean(i, j, k)))
                        if i == j:
                            t = comb((1, t), (g*u*u*(ball*2*N*of.exp()/((N-1)*(N-3)*l)*qfac(u))+zero, e(i)))
                        if proj is not None:
                            bb = b1()/d.Ke; th = arb(str(proj))
                            t = comb((1, t), (bb*(1+th), LinK(i, j, k, n)), (bb*(1+1/th)*DW, D0[(i, j)]))
                        row.append(t)
                    M.append(row)
                m.block('slice k=%d l=%d%s' % (k, ofi, tag), M)
    for i in ids:
        for k in range(0, i-1):
            m.scalar('A%d on T%d' % (i-k, i), comb((d.AA[i][i-k], e(i)), (-1, Dat1(i, i, k, n))))
    for k in range(0, max(ids)-1):
        idx = [i for i in ids if i-k >= 1]
        D0 = Dk(k)
        sub = (lambda i, j: LinK(i, j, k, n)) if k % 2 == 1 and max(i for i in ids)-k >= 3 else ((lambda i, j: mean(i, j, k)) if k % 2 == 0 else (lambda i, j: {}))
        idx = [i for i in idx if i-k >= 2 or k % 2 == 1]
        if idx: m.block('bessel k=%d' % k, [[comb((1, D0[(i, j)]), (-1, sub(i, j))) for j in idx] for i in idx])
    # ---- Fisher ----
    idx = [(i, r) for i in ids for r in (0, 1)]; A2 = d.A[2]
    for c in range(C):
        xl, xr = fmpq(c, C)**2, fmpq(c+1, C)**2
        def bi(i): return fmpq(i, 2) if c == 0 else (fmpq(0) if xr <= fmpq(17, 100) else 1-fmpq(i, 2))
        ch = (((2*N/(N+2)+(A2-2*N/(N+2))*(arb(rho(4, n))*arb(xr).log()).exp())/N) if c < C-1 else A2/N).sqrt(); ch = up(ch)
        assert bool(ch < 1)
        R = len(idx)+1; M = [[{} for _ in range(R)] for _ in range(R)]
        M[0][0] = {Fs[c]: arb(1)}
        for x, (i, r_) in enumerate(idx):
            v = scale(e(i), (1+fmpq(i-2, n))*powint(rho(i, n)+bi(i)+r_, xl, xr))
            M[0][x+1] = v; M[x+1][0] = v
            for y, (j, s_) in enumerate(idx):
                if y < x: M[x+1][y+1] = M[y+1][x+1]; continue
                p0 = bi(i)+bi(j)+r_+s_
                t = {}
                for mm, g in Dcoef(i, j, 1, n).items(): add(t, scale(g, powint(p0+rho(mm, n), xl, xr)))
                for mm, g in Dcoef(i, j, 0, n).items(): add(t, scale(g, -powint(p0+rho(mm, n), xl, xr)/(N*(1+ch))))
                for (a_, b_), g in LINexp[(i, j)]: add(t, scale(g, -powint(p0+rho(a_, n)+rho(b_, n), xl, xr)/(1+ch)))
                add(t, scale(EE[(i, j)], -powint(p0+rho(i, n)+rho(j, n), xl, xr)/N*(1-2/(1+ch))))
                M[x+1][y+1] = t
        m.block('fisher %d' % c, M)
    if zeta: radial(m, e, Dk)
    for a_ in (fmpq(0), fmpq(1, 5), fmpq(2, 5), fmpq(3, 5), fmpq(4, 5)):
        for g_ in traces(m, a_).values():
            for c_ in g_: m.bound(c_)
    support(m, w)
    return m

def support(m, w):
    # ---- support variables ----
    d = m.d; n = m.n; N = arb(n)
    lam = lambda j: fmpq(ell(j, n), n)
    J = (4, 6, 8, 10, 12, 14)
    W = comb(*[(1, w(j)) for j in J]); G = comb(*[(1/lam(j), w(j)) for j in J]); V = comb(*[(1/lam(j)**2, w(j)) for j in J])
    S0 = comb(*[((1-fmpq(1, ell(j, n)))**2 if j < 14 else fmpq(1), w(j)) for j in J])
    m.W, m.G, m.V, m.S0 = W, G, V, S0
    wm = d.w
    Wmax = up(wm[4]+wm[6]+wm[8]+d.tail[10]); 
    Gmax = up(wm[4]/lam(4)+wm[6]/lam(6)+wm[8]/lam(8)+d.tail[10]/lam(10)); m.Vmax = up(wm[4]/lam(4)**2+wm[6]/lam(6)**2+wm[8]/lam(8)**2+d.tail[10]/lam(10)**2)
    Z = d.Z
    s0max = up((Z-1)*Gmax); t0max = up(Gmax+(N*Wmax*s0max).sqrt())
    m.setvar('t0', t0max); m.setvar('s0', s0max); m.setvar('tv', t0max)
    m.scalar('t0>=0', {'t0': arb(1)}); m.scalar('tv>=0', {'tv': arb(1)}); m.scalar('tv', comb((1, {'tv': arb(1), 't0': arb(-1)}), (1, G)))
    if bool(d.Q > 0):
        m.block('support', [[{'s0': arb(1)}, {'t0': arb(1)}, {'tv': arb(1)}], [{'t0': arb(1)}, {1: N/d.Q}, {}], [{'tv': arb(1)}, {}, scale(S0, N)]])
    else: m.block('support', [[{'s0': arb(1)}, {'tv': arb(1)}], [{'tv': arb(1)}, scale(S0, N)]])
    for i in range(0, 25):
        u = arb(fmpq(i, 50)); den = Z-(1+u)**2
        if not bool(den > D('.05')): break
        b = u/den; bp = 1/den+2*u*(1+u)/den**2
        m.scalar('gap%d' % i, comb((1, G), (-(b-bp*u), {'t0': arb(1)}), (-bp, {'s0': arb(1)})))
    if bool(d.Q > 0) and GAPZ(n): gapz(m)
    m.setvar('y', arb(2)); m.obj = {'y': arb(1)}
    m.scalar('y<=2', {1: arb(2), 'y': arb(-1)})
    m.rows = []

GAPZ = lambda n: n < 76
def gapz(m):
    """rows "gapZ" (SYSTEM.md 11.3): max H^2<=Z_1+sig rho_l, rho_l=E_mu(l^3-t^3)_+^2, instead of max H^2<=Z; planes A F+B F^2-C(Z-Z_1)<=F^2/(Z-(1+F)^2)"""
    d = m.d; N = arb(m.n); G = m.G
    for lq, ep in ((90, 3), (92, 3), (93, 4), (94, 4), (95, 5), (96, 5)):
        lq = fmpq(lq, 100); l3 = arb(lq)**3; ep = arb(fmpq(ep, 100)); S1 = lo(l3-ep/2)
        if not bool(S1 > d.smin+D('.02')): continue
        Z1 = up(d.Z0/S1); Zm = d.Z
        if not bool(Z1+D('.05') < Zm): continue
        sg = up((Zm-Z1)*(1+d.A[2])/(2*ep)/(S1-d.smin)); R = {'zeta': d.eps*l3**2}
        for i, (x, y) in enumerate(zip(m.gridq[:-1], m.gridq[1:])):
            if y > lq: break
            gx, gy = l3-arb(x)**3, (l3-arb(y)**3 if y < lq else arb(0)); fx, fy = gx*gx, gy*gy; er = 12*arb(y)*gx*arb(y-x)**2/8
            R['y%d' % i] = fx-fy; R['m%d' % i] = fy+er
        for i, (m1, dz) in enumerate(((.1, .15), (.14, .1), (.14, .3), (.18, .1), (.18, .3), (.18, .5), (.22, .1), (.22, .3), (.22, .5), (.27, .2), (.27, .5))):
            key = (lq, i)
            if key not in d.cz: d.cz[key] = plane_z(Z1, Zm, m1, 1.15*m1*m1, dz)
            if d.cz[key] is None: continue
            A, B, C = [arb(v) for v in d.cz[key]]
            m.scalar('gapZ %s %d' % (lq, i), comb((1, G), (-A, {'t0': arb(1)}), (-B, {'s0': arb(1)}), (up(C*N*sg), R)))
def plane_z(Z1, Zm, m1, m2, th):
    """floats A<=0, B>=0, C>=0 with A F+B F^2-C(Z-Z1)<=F^2/(Z-(1+F)^2) for all Z in [Z1,Zm], 0<=F<sqrt(Z)-1. They are found by linear programming (largest value at F-moments m1,m2 and Z=Z1+th(Zm-Z1)), the inequality is
    proved here: with s=sqrt(C) the minimum over Z of F^2/(Z-q)+C(Z-Z1), q=(1+F)^2, is attained at Z*=q+F/s, or at Z1 (Z*<=Z1), or at Zm (Z*>=Zm)."""
    import numpy as np
    from scipy.optimize import linprog
    z1, zm = float(Z1.mid()), float(Zm.mid()); dZ = zm-z1; rows, rhs = [], []
    for z in np.linspace(z1, zm, 9):
        F = np.concatenate([np.arange(.01, math.sqrt(z)-1.004, .01)]); g = F*F/(z-(1+F)**2); rows += [(a, b, -(z-z1)) for a, b in zip(F, F*F)]; rhs += list(g*(1-2e-3)-1e-6)
    r = linprog([-m1, -m2, th*dZ], A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(-1, -1e-3), (0, 5), (1e-4, 5)], method='highs')
    if r.status != 0: return None
    A, B, C = round(float(r.x[0])-6e-6, 5), round(float(r.x[1])-6e-6, 5), round(float(r.x[2])+6e-6, 5)
    for _ in range(4):
        if plane_ok(Z1, Zm, arb(A), arb(B), arb(C)): return A, B, C
        B = round(B-.004*abs(B)-1e-4, 5); C = round(C*1.02+1e-5, 5)
    return None
def plane_ok(Z1, Zm, A, B, C, st=.004):
    s = C.sqrt(); w = arb(st); dZ = Zm-Z1; q = lambda F: (1+F)**2; j = 0
    b_ = lambda F, Z: F/(Z-q(F)); db = lambda F, Z: 1/(Z-q(F))+2*F*(1+F)/(Z-q(F))**2         # b_Z(F) and its derivative; b_Z is convex on [0,sqrt(Z)-1)
    # (i) Z*<=Z1: b_{Z1}(F)>=A+B F, first order lower bound on each piece
    while bool(q(w*(j+1))+w*(j+1)/s <= Z1):
        x, y = w*j, w*(j+1); u = b_(x, Z1)-A-B*x
        if not (bool(u >= 0) and bool(u+(db(x, Z1)-B)*w >= 0)): return False
        j += 1
    # (ii) Z1<=Z*<=Zm: 2Fs+C(q-Z1)-A F-B F^2 is concave (C<B): end points
    if not bool(C < B): return False
    h = lambda F: 2*F*s+C*(q(F)-Z1)-A*F-B*F*F; x = w*j
    while not bool(q(w*j)+w*j/s >= Zm): j += 1
    y = w*j
    if not (bool(h(x) >= 0) and bool(h(y) >= 0)): return False
    # (iii) Z*>=Zm: F(b_{Zm}(F)-A-B F)+C dZ>=0
    while bool(q(w*j) < Zm):
        x, y = w*j, w*(j+1); u = b_(x, Zm)-A-B*x; v = u+(db(x, Zm)-B)*w
        if not (bool(u*y+C*dZ >= 0) and bool(v*y+C*dZ >= 0)): return False
        j += 1
    return True
GRID = [75, 79, 82, 84, 86, 88, 90, 92, 94, 95.5, 97, 98, 99, 100, 101, 102, 103, 104.5, 106, 108, 110, 113, 116, 120, 125, 131, 138, 146, 155, 165, 176, 188, 200, 214, 229, 245, 262, 280, 300, 320]
GRID1 = [75, 79, 82, 84, 86, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111.5, 113, 116, 120, 125, 131, 138, 146, 155, 165, 176, 188, 200, 214, 229, 245, 262, 280, 300, 320]      # n<=81
GRID2 = sorted(GRID1+[96.5, 97.5, 105.5, 106.5, 107.5, 108.5, 109.5])      # intervals with the marker "g4"
def radial(m, e, Dk):
    """radial cells with v=(1,U_4^*-1), q=(q_4,q_6), budgets, weighted Schur tests (SYSTEM.md, Section 10)"""
    d = m.d; n = m.n; N = arb(n); L = d.ent['L']; eps = d.eps; tm = d.ent['tmax']
    g = [fmpq(int(round(x*10)), 1000) for x in (GRID if n >= 82 else GRID2 if getattr(d, 'fine', False) else GRID1)]; gq = g
    cells = [(arb(a), arb(b)) for a, b in zip(g[:-1], g[1:]) if bool(arb(a) < tm)]
    assert bool(cells[-1][1] >= tm)
    m.cells = cells; m.gridq = gq[:len(cells)+1]; Z = {'zeta': arb(1)}
    M_ = ['m%d' % i for i in range(len(cells))]; Y_ = ['y%d' % i for i in range(len(cells))]
    capm = []
    for i, (l, h) in enumerate(cells):
        c = amin(arb(1), h**(n-1)/L**n); capm.append(c)
        m.setvar(M_[i], c/d.Q); m.setvar(Y_[i], c/d.Q)
        m.scalar('y>=0 %d' % i, {Y_[i]: arb(1)}); m.scalar('m>=y %d' % i, {M_[i]: arb(1), Y_[i]: arb(-1)})
        if bool(c < 1): m.scalar('mass cap %d' % i, {'zeta': c, M_[i]: arb(-1)})
    S = {k: arb(1) for k in M_}
    m.scalar('mass<=', comb((1, Z), (-1, S))); m.scalar('mass>=', comb((-(1-eps), Z), (1, S)))
    m.scalar('sigma', comb((1/L, Z), (-1, {M_[i]: (L/h)**(n-1) for i, (l, h) in enumerate(cells)})))
    def sup(fun, l, h, k=4):
        """enclosure hull of fun on [l,h]"""
        st = (h-l)/k; r = None
        for i in range(k):
            v = fun(l+st*i+st*arb(0.5, 0.5000001)); r = v if r is None else r.union(v)
        return r
    def integ(F, F2, side):
        """linear form >= (side=+1) or <= (side=-1) of int F dmu/a over the grid; F2 second derivative"""
        out = {}
        for i, (l, h) in enumerate(cells):
            r = sup(F2, l, h); er = amax(arb(0), -r)*(h-l)**2/8 if side > 0 else -amax(arb(0), r)*(h-l)**2/8
            Fl, Fh = F(l), F(h)
            out[Y_[i]] = out.get(Y_[i], 0)+Fl-Fh; out[M_[i]] = out.get(M_[i], 0)+Fh+er
        return out
    m.integ = integ
    c3 = (lambda t: t**3-t, lambda t: 6*t)
    m.scalar('balance>=', integ(*c3, 1)); m.scalar('balance<=', comb((eps, Z), (-1, integ(*c3, -1))))
    V = (lambda t: t*(t*t-1)**2, lambda t: 20*t**3-12*t)
    m.scalar('V budget', comb((d.ent['Vt'], Z), (-1, integ(*V, -1))))
    T = (lambda t: (t**3-1)**2, lambda t: 30*t**4-12*t)
    Df = (lambda t: (N-1)*((t**3-t)/2-t.log())+(t+2)*(t-1)**2/2, lambda t: (N-1)*(3*t+1/t**2)+3*t)
    # delta/a
    m.setvar('dl', d.ent['delta']/d.Q); m.scalar('dl>=0', {'dl': arb(1)})
    m.scalar('dl<=delta', comb((d.ent['delta'], Z), (-1, {'dl': arb(1)})))
    kap = up(d.ent['kappa']*d.A[2]*d.ent['b']**2)
    m.scalar('dl<=T', comb((kap, integ(*T, 1)), (kap*eps, Z), (-1, {'dl': arb(1)})))
    # tangents for D on every cell: variables D_i
    ent = {1: arb(1), 'dl': arb(1)}
    for i, (l, h) in enumerate(cells):
        nm = 'D%d' % i; m.setvar(nm, up(amax(Df[0](l), Df[0](h)))*capm[i]/d.Q); ent[nm] = arb(-1)
        for th in (0, fmpq(1, 2), 1):
            tq = gq[i]+(gq[i+1]-gq[i])*th; t0 = arb(tq); lg = arb(0) if tq == 1 else t0.log()
            D0 = (N-1)*((t0**3-t0)/2-lg)+(t0+2)*(t0-1)**2/2; D1 = (N-1)*((3*t0*t0-1)/2-1/t0)+3*(t0*t0-1)/2
            assert D0.is_finite() and D1.is_finite(), (tq, D0, D1)
            m.scalar('D tan %d' % i, {nm: arb(1), M_[i]: -(D0+D1*(h-t0)), Y_[i]: -(D1*(l-h))})
    for F in m.Fs: ent[F] = arb(-1)/2
    m.scalar('entropy2', ent)
    # weighted Schur tests (T3): sum_{j>=k} w_j <= (T_k+eta om_k)(sum m_E q_eta(h_E)+eps^2 zeta/eta)
    wj = lambda j: ({('e', j): d.woe[j]} if j <= 12 else {'w14': fmpq(1)})
    for k in (8, 10, 12, 14):
        Sk = comb(*[(1, wj(j)) for j in (8, 10, 12, 14) if j >= k])
        for i in range(0, 26):
            et = arb(i).exp()
            fac = d.T[k]+et*d.om[k]
            if bool(fac > 40*d.T[k]): break
            g_ = {M_[c]: fac/(1+et*L**n/h**(n-1)) for c, (l, h) in enumerate(cells)}; g_['zeta'] = fac*eps**2/et
            m.scalar('schur k=%d i=%d' % (k, i), comb((1, g_), (-1, Sk)))
    # matrices
    w, dw, ddw = Uw(4, 3, n)
    m.setvar('u4', 3*(d.A[4]*d.e[4]/d.Q).sqrt()/N**2); m.setvar('u6', 3*(d.AA[6][6]*d.e[6]/d.Q).sqrt()/N**3)
    D0_ = Dk(0)
    ws = []
    for l, h in cells:
        vl, vh = w(l)-1, w(h)-1; de = up(abs(sup(ddw, l, h)))*(h-l)**2/8; ws.append((vl, vh, de))
    for eta in (0, 1, 4):
        U = [[{}, {}], [{}, {}]]
        for i, (l, h) in enumerate(cells):
            qh = 1/(1+eta*L**n/h**(n-1)) if eta else arb(1)
            vl, vh, de = ws[i]; B2 = amax(abs(vl), abs(vh))+de
            # error matrix [[0,de],[de,2 B2 de+..]] <= diag(de*s, de/s+2 B2 de), s chosen as typical |v|
            s = amax(B2, arb('0.05'))
            y, mm = Y_[i], M_[i]
            add(U[0][0], {mm: qh*(1+de/s)})
            add(U[0][1], {y: qh*(vl-vh), mm: qh*vh})
            add(U[1][1], {y: qh*(vl*vl-vh*vh), mm: qh*(vh*vh+de*s+2*B2*de)})
        add(U[0][0], {'zeta': 2*eps/(1+(eta/eps if eta else 0))}); add(U[1][1], {'zeta': 2*eps/(1+(eta/eps if eta else 0))})
        U[1][0] = U[0][1]
        def low(i, j):
            t = scale(D0_[(i, j)], arb(1)/N**((i+j)//2))
            if i == j and eta: t = comb((1, t), (eta*arb(math.factorial(i))/arb(dj(n, i)), e(i)))
            return t
        c1 = [scale(e(4), 1/N**2), scale(e(6), 1/N**3)]; c2 = [{'u4': arb(1)}, {'u6': arb(1)}]
        m.block('radial eta=%s' % eta, [[U[0][0], U[0][1], c1[0], c1[1]], [U[1][0], U[1][1], c2[0], c2[1]], [c1[0], c2[0], low(4, 4), low(4, 6)], [c1[1], c2[1], low(6, 4), low(6, 6)]])
    # c_4 bound: <T_4,STF E U_4^* X^4>=e_4 a + n^2 E (U_4^*-1) q_4
    gg = comb((1, e(4)), (N**2, {'u4': arb(1)}))
    m.block('c4', [[{'zeta': d.c4**2}, gg], [gg, e(4)]])
    if FOURTH2(n): fourth2(m, e, lambda i, j: scale(D0_[(i, j)], arb(1)/N**((i+j)//2)), sup, M_, Y_, eps)

FOURTH2 = lambda n: n < 84
THETA4 = (12, 40, 130)
def fourth2_constants(n, ent, eps):
    """omega=E_mu U_2>=omega_, omega^2/E_mu U_0<=cbar, E_mu(U_2-1)^2<=sq2 (SYSTEM.md 5.8; pointwise inequalities: lemmas.py L7)"""
    m1 = up(D('.67')**(n-1)/ent['L']**n); assert bool(m1 < arb(10)**-6)      # mu(t<.67)
    x = up(D('6.6')*ent['Vt']+2*eps)                                        # E_mu[Ubar_0; t>=.67]<=x
    return up((1+x*x/(4*(1+x)))*(1+arb(10)**-4)), D('.999'), up(ratio_to_V(2, 5, n, ent['tmax'])*ent['Vt']+eps)
def fourth2(m, e, low, sup, M_, Y_, eps):
    """(R6'): fourth cumulant bound for the exponential law of the gauge (1-th)|.|_K+th|.|, th=5/(n+4), U_j=t^{j+1}(1+th(t-1))^{-n-j} (U_4 is stationary at t=1)"""
    d = m.d; n = m.n; N = arb(n); cells = m.cells; A2, A3, q = d.A[2], d.A[3], d.q
    def square(j):
        """linear form >= E_mu(U_j-1)^2/a (|U_j-1|<=1 below .75)"""
        w, _, ddw = Uw(j, 5, n); out = {'zeta': eps}
        for i, (l, h) in enumerate(cells):
            vl, vh = w(l)-1, w(h)-1; de = up(abs(sup(ddw, l, h)))*(h-l)**2/8; B = amax(abs(vl), abs(vh))+de
            add(out, {Y_[i]: vl*vl-vh*vh, M_[i]: vh*vh+2*B*de})
        return out
    cbar, om_ = d.cbar, d.omega_; b4 = N*(N+1)/((N+2)*(N+3)); K4 = up(b4*cbar*(D('28.223')*N).sqrt())
    L2 = scale(square(2), up(A2/om_**2)); ep = up((A2*d.sq2).sqrt()/om_); C3 = up(6+4*ep+ep*ep)
    m.setvar('x4', 3*(d.A[4]*d.e[4]/d.Q).sqrt()/N**2); m.setvar('x6', 3*(d.AA[6][6]*d.e[6]/d.Q).sqrt()/N**3)
    m.block('radial U4', [[square(4), {'x4': arb(1)}, {'x6': arb(1)}], [{'x4': arb(1)}, low(4, 4), low(4, 6)], [{'x6': arb(1)}, low(6, 4), low(6, 6)]])
    m.setvar('st', 3*b4*cbar*q*ep**2/d.Q); m.scalar('st<=', comb((3*b4*cbar*q, L2), (-1, {'st': arb(1)}))); m.scalar('st>=', comb((6*b4*cbar, L2), (1, {'st': arb(1)})))
    g = comb((1, e(4)), (N**2, {'x4': arb(1)}), (-1, {'st': arb(1)}))
    G0 = comb((1, {quad((4, 4, 4, 4), (3, 1, 0, 0, 1, 3)): fmpq(1)}), (-1/N, {quad((4, 4, 4, 4), (4, 0, 0, 0, 0, 4)): fmpq(1)}))
    for th in THETA4: m.block('c4b th=%s' % th, [[{'zeta': K4**2}, g], [g, comb((1, e(4)), (2*th+C3*A3, L2), (arb(2)/th, G0))]])

def Ufun(x): return -(1-x).log()-x

def row_form(m, eta, alpha, co, p0):
    """linear upper bound of p/a from majorant U(eta min(u,1))<=X q^2+Y r^2+2B q r+C q^4+F q^3+J q^2 r (co=(X,Y,B,C,F,J)), Q'=D_4+alpha D_6"""
    d = m.d; n = m.n; N = arb(n); eta = arb(eta); U = Ufun(eta); p0 = arb(p0)
    assert bool(p0 >= 4) and bool(p0*U > 1+eta**2/(1-eta)) and bool((p0-2)*U >= eta**2)
    Bs = lo(1-p0*(d.P*m.Vmax).sqrt()/(2*N)); assert bool(Bs > 0)
    xi = 1-eta; cs = lo(D('.8')*xi**2/(2*(1+xi*(d.Z.sqrt()-D('.5')))))
    tr = traces(m, alpha)
    X, Y, B, C, F, J = [arb(c) for c in co]
    BB = comb((X, tr['QQ']), (Y, tr['RR']), (2*B, tr['QR']), (C, tr['Q4']), (F, tr['Q3']), (J, tr['Q2R']))
    num = comb((1, BB), (1/N, m.G), ((p0+2)/N, m.V), (xi, {'t0': arb(1)}), (-cs, {'s0': arb(1)}))
    return comb((1/Bs, num), ((p0/(N*Bs))**2+4/N, m.V))

def traces(m, al_):
    """<tr Q'^2>,... divided by a as linear forms; al_ rational"""
    if not hasattr(m, '_tr'): m._tr = {}
    if al_ in m._tr: return m._tr[al_]
    n = m.n; d = m.d; mult = lambda j: 1-fmpq(n-2, ell(j, n))
    w = lambda j: ({('e', j): d.woe[j]} if j <= 12 else {'w14': fmpq(1)})
    c = {4: fmpq(1), 6: al_}
    o = {}
    o['QQ'] = comb((mult(4), w(4)), (al_*al_*mult(6), w(6)))
    o['RR'] = comb(((1-al_)**2*mult(6), w(6)), *[(mult(j), w(j)) for j in (8, 10, 12)], (1, w(14)))
    o['QR'] = scale(w(6), al_*(1-al_)*mult(6))
    Q3 = {}; Q2R = {}; Q4 = {}
    ids = (4, 6) if al_ != 0 else (4,)
    for i in ids:
        for j in ids:
            for k in ids: add(Q3, trace_form((i, j, k), n), c[i]*c[j]*c[k])
            for k in (6, 8, 10, 12):
                if k > i+j: continue
                add(Q2R, trace_form((i, j, k), n), c[i]*c[j]*((1-al_) if k == 6 else 1))
    for t in itertools.product(ids, repeat=4):
        cc = fmpq(1)
        for i in t: cc *= c[i]
        add(Q4, trace_form(t, n), cc)
    o['Q3'], o['Q2R'], o['Q4'] = Q3, Q2R, Q4
    m._tr[al_] = o
    return o
