# Curated by Paata Ivanisvili
# EXPLORATORY, NOT A PROOF (see ../NOTE_last.md): floating point programme for n >= 7, Problem 8 of Busemann and Petty.
# Bounds are computed as in ../code_A3/p8_n6.py (from which the common parts are loaded), but nothing was verified in interval arithmetic or audited.
# OPT['C1'] is a HYPOTHETICAL switch (smaller constant for the far part of t); with C1 = None it is off.
# n >= 7: cells in the truncated position (min(rho, x0 s0)^{n+2})_2 = 0; parameters lh = E min(rho,X0)^{n+2}/N, tau = E(rho^{n+2}-X0^{n+2})_+/N, N
import math, sys, time, json
import numpy as np, mpmath as mp
from scipy.optimize import linprog, minimize
n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 7
import os; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_A3', 'p8_n6.py')).read()
i = src.index("m = n - 1; mp.mp.dps"); j = src.index("class Cell:\n"); exec(src[i:j])
nu2, nu4, nu6 = 1 / m, 3 / (m * (n + 1)), 15 / (m * (n + 1) * (n + 3)); CR = nu4 - nu6; N4 = nu4 * nu6 * (1 + 1e-14); C2 = (nu2 ** 2 + CR * nu2 - nu4 * nu6) * (1 + 1e-14)
JZ = {6: 4.4934, 7: 5.1356, 8: 5.7634, 9: 6.3801, 10: 6.9879}[n]; W1 = SI(n - 2, math.pi); CN = W1 / SI(n - 3, math.pi)
i = src.index("    def ub(q, f, fs=0.0"); j = src.index("    # ------------------------------------------------------------ tables"); UBSRC = src[i:j]
i = src.index("    def ext(q, co, S"); j = src.index("    # ------------------------------------------------------------ the cell"); EXTSRC = src[i:j]
OPT = dict(C1=None, m4=False, two=True, w7=1.0, y1=1.0, ys=1.15, x0=1.2, xt=1.6, sl=(n + 2) / m)
_th = (np.arange(200000) + .5) / 200000 * math.pi / 2; _w = np.sin(_th) ** (n - 2); _w /= _w.sum(); _c2 = np.cos(_th) ** 2
def mom(p, la, tau): return float(_w @ (la + n * tau * _c2) ** (p / 2)) * (1 + 1e-7)
_dl = lambda l: math.comb(n + l - 1, l) - math.comb(n + l - 3, l - 2)
def _nus():
    v, out = 1.0, []
    for l in range(2, 400, 2): v *= (l - 1) / (n + l - 3); out.append((l, v, _dl(l)))
    return out
NUS = _nus(); KC2 = NUS[0][1] ** 2 * math.sqrt(NUS[0][2]); KC4 = math.sqrt(sum(v ** 4 * d for l, v, d in NUS[1:]) + 1e-6)


class Cell:
    def __init__(q, la, lb, t1, t2, Na, Nb, rr=.8, tau=.02, x0=None):
        x0 = x0 or OPT['x0']; q.par = (la, lb, t1, t2, Na, Nb, rr, tau, x0); Lp = lb + n * t2; q.Lp = Lp; q.la, q.lb, q.t1, q.t2 = la, lb, t1, t2; q.r = lo(mp.sqrt(mp.mpf(3) * la / (n + 2))); q.R = hi(mp.sqrt(mp.mpf(n + 1) * Lp / 2)); q.Na, q.Nb = Na, min(Nb, hi(mp.sqrt(lb + t2)))
        q.slo, q.shi = lo(mp.mpf(Na) ** (mp.mpf(1) / n)), hi(mp.mpf(q.Nb) ** (mp.mpf(1) / n)); q.r1 = max(rr * q.slo, q.r); xt, sl = OPT['xt'], OPT['sl']; q.x0a, q.x0b = min(x0 * q.slo, q.R), min(x0 * q.shi, q.R); q.Xa, q.X1 = min(xt * q.slo, q.R), min(xt * q.shi, q.R); q.rec = {}
        q.LV = [q.X1] + [X for X in (1.35, 1.5, 1.8, 2.2, 2.7, 3.4, 4.4) if q.X1 + .1 < X < q.R - .02]; q.XL = [X for X in np.r_[np.arange(1.05, 1.6, .06), np.arange(1.6, 2.4, .12), np.arange(2.5, 6, .3)] if X < q.R - .02]; q.ys = OPT['ys']; q.y1 = OPT['y1']; q.YL = [q.ys + d for d in (.01, .04, .08, .13, .19, .26, .34, .44, .56, .7, .9, 1.2, 1.6)]; jp = np.r_[q.Xa, q.x0a, q.x0b, q.LV, q.r, q.R, q.XL, [q.shi * y for y in q.YL + [q.ys, q.y1] if q.shi * y < q.R]]; nd = np.r_[np.linspace(q.r, min(q.R, 2.2), 2201), np.linspace(1.45, q.R, 3001), np.linspace(.93, 1.09, 801), jp, 1.0]; nd = np.concatenate([nd] + [jp + sg * 1e-6 * 5.0 ** k for k in range(5) for sg in (1, -1)]); nd = np.unique(nd[(nd >= q.r) & (nd <= q.R)]); q.u, q.v = nd[:-1], nd[1:]; q.c = (q.u + q.v) / 2; q.h = (q.v - q.u) / 2 * (1 + 1e-9) + 1e-16
        c, u, v = q.c, q.u, q.v; PW = sorted({0, m, n, n + 1, n + 2} | {n + p for p in PC}); q.ix = {k: i for i, k in enumerate(PW)}; B, B1, B2 = [], [], []; R = q.R; q.sc = {}
        for k in PW: s = R ** -float(max(k - n, 0)) if k > n + 4 else 1.0; q.sc[k] = s; B.append(s * c ** k); B1.append(s * k * c ** (k - 1.0) if k else 0 * c); B2.append(s * k * (k - 1) * v ** (k - 2.0) if k > 1 else 0 * c)
        w, wu, wv = q.om(c), q.om(u), q.om(v); w1 = lambda x: np.sqrt(q.r1 * x ** (n - 3) / (q.r1 + x)); aw = np.maximum(abs(wu), abs(wv)); V1, w2 = w1(v), w1(v) * (n - 3) / (2 * u); far = u >= q.X1 * (1 - 1e-14); nf = ~far; wX = float(q.om(np.array([q.X1]))[0]); X1, Xa = q.X1, q.Xa; k = n + 2; fa = u >= Xa * (1 - 1e-14); y, y1, y2 = c ** m - 1, m * c ** (m - 1), m * (m - 1) * v ** (m - 2); yX = X1 ** m - 1; wf = w - wX
        def col(nm, a, b, d): q.ix[nm] = len(B); q.sc[nm] = 1.0; B.append(a); B1.append(b); B2.append(d)
        col("w", np.where(far, wX, w), nf * w1(c), nf * w2); col("ww", np.where(far, wX ** 2, w * w), nf * 2 * w * w1(c), nf * (2 * V1 ** 2 + 2 * aw * w2)); E = q.LV + [q.R + 1]
        for j in range(len(q.LV)):
            lo_, up_ = u >= E[j] * (1 - 1e-14), u >= E[j + 1] * (1 - 1e-14); mid = lo_ & ~up_; wa = float(q.om(np.array([E[j]]))[0]); wb = float(q.om(np.array([min(E[j + 1], q.R)]))[0]); f_ = w - wa; col("wf%d" % j, np.where(up_, (wb - wa) ** 2, mid * f_ ** 2), mid * 2 * f_ * w1(c), mid * (2 * V1 ** 2 + 2 * (wv - wa) * w2)); ya, yb = E[j] ** m, min(E[j + 1], q.R) ** m; col("yf%d" % j, np.where(up_, yb - ya, mid * (c ** m - ya)), mid * m * c ** (m - 1), mid * m * (m - 1) * v ** (m - 2))
        y, y1, y2 = c ** m - 1, m * c ** (m - 1), m * (m - 1) * v ** (m - 2)
        col("y", np.where(far, yX, y), nf * y1, nf * y2); col("yy", np.where(far, yX ** 2, y * y), nf * 2 * y * y1, nf * (2 * (m * v ** (m - 1)) ** 2 + 2 * np.maximum(1, abs(v ** m - 1)) * y2)); col("yf", far * (y - yX), far * y1, far * y2)
        def Gcol(nm, s0, xa_, xb_):
            """s0^{n+2} G_vol(x/s0): x^{n+2} up to xa_ = x0 s0, then linear in x^m with slope sl s0^3, constant after xb_ = xt s0"""
            A1, A2 = u >= xa_ * (1 - 1e-14), u >= xb_ * (1 - 1e-14)
            if x0 >= 9: A1 = A2 = np.zeros(len(u), bool)
            S_ = sl * s0 ** 3; g1 = xa_ ** k; g2 = g1 + S_ * (xb_ ** m - xa_ ** m); md = A1 & ~A2; col(nm, np.where(A2, g2, np.where(A1, g1 + S_ * (c ** m - xa_ ** m), c ** k)), np.where(A2, 0, np.where(A1, S_ * m * c ** (m - 1), k * c ** (k - 1))), np.where(A2, 0, np.where(A1, S_ * m * (m - 1) * v ** (m - 2), k * (k - 1) * v ** (k - 2)))); return np.where(A2, g2, np.where(A1, g1 + S_ * (v ** m - xa_ ** m), v ** k))
        gb = Gcol("G", q.shi, q.x0b, q.X1); ga = Gcol("Ga", q.slo, q.x0a, q.Xa); q.dGv = np.maximum.accumulate(np.maximum(gb - ga, 0)) + 1e-9
        for nm, g_ in (("Wa", "Ga"), ("Wb", "G")): j_ = q.ix[g_]; col(nm, c ** k - B[j_], k * c ** (k - 1) - B1[j_], k * (k - 1) * v ** (k - 2) + abs(B2[j_]))
        col("Wt", far * (c ** k - X1 ** k), far * k * c ** (k - 1), far * k * (k - 1) * v ** (k - 2))
        for j_, X_ in enumerate(q.XL): col("I%d" % j_, (u >= X_ * (1 - 1e-14)) * 1.0, 0 * c, 0 * c)
        q.B, q.B1, q.B2 = np.array(B).T, np.array(B1).T, np.array(B2).T; q.nb = q.B.shape[1]; q.far = far; q.H = []; q.fa = (u >= q.x0a * (1 - 1e-14)) * 1.0; q.dG = q.dGv * q.fa
        q.gi = np.unique(np.r_[np.arange(0, len(c), 7)[c[::7] < 1.45], np.arange(0, len(c), 30), np.searchsorted(c, np.r_[.955, 1.0, 1.05])]); jn = np.searchsorted(u, jp); q.gi = np.unique(np.r_[q.gi, jn, jn - 1, 0, 1, len(c) - 1, len(c) - 2]); q.gi = q.gi[(q.gi >= 0) & (q.gi < len(c))]
        A = q.add; A({"Ga": 1, n: -hi(lb)}); A({"G": -1, n: lo(la)}); A({"Wb": 1, n: -hi(t2)}); A({"Wa": -1, n: lo(t1)}); A({n: 1, 0: -q.Nb}); bb = OPT.get('b'); (A({"Wt": 1, n: -bb[1]}), A({"Wt": -1, n: bb[0]})) if bb else None; A({n: -1, 0: Na}); lam = lb + t2; q.smax = hi(mp.sqrt(Lp) / Na)
        for p in PC:
            if p > 2: A({n + p: 1, n: -hi(CP[p] * mom(p, lb, t2))}, R ** -float(p))
            else: A({n + p: -1, n: lo(CP[p] * mp.sqrt(la))}, R ** -float(p))
        if q.smax < 1.6:
            for p in PJ:
                Ap, lp = jointAl(p, q.smax)
                if p > 2:
                    mpp = mom(p, lb, t2); amax = float(MN) * q.Nb / math.sqrt(la); jm = lb ** (p / 2) * (math.sqrt(lb) + amax * (math.sqrt(lb + t2) - math.sqrt(lb))) / Na + float(MN) * (mpp - lb ** (p / 2)); A({n + p: 1, n: -hi(Ap * mpp + lp * jm)}, R ** -float(p))
                else: A({n + p: -1, n: lo(mp.sqrt(la) * (Ap - lp * q.smax))}, R ** -float(p))
        q.Y = q.co({m: 1, 0: -1}); q.rows = []; q.d = []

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
        for k, c in d.items(): a[q.ix[k]] += s * c / q.sc[k]
        return a
    def add(q, d, s=1.0): q.H.append(q.co(d, s))
    exec("if 1:\n" + UBSRC); exec("if 1:\n" + EXTSRC)

    def ypow(q, e):
        """|y|^e, y = x^m - 1, as (value, derivative, bound of the second derivative, size) on the pieces, and a step part near y = 0"""
        y, yu, yv = q.c ** m - 1, q.u ** m - 1, q.v ** m - 1; lo_ = np.minimum(abs(yu), abs(yv)); hi_ = np.maximum(abs(yu), abs(yv)); sm = lo_ > .02; a = np.maximum(abs(y), 1e-9); d = m * q.c ** (m - 1); D = m * q.v ** (m - 1); L_ = np.maximum(lo_, .02)
        return (np.where(sm, a ** e, 0), np.where(sm, e * a ** (e - 1) * np.sign(y) * d, 0), np.where(sm, abs(e * (e - 1)) * np.maximum(L_ ** (e - 2), hi_ ** (e - 2)) * D * D + e * np.maximum(L_ ** (e - 1), hi_ ** (e - 1)) * m * (m - 1) * q.v ** (m - 2), 0), a ** e), np.where(sm, 0, hi_ ** e) * (1 + 1e-12)
    def tables(q):
        """M(a) = dl + be t + C t^2;  gr(rho) = min_a [M - CX t yh(rho) - Gamma(a, max(H^, rho/s_b))] on the pieces, CX = C (1+eps) CR;  P(x);  zg"""
        la, lb, t1_, t2_, Na, Nb, rr, tau, x0 = q.par; sl = lo(mp.sqrt(la) / q.Nb); kh = lo(mp.sqrt(mp.mpf(la) / (n + 2)) / q.shi); ahi, alo = hi(MN * q.N1 / mp.sqrt(la)), lo(YN / q.smax)
        def grid(e):
            a1, a2 = e[:-1], e[1:]; H = kh * chi(a1 * sl * (1 - 1e-12)) * (1 - 1e-12); t1, t2 = a1 - 1, a2 - 1; T2 = np.maximum(t1 ** 2, t2 ** 2); T2l = np.where((t1 <= 0) & (t2 >= 0), 0, np.minimum(t1 ** 2, t2 ** 2)); Gq = sum(j * a2 ** (j - 1) for j in range(1, n + 1)) / n * T2 * (1 + 1e-13); return a1, a2, H, t1, t2, T2l, Gq
        def up(x, g): a1, a2, H, t1, t2, T2l, Gq = g; z = np.maximum(H, x); return np.where(z * a1 >= 1 + 1e-12, np.where(z >= 1, a1 ** (n + 1), a2 ** (n + 1)) * (1 - z) + (1 - z ** -float(n)) / n, Gq) + 1e-13
        g = grid(np.unique(np.r_[np.linspace(alo, ahi, 2001), np.linspace(.9, 1.1, 1001)])); a1, a2, H, t1, t2, T2l, Gq = g; G0 = up(0.0, g)
        T7 = np.maximum(t1, 0) ** n; w7 = max(OPT['w7'] * q.B7 ** (n - 1), 1e-12)
        s = linprog([1, 0, tau, w7], A_ub=np.vstack([-np.c_[np.ones_like(t1), t1, T2l, T7], -np.c_[np.ones_like(t1), t2, T2l, T7]]), b_ub=-np.r_[G0, G0] - 1e-4 * abs(np.r_[G0, G0]) - 1e-7, bounds=[(0, None), (None, None), (0, None), (0, None)], method="highs"); q.dl, q.be, q.C, q.th7 = [float(z) for z in s.x]; q.CX = CX = q.C * CR; q.s7 = q.th7 * q.B7 ** (n - 2) * q.yp - (max(0.0, q.C - OPT['C1']) * N4 * (np.minimum(q.u, q.X1) ** m - 1) ** 2 * (q.u > 1.2 * q.shi) if OPT.get('C1') else 0.0)
        g = grid(np.unique(np.r_[np.linspace(alo, .9, 150), np.linspace(.9, 1.1, 401), np.linspace(1.1, ahi, 1600)])); a1, a2, H, t1, t2, T2l, Gq = g; Ml = q.dl + np.minimum(q.be * t1, q.be * t2) + q.C * T2l + q.th7 * np.maximum(t1, 0) ** n - 1e-13; Mlo = lambda yu, yv: Ml - CX * np.maximum.reduce([t1 * yu, t1 * yv, t2 * yu, t2 * yv])
        yh = lambda x: np.minimum(x, q.X1) ** m - 1; idx = np.unique(np.r_[np.arange(0, len(q.u), 10), len(q.u)]); q.gr = np.zeros(len(q.u)); low = []
        for i, j in zip(idx[:-1], idx[1:]):
            uu, vv = q.u[i], q.v[j - 1]; Mc = Mlo(yh(uu), yh(vv)); q.gr[i:j] = (Mc - up(uu / q.shi, g)).min() - 1e-12
            if uu < q.shi: low.append((uu / q.shi, Mc - q.gr[i]))
        q.g0r = q.gr; q.psi = np.clip((q.v / q.shi - q.y1) / (q.ys - q.y1), 0, 1) * (1 + 1e-12); UY = [up(y_, g) for y_ in q.YL]; gx = np.full(len(q.YL), 9.0)       # phi = 1 - psi
        gi = [k for k in range(len(idx) - 1) if q.u[idx[k]] < q.shi * q.ys]; gi = gi[::3] + gi[-6:]
        for k in gi:
            i, j = idx[k], idx[min(k + 3, len(idx) - 1)]; uu, vv = q.u[i], q.v[j - 1]; ph = 1 - min(1.0, max(0.0, (uu / q.shi - q.y1) / (q.ys - q.y1)))
            if ph <= 0: continue
            Mz = Mlo(yh(uu), yh(vv)) - q.gr[i:j].max(); gx = np.minimum(gx, [max((Mz - U).min(), 0.0) / ph for U in UY])
        q.gx = np.minimum.accumulate(gx[::-1])[::-1] * (1 - 1e-9)
        xs = np.linspace(q.r / q.shi * (1 - 1e-12), 1.0, 401); P = []
        for x1, x2 in zip(xs[:-1], xs[1:]):
            ok = H <= x2; v = 1.0
            if ok.any():
                A = np.array([z[ok] for u_, z in low if u_ <= x2]).min(0) - (1 - x2 ** -n) / n; v = (A * np.where(A > 0, a2[ok], a1[ok]) ** -(n + 1.0)).min() - (1 - x1) - 1e-12
            P.append(v)
        q.xs, q.P = xs, np.minimum.accumulate(np.maximum(P, 0.0))
        u, v = q.u, q.v; k = q.r1 / (q.r1 + u); S = 1 + np.linspace(0, 1, 321) ** 1.5 * (q.R / q.r * (1 + 1e-9) - 1); g = np.full(len(u), 9.0); cs = lambda s: (s - 1) - k * (s * s - 1)
        for s1, s2 in zip(S[:-1], S[1:]):
            ar = v / (q.slo * s1); i = np.searchsorted(q.xs, ar, side="left") - 1; g = np.where(s1 <= v / q.r, np.minimum(g, np.minimum(cs(s1), cs(s2)) + s1 * np.where(ar >= 1, 0.0, q.P[np.clip(i, 0, len(q.P) - 1)])), g)
        g = g - 1e-13; q.gs = g * np.where(g >= 0, u ** m, v ** m) * (1 - np.sign(g) * 1e-13)

    def levels(q):
        """rows  H_i >= slope_ij 1{rho > XL[j]},  H_i >= 1{rho >= shi YL[i]};  d_i = increments of gamma_x"""
        z = np.zeros(q.nb); ind = [(q.u >= X * (1 - 1e-14)) * 1.0 for X in q.XL]; q.mx = []
        for j, I in enumerate(ind):
            v = q.ub(z, I, tries=2, tol=1e-3, tag="mx%d" % j)[0]
            if not np.isfinite(v): return False
            q.mx.append(min(1.0, max(v, 1e-9)))
        q.rows = []; q.d = np.maximum(np.diff(np.r_[0.0, q.gx]), 0.0)
        for i, y in enumerate(q.YL):
            for j, X in enumerate(q.XL):
                if X > q.shi * y * (1 + 1e-9) and q.mx[j] > 1e-8: q.rows.append((i, j, enl(q.mx[j], math.acos(q.shi * y / X) - 1e-12) / q.mx[j] * (1 - 1e-12) * ind[j] - q.psi))
        return True

    def parts(q):
        """b' <= -E w^ <= b;  By >= E y_f;  mu >= sigma{rho > X1};  Lambda (Faber-Krahn), kappa_f"""
        q.b = q.ub(-q.co({"w": 1}), tag="b")[0]; q.bp = -q.ub(q.co({"w": 1}), tag="bp")[0]; z = np.zeros(q.nb); q.By = max(q.ub(q.co({"yf": 1}), tag="By", tol=1e-3)[0], 1e-9); q.mus, q.LFs, d, cst = [], [], {}, 0.0; E = q.LV + [q.R]; CNN = CN * (1 + 1e-9)
        for j, X in enumerate(q.LV):
            mu = min(1.0, max(q.ub(z, (q.u >= X * (1 - 1e-14)) * 1.0, tag="mu%d" % j, tol=1e-3)[0], 1e-9)); q.mus.append(mu); be = np.interp(mu * (1 + 1e-9), CAP, TH) + 1e-6; q.LFs.append(max(0.0, (JZ / be) ** 2 - m * (m - 1) / 6) if be < 3 else 0.0)
            b2 = min(1.5, max(.05, float(np.interp(mu / 2, CAP, TH)) * .8)); d["yf%d" % j] = CNN / math.sin(b2); cst += (E[j + 1] ** m - E[j] ** m) * CNN * 2 / W1 * (SI(n - 3, b2) - SI(n - 2, b2) / math.sin(b2)) * (1 + 1e-9)
        q.kf = max(q.ub(q.co(d), tag="kf", tol=1e-3)[0], 0.0) + cst; q.Syy = math.sqrt(q.ub(q.co({"yy": 1}), tag="Syy", tol=1e-3)[0]); q.mu, q.LF = q.mus[0], q.LFs[0]; e = 0.0; q.cf0 = CR + q.By + q.kf + 2 * KC4 * q.Syy
        q.W0 = q.co({"ww": L4, "w": L4 * (q.b + q.bp), 0: L4 * q.b * q.bp, **{"wf%d" % j: z for j, z in enumerate(q.LFs)}}); q.CS = q.C * C2
    def M0(q, Sy): return q.co({"yy": q.C * N4, "yf": (min(q.C, OPT.get('C1') or 9e9)) * (q.cf0 + 2 * KC2 * Sy)})
    G = lambda q, p: q.co({"w": 1, "G": -p[0], 0: p[0] - p[1]})
    K = lambda q, p: q.co({"y": 1, "G": -p[2], 0: p[2] - p[3]})
    def err(q, S, c): return 2 * math.sqrt(D2) * S * abs(c) * q.dG * (1 + 1e-9)          # G lies between min(x,Xa)^{n+2} and min(x,X1)^{n+2}
    def size2(q, co, c, tag=None, it=2):
        z = np.zeros(q.nb); S = None
        for i in range(it + 1):
            fs = 0.0 if S is None else q.err(S, c); g = q.B @ co; ex = q.ext(co, S)
            if S is None: fs = (2 * (abs(g) + q.h * abs(q.B1 @ co) + 1e-9) * abs(c) * q.dG + (c * q.dG) ** 2)
            v = q.ub(z, fs, ex=ex, tol=2e-3, tag=tag and tag + str(i))[0]
            if not np.isfinite(v): break
            v = math.sqrt(max(v, 1e-12)) * (1 + 1e-9); S = v if S is None else min(S, v)
        return S if S is not None else 9.0
    def bounds(q, p, Sw, Sy, tags=(None, None), br=False):
        T = q.ub(q.M0(Sy), q.dl + q.s7 - (q.g0r if br else q.gr) + q.CS * q.err(Sy, p[2]), q.d if br else None, ex=q.ext(q.K(p), Sy, q.CS), tag=tags[0])[0]
        if not np.isfinite(T): return T, None, None, None
        t = hi(mp.mpf(m) / n * mp.log(q.N1) + mp.log(1 + mp.mpf(max(T, 0)))); return T, t, hi(mp.exp(t) - 1), max(0.0, -q.ub(-q.W0, -q.gs + (L4 - L2) * q.err(Sw, p[0]), ex=q.ext(q.G(p), Sw, L4 - L2), tag=tags[1])[0])
    def final(q, T, t, Dt, D1, Sy):
        th = (t - math.log1p(D1)) / (Dt - D1); al = min(float(mp.log(1 + mp.mpf(D1)) - th * mp.mpf(D1)), float(mp.log(1 + mp.mpf(Dt)) - th * mp.mpf(Dt))) - 1e-13; w0 = .85 * T; sc = 1 / (1 + w0); N0 = (q.Na + q.N1) / 2; cst = al - m / n * (math.log(N0) - 1) - math.log1p(w0) + w0 * sc - sc * q.dl - 1e-13
        q.fin = dict(th=th, w0=w0, N0=N0); return th * q.W0 - sc * q.M0(Sy) + q.co({n: -m / n / N0, 0: cst}), th, sc
    def solve(q, p, br=False, rounds=2, iters=7):
        B = q.B; add = lambda x, y: tuple(i + j for i, j in zip(x, y)); wv, Qv, yv = B @ q.co({"w": 1}), B @ q.co({"G": 1, 0: -1}), B @ q.co({"y": 1}); Sw, Sy = q.size2(q.G(p), p[0]), q.size2(q.K(p), p[2]); r2 = math.sqrt(D2); L = lambda g, F: (lambda f: (2 * g * f - f * f, f))(np.clip(g, -F, F))
        gg = (q.g0r if br else q.gr) - q.s7; Fs = lambda p, s1, s2, th, sc: -(th * q.gs + sc * gg) + th * (L4 - L2) * q.err(s1, p[0]) + sc * q.CS * q.err(s2, p[2])
        for rnd in range(rounds):
            T, t, Dt, D1 = q.bounds(p, Sw, Sy, br=br)
            if t is None: return ("empty" if T < 0 else "fail"), T, p
            if D1 > Dt * 1.01 + 1e-5: break
            if D1 > Dt: D1 = Dt * (1 - 1e-6)
            F0, th, sc = q.final(T, t, Dt, D1, Sy * 1.03); a1, a2 = th * (L4 - L2), sc * q.CS; best = (-9e9, p); W = []; pp = list(p); s1, s2 = Sw * 1.03, Sy * 1.03; fx = th * q.gs + sc * gg
            for _ in range(iters):
                o = q.ub(-F0, Fs(pp, s1, s2, th, sc), sc * q.d if br else None, tries=1, ex=add(q.ext(q.G(pp), s1, a1), q.ext(q.K(pp), s2, a2)))
                if o[1] is None: return ("empty" if o[0] < 0 else "fail"), o[0], p
                if -o[3] > best[0]: best = (-o[3], list(pp))
                i = np.nonzero(o[1] > 1e-12)[0]; W.append((o[1][i], wv[i], Qv[i], yv[i], float(o[1] @ (B @ F0 + fx) + o[2]))); q.law = o[1]
                def vals(z, jac=False):
                    r, J = [], []
                    for pw, wi, qi, yi, c0 in W: l1, f1 = L(wi - z[0] * qi - z[1], r2 * s1); l2, f2 = L(yi - z[2] * qi - z[3], r2 * s2); r.append(c0 - a1 * (pw @ l1) - a2 * (pw @ l2)); J.append([2 * a1 * (pw @ (f1 * qi)), 2 * a1 * (pw @ f1), 2 * a2 * (pw @ (f2 * qi)), 2 * a2 * (pw @ f2)])
                    return (np.array(r), np.array(J)) if jac else np.array(r)
                S = np.array([.03, .03, .3, .1]); uu = 1 / max(1e-5, abs(vals(pp)).max())
                s = minimize(lambda z: -z[4], np.r_[np.array(pp) / S, vals(pp).min() * uu], jac=lambda z: np.array([0, 0, 0, 0, -1.0]), constraints=[{"type": "ineq", "fun": lambda z: vals(z[:4] * S) * uu - z[4], "jac": lambda z: np.hstack([vals(z[:4] * S, True)[1] * S * uu, -np.ones((len(W), 1))])}], method="SLSQP", options=dict(maxiter=100, ftol=1e-8)); pp = [float(x) for x in s.x[:4] * S]
                if s.x[4] / uu - best[0] < 2e-5 + 2e-2 * abs(best[0]): break
            p = best[1]; Sw, Sy = q.size2(q.G(p), p[0]), q.size2(q.K(p), p[2])
        Sw, Sy = q.size2(q.G(p), p[0], "Sw"), q.size2(q.K(p), p[2], "Sy"); T, t, Dt, D1 = q.bounds(p, Sw, Sy, ("T", "D"), br); q.rec.update(p=[float(x) for x in p]); q.rec.pop("F", None); q.info = dict(Sw=Sw, Sy=Sy, T=T, Dt=Dt, D1=D1)
        if t is None: return ("empty" if T < 0 else "fail"), T, p
        if D1 > Dt * 1.002 + 1e-6: return "D1", D1 - Dt, p
        D1 = min(D1, Dt * (1 - 1e-6)); F0, th, sc = q.final(T, t, Dt, D1, Sy); o = q.ub(-F0, Fs(p, Sw, Sy, th, sc), sc * q.d if br else None, tries=6, tol=5e-5, ex=add(q.ext(q.G(p), Sw, th * (L4 - L2)), q.ext(q.K(p), Sy, sc * q.CS)), tag="F"); q.rec["fin"] = q.fin; return ("F" if o[0] < 0 else "neg"), -o[0], p


ENL1 = enl
FT = np.linspace(0, math.pi / 2, 20001); _c, _s = np.cos(FT), np.sin(FT)
def _cum(f):                                                                    # cumulative Simpson, error below 1e-12 here
    h = FT[1] - FT[0]; x = FT[:-1] + h / 2; return np.r_[0, np.cumsum((f(FT[:-1]) + 4 * f(x) + f(FT[1:])) * h / 6)]
TUBE = [];
for k in range(n - 1):
    f = lambda x, k=k: np.cos(x) ** k * np.sin(x) ** (n - 2 - k); v = _cum(f); TUBE.append((v / v[-1], f(FT) / v[-1]))
def _flow():
    """(t, m) samples with m <= solution of m' = min_k I_k(m), m(0) = 0.  Every I_k is concave in m, so on a cell its minimum is at an end point"""
    th, d = TUBE[0]; i0 = int(np.searchsorted(th, .02)); mm = np.r_[th[:i0 + 1], np.linspace(th[i0], 1, 40001)[1:-1]]; I = np.array([np.interp(mm, TUBE[k][0], TUBE[k][1]) for k in range(n - 1)]); J = I.min(0)
    ok = mm[:i0 + 1] > 1e-7; assert (I[0][:i0 + 1] <= J[:i0 + 1] * (1 + 1e-6))[ok].all()                                   # two antipodal caps are optimal for m <= 0.02
    J[i0:] *= 1 - 1e-6; dt = np.diff(mm)[i0:] / np.minimum(J[i0:-1], J[i0 + 1:]); return np.r_[FT[:i0 + 1], FT[i0] + np.cumsum(dt)], mm
FLT, FLM = _flow()
def enl(mu, t):
    """lower bound of the measure of the t-neighbourhood of an even set of measure mu"""
    if mu <= 1e-9: return 0.0
    t0 = np.interp(mu * (1 - 1e-9), FLM, FLT); return max(0.0, float(np.interp(t0 + t, FLT, FLM)) - 1e-7)

ENL2 = enl
def enl(mu, t): return ENL2(mu, t) if OPT.get('two') else ENL1(mu, t)
KJ2 = {}; BR = [True]
def jointAl(p, s):
    k = (p, math.ceil(s * 100) / 100)
    if k not in KJ2: ls = np.linspace(0, {1: 3, 3: 3, 4: 5, 6: 14, 8: 35, 12: 160}[p], 401); KJ2[k] = min((((CJh[p] - l * PHl).max(), l) for l in ls), key=lambda z: z[0] + z[1] * k[1]) if p > 2 else max((((CJl[p] + l * PHl).min(), l) for l in ls), key=lambda z: z[0] - z[1] * k[1])
    return KJ2[k]


def run(la, lb, t1, t2, Na, Nb, p, rr=.8, tf=.03, x0=None):
    q = Cell(la, lb, t1, t2, Na, Nb, rr, tf * max(la + t1 - 1, .005), x0); o = q.ub(q.co({n: 1}), tag="N1")
    if o[0] == -np.inf: return "empty", 0.0, p, q
    if not np.isfinite(o[0]): return "fail", 0.0, p, q
    q.N1 = min(o[0], q.Nb); q.yp = np.maximum(abs(q.u ** m - 1), abs(q.v ** m - 1)) ** (n / m) * (1 + 1e-12)
    if OPT.get('m4'):
        z = np.zeros(q.nb); base = len(q.H)
        for it in range(2):
            mx = [min(1.0, max(q.ub(z, (q.u >= X * (1 - 1e-14)) * 1.0, tries=2, tol=1e-3)[0], 1e-9)) for X in q.XL]; q.H = q.H[:base]
            for j in range(1, len(q.XL)):
                for i in range(max(0, j - 9), j):
                    if q.XL[i] > q.r and mx[j] > 1e-8: sl = enl(mx[j], math.acos(q.r / q.XL[j]) - math.acos(q.r / q.XL[i]) - 1e-12) / mx[j] * (1 - 1e-12); f_ = 1 / max(1.0, sl / 4); q.add({"I%d" % j: sl * f_, "I%d" % i: -f_})
        q.rec['m4'] = (mx[0], mx[len(mx) // 2])
    ex_, st_ = q.ypow(n / m); q.B7 = max(q.ub(np.zeros(q.nb), st_, ex=ex_, tag='B7', tries=5, tol=1e-3)[0], 1e-6); q.tables(); q.parts(); s, v, p2 = q.solve(p); q.plain = (s, float(v))
    if s in ("D1", "F", "empty") or not BR[0]: return s, float(v), p2, q
    best = (s, float(v), p2, q); old = OPT['y1'], OPT['ys']; law = getattr(q, 'law', None); x = q.c / q.shi; top = 1.0
    if law is not None: I = np.nonzero((law > .02) & (x < 1.12))[0]; top = float(x[I].max()) if len(I) else 1.0
    for y1 in (max(1.01, top + .012), max(1.01, top + .05)):
        OPT['y1'], OPT['ys'] = y1, y1 + .12; q2 = Cell(la, lb, t1, t2, Na, Nb, rr, tf * max(la + t1 - 1, .005), x0); q2.H = list(q.H); q2.N1, q2.yp, q2.B7 = q.N1, np.maximum(abs(q2.u ** m - 1), abs(q2.v ** m - 1)) ** (n / m) * (1 + 1e-12), q.B7; q2.tables(); q2.parts(); q2.plain = q.plain
        if q2.levels():
            s, v, p3 = q2.solve(p2, True)
            if s in ("D1", "F", "empty") or v > best[1]: best = (s + "b", float(v), p3, q2)
            if s in ("D1", "F", "empty"): break
    OPT['y1'], OPT['ys'] = old; return best
