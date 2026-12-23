# Curated by Paata Ivanisvili
"""Rigorous part of the proof of Theorem B for n = 4 (Problem 8 of Busemann and Petty).  Notation of constructor_A.md, Sections 3-6.

The law P of x = rho(w) on [r, R] satisfies, with lam = E x^{n+2}/E x^n,
   E x^{n-1} = 1;   E(x^{n+2} - lam x^n) = 0;   E x^{n+p} <= c_p lam^{p/2} E x^n (p > 2),  >= (0 < p < 2);   r^2 = 3 lam/(n+2), R^2 = (n+1) lam/2.
For lam in a cell [la, lb] every statement  "E f <= m0"  is proved by a certificate
   f(x) <= m0 + m1 (x^{n-1}-1) + sum_j eta_j H_j(x)   for all x in [r(la), R(lb)],   eta_j >= 0,  E H_j <= 0 for all lam in the cell.
The multipliers come from a linear program in floating point; the inequality is then verified in ball arithmetic (python-flint) by adaptive
subdivision with first order Taylor forms.  Only the ball arithmetic counts for the proof.
"""
import json
import math
import sys
import time
import numpy as np
from flint import arb, arb_series, ctx
from scipy.optimize import linprog, minimize

ctx.prec = 80
N = 4
PS = (1, 3, 4, 6, 8, 12, 20, 40)
PI = arb.pi()


def gam(num2):
    """Gamma(num2/2)"""
    return (arb(num2) / 2).gamma()


def up(x):
    return arb(x.upper())


def lo(x):
    return arb(x.lower())


def c_p(n, p):
    es = gam(p + 1) * gam(n) / (gam(1) * gam(n + p))                                 # E |s|^p on S^{n-1}
    return (arb(n + p) / n) / es * arb(math.factorial(p) * math.factorial(n)) / arb(math.factorial(n + p)) * (arb(n + 1) / 2) ** (arb(p) / 2)


kap = lambda n: PI ** (arb(n) / 2) / gam(n + 2)
MN = kap(N) / kap(N - 1) * arb(N) / arb(2 * (N + 1)).sqrt()                            # a <= MN * E rho^n / sqrt(lam)
L2, L4 = 2 * N, 4 * (N + 2)
NU2, NU4 = arb(1) / (N - 1) ** 2, arb(9) / ((N - 1) ** 2 * (N + 1) ** 2)
CP = {p: c_p(N, p) for p in PS}


class Cell:
    def __init__(q, la, lb):
        q.la, q.lb, q.log = arb(la), arb(lb), []                                       # log: certificates in the order E rho^n - 1, U, -omega
        q.r = lo((3 * q.la / (N + 2)).sqrt())                                          # r0 <= r(lam) for lam in the cell
        q.R = up((arb(N + 1) * q.lb / 2).sqrt())
        q.w1 = q.om0(arb(1))
        a, b = float(q.r), float(q.R)
        q.x = np.unique(np.r_[a, np.linspace(a, b, 700), np.linspace(max(a, .9), 1.1, 101), 1.0, b])
        q.x = q.x[(q.x >= a) & (q.x <= b)]
        q.Hf = np.array([q.H(j, q.x, True) for j in range(len(PS) + 2)])

    # ---- functions of x, valid for floats (numpy) and for balls / power series
    def om0(q, x, fl=False):
        """primitive of sqrt(r x/(r+x))   (n = 4)"""
        if fl:
            r = float(q.r); return math.sqrt(r) * (np.sqrt(x * (r + x)) - r * np.log((np.sqrt(x) + np.sqrt(x + r)) / math.sqrt(r)))
        r = q.r; return r.sqrt() * ((x * (x + r)).sqrt() - r * ((x.sqrt() + (x + r).sqrt()) / r.sqrt()).log())

    def om(q, x, fl=False):
        return q.om0(x, fl) - (float(q.w1) if fl else q.w1)

    def H(q, j, x, fl=False):
        """functions with E H_j <= 0 for every lam in the cell"""
        f = float if fl else (lambda t: t)
        R = f(q.R)
        if j == 0: return (x ** (N + 2) - f(q.lb) * x ** N) / R ** 2
        if j == 1: return (f(q.la) * x ** N - x ** (N + 2)) / R ** 2
        p = PS[j - 2]
        if p > 2: return x ** N * ((x / R) ** p - f(up(CP[p] * q.lb ** (arb(p) / 2) / q.R ** p)))
        return x ** N * (f(lo(CP[p] * q.la ** (arb(p) / 2) / q.R ** p)) - (x / R) ** p)

    # ---- certificates
    def lp(q, f):
        """max E f over the laws; returns value and multipliers (m1, eta)"""
        sc = max(1e-9, abs(f).max())
        res = linprog(-f / sc, A_ub=q.Hf, b_ub=np.zeros(len(q.Hf)), A_eq=np.vstack([np.ones_like(q.x), q.x ** (N - 1) - 1]), b_eq=[1, 0], bounds=(0, None), method="highs")
        if res.status != 0: return None
        return -res.fun * sc, -res.eqlin.marginals[1] * sc, np.maximum(-res.ineqlin.marginals, 0) * sc, res.x

    def certify(q, fun, m0, m1, eta):
        """proves fun(x) <= m0 + m1(x^{n-1}-1) + sum eta_j H_j(x) on [r, R]"""
        m0, m1 = arb(m0), arb(float(m1)); idx = [j for j in range(len(eta)) if eta[j] > 0]; et = [arb(float(eta[j])) for j in idx]

        def g(x):
            s = m0 + m1 * (x ** (N - 1) - 1) - fun(x)
            for j, e in zip(idx, et): s = s + e * q.H(j, x)
            return s
        return positive(g, q.r, q.R)

    def sup(q, fun, funf, rel=0.01, ab=1e-6):
        """rigorous upper bound for sup E fun"""
        o = q.lp(funf(q.x))
        if o is None: return None
        for k in range(6):
            m0 = o[0] + (rel * abs(o[0]) + ab) * 2 ** k
            if q.certify(fun, m0, o[1], o[2]): q.log.append([m0, float(o[1])] + [float(e) for e in o[2]]); return arb(m0)
        return None


COUNT = [0]
NOLAW, DATA, REG = [], [], {}


def positive(g, a, b, depth=0):
    """g > 0 on [a, b] (adaptive subdivision)"""
    stack = [(float(a), float(b), 0)]
    first, last = arb(a.lower()), arb(b.upper())
    while stack:
        u, v, d = stack.pop()
        U = first if u == float(a) else arb(u); V = last if v == float(b) else arb(v)
        X = U.union(V); m = arb((u + v) / 2); COUNT[0] += 1
        s = g(arb_series([X, 1], 2))
        val = g(m) + s[1] * (X - m)
        if s[0] > 0 or val > 0: continue
        if d > 30 or v - u < 1e-9: return False
        w = (u + v) / 2; stack.append((u, w, d + 1)); stack.append((w, v, d + 1))
    return True


def prepare(q, par):
    """bounds that are common to both regions: E rho^n, C_J, v, c_log, B_w"""
    c, k1, cq, k2 = [arb(float(t)) for t in par]
    N1 = q.sup(lambda x: x ** N - 1, lambda x: x ** N - 1)
    if N1 is None: return None
    q.N1 = 1 + N1
    q.amax = up(MN * q.N1 / q.la.sqrt()); q.amax = q.amax if q.amax < MN else up(MN)
    q.CJ = up(sum(j * q.amax ** (j - 1) for j in range(1, N + 1)) / N)
    Uy = lambda x: NU4 * (x ** (N - 1) - 1) ** 2 + (NU2 - NU4) * (x ** (N - 1) - 1 - cq * (x ** (N + 2) - 1) - k2) ** 2
    Uyf = lambda x: float(NU4) * (x ** (N - 1) - 1) ** 2 + float(NU2 - NU4) * (x ** (N - 1) - 1 - float(cq) * (x ** (N + 2) - 1) - float(k2)) ** 2
    v = q.sup(Uy, Uyf)
    if v is None: return None
    q.top = up(arb(N - 1) / N * q.N1.log() + q.CJ * v)
    q.clog = lo(q.top / (q.top.exp() - 1)) if q.top > 1e-12 else arb("0.999")
    Bw = q.sup(lambda x: -q.om(x), lambda x: -q.om(x, True))
    if Bw is None: return None
    q.Bw = Bw; q.Uy, q.Uyf = Uy, Uyf; q.par = (c, k1, cq, k2)
    return True


def vol(x):
    return (arb(N - 1) * (x ** N - 1) - N * (x ** (N - 1) - 1)) / N


def main_cell(la, lb, par):
    """region II: E F >= m0 > 0"""
    q = Cell(la, lb)
    if q.lp(q.x) is None: return q, "infeasible"
    if prepare(q, par) is None: return q, "no bound"
    c, k1, cq, k2 = q.par
    F = lambda x: q.clog * (L4 * (q.om(x) ** 2 + q.Bw * q.om(x)) - (L4 - L2) * (q.om(x) - c * (x ** (N + 2) - 1) - k1) ** 2) - q.CJ * q.Uy(x) - vol(x)
    Ff = lambda x: float(q.clog) * (L4 * (q.om(x, True) ** 2 + float(q.Bw) * q.om(x, True)) - (L4 - L2) * (q.om(x, True) - float(c) * (x ** (N + 2) - 1) - float(k1)) ** 2) \
        - float(q.CJ) * q.Uyf(x) - ((N - 1) * (x ** N - 1) - N * (x ** (N - 1) - 1)) / N
    o = q.lp(-Ff(q.x))
    if o is None: return q, "infeasible"
    q.val = -o[0]
    if q.val <= 0: return q, "not positive"
    q.m0 = 0.4 * q.val                                                              # certificate:  -F <= -m0 + ...
    q.log.append([-q.m0, float(o[1])] + [float(e) for e in o[2]])
    return q, ("ok" if q.certify(lambda x: -F(x), -q.m0, o[1], o[2]) else "certificate failed")


def region_one(l1, c, cq, kappa):
    """region I, 1 <= lam <= l1: F(x) >= kappa (x-1)^2 pointwise (k1 = k2 = 0)"""
    q = Cell(1.0, l1)
    assert prepare(q, (c, 0.0, cq, 0.0))
    c, _, cq, _ = q.par
    dw = (q.r / (q.r + 1)).sqrt()                                                   # omega'(1)
    W = lambda x: dw / (N - 1) * (x ** (N - 1) - 1) - q.om(x)
    F = lambda x: q.clog * (L4 * (q.om(x) ** 2 - q.Bw * W(x)) - (L4 - L2) * (q.om(x) - c * (x ** (N + 2) - 1)) ** 2) - q.CJ * q.Uy(x) - vol(x) - arb(kappa) * (x - 1) ** 2
    a, b = arb("0.96"), arb("1.04")
    # F(1) = F'(1) = 0 exactly; F'' > 0 on [0.96, 1.04]
    s = F(arb_series([arb(1), 1], 3)); assert s[0].contains(0) and s[1].contains(0)
    m = 40
    for i in range(m):
        X = (a + (b - a) * i / m).union(a + (b - a) * (i + 1) / m)
        assert F(arb_series([X, 1], 3))[2] > 0, i
    assert positive(F, q.r, a) and positive(F, b, q.R)
    REG.update(l1=l1, par=[float(c), 0.0, float(cq), 0.0], cert=q.log)
    print("region I: lam in [1, %s]: F >= %s (x-1)^2 on [%.4f, %.4f]; C_J <= %.4f, c_log >= %.4f, B_w <= %.5f, E rho^n <= %.5f" % (l1, kappa, float(q.r), float(q.R), float(q.CJ), float(q.clog), float(q.Bw), float(q.N1)))


def params(lam):
    t = np.array([1.005, 1.04, 1.1, 1.16, 1.25, 1.35, 1.45, 1.55, 1.65, 1.72])
    A = np.array([[.0266, -.0003, .2008, -.0012], [.0275, -.0026, .2042, -.0097], [.0274, -.0067, .2023, -.0243], [.0272, -.0108, .1996, -.0387], [.0260, -.0167, .1918, -.0589],
                  [.0257, -.0253, .1854, -.0820], [.0245, -.0329, .1765, -.1024], [.0230, -.0393, .1670, -.1202], [.0210, -.0431, .1570, -.1345], [.0200, -.0430, .1530, -.1420]])
    return [float(np.interp(lam, t, A[:, i])) for i in range(4)]


def no_law(la, lb):
    """proves that no law exists for lam in [la, lb]: 0 <= -1 + m1 y + sum eta H"""
    q = Cell(la, lb); n = len(q.Hf)
    # find m1, eta >= 0 with  m1 y + sum eta H >= 1 on the grid (then E of the left side is <= 0, a contradiction)
    A = -np.vstack([q.x ** (N - 1) - 1, -(q.x ** (N - 1) - 1), q.Hf]).T
    res = linprog(np.ones(n + 2), A_ub=A, b_ub=-1.02 * np.ones(len(q.x)), bounds=(0, None), method="highs")
    if res.status != 0: return False
    NOLAW.append([float(la), float(lb), float(res.x[0] - res.x[1])] + [float(e) for e in res.x[2:]])
    return q.certify(lambda x: arb(0) * x, -1.0, res.x[0] - res.x[1], res.x[2:])


def main():
    t0 = time.time(); assert MN < arb("1.4903")
    print("n = %d, M_n = %s, c_p: %s" % (N, MN.str(8), ", ".join("%d: %s" % (p, CP[p].str(6)) for p in PS)))
    l1 = 1.02
    region_one(l1, 0.0266, 0.2008, 0.5)
    lam, w, cells, small = l1, 0.002, 0, None
    lmax = (N + 2) / 3.0                                                             # lam <= (n+2)/3 because rho >= r and E rho^{n-1} = 1
    while lam < lmax:
        while True:
            lb = min(lam + w, lmax); q, msg = main_cell(lam, lb, params((lam + lb) / 2))
            if msg == "ok": break
            if msg == "infeasible":
                if no_law(lam, lb): msg = "no law"; break
            w /= 2
            if w < 1e-6: print("FAILED at lam =", lam, msg); return
        cells += 1
        if msg == "ok": DATA.append(dict(la=float(lam), lb=float(lb), par=params((lam + lb) / 2), cert=q.log))
        if msg == "ok" and (small is None or q.m0 < small[0]): small = (q.m0, lam)
        print("  cell %d: lam in [%.5f, %.5f]: %s%s" % (cells, lam, lb, msg, "" if msg == "no law" else ", E F >= %.5f (LP %.5f), C_J %.3f, c_log %.4f" % (q.m0, q.val, float(q.CJ), float(q.clog))), flush=True)
        lam = lb; w = min(w * (1.5 if msg == "ok" else 2.5), 0.05 if msg == "ok" else 0.1)
    print("ALL VERIFIED for n = %d: lam in [1, %.4f], %d cells, smallest m0 = %.6f at lam = %.4f; %d intervals, %.0f s" % (N, lmax, cells, small[0], small[1], COUNT[0], time.time() - t0))
    json.dump(dict(comment="Curated by Paata Ivanisvili", n=N, p=PS, region1=REG, cells=DATA, nolaw=NOLAW), open("p8_n4_certificates.json", "w"))


if __name__ == "__main__":
    main()
