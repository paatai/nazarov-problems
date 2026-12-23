# Curated by Paata Ivanisvili
"""Second verification of the certificates in p8_n5_certificates.json (n = 5).  No code is shared with verify5.cpp and with search_n5.py.  Method: numpy interval arithmetic with outward rounding, mean value forms, bisection.  Constants are recomputed (mpmath, 30 digits) and rounded
in the safe direction.  The inequality (5.7) (and (6.2)) is checked in double precision with a safety margin.  Notation and numbers of
the paper "The eighth Busemann-Petty problem in dimensions five and six"."""
import json
import math
import sys
import numpy as np
import mpmath as mp

n, m = 5, 4
mp.mp.dps = 30
UP, DN = (lambda x: np.nextafter(x, np.inf)), (lambda x: np.nextafter(x, -np.inf))
hi = lambda x: float(x) * (1 + 1e-14) if x > 0 else float(x) * (1 - 1e-14)
lo = lambda x: float(x) * (1 - 1e-14) if x > 0 else float(x) * (1 + 1e-14)


class I:
    """arrays of intervals"""
    def __init__(s, a, b=None): s.a = np.asarray(a, float); s.b = s.a if b is None else np.asarray(b, float)
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(DN(s.a + o.a), UP(s.b + o.b))
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): return s + (-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o); p = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return I(DN(np.minimum.reduce(p)), UP(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def __truediv__(s, o):                                                             # o > 0
        o = o if isinstance(o, I) else I(o); assert (o.a > 0).all(); return s * I(DN(1 / o.b), UP(1 / o.a))
    def pw(s, k):                                                                      # s > 0
        if k == 0: return I(np.ones_like(s.a))
        return I(s.a ** k * (1 - 1e-14), s.b ** k * (1 + 1e-14))
    def sqrt(s): return I(DN(np.sqrt(s.a)), UP(np.sqrt(s.b)))


kap = lambda k: mp.pi ** (mp.mpf(k) / 2) / mp.gamma(mp.mpf(k) / 2 + 1)
ee = lambda p: mp.gamma(mp.mpf(p + 1) / 2) * mp.gamma(mp.mpf(n) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + p) / 2))
PHB = kap(n - 1) / (kap(n) * mp.sqrt(n + 2)); MN = n / mp.sqrt(2 * (n + 1) * (n + 2)) / PHB; YN = 1 / (mp.sqrt(12) * PHB)
PC, PJ = (1, 3, 4, 6, 8, 12, 20, 40), (1, 3, 4, 6, 8, 12)
CP = {p: mp.mpf(n + p) / n / ee(p) * mp.factorial(p) * mp.factorial(n) / mp.factorial(n + p) * (mp.mpf(n + 1) / 2) ** (mp.mpf(p) / 2) for p in PC}
n2, n4, l2, l4, d2 = mp.mpf(1) / 16, mp.mpf(9) / (16 * 36), 10, 28, 14
STAT, CAP = [0], 400000                                                             # CAP: give up (not verified) if more intervals are open


class Fn:
    """A(x) + B(x) w + S w^2 + g0 + gamma-part;  A, B: dict power -> float interval (pair)"""
    def __init__(s, A, B=None, S=0.0): s.A, s.B, s.S = A, B or {}, S


def add(P, k, c):
    c = c if isinstance(c, tuple) else (c, c); o = P.get(k, (0.0, 0.0)); P[k] = (float(DN(o[0] + c[0])), float(UP(o[1] + c[1])))


def iv(x): x = mp.mpf(x); return (lo(x), hi(x))


def ev(P, X, der=False):
    s = I(np.zeros_like(X.a))
    for k, c in P.items():
        if der:
            if k: s = s + I(c[0], c[1]) * float(k) * X.pw(k - 1)
        else: s = s + I(c[0], c[1]) * X.pw(k)
    return s


class Om:
    """om(x) = sqrt(r)[(2/3)(r+x)^{3/2} - 2 r (r+x)^{1/2}] - const"""
    def __init__(s, r): s.r = r; s.c = I(np.zeros(1)); s.c = s(I(np.ones(1)))
    def __call__(s, X): z = (X + s.r).sqrt(); return I(s.r).sqrt() * (z * z * z * I(DN(2 / 3), UP(2 / 3)) - z * (2 * s.r)) - s.c
    def d(s, X): return (X * X * s.r / (X + s.r)).sqrt()


def positive(F, om, u, v, extra=None, N0=400, name=""):
    """F > 0 on [u, v]; extra = (value, derivative) of a further function on intervals"""
    e = np.linspace(u, v, N0 + 1); a, b = e[:-1], e[1:]
    for depth in range(45):
        c = .5 * (a + b); X, C = I(a, b), I(c)

        def val(Z):
            s = ev(F.A, Z)
            if F.B or F.S:
                w = om(Z); s = s + ev(F.B, Z) * w + w * w * F.S
            return s + extra[0](Z) if extra else s
        dv = ev(F.A, X, True)
        if F.B or F.S: w = om(X); dv = dv + ev(F.B, X, True) * w + (ev(F.B, X) + w * (2 * F.S)) * om.d(X)
        if extra: dv = dv + extra[1](X)
        h = UP(.5 * (b - a)); low = val(C).a - UP(h * np.maximum(abs(dv.a), abs(dv.b))) * (1 + 1e-12); bad = ~(low > 0); STAT[0] += len(a)
        if not bad.any(): return True
        a, b, c = a[bad], b[bad], c[bad]; a, b = np.r_[a, c], np.r_[c, b]
        if len(a) > CAP: break
    print("NOT VERIFIED:", name, "near x =", a[:3]); return False


# ------------------------------------------------------------------ tables
TAU = np.linspace(0, 1, 5001)
def Ij(j): return sum(math.comb(m, i) * (-1) ** i * TAU ** i / (i + j + 1) for i in range(m + 1))
PHI = np.sqrt(Ij(2) / Ij(0)) / (2 * Ij(0)) / float(PHB) * (1 + 1e-12); CHI = np.sqrt(Ij(0) / Ij(2)) * (1 - 1e-12); PHI = np.maximum.accumulate(PHI)


def chi(y): i = np.searchsorted(PHI, y, side="right") - 1; return np.where(i >= 0, CHI[np.maximum(i, 0)], math.sqrt(3) * (1 - 1e-15))


def table_ok(C, g, st, steps, alo, ahi, sl, kh, seen={}):
    """(5.7) with P = 0: Gamma(a, max(H^(a), x)) <= C (a-1)^2 - gamma(x)"""
    key = (C, tuple(g), steps)
    if key in seen and all(z <= y for z, y in zip(seen[key][:2], (sl, kh))) and seen[key][2] >= ahi and seen[key][3] <= alo: return True
    e = np.unique(np.r_[np.linspace(alo, ahi, 5003), np.linspace(.93, 1.07, 9001), 1.0]); a, b = e[:-1], e[1:]; H = kh * chi(a * sl * (1 - 1e-12)); Gq = sum(j * b ** (j - 1) for j in range(1, n + 1)) / n * (1 + 1e-13)
    dmin = np.where((a <= 1) & (b >= 1), 0, np.minimum((a - 1) ** 2, (b - 1) ** 2)); ok = C > Gq[(H * b <= 1 + 1e-12)].max()

    def slack(x):
        z = np.maximum(H, x); big = z * a > 1 + 1e-12; E = np.where(z >= 1, a ** 6, b ** 6) * (1 - z) + (1 - z ** -5.) / 5
        s1 = C * dmin - E; s2 = (C - Gq) * dmin                                        # Gamma <= G always
        return np.where(big, np.maximum(s1, np.where(C > Gq, s2, -9)), s2).min() + 1e-11
    if steps: ok &= all(slack(1 + .02 * j if j else 0.0) >= c for j, c in enumerate(st))
    else:
        ok &= slack(0.0) >= 0; X0 = .02; sm = lambda x: min(3 * (1 - 3 / C) - 7 * x, (C - 3) / (1 + x) ** 2); xx = np.linspace(0, X0, 41)
        ok &= all(sm(q) >= g[0] / (1 + g[1] * p) for p, q in zip(xx[:-1], xx[1:])); xx = np.geomspace(X0, 1.7, 420)
        ok &= all(slack(1 + p) >= g[0] * q * q / (1 + g[1] * q) for p, q in zip(xx[:-1], xx[1:]))
    if ok: seen[key] = (sl, kh, ahi, alo)
    return bool(ok)


BB = np.linspace(0, 1, 6001); b1, b2 = BB[:-1], BB[1:]; c1, c2 = 1 - b2, 1 - b1
def Ib(p):
    f = [math.comb(p, j) * math.factorial(j) * math.factorial(m) / math.factorial(j + n) for j in range(p + 1)]
    return I((b1 ** (p + 1) / (p + 1) + c1 * sum(f[j] * b1 ** (p - j) * c1 ** j for j in range(p + 1))) * (1 - 1e-13), (b2 ** (p + 1) / (p + 1) + c2 * sum(f[j] * b2 ** (p - j) * c2 ** j for j in range(p + 1))) * (1 + 1e-13))
I0, I2 = Ib(0), Ib(2); PH = (I2 / I0).sqrt() / (2 * I0) * float(1 / PHB) * I(1 - 1e-13, 1 + 1e-13)
CJ = {}
for p in PJ:
    q2 = I2 / I0; q = q2.sqrt(); den = I(np.ones_like(b1))
    for _ in range(p): den = den * q
    CJ[p] = Ib(p) / I0 / den * float(1 / (ee(p) * n / (n + p) * mp.sqrt(n + 2) ** p)) * I(1 - 1e-13, 1 + 1e-13)


def joint_ok(p, K, s, seen={}):
    """is K a valid constant of Lemma 3.2(b) for all s <= s_max ?"""
    if (p, K) in seen and seen[p, K] >= s: return True
    for l in np.linspace(0, {1: 3, 3: 3, 4: 5, 6: 12, 8: 30, 12: 120}[p], 601):
        v = (CJ[p].b - l * PH.a).max() + l * s if p > 2 else (CJ[p].a + l * PH.a).min() - l * s
        if (v <= K if p > 2 else v >= K): seen[p, K] = s; return True
    print("joint constant not verified", p, K, s); return False


# ------------------------------------------------------------------ one cell
def cell(c):
    la, lb, Na, Nb = c["cell"]; Nb = Nb if Nb else hi(mp.sqrt(lb)); Nb = min(Nb, 9.0); r, R = lo(mp.sqrt(mp.mpf(3) * la / 7)), hi(mp.sqrt(mp.mpf(3) * lb)); om = Om(r); H = []

    def new(*t):
        P = {}
        for k, v in t: add(P, k, v if isinstance(v, tuple) else iv(v))
        H.append(P)
    new((7, R ** -2.), (5, -mp.mpf(lb) / R ** 2)); new((5, mp.mpf(la) / R ** 2), (7, -R ** -2.)); new((5, 1), (0, -Nb)); new((5, -1), (0, Na))
    for p in PC: new((5 + p, float(R) ** -p), (5, -CP[p] * mp.mpf(lb) ** (mp.mpf(p) / 2) / mp.mpf(R) ** p)) if p > 2 else new((5 + p, -float(R) ** -p), (5, CP[p] * mp.mpf(la) ** (mp.mpf(p) / 2) / mp.mpf(R) ** p))
    smax, ok = hi(mp.sqrt(lb) / Na), True
    if "K" in c:
        for p, K in zip(PJ, c["K"]):
            ok &= joint_ok(p, K, smax); new((5 + p, float(R) ** -p), (5, -K * mp.mpf(lb) ** (mp.mpf(p) / 2) / mp.mpf(R) ** p)) if p > 2 else new((5 + p, -float(R) ** -p), (5, K * mp.mpf(la) ** (mp.mpf(p) / 2) / mp.mpf(R) ** p))

    def comb(ct, H=H, sign=1):
        m0, m1, eta = ct; P = {}; add(P, 0, sign * m0); add(P, 4, m1); add(P, 0, -m1); assert len(eta) == len(H) and min(eta) >= 0
        for e, h in zip(eta, H):
            if e > 0:
                for k, v in h.items(): add(P, k, (DN(e * v[0]), UP(e * v[1])))
        return P

    def plus(P, *t):
        for k, v in t: add(P, k, v if isinstance(v, tuple) else iv(v))
        return P
    if "empty" in c: return ok and positive(Fn(comb(c["empty"])), om, r, R, name="empty %s" % c["cell"])

    def Upoly(cq, k2):                                                                 # nu4^2 y^2 + (nu2^2-nu4^2)(y - cq Q - k2)^2
        cq, k2, w = mp.mpf(cq), mp.mpf(k2), n2 - n4; z = {4: mp.mpf(1), 7: -cq, 0: cq - 1 - k2}; P = {8: n4, 4: -2 * n4, 0: n4}
        for i, u in z.items():
            for j, v in z.items(): P[i + j] = P.get(i + j, 0) + w * u * v
        return P

    def Wpoly(cc, k, bl, bb):                                                          # 28(om^2 + bl om + bb) - 18 (om - cc Q - k)^2
        cc, k = mp.mpf(cc), mp.mpf(k); z = {7: cc, 0: k - cc}; A = {0: mp.mpf(28) * bb}; B = {0: mp.mpf(28) * bl}
        for i, u in z.items():
            B[i] = B.get(i, 0) + 36 * u
            for j, v in z.items(): A[i + j] = A.get(i + j, 0) - 18 * u * v
        return A, B
    ok &= positive(Fn(plus(comb(c["N1"]), (5, -1), (0, 1 - mp.mpf(10) ** -12))), om, r, R, name="N1"); N1 = min(1 + c["N1"][0], Nb)
    if "Ntop" in c: return ok and c["Ntop"] >= 1 + c["N1"][0]                           # N <= Ntop for the whole interval of lambda
    ok &= positive(Fn(comb(c["b"]), {0: (1.0, 1.0)}), om, r, R, name="b") and positive(Fn(comb(c["b1"]), {0: (-1.0, -1.0)}), om, r, R, name="b1"); b, bp = c["b"][0], max(0.0, -c["b1"][0])
    if "region" in c: return ok and region(c, r, R, om, H, comb, plus, Upoly, N1, Nb, b)
    C, sl, kh = c["C"], max(1.0, lo(mp.sqrt(la) / Nb)), lo(mp.sqrt(mp.mpf(la) / 7) / mp.mpf(Nb) ** .2); ahi, alo = hi(MN * min(1, N1 / mp.sqrt(la))), lo(YN / smax)
    ok &= table_ok(C, c["g"], c["st"], c["steps"], alo, ahi, sl, kh); UT = Upoly(*c["Tp"][2:]); T = c["T"][0]; ok &= positive(Fn(plus(comb(c["T"]), *[(k, -C * v) for k, v in UT.items()])), om, r, R, name="T")
    A, B = Wpoly(*c["D1p"], b + bp, b * bp); D1 = max(0.0, -c["D1"][0]) if "D1" in c else 0.0
    if "D1" in c: ok &= positive(Fn(plus(comb(c["D1"]), *A.items()), {k: iv(v) for k, v in B.items()}, 10.0), om, r, R, name="D1")
    T0 = 0.0; frs = [f[1] for f in c["final"]]
    for i, f in enumerate(c["final"]):
        Tb = T * f[1] * (1 + 1e-15); Dt = hi(mp.exp(mp.mpf(4) / 5 * mp.log(N1) + mp.log(1 + Tb)) - 1)
        if f[0] == "D1>DT": ok &= D1 > Dt; T0 = Tb; continue
        q = f[2]; th, al, N0, w0 = q["clog"], q["al"], mp.mpf(q["sc"][0]), mp.mpf(q["sc"][1]); al -= 1e-13; ok &= th > 0 and all(mp.log(1 + mp.mpf(D)) >= al + mp.mpf(th) * D for D in (D1, Dt)); s = 1 / (1 + w0); HH = list(H)
        if len(q["eta"]) > len(H):
            P = {}; plus(P, *[(k, C * v) for k, v in UT.items()], (0, -Tb)); HH.append(P)
        if len(q["eta"]) > len(H) + 1:
            P = {}; plus(P, *[(k, -C * v) for k, v in UT.items()], (0, T0)); HH.append(P)
        T0 = Tb; A, B = Wpoly(q["p"][0], q["p"][1], b + bp, b * bp); P = comb([q["m0"], q["m1"], q["eta"]], HH, -1); plus(P, *[(k, th * v) for k, v in A.items()], (0, al))
        plus(P, (5, -mp.mpf(4) / 5 / N0), (0, -mp.mpf(4) / 5 * (mp.log(N0) - 1) - mp.log(1 + w0) + w0 * s), *[(k, -C * s * v) for k, v in Upoly(*q["p"][2:]).items()]); BB_ = {k: iv(th * v) for k, v in B.items()}; c0 = hi(mp.mpf(Nb) ** .2); s_ = lo(s)
        if c["steps"]:
            pts = [r] + [t for t in (c0 * (1 + .02 * j) for j in range(1, 61)) if r < t < R] + [R]
            for u, v in zip(pts[:-1], pts[1:]):
                j = max(0, int(math.floor((u / c0 - 1) / .02 + 1e-9))); PP = dict(P); add(PP, 0, lo(mp.mpf(c["st"][min(j, 60)]) * s_)); ok &= positive(Fn(PP, BB_, 10 * th), om, u, v, N0=40, name="F")
        else:
            g1, g2 = c["g"][0] * s_, c["g"][1]; ok &= positive(Fn(P, BB_, 10 * th), om, r, min(c0, R), name="F") and (c0 >= R or positive(Fn(P, BB_, 10 * th), om, c0, R, gam(g1, g2, c0), name="F"))
    return bool(ok)


def gam(g1, g2, c0):
    xi = lambda X: I(np.maximum((X / c0 - 1.0).a, 0), np.maximum((X / c0 - 1.0).b, 0))
    return (lambda X: (lambda z: z * z * g1 / (z * g2 + 1.0))(xi(X)), lambda X: (lambda z: z * g1 * (z * g2 + 2.0) / ((z * g2 + 1.0) * (z * g2 + 1.0)))(xi(X)))


def region(c, r, R, om, H, comb, plus, Upoly, N1, Nb, b):
    """Section 6"""
    g = c["region"]; x0, s, sj, cc, cq, kp, C = g["x0"], g["s"], g["sj"], g["c"], g["cq"], g["kappa"], g["C"]; Q0, y0 = x0 ** 7 - 1, x0 ** 4 - 1; ok = True
    for ct, (k, q0) in zip(c["far"], ((7, Q0), (4, y0), (0, None))):
        P = comb(ct); ok &= positive(Fn(P), om, r, x0 * (1 + 1e-12), name="far0") and positive(Fn(plus(dict(P), (k, -1), (0, 1 + q0)) if k else plus(dict(P), (0, -1))), om, x0 * (1 - 1e-12), R, name="far1")
    BQ, By, Bs = [ct[0] for ct in c["far"]]; w0i = om(I(np.array([x0]))); w0 = float(w0i.a[0]); d1 = hi(mp.sqrt(mp.mpf(r) / (1 + r))) / 4; b1 = b + d1 * By * (1 + 1e-12)
    ok &= positive(Fn(plus(comb(c["v"]), *[(k, -v) for k, v in Upoly(cq, 0).items()])), om, r, R, name="v"); T = C * c["v"][0]; L = mp.mpf(4) / 5 * mp.log(N1) + T; th = lo(L / (mp.exp(L) - 1))
    ok &= table_ok(C, g["g"], None, False, lo(YN / mp.sqrt(mp.mpf(c["cell"][1]))), hi(MN * min(1, N1)), 1.0, lo(mp.sqrt(mp.mpf(1) / 7) / mp.mpf(Nb) ** .2))
    be = mp.findroot(lambda t: (2 - 3 * mp.cos(t) + mp.cos(t) ** 3) / 4 - Bs * (1 + mp.mpf(10) ** -9), .3); Lam = lo((mp.mpf("3.8317") / be) ** 2 - 2)
    cn = 8 / (3 * mp.pi); kf = hi(min(cn * (By / mp.sin(t) + (mp.mpf(R) ** 4 - 1 - y0) * mp.mpf(3) / 2 * (mp.quad(lambda z: mp.sin(z) ** 2, [0, t]) - mp.quad(lambda z: mp.sin(z) ** 3, [0, t]) / mp.sin(t))) for t in mp.linspace(.1, 1.5, 57)) * (1 + mp.mpf(10) ** -9)); k1 = (1 + 1 / s) * 14 * BQ; c0 = hi(mp.mpf(Nb) ** .2); G = gam(g["g"][0], g["g"][1], c0)
    n2_, n4_ = float(n2), float(n4)

    def F(X, far):
        w, y, Qx = om(X), X.pw(4) - 1.0, X.pw(7) - 1.0; v = (X.pw(5) * 4.0 - X.pw(4) * 5.0 + 1.0) * I(DN(.2), UP(.2)); W0 = I(w0i.a, w0i.b)
        if not far:
            z, z2 = w - Qx * cc, y - Qx * cq; f = (w * w * 28.0 - (y * d1 - w) * (28 * b1) - z * z * (18 * (1 + s))) * th - (y * y * n4_ + z2 * z2 * ((n2_ - n4_) * (1 + s))) * (C * (1 + sj))
        else:
            Qf, yf, z, z2, wf = Qx - Q0, y - y0, W0 - cc * Q0, y0 - cq * Q0, w - W0
            f = (W0 * W0 * 28.0 - (y * d1 - W0) * (28 * b1) - z * z * (18 * (1 + s)) - Qf * (18 * k1 * cc * cc) + wf * wf * Lam) * th - (I(y0) * y0 * n4_ + (I(z2) * z2 * (1 + s) + Qf * (k1 * cq * cq)) * (n2_ - n4_)) * (C * (1 + sj)) - yf * (C * (1 + 1 / sj) * kf)
        return f - v - (X - 1.0) * (X - 1.0) * kp + (I(np.where(X.a >= c0, G[0](X).a, 0.0), np.where(X.b >= c0, G[0](X).b, 0.0)))

    def low(u, v, far, N0=4000):
        e = np.linspace(u, v, N0 + 1); a, b = e[:-1], e[1:]
        for _ in range(40):
            bad = ~(F(I(a, b), far).a > 0); STAT[0] += len(a)
            if not bad.any(): return True
            a, b = a[bad], b[bad]; c = .5 * (a + b); a, b = np.r_[a, c], np.r_[c, b]
            if len(a) > 5 * CAP: return False
        return False
    ok &= low(r, .98, False) and low(1.02, x0, False) and low(x0, R, True)
    # near 1: F(1) = F'(1) = 0 (exactly, by construction); F'' > 0 on [.98, 1.02], without the term gamma >= 0
    e = np.linspace(.98, 1.02, 401); X = I(e[:-1], e[1:]); w, w1 = om(X), om.d(X); w2 = (I(DN(np.full(400, r / 2))) * X * (X + 2 * r) / ((X + r) * (X + r))) / w1; y, y1, y2 = X.pw(4) - 1., X.pw(3) * 4., X.pw(2) * 12.; q0, q1, q2 = X.pw(7) - 1., X.pw(6) * 7., X.pw(5) * 42.
    sq2 = lambda f, f1, f2: (f1 * f1 + f * f2) * 2.0
    D2F = (sq2(w, w1, w2) * 28.0 - (y2 * d1 - w2) * (28 * b1) - sq2(w - q0 * cc, w1 - q1 * cc, w2 - q2 * cc) * (18 * (1 + s))) * th - (sq2(y, y1, y2) * n4_ + sq2(y - q0 * cq, y1 - q1 * cq, y2 - q2 * cq) * ((n2_ - n4_) * (1 + s))) * (C * (1 + sj)) - (X.pw(3) * 80. - X.pw(2) * 60.) * I(DN(.2), UP(.2)) - 2 * kp
    ok &= bool((D2F.a > 0).all()); print("region I: lam <= %s, F >= %s (x-1)^2: %s (Lambda = %.1f, kappa_f = %.5f, theta = %.5f, min F''/2 near 1: %.3f)" % (c["cell"][1], kp, ok, Lam, kf, th, D2F.a.min() / 2)); return ok


if __name__ == "__main__":
    L = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "p8_n5_certificates.json")); good = 0; cover, top = {}, {}
    for c in L:
        k = cell(c); good += k; key = tuple(c["cell"][:2])
        if not k: print("FAILED", c["cell"])
        if "Ntop" in c: top[key] = c["Ntop"]
        elif c["cell"][3] is None: cover[key] = None                                    # region I, or no body at all
        else: cover.setdefault(key, []).append(tuple(c["cell"][2:]))
    ks = sorted(cover); full = ks[0][0] == 1.0 and ks[-1][1] >= 7 / 3 - 1e-12 and all(p[1] >= q[0] for p, q in zip(ks[:-1], ks[1:]))
    for k in ks:
        if cover[k]: v = sorted(cover[k]); full &= v[0][0] == 1.0 and all(p[1] >= q[0] for p, q in zip(v[:-1], v[1:])) and v[-1][1] >= top[k]
    print("%d of %d entries verified; the cells cover 1 <= lambda <= 7/3 and all N: %s; %d interval evaluations" % (good, len(L), full, STAT[0]))
