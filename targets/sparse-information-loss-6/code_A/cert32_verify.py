# Curated by Paata Ivanisvili
# Exact verification of the certificate for n = 3, m = 2 (constructor_A6.md).  Data: cert32_data.json (rational numbers).
# (1) builds the forms of Section 4 as polynomials in x = (T, D, p, sig) with rational coefficients;
# (2) corrects a few multiplier entries by exact linear algebra and checks the identity (4.1) coefficient by coefficient, exactly;
# (3) proves that all multiplier matrices and the function y-c*eta_1-c*l_0 are positive for all c in [0,1], with ball arithmetic (python-flint).
import json, os, sys, time
import numpy as np
from fractions import Fraction as Fr
from flint import fmpq, fmpq_poly, fmpq_mat, arb, arb_mat, arb_poly, ctx
ctx.prec = 160
HERE = os.path.dirname(os.path.abspath(__file__))
VARS = ['T', 'D11', 'D12', 'D13', 'D22', 'D23', 'D33', 'p1', 'p2', 'p3', 'sig']; NV = len(VARS)
class Pol:                                  # polynomial in x with rational coefficients: dict exponent tuple -> fmpq
    __slots__ = ('d',)
    def __init__(s, d=None): s.d = d or {}
    @staticmethod
    def const(a): return Pol({(0,)*NV: fmpq(a) if not isinstance(a, fmpq) else a} if a != 0 else {})
    @staticmethod
    def var(n): e = [0]*NV; e[VARS.index(n)] = 1; return Pol({tuple(e): fmpq(1)})
    def __add__(s, o):
        o = o if isinstance(o, Pol) else Pol.const(o); d = dict(s.d)
        for k, v in o.d.items():
            w = d.get(k, fmpq(0))+v
            if w == 0: d.pop(k, None)
            else: d[k] = w
        return Pol(d)
    __radd__ = __add__
    def __neg__(s): return Pol({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s+(-o if isinstance(o, Pol) else Pol.const(-o))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, Pol):
            o = fmpq(o) if not isinstance(o, fmpq) else o
            return Pol({k: v*o for k, v in s.d.items()}) if o != 0 else Pol()
        d = {}
        for k, v in s.d.items():
            for l, w in o.d.items():
                e = tuple(a+b for a, b in zip(k, l)); d[e] = d.get(e, fmpq(0))+v*w
        return Pol({k: v for k, v in d.items() if v != 0})
    __rmul__ = __mul__
def dot(a, b): return sum((x*y for x, y in zip(a, b)), Pol())
half = fmpq(1, 2); x = {n: Pol.var(n) for n in VARS}; T = x['T']; p = [x['p1'], x['p2'], x['p3']]; sig = x['sig']
D = [[x['D11'], x['D12'], x['D13']], [x['D12'], x['D22'], x['D23']], [x['D13'], x['D23'], x['D33']]]; R3 = range(3)
tr = D[0][0]+D[1][1]+D[2][2]; kap = -T-tr; pp = dot(p, p); S = half*pp+sig; z = 1-T
D2 = [[dot(D[i], D[j]) for j in R3] for i in R3]; N = [[tr*D[i][j]-D2[i][j] for j in R3] for i in R3]; trN = N[0][0]+N[1][1]+N[2][2]
Dp = [dot(D[i], p) for i in R3]; L = [Dp[i]-tr*p[i] for i in R3]; w = [-L[i] for i in R3]; DD = sum((D2[i][i] for i in R3), Pol()); pDp = dot(p, Dp)
p1, D11 = p[0], D[0][0]; D1p, D1D1, D1w = Dp[0], D2[0][0], dot(D[0], w)
# ---- the forms F_j of 'Explicit form of I_1' (Section 4), after division by c; second entry 1: an additional factor c
FORMS = {
 'S': (S, 0), 'eta2': (2*kap*kap-2*kap*S, 0), 'hP': (-kap*T, 0), 'hr': (-kap*p1, 0), 'A': (p1*p1-D11*T, 0),
 'B': (sum((p[j]*p[j]-D[j][j]*T for j in (1, 2)), Pol()), 0), 'E': (sum((p[j]*D[0][j]-p1*D[j][j] for j in (1, 2)), Pol()), 0),
 'b1': (-1*sum((D11*D[j][j]-D[0][j]*D[0][j] for j in (1, 2)), Pol()), 0), 'psi': (-1*sum((D[i][i]*D[j][j]-D[i][j]*D[i][j] for i in (1, 2) for j in (1, 2)), Pol()), 0),
 'a': (2*trN, 0), 'br2': (2*N[0][0], 0), 'gr': (2*L[0], 0),
 'aP': (T*trN-2*dot(p, w), 1), 'ar': (p1*trN-2*D1w, 1), 'bPr2': (T*N[0][0]-(pp*D11-D1p*p1)-p1*w[0], 1), 'brr2': (p1*N[0][0]-(D1p*D11-D1D1*p1)-D11*w[0], 1),
 'br': (2*dot(p, [N[i][0] for i in R3])-(dot(Dp, D[0])-DD*p1)-(dot(Dp, D[0])-dot([dot(D[0], [D[k][i] for k in R3]) for i in R3], p))-(tr*w[0]+D1w), 1),
 'gPr': (T*L[0]-(D1p*T-pp*p1)-p1*(pp-tr*T), 1), 'grr': (p1*L[0]-(D1D1*T-D1p*p1)-D11*(pp-tr*T), 1), 'g': (dot(p, L)-(DD*T-pDp)-tr*(pp-tr*T), 1),
 'h2P': (kap*kap*T, 1), 'h2r': (kap*kap*p1, 1)}
# ---- the matrices M_k (Section 4)
s_ = [T, D11, p1, D[1][1]+D[2][2]]; v = [[D[0][1], D[0][2]], [p[1], p[2]]]; gd = half*(D[1][1]-D[2][2]); G = [[gd, D[1][2]], [D[1][2], -gd]]; ZERO, ONE = Pol(), Pol.const(1)
g2 = sum((G[i][j]*G[i][j] for i in (0, 1) for j in (0, 1)), Pol()); C2 = 6+T-kap; C4 = kap*z-half*pp; Us = z*(9-z)-S
BB = [[z, p[0], p[1], p[2]]]+[[p[i]]+[(2 if i == j else 0)-D[i][j] for j in R3] for i in R3]; tb = BB[2][2]+BB[3][3]
outer = lambda f, u: [[f*(a*b) for b in u] for a in u]; V2 = [[dot(a, b) for b in v] for a in v]
def gram(maps):                             # maps: list of matrices (rows) x 4 ; entries tr(M_k BB M_l^T)
    MB = [[[dot(row, [BB[i][j] for i in range(4)]) for j in range(4)] for row in M] for M in maps]
    return [[sum((dot(ra, rb) for ra, rb in zip(MB[a], maps[b])), Pol()) for b in range(len(maps))] for a in range(len(maps))]
I2 = [[ONE, ZERO], [ZERO, ONE]]
mS = [[[f if t == i else ZERO for t in range(4)]] for i in (0, 1) for f in s_]+[[[ZERO, ZERO, a[0], a[1]]] for a in v]
mV = [[[a[l] if t == i else ZERO for t in range(4)] for l in (0, 1)] for a in v for i in (0, 1)]+[[[ZERO, ZERO]+[f*I2[l][t] for t in (0, 1)] for l in (0, 1)] for f in s_]+[[[ZERO, ZERO]+G[l] for l in (0, 1)]]
def sym0(a, l): m = [[half*(a[i]*(1 if j == l else 0)+a[j]*(1 if i == l else 0)) for j in (0, 1)] for i in (0, 1)]; t = half*(m[0][0]+m[1][1]); m[0][0] = m[0][0]-t; m[1][1] = m[1][1]-t; return m
def asym(a, l): return [[half*(a[i]*(1 if j == l else 0)-a[j]*(1 if i == l else 0)) for j in (0, 1)] for i in (0, 1)]
flat = lambda f, a: [[ZERO, ZERO, f(a, 0)[i][j], f(a, 1)[i][j]] for i in (0, 1) for j in (0, 1)]
mW = [flat(sym0, a) for a in v]+[[[G[i][j] if t == k else ZERO for t in range(4)] for i in (0, 1) for j in (0, 1)] for k in (0, 1)]; mA = [flat(asym, a) for a in v]
FAM = {'A0': (lambda: outer(ONE, s_), [0, 0, 1, 0]), 'B0': (lambda: V2, [1, 0]), 'C0': (lambda: [[g2]], [0]),
 'A1': (lambda: outer(kap, [ONE]+s_), [0, 0, 0, 1, 0]), 'B1': (lambda: [[kap*e for e in r] for r in V2], [1, 0]), 'C1': (lambda: [[kap*g2]], [0]),
 'A2': (lambda: outer(C2, s_), [0, 0, 1, 0]), 'B2': (lambda: [[C2*e for e in r] for r in V2], [1, 0]), 'C2': (lambda: [[C2*g2]], [0]),
 'GS': (lambda: gram(mS), [0, 0, 1, 0, 1, 1, 0, 1, 1, 0]), 'GV': (lambda: gram(mV), [1, 0, 0, 1, 0, 0, 1, 0, 0]), 'GW': (lambda: gram(mW), [1, 0, 0, 1]), 'GA': (lambda: gram(mA), [1, 0]),
 'G3': (lambda: [[g2*tb]], [0]), 'S1': (lambda: [[kap*BB[i][j] for j in (0, 1)] for i in (0, 1)], [0, 1]), 's1': (lambda: [[kap*tb]], [0]),
 'Y3': (lambda: [[C4*BB[i][j] for j in (0, 1)] for i in (0, 1)], [0, 1]), 'Y3p': (lambda: [[C4*tb]], [0]), 'm1': (lambda: [[kap*C2]], [0]), 'm4': (lambda: [[C4]], [0]), 'm5': (lambda: [[kap*C4]], [0]), 'm7': (lambda: [[C2*C4]], [0]),
 'u1': (lambda: [[sig]], [0]), 'u2': (lambda: [[kap*sig]], [0]), 'u3': (lambda: [[sig*C2]], [0]), 'u4': (lambda: [[sig*z]], [0]), 'u5': (lambda: [[kap*Us]], [0])}
# ---- structural coefficients as polynomials in c; second entry 1: an additional factor s = (1-c^2)^(1/2)
C = fmpq_poly([0, 1]); S2 = fmpq_poly([1, 0, -1])
def P_(d, f): return d*C*f+S2*f.derivative()
def R_(d, f): return d*f-C*f.derivative()
def structure(dat):
    g = {k: fmpq_poly([fmpq(int(a), int(dat['den'])) for a in dat[k]]) for k in ('phi', 'psi', 'eta1', 'eta2', 'a', 'b', 'g', 'l0')}; q = half
    y = P_(q, g['phi']); zv = R_(q, g['phi']); PP = P_(q-1, y); Ry = R_(q-1, y); rr = (q-1)*zv-C*Ry; psi, eta, e2, a, b, gg = g['psi'], C*g['eta1'], g['eta2'], g['a'], g['b'], g['g']
    st = {'S': (g['eta1'], 0), 'eta2': (e2, 0), 'hP': (P_(q-1, eta), 0), 'hr': (R_(q-1, eta), 1), 'A': (PP+rr, 0), 'B': (PP+zv, 0), 'E': (Ry+P_(q-2, psi), 1), 'b1': (2*psi+S2*R_(q-2, psi), 0), 'psi': (psi, 0),
          'a': (a, 0), 'br2': (S2*b, 0), 'gr': (gg, 1), 'aP': (P_(q-2, a), 0), 'ar': (R_(q-2, a), 1), 'bPr2': (S2*P_(q-4, b), 0), 'brr2': (S2*R_(q-4, b), 1), 'br': (b, 1), 'gPr': (P_(q-3, gg), 1), 'grr': (S2*R_(q-3, gg), 0), 'g': (gg, 0),
          'h2P': (P_(q-2, e2), 0), 'h2r': (R_(q-2, e2), 1)}
    return g, y, {k: (v[0]*C if FORMS[k][1] else v[0], v[1]) for k, v in st.items()}
def parity(e): return sum(e[VARS.index(n)] for n in ('D12', 'D13', 'p1')) % 2
def taylor_ball(f, c0, h):
    """enclosure of f on [c0-h, c0+h] (Taylor expansion at c0); f is an arb_poly"""
    co = f(arb_poly([arb(c0), 1])).coeffs()
    if not co: return arb(0)
    r = arb(0); hh = arb(h)
    for a in reversed(co[1:]): r = (r+abs(a))*hh
    return co[0]+r*arb(0, 1)
def positive(Z, par, c0, h, s1):
    """Proof that [Z_ij(c) s^|par_i-par_j|] is positive definite for all c in [c0-h, c0+h], 0 <= s <= s1.  It is enough to take s = s1: the
    matrix with s is a convex combination of those with s1 and -s1, and these two are congruent.  With Z(c0+u) = sum_k Z_k u^k and a
    lower triangular L (floating point numbers, used as exact numbers): L Z(c0+u) L^T = I+E(u), |E(u)| <= |L Z_0 L^T-I|+sum_k h^k |L Z_k L^T| < 1."""
    n = len(par); T = [[None]*n for _ in range(n)]; sh = arb_poly([arb(c0), 1]); deg = 0
    for i in range(n):
        for j in range(i, n): co = Z[i][j](sh).coeffs(); T[i][j] = T[j][i] = co; deg = max(deg, len(co))
    zk = [arb_mat(n, n, [(T[i][j][k] if k < len(T[i][j]) else arb(0))*(arb(s1) if par[i] != par[j] else 1) for i in range(n) for j in range(n)]) for k in range(max(deg, 1))]
    A0 = np.array([[float(zk[0][i, j].mid()) for j in range(n)] for i in range(n)])
    try: L = np.linalg.inv(np.linalg.cholesky(A0))
    except np.linalg.LinAlgError: return None
    if not (np.diag(L) > 0).all(): return None
    La = arb_mat(n, n, [arb(float(L[i, j])) if j <= i else arb(0) for i in range(n) for j in range(n)]); Lt = La.transpose(); tot = arb(0); hh = arb(h); pw = arb(1)
    for k, m in enumerate(zk):
        W = La*m*Lt; nr = arb(0)
        for i in range(n):
            for j in range(n): e = W[i, j]-(1 if (k == 0 and i == j) else 0); nr += e*e
        tot += pw*nr.sqrt(); pw = pw*hh
    if not tot < 1: return None
    return float(np.linalg.eigvalsh(A0)[0]), float(tot.upper())
def main(fn=os.path.join(HERE, 'cert32_data.json'), steps=8):
    t0 = time.time(); dat = json.load(open(fn)); g, y, st = structure(dat); fam = dat['families']; M = {k: FAM[k][0]() for k in fam}; par = {k: FAM[k][1] for k in fam}
    ent = [(k, i, j) for k in fam for i in range(len(par[k])) for j in range(i, len(par[k]))]; bad = 0
    lhs = {}
    for F, (f, _) in FORMS.items():
        co, od = st[F]
        for e, v_ in f.d.items(): bad += (parity(e) != od); lhs[e] = lhs.get(e, fmpq_poly([0]))+co*v_
    for e, v_ in kap.d.items(): lhs[e] = lhs.get(e, fmpq_poly([0]))+g['l0']*v_
    col = {}
    for k, i, j in ent:
        f = M[k][i][j]; mu = 1 if i == j else 2; col[k, i, j] = {e: v_*mu for e, v_ in f.d.items()}
        for e in f.d: bad += (parity(e) != (par[k][i]+par[k][j]) % 2)
    assert bad == 0, 'parity'
    mons = sorted(set(lhs) | set(e for c_ in col.values() for e in c_)); piv = [tuple(a) for a in dat['pivots']]; rows = [tuple(a) for a in dat['rows']]; n = len(piv)
    B = fmpq_mat(n, n, [col[c_].get(e, fmpq(0)) for e in rows for c_ in piv]).inv(); ya = arb_poly(y-C*g['eta1']-C*g['l0'])
    print('%d monomials, %d multiplier entries, rank %d, %d pieces' % (len(mons), len(ent), n, len(dat['pieces'])), flush=True)
    low = {}; big = 0.0; end = fmpq(0); worst = 0.0
    for pc in dat['pieces']:
        lo, hi = [fmpq(int(a), int(b)) for a, b in (pc['lo'], pc['hi'])]; assert lo == end and hi > lo; end = hi; Z = {}
        for k in fam:
            m_ = len(par[k]); Z[k] = [[None]*m_ for _ in range(m_)]
            for i in range(m_):
                for j in range(i, m_): Z[k][i][j] = Z[k][j][i] = fmpq_poly([fmpq(int(a), int(dat['zden'])) for a in pc['Z'][k]['%d,%d' % (i, j)]])
        def residual():
            r = {e: lhs.get(e, fmpq_poly([0])) for e in mons}
            for (k, i, j), c_ in col.items():
                for e, v_ in c_.items(): r[e] = r[e]-Z[k][i][j]*v_
            return r
        r = residual(); deg = max([f.degree() for f in r.values()]+[0]); X = fmpq_mat(n, deg+1, [(r[e][t] if t <= r[e].degree() else fmpq(0)) for e in rows for t in range(deg+1)]); sol = B*X
        for a, (k, i, j) in enumerate(piv):
            f = fmpq_poly([sol[a, t] for t in range(deg+1)]); Z[k][i][j] = Z[k][j][i] = Z[k][i][j]+f; big = max(big, abs(float(arb(f(lo)))), abs(float(arb(f(hi)))))
        assert all(f == fmpq_poly([0]) for f in residual().values()), 'identity'
        ZA = {k: [[arb_poly(f) for f in row] for row in Z[k]] for k in fam}; h = (hi-lo)/(2*steps); todo = [(lo+h*(2*u+1), h) for u in range(steps)]; cnt = 0
        while todo:
            c1, h1 = todo.pop(); cnt += 1; s1 = min(fmpq(1), fmpq(int(float((1-arb(c1-h1)**2).sqrt().upper())*10**6)+2, 10**6)); where = 'y-c*eta_1-c*l_0'; val = taylor_ball(ya, c1, h1); good = bool(val > 0)
            if good: low['y-c*eta_1-c*l_0'] = min(low.get('y-c*eta_1-c*l_0', 1e9), float(val.lower()))
            for k in fam:
                if not good: break
                m_ = positive(ZA[k], par[k], c1, h1, s1)
                if m_ is None: good = False; where = k
                else: low[k] = min(low.get(k, 1e9), m_[0]); worst = max(worst, m_[1])
            if not good:
                if h1 < fmpq(1, 10**6): print('FAILED near c =', float(arb(c1)), where); return False
                todo += [(c1-h1/2, h1/2), (c1+h1/2, h1/2)]
        print('piece [%s, %s]: identity exact, positive on %d intervals  (%.0f s)' % (lo, hi, cnt, time.time()-t0), flush=True)
    assert end == 1
    print('largest correction %.1e; largest |E| %.3f; smallest eigenvalues at the centres' % (big, worst), {k: float('%.1e' % a) for k, a in low.items()}); return True
if __name__ == '__main__': print('VERIFIED' if main(*sys.argv[1:2]) else 'NOT VERIFIED')
