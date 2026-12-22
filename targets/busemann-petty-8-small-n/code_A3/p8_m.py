# Curated by Paata Ivanisvili
"""Rigorous part of the proof of Theorem B_5 (Problem 8 of Busemann and Petty), dimension n = first argument (n = 5 is the proved case).
Notation of constructor_A2.md: PC, PJ = moments of (5.2); JO = Lemma 8; TR = Lemma 6; jensen = (4.1); Cell.main = Section 5; region_one = Section 6.

The law P of x = rho(w) is known to satisfy, for lam in [la, lb], N = E rho^n in [Na, Nb] (and T = E T_x in [Ta, Tb]):
   x in [r(la), R(lb)],  E(x^{n-1} - 1) = 0,  E H(x) <= 0 for the functions H of Section 5.
Statement "E f <= m0" is proved by a certificate  f <= m0 + m1 (x^{n-1}-1) + sum eta_j H_j  on [r, R], eta_j >= 0.
Multipliers and parameters come from floating point optimisation; every inequality is then proved in ball arithmetic (python-flint).
"""
import json
import math
import sys
import time
import numpy as np
from flint import arb, arb_series, ctx
from scipy.optimize import linprog, minimize

ctx.prec = 70
n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
m = n - 1
PC = (1, 3, 4, 6, 8, 12, 20, 40)                                                     # cone moments
PJ = (1, 3, 4, 6, 8, 12)                                                               # joint moments
PI = arb.pi()
up = lambda x: arb(x.upper())
lo = lambda x: arb(x.lower())
F_ = lambda x: float(x.mid())
gam = lambda k: (arb(k) / 2).gamma()
kap = lambda k: PI ** (arb(k) / 2) / gam(k + 2)
sq = lambda z: z * z                                                                # z ** 2 fails for balls with midpoint 0
es = lambda p: gam(p + 1) * gam(n) / (gam(1) * gam(n + p))
fac = math.factorial
CP = {p: arb(n + p) / n / es(p) * arb(fac(p) * fac(n)) / fac(n + p) * (arb(n + 1) / 2) ** (arb(p) / 2) for p in PC}
PHB = kap(n - 1) / kap(n) / arb(n + 2).sqrt()                                         # f_u(0) q for the ball
MN = kap(n) / kap(n - 1) * arb(n) / arb(2 * (n + 1)).sqrt()
YMIN = 1 / (arb(12).sqrt() * PHB)                                                     # a s >= YMIN
L2, L4, D2 = 2 * n, 4 * (n + 2), (n - 1) * (n + 2) // 2
NU2, NU4 = arb(1) / m ** 2, arb(9) / (m ** 2 * (n + 1) ** 2)
CNT = [0, 0]
LOG = []


# ---------------------------------------------------------------- positivity of functions of one variable
def positive(g, a, b):
    """g > 0 on [a, b]; first order Taylor forms, adaptive bisection"""
    a, b = arb(a), arb(b); st = [(float(a.lower()), float(b.upper()), 0)]
    A, B = st[0][0], st[0][1]
    while st:
        u, v, d = st.pop(); U = lo(a) if u == A else arb(u); V = up(b) if v == B else arb(v); X = U.union(V); c = arb((u + v) / 2); CNT[0] += 1
        s = g(arb_series([X, 1], 2))
        if s[0] > 0 or g(arb_series([c], 1))[0] + s[1] * (X - c) > 0: continue
        if d > 34: return False
        w = (u + v) / 2; st.append((u, w, d + 1)); st.append((w, v, d + 1))
    return True


class Poly:
    """sparse polynomial with ball coefficients"""
    def __init__(s, d=None): s.d = dict(d or {})
    def __add__(s, o):
        r = dict(s.d)
        for k, v in o.d.items(): r[k] = r.get(k, arb(0)) + v
        return Poly(r)
    def __mul__(s, c):
        if isinstance(c, Poly):
            r = {}
            for k, v in s.d.items():
                for l, w in c.d.items(): r[k + l] = r.get(k + l, arb(0)) + v * w
            return Poly(r)
        return Poly({k: v * c for k, v in s.d.items()})
    __rmul__ = __mul__
    def __call__(s, x):
        r = x * 0
        for k, v in s.d.items(): r = r + (x ** k * v if k else v)
        return r
    def f(s, x):
        return sum((F_(v) * x ** k for k, v in s.d.items()), 0 * x)


one = Poly({0: arb(1)})
Xp = lambda k, c=1: Poly({k: arb(c)})
Y = Xp(m) + Xp(0, -1)
Q = Xp(n + 2) + Xp(0, -1)
VOL = (Xp(n, m) + Xp(m, -n) + one) * (arb(1) / n)                                      # ((n-1)(x^n-1) - n(x^{n-1}-1))/n


# ---------------------------------------------------------------- lower bound for h in terms of a (Lemma 6)
class Trap:
    """marginals f0 (1-tau s/H)^{n-1} on [0,H]:  phi = f0 q,  chi = H/q"""
    def I(s, j, t):                                                                  # int_0^1 x^j (1-t x)^{n-1} dx
        return sum((arb(math.comb(m, i)) * (-1) ** i * t ** i / (i + j + 1) for i in range(m + 1)), arb(0))
    def __init__(s, K=1500):
        s.phi, s.chi = [], []
        for i in range(K + 1):
            t = arb(i) / K; a, b = s.I(0, t), s.I(2, t); s.phi.append(up((b / a).sqrt() / (2 * a) / PHB)); s.chi.append(lo((a / b).sqrt()))
        s.pf = np.maximum.accumulate(np.array([float(x) for x in s.phi]) * (1 + 1e-13))
        s.cf = np.array([float(x) for x in s.chi]) * (1 - 1e-13)
    def low(s, y):
        """lower bound of h/q if a s >= y (y float); y in units of phi_B"""
        i = np.searchsorted(s.pf, y, side="right") - 1
        return np.where(i >= 0, s.cf[np.maximum(i, 0)], math.sqrt(3) * (1 - 1e-13))


TR = Trap()
CACHE = {}


def jensen(sl, kh, ahi, alo, infl=1.0, r1=0.0, Rr=2.0, xmin=0.5):
    """C', g1, g2 and a step function st with  G~(a, max(kh chi(a sl), x)) <= C'(a-1)^2 - gamma(x)  for a in [alo, ahi], where
    gamma(1+xi) >= g1 xi^2/(1+g2 xi) for 0 <= xi <= 1.6, gamma(x) >= st[j] for x >= 1 + .02 j, gamma(x) >= st[0] for all x.
    numpy floats with explicit safety margins (all quantities are of size < 1000; relative rounding errors are below 1e-12)"""
    key = (math.floor(sl * 500) / 500, math.floor(kh * 1000) / 1000, math.ceil(ahi * 50) / 50, math.floor(alo * 50) / 50, infl, r1, math.ceil(Rr * 50) / 50, math.floor(xmin * 200) / 200)
    if key in CACHE: return CACHE[key]
    sl, kh, ahi, alo, infl, r1, Rr, xmin = key; e = np.unique(np.r_[np.linspace(alo, ahi, 2401), np.linspace(.94, 1.06, 6001), 1.0]); a1, a2 = e[:-1], e[1:]
    H0 = kh * TR.low(a1 * sl * (1 - 1e-13)) * (1 - 1e-13)
    G = lambda a: sum(j * a ** (j - 1) for j in range(1, n + 1)) / n                     # G(a) = (a-1)^2 * this (increasing)
    d2min = np.where((a1 <= 1) & (a2 >= 1), 0.0, np.minimum((a1 - 1) ** 2, (a2 - 1) ** 2)); d2max = np.maximum((a1 - 1) ** 2, (a2 - 1) ** 2)

    def upper(eta):
        """upper bound of G~(a, eta) on the boxes, eta array (lower bound of h/c)"""
        big = eta * a1 >= 1 + 1e-12
        E = np.where(eta >= 1, a1 ** (n + 1), a2 ** (n + 1)) * (1 - eta) + (1 - eta ** -n) / n
        return np.where(big, E, G(a2) * d2max), big
    u0, big = upper(H0); near = d2min == 0
    # part x < r1 (h < r_1): sup of a^{n+1}(1 - x + pen(x)) + (1 - x^{-n})/n over x >= max(H^(a), xmin);  pen(x) = (Rr - x)(r1 - x)/(x (r1 + Rr)), decreasing
    up1 = np.full(len(a1), -9.0)
    if r1 > 0:
        xb = np.linspace(xmin, r1, 1201)
        for x1, x2 in zip(xb[:-1], xb[1:]):
            act = H0 < x2; val = a2[act] ** (n + 1) * (1 - x1 + (Rr - x1) * (r1 - x1) / (x1 * (r1 + Rr))) + (1 - x2 ** -n) / n; up1[act] = np.maximum(up1[act], val * (1 + np.sign(val) * 1e-12))
        assert not (near & (up1 > 0)).any(), "r1 too large"
    assert not (big & near & (u0 > 0)).any()
    C = np.where(big, np.minimum(np.where(near, 0.0, u0 / np.maximum(d2min, 1e-300)), G(a2)), G(a2)).max() * 1.0005 * infl + 1e-6            # G~ <= G always
    if r1 > 0: C = max(C, np.where(near, 0.0, up1 / np.maximum(d2min, 1e-300)).max() * 1.0005 + 1e-6)
    # g1, g2 : float fit, then verification: xi <= X0 by formula (gamma small), xi >= X0 on boxes in (a, xi)
    xs = np.r_[np.linspace(0.002, .02, 10), np.linspace(0.02, 1.6, 160)]; af = np.unique(np.r_[np.linspace(alo, ahi, 1500), np.linspace(.9, 1.1, 801)]); Hf = kh * TR.low(af * sl); g = []
    for x in xs:
        h = np.maximum(Hf, 1 + x); Gt = np.where(af * h > 1, af ** (n + 1) * (1 - h) + (1 - h ** -n) / n, G(af) * (af - 1) ** 2); g.append((C * (af - 1) ** 2 - Gt).min())
    g = np.array(g); best = None; X0 = .02
    small = lambda x: min((n + 1) / 2 * (1 - (n + 1) / (2 * C)) - (n + 1) * (n + 2) / 6 * x, (C - (n + 1) / 2) / (1 + x) ** 2)
    for g2 in np.linspace(0, 10, 101):
        g1 = min((g * (1 + g2 * xs) / xs ** 2).min(), min(small(x) * (1 + g2 * x) for x in (0, X0 / 2, X0))); val = (np.minimum(xs, .6) ** 2 * g1 / (1 + g2 * xs) / xs ** 2).sum()
        if best is None or val > best[0]: best = (val, g1, g2)
    g1, g2 = 0.96 * best[1], best[2]; xe = np.geomspace(X0, 1.6, 300)

    def check():
        if min(small(X0), small(X0 / 2) if g2 else 9) <= 0: return False
        for x1, x2 in zip(np.linspace(0, X0, 21)[:-1], np.linspace(0, X0, 21)[1:]):
            if small(x2) * (1 - 1e-9) < g1 / (1 + g2 * x1): return False
        for x1, x2 in zip(xe[:-1], xe[1:]):
            U, bg = upper(np.maximum(H0, 1 + x1))
            if (np.where(bg, C * d2min - U, (C - G(a2)) * d2min) - g1 * x2 ** 2 / (1 + g2 * x2) * (1 + 1e-12) - 1e-13).min() < 0: return False
        return True
    for t in range(8):
        if check(): break
        g1 *= 0.93
    else: g1 = 0.0
    # step function: gamma(x) >= st[j] for x >= 1 + .02 j  (x = h/c; st non-decreasing)
    st = []
    for j in range(61):
        U, bg = upper(np.maximum(H0, 1 + .02 * j) if j else H0); st.append(max(0.0, min(np.where(bg, C * d2min - U, (C - G(a2)) * d2min).min(), (C * d2min - up1).min() if j == 0 else 9.0) * (1 - 1e-9) - 1e-12))
    CACHE[key] = (C, g1, g2, np.maximum.accumulate(st)); return CACHE[key]


# ---------------------------------------------------------------- joint moments (Lemma 8)
class Joint:
    """flat-top marginals: k = 1 on [0,b], linear to 0 on [b,1];  y = f(0) q/phi_B,  C_p = (M_p/q^p)/ball"""
    def I(s, p, b):
        c = 1 - b
        return b ** (p + 1) / (p + 1) + c * sum((arb(math.comb(p, j)) * b ** (p - j) * c ** j * arb(fac(j) * fac(m)) / fac(j + n) for j in range(p + 1)), arb(0))
    def __init__(s):
        s.ball = {p: es(p) * n / (n + p) * arb(n + 2) ** (arb(p) / 2) for p in PJ}; s.memo = {}
        s.bf = np.linspace(0, 1, 1201); v = [s.val(arb(float(b))) for b in s.bf]; s.yf = np.array([F_(a[0]) for a in v]); s.cf = {p: np.array([F_(a[1][p]) for a in v]) for p in PJ}
        s.boxes = [s.val(arb(i / 1600).union(arb((i + 1) / 1600))) for i in range(1600)]
    def val(s, b):
        I0, I2 = s.I(0, b), s.I(2, b); q2 = I2 / I0
        return q2.sqrt() / (2 * I0) / PHB, {p: s.I(p, b) / I0 / q2 ** (arb(p) / 2) / s.ball[p] for p in PJ}
    def K(s, p, sh):
        """K_p with E_u C_p(a(u) s) <= K_p (p > 2), >= K_p (p < 2) for all s <= sh"""
        k = math.ceil(sh * 200) / 200
        if (p, k) in s.memo: return s.memo[p, k]
        sg = 1 if p > 2 else -1; y, c = s.yf, sg * s.cf[p]; c0 = np.interp(k, y[::-1], c[::-1]); best = None
        for l in np.linspace(0, {1: 6, 3: 6, 4: 6, 6: 14, 8: 30, 12: 120}[p], 1401):
            A = (c - l * y).max()
            if best is None or A + l * k < best[0]: best = (A + l * k, A, l)
        A, l = best[1] + 2e-3, best[2]
        while not all(sg * C[p] - l * yy < A for yy, C in s.boxes): A += 1e-3
        s.memo[p, k] = arb(sg * (A + l * k)); return s.memo[p, k]


JO = Joint()


# ---------------------------------------------------------------- one cell
class Cell:
    def __init__(q, la, lb, Na=1.0, Nb=None, grid=520, rel=0.0):
        q.la, q.lb, q.Na = arb(la), arb(lb), arb(Na); q.Nb = arb(Nb) if Nb else up(q.lb.sqrt()); q.r = lo((3 * q.la / (n + 2)).sqrt()); q.R = up((arb(n + 1) * q.lb / 2).sqrt())
        q.c0 = up(q.Nb ** (arb(1) / n)); a, b = float(q.r), float(q.R); q.slo = lo(q.Na ** (arb(1) / n)); q.rel = rel; q.r1 = lo(q.slo * arb(rel)) if rel and lo(q.slo * arb(rel)) > q.r else q.r
        if not q.r1 > q.r: q.rel = 0.0
        q.x = np.unique(np.r_[a, np.linspace(a, b, grid), np.linspace(.9, 1.12, 441 if lb < 1.05 else 89), np.linspace(1.4, b, 1200 if lb < 1.03 else 300), 1.0, b]); q.x = q.x[(q.x >= a) & (q.x <= b)]
        q.rec = {"cell": [float(la), float(lb), float(Na), float(Nb) if Nb else None]}; q.w1 = arb(0); q.w1 = q.om(arb(1)); xb = lambda p: q.R ** p; H = [(Xp(n + 2) + Xp(n, 1) * (-q.lb)) * (1 / xb(2)), (Xp(n, 1) * q.la + Xp(n + 2, -1)) * (1 / xb(2)), Xp(n) + one * (-q.Nb), one * q.Na + Xp(n, -1)]
        for p in PC:
            H.append(Xp(n + p) * (1 / xb(p)) + Xp(n) * (-up(CP[p] * q.lb ** (arb(p) / 2) / xb(p))) if p > 2 else Xp(n) * lo(CP[p] * q.la ** (arb(p) / 2) / xb(p)) + Xp(n + p) * (-1 / xb(p)))
        q.sh = up(q.lb.sqrt() / q.Na); q.sl = max(1.0, float(lo(q.la.sqrt() / q.Nb)) * (1 - 1e-13))
        if q.sh < 1.4:
            for p in PJ:
                K = JO.K(p, float(q.sh) * (1 + 1e-13)); q.rec.setdefault("K", []).append(float(K))
                H.append(Xp(n + p) * (1 / xb(p)) + Xp(n) * (-up(K * q.lb ** (arb(p) / 2) / xb(p))) if p > 2 else Xp(n) * lo(K * q.la ** (arb(p) / 2) / xb(p)) + Xp(n + p) * (-1 / xb(p)))
        q.H = H; q.Hf = np.array([h.f(q.x) for h in H])

    def om(q, x):
        """om' = (r x^{n-3}/(r+x))^{1/2}, om(1) = 0, with the effective inradius r = r_1"""
        r = q.r1
        if n % 2:
            z = (x + r).sqrt(); z2 = z * z; s = z * 0
            for i in range((n - 3) // 2 + 1): s = s + math.comb((n - 3) // 2, i) * (-r) ** ((n - 3) // 2 - i) * z * (z2 ** i if i else 1) * (arb(2) / (2 * i + 1))
        else:
            a, b = x.sqrt(), (x + r).sqrt(); s = 2 * ((a + b) / r.sqrt()).log(); ab = a * b
            for j in range((n - 4) // 2 + 1): s = ((x ** j if j else 1) * ab - r * (arb(2 * j + 1) / 2) * s) / (j + 1)
        return r.sqrt() * s - q.w1
    def omf(q, x):
        r = float(q.r1)
        if n % 2:
            z = np.sqrt(x + r); s = sum(math.comb((n - 3) // 2, i) * (-r) ** ((n - 3) // 2 - i) * z ** (2 * i + 1) * 2 / (2 * i + 1) for i in range((n - 3) // 2 + 1))
        else:
            a, b = np.sqrt(x), np.sqrt(x + r); s = 2 * np.log((a + b) / math.sqrt(r))
            for j in range((n - 4) // 2 + 1): s = (x ** j * a * b - r * (j + .5) * s) / (j + 1)
        return math.sqrt(r) * s - F_(q.w1)

    def lp(q, f, extra=None):
        A = q.Hf if extra is None else np.vstack([q.Hf, extra]); sc = max(1e-9, abs(f).max())
        for meth in ("highs", "highs-ds", "highs-ipm"):
            s = linprog(-f / sc, A_ub=A, b_ub=np.zeros(len(A)), A_eq=np.vstack([np.ones_like(q.x), q.x ** m - 1]), b_eq=[1, 0], bounds=(0, None), method=meth)
            if s.status == 0: break
        return None if s.status else (-s.fun * sc, -s.eqlin.marginals[1] * sc, np.maximum(-s.ineqlin.marginals, 0) * sc, s.x)

    def cert(q, m0, m1, eta, H, poly=None, lin=None, sq=None, gam_=None, brk=()):
        """m0 + m1 Y + sum eta H + poly + lin*om + sq*om^2 + gamma > 0 on [r,R]"""
        P = one * arb(m0) + Y * arb(float(m1))
        for e, h in zip(eta, H):
            if e > 0: P = P + h * arb(float(e))
        if poly: P = P + poly
        def g(x):
            s = P(x)
            if lin or sq:
                w = q.om(x)
                if lin: s = s + lin(x) * w
                if sq is not None: s = s + sq * w * w
            return s
        def gg(x):
            xi = x / q.c0 - 1; return g(x) + gam_[0] * xi * xi / (1 + gam_[1] * xi)
        if gam_ and q.steps:
            u = q.r
            for j in range(1, 62):
                v = q.c0 * (1 + arb(j) / 50) if j < 61 else q.R
                if v < u: continue
                if not v > u: return False
                if v > q.R or j == 61: v = q.R
                if not positive(lambda x: g(x) + arb(q.st[j - 1]) * q.sc, u, v): return False
                if v is q.R: return True
                u = v
        if gam_ and q.c0 < q.R: return positive(g, q.r, q.c0) and positive(gg, q.c0, q.R)
        return positive(g, q.r, q.R)

    def sup(q, poly=None, lin=None, f=None, rel=0.01, ab=1e-7, sq=None, tag=None):
        """upper bound for E(poly + lin*om - sq*om^2)"""
        o = q.lp(f)
        if o is None: return None
        for k in range(8):
            m0 = o[0] + (rel * abs(o[0]) + ab) * 2 ** k
            if q.cert(m0, o[1], o[2], q.H, poly=(poly * -1 if poly else None), lin=(lin * -1 if lin else None), sq=sq):
                if tag: q.rec[tag] = [m0, float(o[1]), [float(t) for t in o[2]]]
                return arb(m0)
        return None

    def nolaw(q, extra=None, H=None):
        """certificate that no law exists: sum eta_j H_j + m1 Y >= tau > 0 on [r, R], sum eta_j = 1  (dual of: minimise the largest violation)"""
        A = q.Hf if extra is None else np.vstack([q.Hf, extra]); H = H or q.H; K = len(q.x); sc = np.maximum(abs(A).max(1), 1e-9)
        s = linprog(np.r_[np.zeros(K), 1.0], A_ub=np.hstack([A / sc[:, None], -np.ones((len(A), 1))]), b_ub=np.zeros(len(A)), A_eq=np.vstack([np.r_[np.ones(K), 0], np.r_[q.x ** m - 1, 0]]), b_eq=[1, 0], bounds=[(0, None)] * K + [(None, None)], method="highs")
        if s.status or s.fun <= 0: return False
        for sg in (-1, 1):
            if q.cert(-s.fun / 2, sg * s.eqlin.marginals[1], np.maximum(-s.ineqlin.marginals, 0) / sc, H):
                q.rec["empty"] = [-s.fun / 2, float(sg * s.eqlin.marginals[1]), [float(t) for t in np.maximum(-s.ineqlin.marginals, 0) / sc]]; return True
        return False

    def setup(q):
        o = q.sup(poly=Xp(n) + one * -1, f=q.x ** n - 1, tag="N1")
        if o is None: return False
        q.N1 = min(float(up(1 + o)), float(q.Nb)); ahi = float(up(MN)) * min(1.0, q.N1 / float(lo(q.la.sqrt()))) * (1 + 1e-12); alo = float(lo(YMIN / q.sh)) * (1 - 1e-12)
        kh = float(lo((q.la / (n + 2)).sqrt() / q.Nb ** (arb(1) / n))) * (1 - 1e-12); 
        q.kh, q.ahi, q.alo = kh, ahi, alo; q.steps = q.la > 1.35; q.table(1.0)
        q.Bw = q.sup(lin=one * -1, f=-q.omf(q.x), tag="b"); b = q.sup(lin=one, f=q.omf(q.x), tag="b1")
        if q.Bw is None or b is None: return False
        b1 = arb(max(0.0, -float(up(b)))); q.Bl, q.B0 = q.Bw + b1, q.Bw * b1; return True                                      # b1 <= -E om <= Bw;  (E om)^2 <= -Bl E om - B0

    def table(q, infl):
        q.C, q.g1, q.g2, q.st = jensen(q.sl, q.kh, q.ahi, q.alo, infl, q.rel, float(up(q.R / q.slo)), float(lo(q.r / q.c0))); x = q.x / float(q.c0) * (1 - 1e-13); xi = np.maximum(x - 1, 0)
        q.gf = q.st[np.clip(np.floor(xi / .02 - 1e-9).astype(int), 0, 60)] if q.steps else q.g1 * xi ** 2 / (1 + q.g2 * xi)

    def U(q, cq, k2):
        z = Y + Q * -cq + one * -k2; return Y * Y * NU4 + z * z * (NU2 - NU4)

    def tangents(q, w0):
        """log v <= (m/n)(log N0 - 1 + E x^n/N0);  log(1 + w) <= log(1 + w0) + (w - w0)/(1 + w0),  w = E(C' U - gamma)"""
        N0 = arb((float(q.Na) + q.N1) / 2); q.w0 = float(w0); w0 = arb(w0); q.sc = 1 / (1 + w0); q.Ce = arb(q.C) * q.sc
        q.LV = Xp(n, 1 / N0) * (arb(m) / n) + one * (arb(m) / n * (N0.log() - 1) + (1 + w0).log() - w0 * q.sc)

    def choose(q, p, clog, extra=None, iters=12, const=0.0):
        """floating point choice of (c, k, c', k') by cutting planes: maximise the minimum over laws of E F"""
        x = q.x; w = q.omf(x); y = x ** m - 1; Qf = x ** (n + 2) - 1; gf = q.gf * F_(q.sc) - q.LV.f(x); C, B, n2, n4 = F_(q.Ce), F_(q.Bl), F_(NU2), F_(NU4); const += clog * L4 * F_(q.B0); a1, a2 = clog * (L4 - L2), C * (n2 - n4); W = []; best = (-1e9, p)
        for _ in range(iters):
            f = clog * (L4 * (w * w + B * w) - (L4 - L2) * (w - p[0] * Qf - p[1]) ** 2) - C * (n4 * y * y + (n2 - n4) * (y - p[2] * Qf - p[3]) ** 2) + gf + const; o = q.lp(-f, extra)
            if o is None: return None
            if -o[0] > best[0]: best = (-o[0], list(p))
            W.append(o[3]); P = np.array(W); M = lambda g: P @ g; c0 = M(clog * L4 * (w * w + B * w) - C * n4 * y * y + gf + const); A = [M(g) for g in (w * w, w, w * Qf, Qf, Qf * Qf, y * y, y, y * Qf)]
            vals = lambda z: c0 - a1 * (A[0] + z[0] ** 2 * A[4] + z[1] ** 2 - 2 * z[0] * A[2] - 2 * z[1] * A[1] + 2 * z[0] * z[1] * A[3]) - a2 * (A[5] + z[2] ** 2 * A[4] + z[3] ** 2 - 2 * z[2] * A[7] - 2 * z[3] * A[6] + 2 * z[2] * z[3] * A[3])
            sc = np.array([.01, .03, .1, .1]); u = 1 / max(1e-5, abs(vals(p)).max()); s = minimize(lambda z: -z[4], np.r_[np.array(p) / sc, vals(p).min() * u], constraints=[{"type": "ineq", "fun": lambda z: vals(z[:4] * sc) * u - z[4]}], method="SLSQP", options=dict(maxiter=200, ftol=1e-9)); p = list(s.x[:4] * sc); s.x[4] /= u
            if s.x[4] - best[0] < 1e-6 + 3e-3 * abs(s.x[4]): break
        return best

    def main(q, p, Tsplit=(1.0,)):
        """E F >= m > 0 in the cell; returns (status, smallest m, parameters)"""
        lv = lambda u: arb(m) / n * arb(q.N1).log() + (1 + u).log()                                        # log V <= lv(sup of C' E U)
        q.tangents(0.0); b = q.choose(p, 0.95 if q.la < 1.4 else .86); small = None
        if b is None: return ("nolaw" if q.nolaw() else "fail"), None, p
        p = b[1]
        for rnd in range(2):
            U = q.U(arb(p[2]), arb(p[3])) * arb(q.C); top = q.sup(poly=U, f=U.f(q.x), tag="T"); q.rec["Tp"] = [float(t) for t in p]
            if top is None: return "fail", None, p
            if rnd == 0:
                t = float(lv(top)); q.tangents(.85 * float(top)); b = q.choose(p, t / math.expm1(t))
                if b: p = b[1]
        c, k = arb(p[0]), arb(p[1]); z = Q * c + one * k; e = z * z * (L4 - L2) + one * (-L4 * q.B0); l = one * (-L4 * q.Bl) + z * (-2 * (L4 - L2)); w = q.omf(q.x)
        D1 = q.sup(poly=e, lin=l, f=e.f(q.x) + l.f(q.x) * w - L2 * w ** 2, sq=arb(L2), tag="D1"); q.rec.update(D1p=[float(p[0]), float(p[1])], C=q.C, g=[q.g1, q.g2], st=[float(t) for t in q.st], steps=bool(q.steps), a=[q.alo, q.ahi], final=[]); D1 = lo(-D1) if D1 is not None and -D1 > 0 else arb(0)                          # D >= D1
        T0 = 0.0
        for i, fr in enumerate(Tsplit):
            Tb = top * fr; H = q.H + [U + one * -Tb] + ([one * T0 + U * -1] if i else []); ex = np.array([h.f(q.x) for h in H[len(q.H):]]); t = lv(Tb); Dt = up(t.exp() - 1); q.tangents((float(T0) + float(Tb)) / 2 if i else .85 * float(Tb)); T0 = Tb
            if Dt < D1:
                small = 1.0 if small is None else small; q.rec["final"].append(["D1>DT", fr]); continue
            clog = arb(float((t - (1 + D1).log()) / (Dt - D1))) if Dt > D1 * arb("1.001") else 1 / (1 + Dt); al = min(lo((1 + D1).log() - clog * D1), lo((1 + Dt).log() - clog * Dt), key=float)     # log(1+D) >= al + clog D on [D1, Dt]
            b = q.choose(p, float(clog), ex, const=float(al))
            if b is None:
                if q.nolaw(ex, H): continue
                return "fail", None, p
            if b[0] <= 0: return "neg", b[0], p
            c, k, cq2, k22 = [arb(t) for t in b[1]]; z = Q * c + one * k; A = z * z * (-clog * (L4 - L2)) + q.U(cq2, k22) * -q.Ce + q.LV * -1 + one * (al + clog * L4 * q.B0); B = (z * 2 * (L4 - L2) + one * (L4 * q.Bl)) * clog
            f = (A.f(q.x) + B.f(q.x) * w + float(clog) * L2 * w ** 2 + q.gf * F_(q.sc)); o = q.lp(-f, ex); m0 = 0.4 * (-o[0])
            if m0 <= 0: return "neg", -o[0], p
            if not q.cert(-m0, o[1], o[2], H, poly=A, lin=B, sq=clog * L2, gam_=(arb(q.g1) * q.sc, arb(q.g2))): return "fail", m0, p
            small = m0 if small is None else min(small, m0); q.rec["final"].append(["F", fr, dict(clog=float(clog), al=float(al), sc=[(float(q.Na) + q.N1) / 2, q.w0], p=[float(t) for t in b[1]], m0=float(m0), m1=float(o[1]), eta=[float(t) for t in o[2]])])
        return ("ok" if small is not None else "nolaw"), small, p


JZ = {5: '3.8317', 6: '4.4934', 7: '5.1356', 8: '5.7634', 9: '6.3801', 10: '6.9879'}                       # lower bounds of the zeros j_{(n-3)/2,1}


def SI(k, b):
    """int_0^b sin^k"""
    if k == 0: return arb(b)
    if k == 1: return 1 - arb(b).cos()
    return (-arb(b).cos() * arb(b).sin() ** (k - 1) + (k - 1) * SI(k - 2, b)) / k


def region_one(l1, x0, s, sj, c, cq, kappa):
    """1 <= lam <= l1: F(x) >= kappa (x-1)^2, with the energy split at the level x0 (Section 6)"""
    q = Cell(1.0, l1); assert q.setup(); x0 = arb(x0); s, sj, c, cq = arb(s), arb(sj), arb(c), arb(cq); Q0, Y0, W0 = Q(x0), Y(x0), q.om(x0); xf = float(x0)
    BQ, BY, BS = q.farsup(Q, Q0, x0), q.farsup(Y, Y0, x0), q.farsup(None, None, x0)
    U = q.U(cq, arb(0)); v = q.sup(poly=U, f=U.f(q.x), tag="v"); v0 = float(v); top = up(arb(m) / n * arb(q.N1).log() + q.C * v); clog = lo(top / (top.exp() - 1))
    # Faber-Krahn: cap of S^{n-1} with measure >= BS
    b = 0.05
    while not SI(n - 2, arb(b)) / SI(n - 2, PI) > BS: b += 0.005
    LF = lo(sq(arb(JZ[n]) / b) - arb(m * (m - 1)) / 6)
    # kernel of R^2: c_n (1-t^2)^{-1/2}; sup R^2 yf <= c_n (BY/sin b0 + 2 Ymax int_0^{b0} (1/sin - 1/sin b0) dsigma)
    W1 = SI(n - 2, PI); cn = W1 / SI(n - 3, PI); Ym = Y(q.R) - Y0; kF = None
    for i in range(4, 78):
        b0 = arb(i) / 50; t = cn * (BY / b0.sin() + Ym * 2 / W1 * (SI(n - 3, b0) - SI(n - 2, b0) / b0.sin())); kF = t if kF is None or float(up(t)) < float(up(kF)) else kF
    d1 = (q.r1 / (q.r1 + 1)).sqrt(); Bw = q.Bw + d1 / m * BY; k1 = (1 + 1 / s) * D2 * BQ; C = arb(q.C); g1, g2 = arb(q.g1), arb(q.g2)

    def near(x):
        w = q.om(x); W = Y(x) * (d1 / m) - w
        return clog * (L4 * (sq(w) - Bw * W) - (L4 - L2) * (1 + s) * sq(w - c * Q(x))) - C * (1 + sj) * (NU4 * sq(Y(x)) + (NU2 - NU4) * (1 + s) * sq(Y(x) - cq * Q(x))) - VOL(x) - arb(kappa) * sq(x - 1)

    def gamma(x):
        xi = x / q.c0 - 1; return g1 * xi * xi / (1 + g2 * xi)

    def farr(x):
        w = q.om(x); Qf = Q(x) - Q0; Yf = Y(x) - Y0; W = Y(x) * (d1 / m) - W0
        return clog * (L4 * (sq(W0) - Bw * W) - (L4 - L2) * ((1 + s) * sq(W0 - c * Q0) + k1 * c * c * Qf) + LF * sq(w - W0)) - C * ((1 + sj) * (NU4 * sq(Y0) + (NU2 - NU4) * ((1 + s) * sq(Y0 - cq * Q0) + k1 * cq * cq * Qf)) + (1 + 1 / sj) * kF * Yf) + gamma(x) - VOL(x) - arb(kappa) * sq(x - 1)
    a, b1 = arb("0.97"), arb("1.03"); z = near(arb_series([arb(1), 1], 3)); assert z[0].contains(0) and z[1].contains(0)
    for i in range(40):
        X = (a + (b1 - a) * i / 40).union(a + (b1 - a) * (i + 1) / 40); assert near(arb_series([X, 1], 3))[2] > 0
    assert positive(near, q.r, a) and positive(lambda x: near(x) + (gamma(x) if q.c0 < b1 else 0), b1, x0) and positive(farr, x0, q.R)
    q.rec["region"] = dict(x0=float(x0), s=float(s), sj=float(sj), c=float(c), cq=float(cq), kappa=float(kappa), v=v0, C=q.C, g=[q.g1, q.g2], a=[q.alo, q.ahi]); LOG.append(q.rec)
    print("region I: lam in [1, %s]: F >= %s (x-1)^2 on [%.4f, %.4f]; x0 = %s, C' = %.4f, g = (%.3f, %.2f), c_log >= %.4f, E(Q-Q0)+ <= %.5f, E(y-y0)+ <= %.5f, sigma(rho>x0) <= %.6f, Faber-Krahn %.1f, kF %.5f"
          % (l1, kappa, float(q.r), float(q.R), xf, q.C, q.g1, q.g2, float(clog), float(BQ), float(BY), float(BS), float(LF), float(up(kF))), flush=True)


def farsup(q, P, P0, x0):
    """upper bound for E (P(x)-P0)_+ (P increasing), or for sigma(x > x0) if P is None"""
    xf = float(x0); f = np.where(q.x > (xf if P else xf - .012), (P.f(q.x) - F_(P0)) if P else 1.0, 0.0); o = q.lp(f)
    for k in range(9):
        m0 = o[0] * (1 + .02 * 2 ** k) + 1e-7 * 2 ** k; B = one * arb(m0) + Y * arb(float(o[1]))
        for e, h in zip(o[2], q.H):
            if e > 0: B = B + h * arb(float(e))
        G = B + (P * -1 + one * P0 if P else one * -1)
        if positive(B, q.r, x0) and positive(G, x0, q.R):
            q.rec.setdefault("far", []).append([m0, float(o[1]), [float(t) for t in o[2]]]); return arb(m0)
    raise ValueError


Cell.farsup = farsup


def main():
    t0 = time.time(); print("n = %d, M_n = %s, Y_min = %s" % (n, MN.str(7), YMIN.str(7)), flush=True)
    l1, par = {5: (1.01, (1.50, 0.20, 0.17, 0.026, 0.26, 0.25)), 6: (1.003, (1.30, 0.34, 0.29, 0.033, 0.374, 0.25))}[n]; region_one(l1, *par)
    lam, wd, p, tot, small, lmax = l1, 0.0006, [.028, -.001, .24, -.002], 0, 9.0, (n + 2) / 3
    while lam < lmax - 1e-12:
        lb = min(lam + wd, lmax); base = Cell(lam, lb, 1.0)
        if base.lp(base.x) is None:
            if base.nolaw(): print("  lam in [%.5f, %.5f]: no law" % (lam, lb), flush=True); LOG.append(base.rec); lam = lb; wd = min(.2, wd * 2); continue
            wd /= 2; continue
        N1 = base.sup(poly=Xp(n) + one * -1, f=base.x ** n - 1, tag="N1"); N1 = float(up(1 + N1)); base.rec["Ntop"] = N1; Nm = -base.lp(-base.x ** n)[0]; ok, cells = True, 0; N = 1.0; recs = []; step = (N1 - Nm) / (5 if lam < 1.4 else 6); pp = p; mn = 9.0
        while N < N1 - 1e-12 and ok:
            Nb = N1 if N1 - N < 1.2 * step else (max(N + step, Nm - 1e-4) if N < Nm - step else N + step); st, dep = None, 0
            while True:
                q = Cell(lam, lb, N, Nb)
                if q.lp(q.x) is None: st = "nolaw" if q.nolaw() else "fail"
                elif not q.setup(): st = "fail"
                else:
                    st, v, p2 = q.main(pp)
                    if st == "neg" or st == "fail": st, v, p2 = q.main(p2, (0.75, 0.88, 1.0))
                    if st == "ok": mn = min(mn, v); pp = p2
                if st in ("ok", "nolaw"): break
                dep += 1
                if dep > 3: ok = False; break
                Nb = (N + Nb) / 2
            cells += 1; N = Nb; recs.append(q.rec)
        if not ok:
            wd /= 2
            if wd < 2e-4: print("FAILED at lam = %.5f, N = %.5f: %s" % (lam, N, st)); return
            continue
        LOG.append(base.rec); LOG.extend(recs); tot += cells; small = min(small, mn); print("  lam in [%.5f, %.5f]: E rho^n in [1, %.5f], %d cells, E F >= %.5f   [%.0f s]" % (lam, lb, N1, cells, mn, time.time() - t0), flush=True); lam = lb; wd = min(wd * 1.5, .05)
    json.dump(LOG, open("p8_n%d_certificates.json" % n, "w"))
    print("ALL VERIFIED for n = %d: 1 <= lam <= %.4f; %d cells, smallest lower bound %.6f; %d intervals, %d Jensen tables, %.0f s" % (n, lmax, tot, small, CNT[0], len(CACHE), time.time() - t0))


if __name__ == "__main__":
    main()
