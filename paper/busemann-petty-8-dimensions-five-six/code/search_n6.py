# Curated by Paata Ivanisvili
"""Problem 8 of Busemann and Petty, n = 6, lambda >= 1.003: search for the certificates (Section 5 of the paper "The eighth Busemann-Petty problem in dimensions five and six";
the first argument is n).  Not needed for the proof.
Every bound  E f(rho) <= m0  comes from a certificate  f <= m0 + m1 y + sum eta_j H_j (+ broad effect)  on [r, R].  Multipliers come from linear
programming in floating point; the inequality is then checked on a partition of [r, R] with second-order Taylor bounds (double precision with
explicit error terms EPS).  All multipliers are stored; verify6.cpp and verify_n6.py check everything again, without common code."""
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

# Lemma 3.1(e)
TAU = np.linspace(0, 1, 4001)
Ij = lambda j: sum(math.comb(m, i) * (-1) ** i * TAU ** i / (i + j + 1) for i in range(m + 1))
PHI = np.maximum.accumulate(np.sqrt(Ij(2) / Ij(0)) / (2 * Ij(0)) / float(PHB) * (1 + 1e-11)); CHI = np.sqrt(Ij(0) / Ij(2)) * (1 - 1e-11)
def chi(y): i = np.searchsorted(PHI, y, side="right") - 1; return np.where(i >= 0, CHI[np.maximum(i, 0)], math.sqrt(3) * (1 - 1e-14))

# Lemma 3.2(b)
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
    """Levy: lower bound of sigma(cap of radius beta(mu)+t), sigma(cap of radius beta(mu)) = mu"""
    if mu <= 1e-9: return 0.0
    b = np.interp(mu * (1 - 1e-9), CAP, TH) - 1e-7; return max(0.0, float(np.interp(min(b + t, math.pi), TH, CAP)) - 1e-7)


D2 = (n - 1) * (n + 2) // 2                                                         # dimension of H_2;  |f| <= D2^{1/2} |f|_2 in H_2


class Cell:
    def __init__(q, la, lb, Na, Nb, rr=.8, tau=.02):
        q.par = (la, lb, Na, Nb, rr, tau); q.r = lo(mp.sqrt(mp.mpf(3) * la / (n + 2))); q.R = hi(mp.sqrt(mp.mpf(n + 1) * lb / 2)); q.Na, q.Nb = Na, min(Nb, hi(mp.sqrt(lb)))
        q.slo, q.shi = lo(mp.mpf(Na) ** (mp.mpf(1) / n)), hi(mp.mpf(q.Nb) ** (mp.mpf(1) / n)); q.r1 = max(rr * q.slo, q.r); q.la, q.lb = la, lb
        q.XL = [X for X in np.r_[np.arange(1.04, 1.6, .05), np.arange(1.6, q.R - .02, .1)]]; q.YL = [1 + .02 * j for j in range(1, 61)]; q.rec = {}
        nd = np.r_[np.linspace(q.r, q.R, 2601), np.linspace(1.45, q.R, 5001), np.linspace(.93, 1.09, 1201), q.XL, [q.shi * y for y in q.YL], 1.0]; jp = np.r_[q.XL, [q.shi * y for y in q.YL], q.r, q.R]; nd = np.concatenate([nd] + [jp + sg * 1e-6 * 5.0 ** k for k in range(5) for sg in (1, -1)]); nd = np.unique(nd[(nd >= q.r) & (nd <= q.R)]); q.u, q.v = nd[:-1], nd[1:]; q.c = (q.u + q.v) / 2; q.h = (q.v - q.u) / 2 * (1 + 1e-9) + 1e-16
        c, u, v = q.c, q.u, q.v; PW = sorted({0, m, n, n + 1, n + 2, 2 * m, 2 * n + 1, 2 * n + 4} | {n + p for p in PC}); q.ix = {k: i for i, k in enumerate(PW)}; B, B1, B2 = [], [], []; R = q.R; q.sc = {}
        for k in PW: s = R ** -float(max(k - n, 0)) if k > 2 * n + 4 else 1.0; q.sc[k] = s; B.append(s * c ** k); B1.append(s * k * c ** (k - 1.0) if k else 0 * c); B2.append(s * k * (k - 1) * v ** (k - 2.0) if k > 1 else 0 * c)
        w, wu, wv = q.om(c), q.om(u), q.om(v); w1 = lambda x: np.sqrt(q.r1 * x ** (n - 3) / (q.r1 + x)); aw = np.maximum(abs(wu), abs(wv)); W1, w2 = w1(v), w1(v) * (n - 3) / (2 * u); k = n + 2
        q.iw = len(PW); B += [w, w * w]; B1 += [w1(c), 2 * w * w1(c)]; B2 += [w2, 2 * W1 ** 2 + 2 * aw * w2]
        q.B, q.B1, q.B2 = np.array(B).T, np.array(B1).T, np.array(B2).T; q.nb = q.B.shape[1]; q.H = []
        q.gi = np.unique(np.r_[np.arange(0, len(c), 7)[c[::7] < 1.45], np.arange(0, len(c), 40), np.searchsorted(c, np.r_[.955, 1.0, 1.05])]); jn = np.searchsorted(q.u, np.r_[q.XL, [q.shi * y for y in q.YL if q.shi * y < q.R]]); q.gi = np.unique(np.r_[q.gi, jn, jn - 1, 0, 1, len(c) - 1, len(c) - 2]); q.gi = q.gi[(q.gi >= 0) & (q.gi < len(c))]
        A = q.add; A({n + 2: 1, n: -hi(lb)}, R ** -2.); A({n + 2: -1, n: lo(la)}, R ** -2.); A({n: 1, 0: -q.Nb}); A({n: -1, 0: Na})
        for p in PC:
            if p > 2: A({n + p: 1, n: -hi(CP[p] * mp.mpf(lb) ** (mp.mpf(p) / 2))}, R ** -float(p))
            else: A({n + p: -1, n: lo(CP[p] * mp.mpf(la) ** (mp.mpf(p) / 2))}, R ** -float(p))
        smax = hi(mp.sqrt(lb) / Na)
        for p in PJ:
            K = joint(p, smax)
            if p > 2: A({n + p: 1, n: -hi(K * mp.mpf(lb) ** (mp.mpf(p) / 2))}, R ** -float(p))
            else: A({n + p: -1, n: lo(K * mp.mpf(la) ** (mp.mpf(p) / 2))}, R ** -float(p))
        q.rows = []; q.d = []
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
        for k, c in d.items(): a[q.ix[k] if not isinstance(k, str) else {"w": q.iw, "ww": q.iw + 1}[k]] += s * c / (q.sc[k] if not isinstance(k, str) else 1.0)
        return a
    def add(q, d, s=1.0): q.H.append(q.co(d, s))

    # ------------------------------------------------------------ certified upper bound of E(f + fs + ex) - sum d_i H_i
    def ub(q, f, fs=0.0, d=None, tries=3, tol=2e-4, ex=None, tag=None):
        """f: coefficients in the basis, fs: step part (upper values on the pieces), ex: smooth part (see ext).
        Returns (proved upper bound, law of the linear program, sum d_i H_i there, value of the linear program)"""
        fs = np.zeros(len(q.c)) + fs; H = np.array(q.H); Hv = q.B @ H.T; fv = q.B @ f + fs + (ex[0] if ex else 0.0); yv = q.B @ q.Y; R = q.rows if d is not None else []; best = None; gi = q.gi
        nH = len(d) if d is not None else 0; Rv = np.array([r[2] for r in R]).T if R else None; ri = [r[0] for r in R]; sc = max(1e-7, abs(fv).max())
        for t in range(tries):
            g = gi; A = Hv[g].T; k = len(g)
            if R: A = np.vstack([np.hstack([A, np.zeros((len(A), nH))]), np.hstack([Rv[g].T, np.zeros((len(R), nH))])]); A[np.arange(len(H), len(A)), k + np.array(ri)] = -1
            cost = np.r_[-fv[g] / sc, (d / sc if nH else [])]; E = np.vstack([np.r_[np.ones(k), np.zeros(nH)], np.r_[yv[g], np.zeros(nH)]])
            for me in ("highs", "highs-ipm"):
                s = linprog(cost, A_ub=A, b_ub=np.zeros(len(A)), A_eq=E, b_eq=[1, 0], bounds=(0, None), method=me)
                if s.status in (0, 2): break
            if s.status == 2: return (-np.inf, None, None, 0) if q.empty() else (np.inf, None, None, 0)
            if s.status: return (np.inf, None, None, 0) if best is None else best
            m1 = -s.eqlin.marginals[1] * sc; eta = np.maximum(-s.ineqlin.marginals, 0) * sc; e1, wr = eta[:len(H)], eta[len(H):]; a = m1 * q.Y + e1 @ H - f; st = -fs
            if R:
                tot = np.zeros(nH); np.add.at(tot, ri, wr); wr = wr * (np.where(tot > d, d / np.maximum(tot, 1e-300), 1.0) * (1 - 1e-12))[ri]; st = st + Rv @ wr
            low = q.B @ a + st - (ex[0] if ex else 0.0) - q.h * abs(q.B1 @ a - (ex[1] if ex else 0.0)) - q.h ** 2 / 2 * (q.B2 @ abs(a) + (ex[2] if ex else 0.0)) - EPS * (abs(q.B) @ abs(a) + abs(st) + (ex[3] if ex else 0.0)) - 1e-13 * abs(a).sum(); val = -low.min(); law = np.zeros(len(q.c)); law[g] = s.x[:k]
            if best is None or val < best[0]:
                best = (val, law, float(s.x[k:] @ d) if nH else 0.0, -s.fun * sc)
                if tag: q.rec[tag] = [float(m1), [float(x) for x in e1]] + ([[[R[i][0], R[i][1], float(x)] for i, x in enumerate(wr) if x > 0]] if R else [])
            if val - (-s.fun * sc) < tol * max(1, abs(val)) * .5: break
            bad = np.argsort(low)[:360]; loc = np.where((low[1:-1] <= low[:-2]) & (low[1:-1] <= low[2:]))[0] + 1; loc = loc[low[loc] < -(-s.fun * sc) + tol]; gi = np.unique(np.r_[gi, bad[::5], loc])
        return best

    def empty(q):
        """certificate that no law exists"""
        Hv = q.B @ np.array(q.H).T; H = np.array(q.H); g = q.gi; sc = np.maximum(abs(Hv).max(0), 1e-9); k = len(g)
        s = linprog(np.r_[np.zeros(k), 1], A_ub=np.hstack([(Hv[g] / sc).T, -np.ones((len(sc), 1))]), b_ub=np.zeros(len(sc)), A_eq=np.vstack([np.r_[np.ones(k), 0], np.r_[(q.B @ q.Y)[g], 0]]), b_eq=[1, 0], bounds=[(0, None)] * k + [(None, None)], method="highs")
        if s.status or s.fun <= 0: return False
        for sg in (1, -1):
            e = np.maximum(-s.ineqlin.marginals, 0) / sc; m1 = sg * s.eqlin.marginals[1]; a = m1 * q.Y + e @ H; low = q.B @ a - q.h * abs(q.B1 @ a) - q.h ** 2 / 2 * (q.B2 @ abs(a)) - EPS * (abs(q.B) @ abs(a)) - 1e-13 * abs(a).sum()
            if low.min() > 0: q.rec["empty"] = [float(m1), [float(x) for x in e]]; return True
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

    # ------------------------------------------------------------ broad effect (Lemma 4.3)
    def levels(q):
        """mx[j] >= sigma{rho > XL[j]};  rows  H_i >= slope_ij 1{rho > XL[j]},  H_i >= 1{rho >= shi YL[i]}"""
        z = np.zeros(q.nb); ind = [(q.u >= X) * 1.0 for X in q.XL]; q.mx = []
        for j, I in enumerate(ind):
            v = q.ub(z, I, tries=2, tol=1e-3, tag="mx%d" % j)[0]
            if not np.isfinite(v): return False
            q.mx.append(min(1.0, max(v, 0)))
        q.rows, dd = [], []; dg = np.diff(q.gam)
        for i, y in enumerate(q.YL):
            if dg[i] <= 0: dd.append(0.0); continue
            for j, X in enumerate(q.XL):
                if X > q.shi * y * (1 + 1e-9) and q.mx[j] > 1e-8: q.rows.append((i, j, enl(q.mx[j], math.acos(q.shi * y / X) - 1e-12) / q.mx[j] * (1 - 1e-12) * ind[j]))
            q.rows.append((i, -1, (q.u >= q.shi * y - 1e-15) * 1.0)); dd.append(dg[i])
        q.d = np.array(dd); return True

    # ------------------------------------------------------------ parts of degree 2 (Lemma 4.2)
    def ext(q, co, S, c=1.0):
        """c L_S(g(x)), g = co . basis, L_S(g) = sup{2 g f - f^2 : |f| <= F}, F = D2^{1/2} S; S = None: c g^2.
        value and derivative at the midpoints, bound of the second derivative on the pieces, size for rounding"""
        g, g1, g2 = q.B @ co, q.B1 @ co, q.B2 @ abs(co); G1 = abs(g1) + q.h * g2; Gm = abs(g) + q.h * G1; A = abs(q.B) @ abs(co); F = math.sqrt(D2) * S * (1 + 1e-12) if S else 1e300; f = np.clip(g, -F, F); cap = abs(g) - q.h * G1 > F * (1 + 1e-12)
        return c * (2 * g * f - f * f), c * 2 * f * g1, c * (np.where(cap, 0.0, 2 * G1 ** 2) + 2 * np.minimum(F, Gm) * g2), c * 2 * A * np.minimum(F, A)

    def size2(q, co, tag=None, it=2):
        """proved upper bound S for the norm of the part of degree 2 of g"""
        z = np.zeros(q.nb); S = None; seq = []
        for i in range(it + 1):
            v = q.ub(z, ex=q.ext(co, S), tol=2e-3, tag=tag and tag + str(i))[0]
            if not np.isfinite(v): break
            v = math.sqrt(max(v, 1e-12)) * (1 + 1e-9); S = v if S is None else min(S, v)
        return S

    # ------------------------------------------------------------ the cell
    def parts(q):
        q.wc = q.co({"w": 1}); q.Q0 = q.co({n + 2: 1, 0: -1}); q.one = q.co({0: 1}); q.Y2 = q.co({2 * m: N4, m: -2 * N4, 0: N4}); q.b = q.ub(-q.wc, tag="b")[0]; q.bp = max(0.0, -q.ub(q.wc, tag="bp")[0]); q.W0 = q.co({"ww": L4, "w": L4 * (q.b + q.bp), 0: L4 * q.b * q.bp})
    G = lambda q, p: q.wc - p[0] * q.Q0 - p[1] * q.one
    K = lambda q, p: q.Y - p[2] * q.Q0 - p[3] * q.one
    def bounds(q, p, Sw, Sy, dd, gst, tags=(None, None)):
        """T >= E M(a) - E gamma, D_T >= D, D_1 <= D"""
        T = q.ub(q.C * q.Y2, -gst + q.dl, dd, ex=q.ext(q.K(p), Sy, q.C * (N2 - N4)), tag=tags[0])[0]
        if not np.isfinite(T): return T, None, None, None
        t = hi(mp.mpf(m) / n * mp.log(q.N1) + mp.log(1 + mp.mpf(max(T, 0)))); return T, t, hi(mp.exp(t) - 1), max(0.0, -q.ub(-q.W0, -q.gs, ex=q.ext(q.G(p), Sw, L4 - L2), tag=tags[1])[0])
    def final(q, T, t, Dt, D1):
        th = (t - math.log1p(D1)) / (Dt - D1); al = min(float(mp.log(1 + mp.mpf(D1)) - th * mp.mpf(D1)), float(mp.log(1 + mp.mpf(Dt)) - th * mp.mpf(Dt))) - 1e-13; w0 = .85 * T; sc = 1 / (1 + w0); N0 = (q.Na + q.N1) / 2; cst = al - m / n * (math.log(N0) - 1) - math.log1p(w0) + w0 * sc - sc * q.dl - 1e-13
        q.fin = dict(th=th, w0=w0, N0=N0); return th * q.W0 - sc * q.C * q.Y2 + q.co({n: -m / n / N0, 0: cst}), th, sc
    def solve(q, p, broad, rounds=2, iters=8):
        """floating point choice of p = (c, k, c', k') by cutting planes, then the certified chain (tags are stored)"""
        dd = q.d if broad else None; gst = q.gam[0] if broad else q.gr; B = q.B; add = lambda x, y: tuple(i + j for i, j in zip(x, y)); wv, Qv, yv = B @ q.wc, B @ q.Q0, B @ q.Y; Sw, Sy = q.size2(q.G(p)), q.size2(q.K(p)); r2 = math.sqrt(D2); L = lambda g, F: (lambda f: (2 * g * f - f * f, f))(np.clip(g, -F, F))
        for rnd in range(rounds):
            T, t, Dt, D1 = q.bounds(p, Sw, Sy, dd, gst)
            if t is None: return ("empty" if T < 0 else "fail"), T, p
            if D1 > Dt: break
            F0, th, sc = q.final(T, t, Dt, D1); Fs = th * q.gs + sc * gst; a1, a2 = th * (L4 - L2), sc * q.C * (N2 - N4); best = (-9e9, p); W = []; pp = list(p); s1, s2 = Sw * 1.03, Sy * 1.03
            for _ in range(iters):
                o = q.ub(-F0, -Fs, sc * dd if broad else None, tries=1, ex=add(q.ext(q.G(pp), s1, a1), q.ext(q.K(pp), s2, a2)))
                if o[1] is None: return ("empty" if o[0] < 0 else "fail"), o[0], p
                if -o[3] > best[0]: best = (-o[3], list(pp))
                i = np.nonzero(o[1] > 1e-12)[0]; W.append((o[1][i], wv[i], Qv[i], yv[i], float(o[1] @ (B @ F0 + Fs) + o[2])))
                def vals(z, jac=False):
                    r, J = [], []
                    for pw, wi, qi, yi, c0 in W:
                        l1, f1 = L(wi - z[0] * qi - z[1], r2 * s1); l2, f2 = L(yi - z[2] * qi - z[3], r2 * s2); r.append(c0 - a1 * (pw @ l1) - a2 * (pw @ l2)); J.append([2 * a1 * (pw @ (f1 * qi)), 2 * a1 * (pw @ f1), 2 * a2 * (pw @ (f2 * qi)), 2 * a2 * (pw @ f2)])
                    return (np.array(r), np.array(J)) if jac else np.array(r)
                S = np.array([.01, .03, .1, .1]); uu = 1 / max(1e-5, abs(vals(pp)).max())
                s = minimize(lambda z: -z[4], np.r_[np.array(pp) / S, vals(pp).min() * uu], jac=lambda z: np.array([0, 0, 0, 0, -1.0]), constraints=[{"type": "ineq", "fun": lambda z: vals(z[:4] * S) * uu - z[4], "jac": lambda z: np.hstack([vals(z[:4] * S, True)[1] * S * uu, -np.ones((len(W), 1))])}], method="SLSQP", options=dict(maxiter=100, ftol=1e-8)); pp = [float(x) for x in s.x[:4] * S]
                if s.x[4] / uu - best[0] < 2e-5 + 2e-2 * abs(best[0]): break
            p = best[1]; Sw, Sy = q.size2(q.G(p)), q.size2(q.K(p))
        # certified chain
        Sw, Sy = q.size2(q.G(p), "Sw"), q.size2(q.K(p), "Sy"); T, t, Dt, D1 = q.bounds(p, Sw, Sy, dd, gst, ("T", "D")); q.rec.update(p=[float(x) for x in p], broad=int(broad)); q.rec.pop("F", None)
        if t is None: return "fail", T, p
        if D1 > Dt * 1.002 + 1e-6: return "D1", D1 - Dt, p                                       # margins: for the second verification
        if D1 > Dt * (1 - 1e-6): return "neg", Dt - D1, p
        F0, th, sc = q.final(T, t, Dt, D1); o = q.ub(-F0, -(th * q.gs + sc * gst), sc * dd if broad else None, tries=6, tol=5e-5, ex=add(q.ext(q.G(p), Sw, th * (L4 - L2)), q.ext(q.K(p), Sy, sc * q.C * (N2 - N4))), tag="F"); q.rec["fin"] = q.fin; return ("F" if -o[0] > min(4e-4, .02 * (q.la - 1)) else "neg"), -o[0], p


def run_cell(la, lb, Na, Nb, p, modes):
    """tries the modes (r1/s0, tau, broad?) one after the other; returns (status, value, p, record)"""
    last = None
    for rr, tf, br in modes:
        if last is None or last[0] != (rr, tf):
            q = Cell(la, lb, Na, Nb, rr, tf * (la - 1)); o = q.ub(q.co({n: 1}), tag="N1"); q.rec["cell"] = [la, lb, Na, Nb, rr, tf]
            if o[0] == -np.inf: q.rec = {"cell": q.rec["cell"], "empty": q.rec["empty"]}; return "empty", 0.0, p, q.rec
            q.N1 = min(o[0], q.Nb); q.table(); q.parts(); q.rec["maj"] = [q.dl, q.be, q.C]; last = ((rr, tf), q); lev = False
        q = last[1]
        if br and not lev:
            if not q.levels(): continue
            lev = True
        s, v, p2 = q.solve(p, bool(br))
        if s in ("D1", "F"): return s, float(v), p2, q.rec
        if s == "empty": return "empty", 0.0, p, {"cell": q.rec["cell"], "empty": q.rec["empty"]}
        p = p2
    return s, float(v), p, None


def main(lam, end, wd, out, limit=1e9):
    t0 = time.time(); recs = []; p0 = [.0115 * 5 / n, -.06 * (lam - 1), .8 / n, -.16 * (lam - 1)]; ncell = 0; modes = {}; small = 9.0; P = {}
    while lam < end - 1e-12:
        if time.time() - t0 > limit: print("time limit at lambda = %r" % lam); break
        lb = float(min(lam + wd, end)); q = Cell(lam, lb, 1.0, 9.0); f = q.co({n: 1}); o = q.ub(f, tag="N1")
        if o[0] == -np.inf: recs.append({"cell": [lam, lb, 1.0, 9.0, 0, 0], "empty": q.rec["empty"]}); print("lambda in [%.5f, %.5f]: no law" % (lam, lb), flush=True); lam = lb; wd = min(wd * 1.4, .2); continue
        if not np.isfinite(o[0]): wd /= 2; continue
        N1 = min(o[0], hi(mp.sqrt(lb))); o = q.ub(-f, tag="N0"); Nm = max(1.0, -o[0]); rng = {"cell": [lam, lb, 1.0, 9.0, 0, 0], "range": [Nm, N1], "N1": q.rec["N1"], "N0": q.rec["N0"]}; e = [float(x) for x in np.linspace(Nm, N1, KN + 1)]; e[0], e[-1] = max(1.0, Nm * (1 - 2e-6)), N1 * (1 + 2e-6); loc, kinds, ok, mn = [], {}, True, 9.0; todo = [(e[i], e[i + 1], i, 0) for i in range(KN)][::-1]
        while todo:
            a, b, i, dep = todo.pop(); base = [(.8, TF(lam), 0), (.8, TF(lam), 1), (.9, .06, 0), (.9, .06, 1)] if modes.get(i, 0) == 0 else [(.8, TF(lam), 1), (.9, .06, 1)]; s, v, p, rec = run_cell(lam, lb, a, b, P.get(i, p0), base)
            if rec is None:
                if dep >= 1: ok = False; break
                c = (a + b) / 2; todo += [(c, b, i, dep + 1), (a, c, i, dep + 1)]; continue
            loc.append(rec); P[i] = p; k = s + ("b" if rec.get("broad") else ""); kinds[k] = kinds.get(k, 0) + 1; modes[i] = 1 if rec.get("broad") else 0
            if s == "F": mn = min(mn, v)
        if not ok:
            print("   (not closed: lambda in [%.5f, %.5f], N in [%.5f, %.5f]: %s %.5f)" % (lam, lb, a, b, s, v), flush=True); wd /= 2
            if wd < 1e-5: print("STOP"); break
            continue
        recs.append(rng); recs += loc; ncell += len(loc); small = min(small, mn); print("lambda in [%.5f, %.5f], N in [%.5f, %.5f]: %d cells %s%s  [%.0f s]" % (lam, lb, Nm, N1, len(loc), kinds, ", E F >= %.5f" % mn if mn < 9 else "", time.time() - t0), flush=True); lam = lb; wd = min(wd * 1.3, .05)
        json.dump(recs, open(out, "w"))
    else: print("COMPLETE for n = %d: lambda up to %.5f, %d cells, smallest E F %.6f, %.0f s" % (n, end, ncell, small, time.time() - t0))
    json.dump(recs, open(out, "w"))


KN = 6
TF = lambda lam: .03 if lam < 1.08 else .05
if __name__ == "__main__": main(float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
