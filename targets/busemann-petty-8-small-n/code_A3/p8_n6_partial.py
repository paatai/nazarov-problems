# Curated by Paata Ivanisvili
"""UNFINISHED WORK for n = 6 (see SKETCH.md; not audited).  Cells for the law of rho with the master inequality (M) of SKETCH.md, general n.  Every bound  E f <= m0  is certified on a partition of [r, R]:
on each piece a second-order Taylor bound of  m1 y + sum eta_j H_j + sum w_ij row_ij - f  (double precision with explicit error terms)."""
import math, sys, time, json
import numpy as np
import mpmath as mp
from scipy.optimize import linprog, minimize
from scipy.special import comb as binom

n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 6
m = n - 1; mp.mp.dps = 25; EPS = 1e-12
hi = lambda x: float(x) * (1 + 1e-14) if x > 0 else float(x) * (1 - 1e-14)
lo = lambda x: float(x) * (1 - 1e-14) if x > 0 else float(x) * (1 + 1e-14)
kap = lambda k: mp.pi ** (mp.mpf(k) / 2) / mp.gamma(mp.mpf(k) / 2 + 1)
ee = lambda p: mp.gamma(mp.mpf(p + 1) / 2) * mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + p) / 2))
PHB = kap(n - 1) / (kap(n) * mp.sqrt(n + 2)); MN = n / mp.sqrt(2 * (n + 1) * (n + 2)) / PHB; YN = 1 / (mp.sqrt(12) * PHB)
PC, PJ = (1, 3, 4, 6, 8, 12, 20, 40), (1, 3, 4, 6, 8, 12)
CP = {p: mp.mpf(n + p) / n / ee(p) * mp.factorial(p) * mp.factorial(n) / mp.factorial(n + p) * (mp.mpf(n + 1) / 2) ** (mp.mpf(p) / 2) for p in PC}
N2, N4, L2, L4 = 1 / m ** 2, 9 / (m ** 2 * (n + 1) ** 2), 2 * n, 4 * (n + 2)

# Lemma 6
TAU = np.linspace(0, 1, 4001)
Ij = lambda j: sum(math.comb(m, i) * (-1) ** i * TAU ** i / (i + j + 1) for i in range(m + 1))
PHI = np.maximum.accumulate(np.sqrt(Ij(2) / Ij(0)) / (2 * Ij(0)) / float(PHB) * (1 + 1e-11)); CHI = np.sqrt(Ij(0) / Ij(2)) * (1 - 1e-11)
def chi(y): i = np.searchsorted(PHI, y, side="right") - 1; return np.where(i >= 0, CHI[np.maximum(i, 0)], math.sqrt(3) * (1 - 1e-14))

# Lemma 8
BB = np.linspace(0, 1, 4001); b1_, b2_ = BB[:-1], BB[1:]; c1_, c2_ = 1 - b2_, 1 - b1_
def Ib(p):
    f = [math.comb(p, j) * math.factorial(j) * math.factorial(m) / math.factorial(j + n) for j in range(p + 1)]
    return (b1_ ** (p + 1) / (p + 1) + c1_ * sum(f[j] * b1_ ** (p - j) * c1_ ** j for j in range(p + 1))) * (1 - 1e-12), (b2_ ** (p + 1) / (p + 1) + c2_ * sum(f[j] * b2_ ** (p - j) * c2_ ** j for j in range(p + 1))) * (1 + 1e-12)
I0, I2 = Ib(0), Ib(2); PHl = np.sqrt(I2[0] / I0[1]) / (2 * I0[1]) / float(PHB) * (1 - 1e-12); CJl, CJh = {}, {}
for p in PJ:
    J = Ib(p); bp = float(ee(p) * n / (n + p) * mp.sqrt(n + 2) ** p); CJl[p] = J[0] / I0[1] * (I0[0] / I2[1]) ** (p / 2) / bp * (1 - 1e-12); CJh[p] = J[1] / I0[0] * (I0[1] / I2[0]) ** (p / 2) / bp * (1 + 1e-12)
KJ = {}
def joint(p, s):
    k = (p, math.ceil(s * 200) / 200)
    if k not in KJ:
        s = k[1]; ls = np.linspace(0, {1: 3, 3: 3, 4: 5, 6: 14, 8: 35, 12: 160}[p], 801); KJ[k] = min((CJh[p] - l * PHl).max() + l * s for l in ls) if p > 2 else max((CJl[p] + l * PHl).min() - l * s for l in ls)
    return KJ[k]

# caps of S^{n-1}
def SI(k, b):
    if k == 0: return b
    if k == 1: return 1 - np.cos(b)
    return (-np.cos(b) * np.sin(b) ** (k - 1) + (k - 1) * SI(k - 2, b)) / k
WT = SI(n - 2, math.pi); TH = np.linspace(0, math.pi, 40001); CAP = SI(n - 2, TH) / WT
def enl(mu, t):
    """lower bound of sigma(cap of radius beta(mu)+t), sigma(cap beta(mu)) = mu"""
    i = max(0, np.searchsorted(CAP, mu * (1 - 1e-12) - 1e-15) - 1); a, b = TH[i], TH[min(i + 1, len(TH) - 1)]
    for _ in range(30):
        c = (a + b) / 2
        if SI(n - 2, c) / WT < mu * (1 - 1e-10): a = c
        else: b = c
    return max(0.0, float(SI(n - 2, np.minimum(a + t, math.pi)) / WT) - 1e-11) if mu > 1e-9 else 0.0
def chord(mi, ma, t):
    a, b = (enl(mi, t) if mi > 0 else 0.0), enl(ma, t)
    if ma - mi < 1e-9: return 0.0, min(a, b)
    s = (b - a) / (ma - mi); return s, min(a - s * mi, b - s * ma) - 1e-12


class Cell:
    def __init__(q, la, lb, Na, Nb, rr=.8, tau=.02):
        q.par = (la, lb, Na, Nb, rr, tau); q.r = lo(mp.sqrt(mp.mpf(3) * la / (n + 2))); q.R = hi(mp.sqrt(mp.mpf(n + 1) * lb / 2)); q.Na, q.Nb = Na, min(Nb, hi(mp.sqrt(lb)))
        q.slo, q.shi = lo(mp.mpf(Na) ** (mp.mpf(1) / n)), hi(mp.mpf(q.Nb) ** (mp.mpf(1) / n)); q.r1 = max(rr * q.slo, q.r); q.la, q.lb = la, lb
        q.XL = [X for X in np.r_[np.arange(1.04, 1.6, .05), np.arange(1.6, q.R - .02, .1)]]; q.YL = [1 + .02 * j for j in range(1, 61)]; xb = 1.4; q.xb = xb
        nd = np.r_[np.linspace(q.r, q.R, 2601), np.linspace(.93, 1.09, 1201), q.XL, [q.shi * y for y in q.YL], xb, 1.0]; jp = np.r_[q.XL, [q.shi * y for y in q.YL], xb]; nd = np.concatenate([nd] + [jp + sg * 1e-6 * 5.0 ** k for k in range(5) for sg in (1, -1)]); nd = np.unique(nd[(nd >= q.r) & (nd <= q.R)]); q.u, q.v = nd[:-1], nd[1:]; q.c = (q.u + q.v) / 2; q.h = (q.v - q.u) / 2 * (1 + 1e-9) + 1e-16
        c, u, v = q.c, q.u, q.v; PW = sorted({0, m, n, n + 1, n + 2, 2 * m, 2 * n + 1, 2 * n + 4} | {n + p for p in PC}); q.ix = {k: i for i, k in enumerate(PW)}; B, B1, B2 = [], [], []; R = q.R; q.sc = {}
        for k in PW: s = R ** -float(max(k - n, 0)) if k > 2 * n + 4 else 1.0; q.sc[k] = s; B.append(s * c ** k); B1.append(s * k * c ** (k - 1.0) if k else 0 * c); B2.append(s * k * (k - 1) * v ** (k - 2.0) if k > 1 else 0 * c)
        w, wu, wv = q.om(c), q.om(u), q.om(v); w1 = lambda x: np.sqrt(q.r1 * x ** (n - 3) / (q.r1 + x)); aw = np.maximum(abs(wu), abs(wv)); W1, w2 = w1(v), w1(v) * (n - 3) / (2 * u); k = n + 2
        q.iw = len(PW); B += [w, w * c ** k, w * w]; B1 += [w1(c), w1(c) * c ** k + k * w * c ** (k - 1), 2 * w * w1(c)]; B2 += [w2, w2 * v ** k + 2 * k * W1 * v ** (k - 1) + k * (k - 1) * aw * v ** (k - 2), 2 * W1 ** 2 + 2 * aw * w2]
        far = u >= xb; B.append(np.where(far, c ** k, 0)); B1.append(np.where(far, k * c ** (k - 1), 0)); B2.append(np.where(far, k * (k - 1) * v ** (k - 2), 0)); q.im = len(B) - 1
        q.B, q.B1, q.B2 = np.array(B).T, np.array(B1).T, np.array(B2).T; q.nb = q.B.shape[1]; q.H, q.HS = [], []; far1 = far * 1.0; q.far = far1
        q.gi = np.unique(np.r_[np.arange(0, len(c), 7), np.searchsorted(c, np.r_[.955, 1.0, 1.05])]); jn = np.searchsorted(q.u, np.r_[q.XL, [q.shi * y for y in q.YL if q.shi * y < q.R], xb]); q.gi = np.unique(np.r_[q.gi, jn, jn - 1]); q.gi = q.gi[(q.gi >= 0) & (q.gi < len(c))]
        A = q.add; A({n + 2: 1, n: -hi(lb)}, R ** -2.); A({n + 2: -1, n: lo(la)}, R ** -2.); A({n: 1, 0: -q.Nb}); A({n: -1, 0: Na})
        for p in PC:
            if p > 2: A({n + p: 1, n: -hi(CP[p] * mp.mpf(lb) ** (mp.mpf(p) / 2))}, R ** -float(p))
            else: A({n + p: -1, n: lo(CP[p] * mp.mpf(la) ** (mp.mpf(p) / 2))}, R ** -float(p))
        smax = hi(mp.sqrt(lb) / Na)
        for p in PJ:
            K = joint(p, smax)
            if p > 2: A({n + p: 1, n: -hi(K * mp.mpf(lb) ** (mp.mpf(p) / 2))}, R ** -float(p))
            else: A({n + p: -1, n: lo(K * mp.mpf(la) ** (mp.mpf(p) / 2))}, R ** -float(p))
        q.nm = len(q.H); q.cut = []; q.Hx = {}; q.rows = []; q.d = []
        q.Y = q.co({m: 1, 0: -1})

    def om(q, x):
        r = q.r1; a, b = np.sqrt(x), np.sqrt(x + r)
        def F(x, a, b):
            if n % 2: j = (n - 3) // 2; return sum(math.comb(j, i) * (-r) ** (j - i) * b ** (2 * i + 1) * 2 / (2 * i + 1) for i in range(j + 1))
            s = 2 * np.log((a + b) / math.sqrt(r))
            for j in range((n - 4) // 2 + 1): s = (x ** j * a * b - r * (j + .5) * s) / (j + 1)
            return s
        return math.sqrt(r) * (F(x, a, b) - F(1.0, 1.0, math.sqrt(1 + r)))

    def co(q, d, s=1.0):
        a = np.zeros(q.nb)
        for k, c in d.items(): a[q.ix[k] if not isinstance(k, str) else {"w": q.iw, "wQ": q.iw + 1, "ww": q.iw + 2, "xb": q.im}[k]] += s * c / (q.sc[k] if not isinstance(k, str) else 1.0)
        return a
    def add(q, d, s=1.0, st=0.0): q.H.append(q.co(d, s)); q.HS.append(np.zeros(len(q.c)) + st)

    # ------------------------------------------------------------ certified upper bound of E(f) - sum d_i H_i
    def ub(q, f, fs=0.0, d=None, tries=3, tol=2e-4, want=False):
        """f: coefficients, fs: step part (upper values on the pieces).  Returns a proved upper bound (and the law of the linear program)"""
        fs = np.zeros(len(q.c)) + fs; H, HS = np.array(q.H), np.array(q.HS); Hv = q.B @ H.T + HS.T; fv = q.B @ f + fs; yv = q.B @ q.Y; R = q.rows if d is not None else []; best = None; gi = q.gi
        nH = len(d) if d is not None else 0; Rv = np.array([r[1] for r in R]).T if R else None; sc = max(1e-7, abs(fv).max())
        for t in range(tries):
            g = gi; A = Hv[g].T; k = len(g)
            if R:
                A = np.vstack([np.hstack([A, np.zeros((len(A), nH))]), np.hstack([Rv[g].T, np.zeros((len(R), nH))])]); A[np.arange(len(Hv.T), len(A)), k + np.array([r[0] for r in R])] = -1
            cost = np.r_[-fv[g] / sc, (d / sc if nH else [])]; E = np.vstack([np.r_[np.ones(k), np.zeros(nH)], np.r_[yv[g], np.zeros(nH)]])
            for me in ("highs", "highs-ipm"):
                s = linprog(cost, A_ub=A, b_ub=np.zeros(len(A)), A_eq=E, b_eq=[1, 0], bounds=(0, None), method=me)
                if s.status in (0, 2): break
            if s.status == 2: return (-np.inf, None, None, 0) if q.empty() else (np.inf, None, None, 0)
            if s.status: return (np.inf, None, None, 0) if best is None else best
            m1 = -s.eqlin.marginals[1] * sc; eta = np.maximum(-s.ineqlin.marginals, 0) * sc; e1, wr = eta[:len(H)], eta[len(H):]; a = m1 * q.Y + e1 @ H - f; st = e1 @ HS - fs
            if R:
                tot = np.zeros(nH); np.add.at(tot, [r[0] for r in R], wr); fac = np.where(tot > d, d / np.maximum(tot, 1e-300), 1.0) * (1 - 1e-13); wr = wr * fac[[r[0] for r in R]]; st = st + Rv @ wr
            low = q.B @ a + st - q.h * abs(q.B1 @ a) - q.h ** 2 / 2 * (q.B2 @ abs(a)) - EPS * (abs(q.B) @ abs(a) + abs(st)); val = -low.min(); law = np.zeros(len(q.c)); law[g] = s.x[:k]
            if best is None or val < best[0]: best = (val, law, float(s.x[k:] @ d) if nH else 0.0, -s.fun * sc)
            if val - (-s.fun * sc) < tol * max(1, abs(val)) * .5: break
            bad = np.argsort(low)[:360]; loc = np.where((low[1:-1] <= low[:-2]) & (low[1:-1] <= low[2:]))[0] + 1; loc = loc[low[loc] < -(-s.fun * sc) + tol]; gi = np.unique(np.r_[gi, bad[::5], loc])
        return best

    def empty(q):
        """certificate that no law exists"""
        H, HS = np.array(q.H), np.array(q.HS); Hv = q.B @ H.T + HS.T; g = q.gi; sc = np.maximum(abs(Hv).max(0), 1e-9); k = len(g)
        s = linprog(np.r_[np.zeros(k), 1], A_ub=np.hstack([(Hv[g] / sc).T, -np.ones((len(sc), 1))]), b_ub=np.zeros(len(sc)), A_eq=np.vstack([np.r_[np.ones(k), 0], np.r_[(q.B @ q.Y)[g], 0]]), b_eq=[1, 0], bounds=[(0, None)] * k + [(None, None)], method="highs")
        if s.status or s.fun <= 0: return False
        for sg in (1, -1):
            e = np.maximum(-s.ineqlin.marginals, 0) / sc; a = sg * s.eqlin.marginals[1] * q.Y + e @ H; st = e @ HS; low = q.B @ a + st - q.h * abs(q.B1 @ a) - q.h ** 2 / 2 * (q.B2 @ abs(a)) - EPS * (abs(q.B) @ abs(a) + abs(st))
            if low.min() > 0: return True
        return False

    # ------------------------------------------------------------ tables: majorant, gamma, P, g
    TAB = {}
    def table(q):
        la, lb, Na, Nb, rr, tau = q.par; smax = hi(mp.sqrt(lb) / Na); N1 = q.N1; key = (math.floor(max(1.0, lo(mp.sqrt(la) / q.Nb)) * 500) / 500, math.floor(lo(mp.sqrt(mp.mpf(la) / (n + 2)) / q.shi) * 1000) / 1000, math.ceil(hi(MN * min(1, N1 / mp.sqrt(la))) * 50) / 50, math.floor(lo(YN / smax) * 50) / 50, round(tau, 3), math.floor(q.r / q.shi * 200) / 200)
        if key not in Cell.TAB:
            sl, kh, ahi, alo, tau, xmin = key; e = np.unique(np.r_[np.linspace(alo, ahi, 3001), np.linspace(.9, 1.1, 2001)]); a1, a2 = e[:-1], e[1:]; H = kh * chi(a1 * sl * (1 - 1e-12)) * (1 - 1e-12); Gq = sum(j * a2 ** (j - 1) for j in range(1, n + 1)) / n; T2 = np.maximum((a1 - 1) ** 2, (a2 - 1) ** 2)
            def up(x): z = np.maximum(H, x); return np.where(z * a1 >= 1 + 1e-12, np.where(z >= 1, a1 ** (n + 1), a2 ** (n + 1)) * (1 - z) + (1 - z ** -float(n)) / n, Gq * T2) + 1e-13
            G0 = up(0.0); t1, t2 = a1 - 1, a2 - 1; T2l = np.where((t1 <= 0) & (t2 >= 0), 0, np.minimum(t1 ** 2, t2 ** 2))
            s = linprog([1, 0, tau], A_ub=np.vstack([-np.c_[np.ones_like(t1), t1, T2l], -np.c_[np.ones_like(t1), t2, T2l]]), b_ub=-np.r_[G0, G0] - 1e-4 * abs(np.r_[G0, G0]) - 1e-7, bounds=[(0, None), (None, None), (0, None)], method="highs"); dl, be, C = s.x; Ml = dl + np.minimum(be * t1, be * t2) + C * T2l - 1e-13
            assert (Ml >= G0).all(); g = [max(0.0, (Ml - up(1 + .02 * j if j else 0.0)).min()) for j in range(61)]; g = np.maximum.accumulate(g)
            xs = np.linspace(xmin, 1.0, 1601); P = []; k = 4; A1, A2 = a1[::k], np.r_[a1[k::k], a2[-1]]; Hm = np.minimum.reduceat(H, np.arange(0, len(H), k)); T1, T2_ = A1 - 1, A2 - 1; Mm = dl + np.minimum(be * T1, be * T2_) + C * np.where((T1 <= 0) & (T2_ >= 0), 0, np.minimum(T1 ** 2, T2_ ** 2)) - 1e-13; an = A2 ** -(n + 1.0)
            for x1, x2 in zip(xs[:-1], xs[1:]):
                ok = Hm <= x2; P.append(((Mm[ok] - g[0] - (1 - x2 ** -n) / n) * np.where(Mm[ok] - g[0] - (1 - x2 ** -n) / n > 0, an[ok], A1[ok] ** -(n + 1.0))).min() - (1 - x1) - 1e-12 if ok.any() else 1.0)
            Cell.TAB[key] = (dl, be, C, g, xs, np.minimum.accumulate(np.maximum(P, 0.0)))
        q.dl, q.be, q.C, q.gam, q.xs, q.P = Cell.TAB[key]
        # g(x) = min_{1<=s<=x/r} [ (s-1) - k(x)(s^2-1) + s P(x/(slo s)) ],  k = r1/(r1+x)
        u, v = q.u, q.v; k = q.r1 / (q.r1 + u); S = 1 + np.linspace(0, 1, 321) ** 1.5 * (q.R / q.r * (1 + 1e-9) - 1); g = np.full(len(u), 9.0); cs = lambda s: (s - 1) - k * (s * s - 1)
        for s1, s2 in zip(S[:-1], S[1:]):
            ar = v / (q.slo * s1); i = np.searchsorted(q.xs, ar, side="left") - 1; Pv = np.where(ar >= 1, 0.0, q.P[np.clip(i, 0, len(q.P) - 1)]); L = np.minimum(cs(s1), cs(s2)) + s1 * Pv; g = np.where(s1 <= v / q.r, np.minimum(g, L), g)
        g = g - 1e-13; q.gs = g * np.where(g >= 0, u ** m, v ** m) * (1 - np.sign(g) * 1e-13)
        jj = np.floor((u / q.shi - 1) / .02 + 1e-9).astype(int); q.gr = q.gam[np.clip(jj, 0, 60)] * (jj >= 1) + q.gam[0] * (jj < 1)                                # gamma(rho/s0) on the pieces

    # ------------------------------------------------------------ rows (M3), (M4)
    def levels(q, cec=2):
        ind = [(q.u >= X) * 1.0 for X in q.XL]; z = np.zeros(q.nb); q.H, q.HS = q.H[:q.nm] + [h for h, _ in q.cut], q.HS[:q.nm] + [s for _, s in q.cut]; nb = len(q.H)
        for it in range(max(cec, 1)):
            mx = [min(1.0, max(q.ub(z, I, tries=2, tol=1e-3)[0], 0)) for I in ind]; mn = [max(0.0, -q.ub(z, -I, tries=2, tol=1e-3)[0]) for I in ind]
            if not np.isfinite(mx).all() or min(mx) < 0: return False
            q.mx, q.mn = mx, mn
            if it < cec:
                q.H, q.HS = q.H[:nb], q.HS[:nb]
                for j, Xj in enumerate(q.XL):
                    if mx[j] < 1e-8: continue
                    for i in range(max(0, j - 5), j):
                        if q.XL[i] <= q.r: continue
                        s, c = chord(mn[j], mx[j], math.acos(q.r / Xj) - math.acos(q.r / q.XL[i]) - 1e-12); f = 1 / max(1.0, s / 4); q.H.append(z); q.HS.append(f * (s * ind[j] - ind[i] + c))
        q.rows, dd = [], []; dg = np.diff(q.gam)
        for i, y in enumerate(q.YL):
            if dg[i] <= 0: continue
            k = len(dd); any_ = False
            for j, X in enumerate(q.XL):
                if X > q.shi * y * (1 + 1e-9) and q.mx[j] > 1e-8: s, c = chord(q.mn[j], q.mx[j], math.acos(q.shi * y / X) - 1e-12); q.rows.append((k, s * ind[j] + c)); any_ = True
            iy = (q.u >= q.shi * y - 1e-15) * 1.0; q.rows.append((k, iy)); dd.append(dg[i])
        q.d = np.array(dd); return True

    # ------------------------------------------------------------ the cell
    def solve(q, p, broad=True):
        z = np.zeros(q.nb); w = q.co({"w": 1}); b = q.ub(-w)[0]; bp = max(0.0, -q.ub(w)[0]); B, Q0 = q.B, q.co({n + 2: 1, 0: -1}); C, dl = q.C, q.dl; dd = q.d if broad else None; gst = q.gam[0] if broad else q.gr; law = None
        def U(c, k):                                                                              # N4 y^2 + (N2-N4)(y - c Q - k)^2
            e = c - 1 - k; W = N2 - N4; return q.co({2 * m: N4 + W, m: -2 * N4 + 2 * W * e, 0: N4 + W * e * e, 2 * n + 4: W * c * c, n + 2: -2 * W * c * e, 2 * n + 1: -2 * W * c})
        def Wc(c, k):                                                                             # L4(w^2+Bl w+B0) - (L4-L2)(w - c Q - k)^2
            e = k - c; D = L4 - L2; return q.co({"ww": L2, "w": L4 * (b + bp) + 2 * D * e, "wQ": 2 * D * c, 2 * n + 4: -D * c * c, n + 2: -2 * D * c * e, 0: L4 * b * bp - D * e * e})
        wv, Qv, yv = B @ w, B @ Q0, B @ q.Y
        for rnd in range(2):
            o = q.ub(C * U(p[2], p[3]), -gst + dl, dd); top = o[0]
            if not np.isfinite(top): return ("empty" if top < 0 else "fail"), top, p
            t = hi(mp.mpf(m) / n * mp.log(q.N1) + mp.log(1 + mp.mpf(max(top, 0)))); Dt = hi(mp.exp(t) - 1); D1 = max(0.0, -q.ub(-Wc(p[0], p[1]), -q.gs)[0])
            if D1 > Dt: return "D1", D1 - Dt, p
            th = (t - math.log1p(D1)) / (Dt - D1); al = min(float(mp.log(1 + mp.mpf(D1)) - th * mp.mpf(D1)), float(mp.log(1 + mp.mpf(Dt)) - th * mp.mpf(Dt))) - 1e-13; w0 = .85 * top; sc = 1 / (1 + w0); N0 = (q.Na + q.N1) / 2; cst = al - m / n * (math.log(N0) - 1) - math.log1p(w0) + w0 * sc - sc * dl - 1e-13
            def Fc(p): f = th * Wc(p[0], p[1]) - sc * C * U(p[2], p[3]) + q.co({n: -m / n / N0, 0: cst}); return f
            Fs = th * q.gs + sc * gst; best = (-9e9, p); W = []; pp = list(p); a1, a2 = th * (L4 - L2), sc * C * (N2 - N4)
            for _ in range(8):
                o = q.ub(-Fc(pp), -Fs, sc * dd if broad else None, tries=1)
                if o[1] is None: return ("empty" if o[0] < 0 else "fail"), o[0], p
                if -o[3] > best[0]: best = (-o[3], list(pp))
                W.append((o[1], o[2])); PM = np.array([x[0] for x in W]); hh = np.array([x[1] for x in W]); M = lambda f: PM @ f; base = M(B @ Fc([0, 0, 0, 0]) + Fs) + hh + a1 * M(wv * wv) + a2 * M(yv * yv); A = [M(x) for x in (wv * wv, wv, wv * Qv, Qv, Qv * Qv, yv * yv, yv, yv * Qv)]
                vals = lambda z: base - a1 * (A[0] + z[0] ** 2 * A[4] + z[1] ** 2 - 2 * z[0] * A[2] - 2 * z[1] * A[1] + 2 * z[0] * z[1] * A[3]) - a2 * (A[5] + z[2] ** 2 * A[4] + z[3] ** 2 - 2 * z[2] * A[7] - 2 * z[3] * A[6] + 2 * z[2] * z[3] * A[3])
                S = np.array([.01, .03, .1, .1]); uu = 1 / max(1e-5, abs(vals(pp)).max()); s = minimize(lambda z: -z[4], np.r_[np.array(pp) / S, vals(pp).min() * uu], constraints=[{"type": "ineq", "fun": lambda z: vals(z[:4] * S) * uu - z[4]}], method="SLSQP", options=dict(maxiter=200, ftol=1e-9)); pp = [float(x) for x in s.x[:4] * S]
                if s.x[4] / uu - best[0] < 2e-5 + 2e-2 * abs(best[0]): break
            p = best[1]
        o = q.ub(-Fc(p), -Fs, sc * dd if broad else None, tries=9, tol=5e-5); return ("F" if -o[0] > 0 else "neg"), -o[0], p


def run_cell(la, lb, Na, Nb, p, rr=.8, tf=.06, bcuts=(0, .15, .3, .4, .5, .6, .8, 1), verbose=False, quick=False):
    """returns (closed?, list of results, parameters)"""
    q = Cell(la, lb, Na, Nb, rr, tf * (la - 1)); f = q.co({n: 1}); o = q.ub(f)
    if o[0] == -np.inf: return True, ["empty"], p
    q.N1 = min(o[0], q.Nb); q.table(); s, v, p2 = q.solve(p, False)
    if s in ("D1", "F", "empty"): return True, [(s, round(float(v), 5))], p2
    if quick: return False, [(s, round(float(v), 5))], p2
    if not q.levels(0): return False, ["levels"], p
    s, v, p3 = q.solve(p2, True); res = [("all", s, round(float(v), 5))]
    if s in ("D1", "F", "empty"): return True, res, p3
    qt = q.co({"xb": 1}); base = -hi(q.xb ** (n + 2)) * q.far; bm = q.ub(qt, base * (1 - 2e-14))[0]; sc = 1 / q.R ** 2; good = True
    for b1, b2 in zip(bcuts[:-1], bcuts[1:]):
        cu = [(sc * qt, sc * (base - b2 * bm))] + ([(-sc * qt, sc * (b1 * bm - base * (1 - 2e-14)))] if b1 > 0 else []); q.cut = cu; ok = q.levels(2)
        if not ok:
            e = q.empty(); res.append((b1, "empty" if e else "levels?")); good &= e; continue
        s, v, p4 = q.solve(p3, True); res.append((b1, s, round(float(v), 5))); good &= s in ("D1", "F", "empty")
        if not good and not verbose: return False, res, p3
    return good, res, p3


if __name__ == "__main__":
    la, wd, K = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); t0 = time.time(); q = Cell(la, la + wd, 1.0, 9.0); f = q.co({n: 1}); N1 = q.ub(f)[0]; Nm = -q.ub(-f)[0]; print("n", n, "lam", la, "+", wd, "N in", Nm, N1, "%.1fs" % (time.time() - t0)); p = [.0115 * 5 / n, -.06 * (la - 1), .8 / n, -.16 * (la - 1)]
    for i in ([int(z) for z in sys.argv[5].split(",")] if len(sys.argv) > 5 else range(K)):
        a, b = Nm + (N1 - Nm) * i / K, Nm + (N1 - Nm) * (i + 1) / K; r = run_cell(la, la + wd, a, b, p, verbose=True); print("  N [%.4f, %.4f]" % (a, b), r[0], r[1], "%.1fs" % (time.time() - t0), flush=True); p = r[2]
