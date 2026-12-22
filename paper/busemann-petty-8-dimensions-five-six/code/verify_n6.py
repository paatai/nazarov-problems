# Curated by Paata Ivanisvili
"""Second verification of the certificates for n = 6, lambda >= 1.003 (Section 7 of the paper "The eighth Busemann-Petty problem in dimensions five and six").
No code is shared with verify6.cpp and with the search programs.  The tables for the inequality (5.7) are in double precision with safety margins.  From the file of records only
the cells, the parameters (c, k, c', k'), the majorant (delta, beta, C), N0, w0 and the multipliers are used; every bound (N1, b, S, mu_j, T, D_1, ...)
is computed again: numpy interval arithmetic with outward rounding, mean value forms, bisection until the bound is accurate.  Constants: mpmath.
usage: verify_n6.py records.json [every]"""
import json
import math
import sys
import time
import numpy as np
import mpmath as mp

n, m = 6, 5
mp.mp.dps = 30
UP, DN = (lambda x: np.nextafter(x, np.inf)), (lambda x: np.nextafter(x, -np.inf))
hi = lambda x: float(x) + abs(float(x)) * 4e-16 + 1e-300
lo = lambda x: float(x) - abs(float(x)) * 4e-16 - 1e-300


class I:
    """arrays of intervals"""
    __slots__ = ("a", "b")
    def __init__(s, a, b=None): s.a = np.asarray(a, float); s.b = s.a if b is None else np.asarray(b, float)
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(DN(s.a + o.a), UP(s.b + o.b))
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): return s + (-(o if isinstance(o, I) else I(o)))
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o); p = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return I(DN(np.minimum.reduce(p)), UP(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def inv(s): assert (s.a > 0).all(); return I(DN(1 / s.b), UP(1 / s.a))
    def pw(s, k): return I(s.a ** k * (1 - 1e-14), s.b ** k * (1 + 1e-14)) if k else I(np.ones_like(s.a))          # s > 0
    def sqrt(s): return I(DN(np.sqrt(s.a)), UP(np.sqrt(s.b)))
    def log(s): return I(np.log(s.a) - 1e-15 * (1 + abs(np.log(s.a))), np.log(s.b) + 1e-15 * (1 + abs(np.log(s.b))))
    def sq(s): lo_ = np.where((s.a <= 0) & (s.b >= 0), 0.0, np.minimum(s.a * s.a, s.b * s.b)); return I(DN(lo_), UP(np.maximum(s.a * s.a, s.b * s.b)))


iv = lambda x: I(lo(x), hi(x))
kap = lambda k: mp.pi ** (mp.mpf(k) / 2) / mp.gamma(mp.mpf(k) / 2 + 1)
ee = lambda p: mp.gamma(mp.mpf(p + 1) / 2) * mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + p) / 2))
PHB = kap(n - 1) / (kap(n) * mp.sqrt(n + 2)); MN = n / mp.sqrt(2 * (n + 1) * (n + 2)) / PHB; YN = 1 / (mp.sqrt(12) * PHB)
PC, PJ = (1, 3, 4, 6, 8, 12, 20, 40), (1, 3, 4, 6, 8, 12)
CP = {p: mp.mpf(n + p) / n / ee(p) * mp.factorial(p) * mp.factorial(n) / mp.factorial(n + p) * (mp.mpf(n + 1) / 2) ** (mp.mpf(p) / 2) for p in PC}
NU2, NU4, D2 = mp.mpf(1) / m ** 2, mp.mpf(9) / (m ** 2 * (n + 1) ** 2), 20
L2, L4 = 12, 32
STAT, ONLY = [0, 0], set()

# ------------------------------------------------------------ Lemma 3.1(e) (chi) and Lemma 3.2(b) (moments), own grids
TAU = np.linspace(0, 1, 7001)
def Ij(j): return sum(math.comb(m, i) * (-1) ** i * TAU ** i / (i + j + 1) for i in range(m + 1))
PHI = np.maximum.accumulate(np.sqrt(Ij(2) / Ij(0)) / (2 * Ij(0)) / float(PHB) * (1 + 1e-11)); CHI = np.sqrt(Ij(0) / Ij(2)) * (1 - 1e-11)
def chi(y): i = np.searchsorted(PHI, y, side="right") - 1; return np.where(i >= 0, CHI[np.maximum(i, 0)], math.sqrt(3) * (1 - 1e-15))


BB = np.linspace(0, 1, 6001); b1, b2 = BB[:-1], BB[1:]; c1, c2 = 1 - b2, 1 - b1
def Ib(p):
    f = [math.comb(p, j) * math.factorial(j) * math.factorial(m) / math.factorial(j + n) for j in range(p + 1)]
    return I((b1 ** (p + 1) / (p + 1) + c1 * sum(f[j] * b1 ** (p - j) * c1 ** j for j in range(p + 1))) * (1 - 1e-13), (b2 ** (p + 1) / (p + 1) + c2 * sum(f[j] * b2 ** (p - j) * c2 ** j for j in range(p + 1))) * (1 + 1e-13))
I0, I2 = Ib(0), Ib(2); PH = (I2 * I0.inv()).sqrt() * (I0 * 2.0).inv() * iv(1 / PHB) * I(1 - 1e-13, 1 + 1e-13); CJ = {}
for p in PJ:
    q = (I2 * I0.inv()).sqrt(); den = I(np.ones_like(b1))
    for _ in range(p): den = den * q
    CJ[p] = Ib(p) * I0.inv() * den.inv() * iv(1 / (ee(p) * n / (n + p) * mp.sqrt(n + 2) ** p)) * I(1 - 1e-13, 1 + 1e-13)
KJ = {}
def joint(p, s):
    k = (p, math.ceil(s * 200) / 200)
    if k not in KJ: ls = np.linspace(0, {1: 3, 3: 3, 4: 5, 6: 14, 8: 35, 12: 160}[p], 801); KJ[k] = min((CJ[p].b - l * PH.a).max() + l * k[1] for l in ls) * (1 + 1e-13) if p > 2 else max((CJ[p].a + l * PH.a).min() - l * k[1] for l in ls) * (1 - 1e-13)
    return KJ[k]


# ------------------------------------------------------------ caps of S^5:  sigma(cap of radius b) = (12 b - 8 sin 2b + sin 4b)/(12 pi)
CAPF = lambda b: (12 * b - 8 * np.sin(2 * b) + np.sin(4 * b)) / (12 * math.pi)
def levy(mu, t):
    a, b = 0.0, math.pi
    for _ in range(60):
        c = (a + b) / 2
        if CAPF(c) < mu * (1 - 1e-9) - 1e-15: a = c
        else: b = c
    return max(0.0, CAPF(min(a + t, math.pi)) - 1e-12)


# ------------------------------------------------------------ lower bound of a function on [u, v]
def lowest(F, pts, tol, goal=None):
    """F(X, C) = (interval value at the midpoints C, interval of the derivative on X); steps of F only at pts.
    Returns a proved lower bound of the infimum that is accurate up to tol (or stops as soon as the bound is > goal)"""
    e = np.unique(np.asarray(pts, float)); e = np.unique(np.concatenate([np.linspace(u, v, max(2, int((v - u) / .002) + 2)) for u, v in zip(e[:-1], e[1:])])); a, b = e[:-1], e[1:]; done = np.inf
    for _ in range(60):
        c = .5 * (a + b); val, dv = F(I(a, b), I(c)); h = UP(np.maximum(b - c, c - a)); sl = UP(h * np.maximum(abs(dv.a), abs(dv.b))); low = DN(val.a - sl); STAT[0] += len(a); top = min(val.b.min(), done + tol)
        bad = (low < top - tol) & (sl > val.b - val.a) if goal is None else low <= goal                       # no bisection where rounding dominates
        if (~bad).any(): done = min(done, low[~bad].min())
        if not bad.any(): return float(done)
        if len(a) > 3e6 or (goal is not None and val.b.min() <= goal): return -np.inf
        a, b, c = a[bad], b[bad], c[bad]; a, b = np.r_[a, c], np.r_[c, b]
    return float(min(done, low.min()))


class Cell:
    def __init__(q, la, lb, Na, Nb, rr):
        Nb = min(Nb, hi(mp.sqrt(lb))); q.la, q.lb, q.Na, q.Nb = la, lb, Na, Nb; q.r = lo(mp.sqrt(mp.mpf(3) * la / (n + 2))); q.R = hi(mp.sqrt(mp.mpf(n + 1) * lb / 2)); q.slo, q.shi = lo(mp.root(Na, n)), hi(mp.root(Nb, n)); q.r1 = max(rr * q.slo, q.r); R = mp.mpf(q.R); q.H = []; A = q.H.append
        A({n + 2: 1 / R ** 2, n: -mp.mpf(lb) / R ** 2}); A({n + 2: -1 / R ** 2, n: mp.mpf(la) / R ** 2}); A({n: mp.mpf(1), 0: -mp.mpf(Nb)}); A({n: mp.mpf(-1), 0: mp.mpf(Na)}); smax = hi(mp.sqrt(lb) / Na); q.smax = smax
        for K in [CP[p] for p in PC], [mp.mpf(joint(p, smax)) for p in PJ]:
            for p, k in zip(PC if len(K) == 8 else PJ, K): A({n + p: 1 / R ** p, n: -k * mp.mpf(lb) ** (mp.mpf(p) / 2) / R ** p} if p > 2 else {n + p: -1 / R ** p, n: k * mp.mpf(la) ** (mp.mpf(p) / 2) / R ** p})
        r = q.r1; q.w1 = I(0.0); q.w1 = q.om(I(np.ones(1)))

    def om(q, x):
        """(r/(r+x))^{1/2} x^{3/2} integrated:  sqrt(r) [ sqrt(x(x+r)) (x/2 - 3r/4) + (3 r^2/4) log((sqrt x + sqrt(x+r))/sqrt r) ]"""
        r = q.r1; a, b = x.sqrt(), (x + r).sqrt(); return I(r).sqrt() * (a * b * (x * .5 - I(r) * .75) + I(r).sq() * .75 * ((a + b) * I(r).sqrt().inv()).log()) - q.w1
    def dom(q, x): return (x.pw(3) * q.r1 * (x + q.r1).inv()).sqrt()

    def comb(q, ct):
        """m1 y + sum eta_j H_j  as a polynomial"""
        P = {m: mp.mpf(ct[0]), 0: -mp.mpf(ct[0])}; assert len(ct[1]) == len(q.H) and min(ct[1]) >= 0
        for e, h in zip(ct[1], q.H):
            if e > 0:
                for k, v in h.items(): P[k] = P.get(k, 0) + mp.mpf(e) * v
        return P

    def upper(q, ct, poly=None, lin=None, sq=0.0, caps=(), step=None, pts=(), tol=1e-7, goal=None):
        """proved upper bound of E f, f = poly + lin*om + sq*om^2 + sum c L_S(g_j) + step, from the certificate  m0 + m1 y + sum eta H - f >= 0"""
        P = {k: iv(v) for k, v in addp(q.comb(ct), poly or {}, -1).items()}; use = lin is not None or sq

        def F(X, C):
            v, d = I(np.zeros_like(X.a)), I(np.zeros_like(X.a))
            for k, z in P.items():
                v = v + C.pw(k) * z
                if k: d = d + X.pw(k - 1) * (z * float(k))
            if use or any(g[0] for _, _, g in caps):
                wC, wX, dw = q.om(C), q.om(X), q.dom(X)
                if use: v = v - (wC * (lin or 0.0) + wC.sq() * sq); d = d - dw * (I(lin or 0.0) + wX * (2 * sq))
            for co, Fc, (isw, c, k) in caps:                                          # co * L(g), g = (om or y) - c Q - k,  L(g) = g^2 or 2 Fc|g| - Fc^2
                cc, kk = iv(c), iv(k); g = lambda Z, w: (w if isw else Z.pw(m) - 1.0) - (Z.pw(n + 2) - 1.0) * cc - kk; gC, gX = g(C, wC if isw else None), g(X, wX if isw else None); dg = (dw if isw else X.pw(m - 1) * float(m)) - X.pw(n + 1) * (cc * float(n + 2))
                ab = I(np.where((gC.a <= 0) & (gC.b >= 0), 0, np.minimum(abs(gC.a), abs(gC.b))), np.maximum(abs(gC.a), abs(gC.b))); Lu = UP(np.where(ab.b <= Fc, ab.b * ab.b, UP(2 * Fc * ab.b) - DN(Fc * Fc))) * (1 + 1e-15); f = I(np.clip(gX.a, -Fc, Fc), np.clip(gX.b, -Fc, Fc))
                v = v - I(Lu) * co; d = d - f * dg * (2 * co)
            if step: v = v - I(step(X))
            return v, d
        z = lowest(F, np.r_[q.r, [p for p in pts if q.r < p < q.R], q.R], tol, None if goal is None else -goal); return -z

    # -------------------------------------------------------- tables for (H)
    def tables(q, maj, N1):
        dl, be, C = maj; q.dl, q.C = dl, C; assert dl >= 0 and C >= 0; sl = max(1.0, lo(mp.sqrt(q.la) / q.Nb)); kh = lo(mp.sqrt(mp.mpf(q.la) / (n + 2)) / q.shi); ahi, alo = hi(MN * min(1, N1 / mp.sqrt(q.la))), lo(YN / q.smax); e = np.unique(np.r_[np.linspace(alo, ahi, 5003), np.linspace(.9, 1.1, 5001)]); e = e[(e >= alo) & (e <= ahi)]; a1, a2 = e[:-1], e[1:]
        H = kh * chi(a1 * sl * (1 - 1e-12)) * (1 - 1e-12); t1, t2 = a1 - 1, a2 - 1; T2 = np.where((t1 <= 0) & (t2 >= 0), 0, np.minimum(t1 * t1, t2 * t2)); Ml = dl + np.minimum(be * t1, be * t2) + C * T2 - 1e-13; Gq = sum(j * a2 ** (j - 1) for j in range(1, n + 1)) / n * np.maximum(t1 * t1, t2 * t2) * (1 + 1e-13)

        def sup(x):                                                                   # sup over x' >= max(H, x) of a^{n+1}(1-x') + (1-x'^{-n})/n
            z = np.maximum(H, x); return np.where(z * a1 >= 1 + 1e-12, np.minimum(np.where(z >= 1, a1, a2) ** (n + 1) * (1 - z) + (1 - z ** -6.) / n, Gq), Gq) + 1e-12
        if not (Ml >= sup(0.0)).all(): return False
        q.gam = np.maximum.accumulate([max(0.0, (Ml - sup(1 + .02 * j if j else 0.0)).min()) for j in range(61)]); xs = np.linspace(q.r / q.shi * (1 - 1e-12), 1, 3001); P = []
        for x1, x2 in zip(xs[:-1], xs[1:]): ok = H <= x2; z = Ml[ok] - q.gam[0] - (1 - x2 ** -6.) / n; P.append((z * np.where(z > 0, a2[ok], a1[ok]) ** -7.).min() - (1 - x1) - 1e-12 if ok.any() else 1.0)
        q.xs, q.P = xs, np.minimum.accumulate(np.maximum(P, 0.0)); return True

    def zg(q, X):
        """lower bound of rho^{n-1} g(rho) on the intervals X (Lemma 4.1)"""
        u, v = X.a, X.b; k = q.r1 / (q.r1 + u) * (1 + 1e-15); S = 1 + np.linspace(0, 1, 701) ** 1.5 * (q.R / q.r * (1 + 1e-9) - 1); g = np.full(len(u), 9.0); cs = lambda s: (s - 1) - k * (s * s - 1)
        for s1, s2 in zip(S[:-1], S[1:]):
            on = s1 <= v / q.r * (1 + 1e-12)
            if not on.any(): break
            ar = v / (q.slo * s1) * (1 + 1e-12); i = np.clip(np.searchsorted(q.xs, ar, side="left") - 1, 0, len(q.P) - 1); g = np.where(on, np.minimum(g, np.minimum(cs(s1), cs(s2)) + s1 * np.where(ar >= 1, 0.0, q.P[i])), g)
        g = g - 1e-12; return g * np.where(g >= 0, u, v) ** m * (1 - np.sign(g) * 1e-13)

    def gplain(q, X): j = np.floor((X.a / q.shi - 1) / .02 + 1e-9).astype(int); return np.where(j >= 1, q.gam[np.clip(j, 0, 60)], q.gam[0])


def addp(a, b, s=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + s * v
    return r


XL = lambda R: [X for X in np.r_[np.arange(1.04, 1.6, .05), np.arange(1.6, R - .02, .1)]]


def check(c):
    """returns (ok, status)"""
    la, lb, Na, Nb, rr, tf = c["cell"]; q = Cell(la, lb, Na, Nb, rr or .8); zero = {}
    if "empty" in c: return q.upper(c["empty"], zero, goal=0.0) < 0, "empty"
    N1 = min(q.upper(c["N1"], {n: mp.mpf(1)}), q.Nb)
    if "range" in c: return True, ("range", max(1.0, -q.upper(c["N0"], {n: mp.mpf(-1)})), N1)                                                       # N lies in this interval
    if not q.tables(c["maj"], N1): return False, "table"
    b, bp = q.upper(c["b"], zero, lin=-1.0), max(0.0, -q.upper(c["bp"], zero, lin=1.0)); c1, k1, c2, k2 = c["p"]; gw, gy = (True, c1, k1), (False, c2, k2); F = {}
    for nm, g in (("Sw", gw), ("Sy", gy)):
        S = None
        for i in range(3):
            if nm + str(i) not in c: break
            v = math.sqrt(max(q.upper(c[nm + str(i)], zero, caps=[(1.0, F[nm] if S else 1e300, g)], tol=1e-9), 1e-12)) * (1 + 1e-12); S = v if S is None else min(S, v); F[nm] = hi(mp.sqrt(D2) * S)
    C, dl, th4 = mp.mpf(q.C), mp.mpf(q.dl), NU2 - NU4; Y2 = {2 * m: NU4, m: -2 * NU4, 0: NU4}; steps = [q.shi * (1 + .02 * j) for j in range(1, 61)]; X_ = XL(q.R); pts = steps + X_

    def broad(ct, scale):
        """(g0, Br): E gamma(h/s_0) * scale >= g0 + E Br(rho).  With w_i = sum_j w_ij, gamma*scale >= g0 + sum_{i <= j} w_i on [1+j/50, 1+(j+1)/50) for all j"""
        w = {}
        for i, j, x in (ct[2] if len(ct) > 2 else []): assert x >= 0; w.setdefault(i, []).append((j, x))
        part = np.cumsum([0.0] + [sum(x for _, x in w.get(i, [])) for i in range(60)]); g0 = float((q.gam * scale - part).min()) - 1e-12; jump = np.zeros(len(X_)); own = []
        for i, l in w.items():
            for j, x in l:
                if j < 0: own.append((steps[i], x))
                elif X_[j] > steps[i] * (1 + 1e-9): jump[j] += x * levy(mu[j], math.acos(steps[i] / X_[j]) - 1e-12) / mu[j] * (1 - 1e-11)

        def st(X):
            r = np.zeros_like(X.a)
            for z, x in list(zip(X_, jump)) + own: r = r + np.where(X.a >= z * (1 - 1e-15), x, 0.0)
            return r * (1 - 1e-12)
        return g0, st
    if c["broad"]:                                                                       # mu[j] >= sigma{rho > X_j}
        mu = []
        for j, Xj in enumerate(X_):
            f = lambda tol: q.upper(c["mx%d" % j], zero, step=lambda X: (X.b > Xj * (1 + 1e-15)) * 1.0, pts=[Xj], tol=tol); z = f(1e-7) if "mx%d" % j in c else 1.0; mu.append(max(min(1.0, z, f(1e-6 * z) if 0 < z < .1 else z), 1e-12))
        g0, br = broad(c["T"], 1.0); gT = lambda X: q.dl - g0 - br(X) + 1e-13
    else: gT = lambda X: q.dl - q.gplain(X) + 1e-13
    T = q.upper(c["T"], {k: C * v for k, v in Y2.items()}, caps=[(hi(C * th4), F["Sy"], gy)], step=gT, pts=pts); lgV = lambda T: mp.mpf(m) / n * mp.log(N1) + mp.log(1 + mp.mpf(max(T, 0.0))); t = lgV(T); Dt = mp.exp(t) - 1
    D1 = max(0.0, -q.upper(c["D"], {0: -mp.mpf(L4) * b * bp}, lin=-L4 * (b + bp), sq=-float(L4), caps=[(float(L4 - L2), F["Sw"], gw)], step=lambda X: -q.zg(X), pts=pts))
    if D1 > Dt: return True, "D1"
    if "F" not in c: return False, "D1 %.6f Dt %.6f" % (D1, Dt)
    N0, w0 = mp.mpf(c["fin"]["N0"]), mp.mpf(c["fin"]["w0"]); th = c["fin"]["th"]; assert th > 0; al = min(mp.log(1 + mp.mpf(D1)) - th * mp.mpf(D1), t - th * Dt); sc = 1 / (1 + w0); scf = lo(sc); cst = al - mp.mpf(m) / n * (mp.log(N0) - 1) - mp.log(1 + w0) + w0 * sc - sc * dl
    poly = addp({k: sc * C * v for k, v in Y2.items()}, {n: mp.mpf(m) / n / N0, 0: -cst - th * mp.mpf(L4) * b * bp})
    if c["broad"]: g1, bf = broad(c["F"], scf); gF = lambda X: g1 + bf(X)
    else: gF = lambda X: q.gplain(X) * scf
    z = q.upper(c["F"], poly, lin=-th * L4 * (b + bp), sq=-th * L4, caps=[(hi(th * (L4 - L2)), F["Sw"], gw), (hi(sc * C * th4), F["Sy"], gy)], step=lambda X: -th * q.zg(X) - gF(X) + 1e-13, pts=pts, goal=0.0); return z < 0, "F"


if __name__ == "__main__":
    t0 = time.time(); L = json.load(open(sys.argv[1])); every = int(sys.argv[2]) if len(sys.argv) > 2 else 1; good = 0; tot = 0; kinds = {}; cover = {}
    for i, c in enumerate(L):
        key = tuple(c["cell"][:2])
        if "range" not in c and c["cell"][4]: cover.setdefault(key, []).append(tuple(c["cell"][2:4]))
        if every < 0 and i not in ONLY: continue
        if every > 0 and i % every and "range" not in c: continue
        ok, s = check(c); tot += 1; good += bool(ok); nm = s if isinstance(s, str) else s[0]; kinds[nm] = kinds.get(nm, 0) + 1
        if not isinstance(s, str): cover.setdefault(key, []).insert(0, ("range",) + s[1:])
        elif c["cell"][4] == 0 and ok: cover[key] = None
        if not ok: print("NOT VERIFIED", c["cell"], s, flush=True)
    full = True; ks = sorted(cover); full &= all(p[1] == q[0] for p, q in zip(ks[:-1], ks[1:]))
    for k in ks:
        if cover[k] is None: continue
        rg = [x for x in cover[k] if x[0] == "range"][0]; v = sorted(x for x in cover[k] if x[0] != "range"); full &= v[0][0] <= rg[1] and v[-1][1] >= rg[2] and all(p[1] >= q[0] for p, q in zip(v[:-1], v[1:]))
    print("%d of %d records verified %s; lambda from %r to %r, cells cover all N: %s; %d interval evaluations, %.0f s" % (good, tot, kinds, ks[0][0], ks[-1][1], full, STAT[0], time.time() - t0))
