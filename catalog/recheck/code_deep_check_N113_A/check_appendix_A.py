# Curated by Paata Ivanisvili
"""Appendix A of arXiv:2612.41857v1: rigorous check of the three constants of Proposition 2.2
(.18933 in (i), 5 in (ii), 3.2 in (iii)).  Written from the printed text only.
Exact rational arithmetic for polynomials, Arb balls (python-flint) for everything else."""
import sys
from fractions import Fraction as Q
from math import comb
from flint import arb, ctx, fmpq
ctx.prec = 160
def A(q): q = Q(q); return arb(fmpq(q.numerator, q.denominator))
def ball(lo, hi): return A(lo).union(A(hi))
def ok(name, cond, info=""):
    print(("PASS " if cond else "FAIL ") + name, info); 
    if not cond: sys.exit(1)
# ---------------------------------------------------------------- polynomials (lists, increasing powers)
def pmul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] += a * b
    return r
def padd(*ps):
    r = [Q(0)] * max(map(len, ps))
    for p in ps:
        for i, a in enumerate(p): r[i] += a
    return r
def scal(c, p): return [Q(c) * a for a in p]
def der(p): return [i * a for i, a in enumerate(p)][1:]
def shift(p, s):                      # coefficients in powers of (x - s)
    n = len(p); r = [Q(0)] * n
    for i, a in enumerate(p):
        for k in range(i + 1): r[k] += a * comb(i, k) * Q(s) ** (i - k)
    return r
def bern(p, lo, hi):                  # Bernstein coefficients on [lo, hi] (scaled as in the text)
    c = shift(p, lo); d = len(c) - 1; h = Q(hi) - Q(lo); c = [a * h ** i for i, a in enumerate(c)]
    return [sum(comb(d - i, j - i) * c[i] for i in range(j + 1)) for j in range(d + 1)]
# ---------------------------------------------------------------- (iii): constant 3.2
p = [Q(x) for x in (972, -3977, -3750)]
ok("(iii) t in [-1,0]: 972-3977t-3750t^2 > 0 (concave, end points)", p[0] - p[1] + p[2] > 0 and p[0] > 0)
q = [Q(x) for x in (97200, 377980, -59432, -483078, 178482, 458223, 138750)]
ok("(iii) t in [0,1]: Bernstein coefficients > 0", min(bern(q, 0, 1)) > 0)
ok("(iii) t >= 1: coefficients in powers of t-1 > 0", min(shift(q, 1)) > 0)
# ---------------------------------------------------------------- (ii): constant 5
a1, b1, a2, b2, xk = Q("2.68"), Q("5.03"), Q("3.2335"), Q("3.8"), Q("0.45")
ok("(ii) weight continuous at .45", a1 + b1 * xk == a2 + b2 * xk)
def F0(x):                            # int_0^x w0^2
    x = Q(x)
    if x <= xk: return a1**2 * x + a1 * b1 * x**2 + b1**2 * x**3 / 3
    return F0(xk) + a2**2 * (x - xk) + a2 * b2 * (x**2 - xk**2) + b2**2 * (x**3 - xk**3) / 3
N = F0(1); ok("(ii) N = 3198570379/120000000", N == Q(3198570379, 120000000))
sN = A(N).sqrt()
kF = F0(xk) - (a2**2 * xk + a2 * b2 * xk**2 + b2**2 * xk**3 / 3)
def D(x, piece):                      # x an arb ball inside one piece
    lx = x.log()
    if piece == 1:                    # H continuous at .45
        Hk = A(a2) * A(xk).log() + A(b2 * (xk - 1))
        H0 = Hk + A(a1) * (lx - A(xk).log()) + A(b1) * (x - A(xk))
        G = (A(a1**2) + A(a1 * b1) * x + A(b1**2 / 3) * x * x) / A(N)
    else:
        H0 = A(a2) * lx + A(b2) * (x - 1)
        G = (A(kF) / x + A(a2**2) + A(a2 * b2) * x + A(b2**2 / 3) * x * x) / A(N)
    B0 = (x * x - 1) / 6 + 2 * (x - 1) / 3 - lx
    return 2 * H0 * H0 / A(N) - G + 1 + G.log() - 5 * B0
def xDp(x, piece):
    lx = x.log()
    if piece == 1:
        Hk = A(a2) * A(xk).log() + A(b2 * (xk - 1))
        H0 = Hk + A(a1) * (lx - A(xk).log()) + A(b1) * (x - A(xk)); w0 = A(a1) + A(b1) * x
        G = (A(a1**2) + A(a1 * b1) * x + A(b1**2 / 3) * x * x) / A(N)
    else:
        H0 = A(a2) * lx + A(b2) * (x - 1); w0 = A(a2) + A(b2) * x
        G = (A(kF) / x + A(a2**2) + A(a2 * b2) * x + A(b2**2 / 3) * x * x) / A(N)
    xG = w0 * w0 / A(N) - G
    return 4 * H0 * w0 / A(N) - xG + xG / G - 5 * (x * x / 3 + 2 * x / 3 - 1)
def positive_on(f, fp, lo, hi, piece, depth=0):
    """midpoint value minus (hi-lo) sup|x f'| / (2 lo) > 0, bisection otherwise; returns number of intervals"""
    mid = (lo + hi) / 2
    v = f(A(mid), piece); s = fp(ball(lo, hi), piece)
    bound = v - A(hi - lo) * abs(s) / A(2 * lo)
    if bound > 0: return 1
    if depth > 60: raise RuntimeError((lo, hi))
    r = (lo * hi) ; m = mid
    return positive_on(f, fp, lo, m, piece, depth + 1) + positive_on(f, fp, m, hi, piece, depth + 1)
e5 = Q(1, 10**5)
cnt = 0; x0 = e5
while x0 < xk:
    x1 = min(2 * x0, xk); cnt += positive_on(D, xDp, x0, x1, 1); x0 = x1
ok("(ii) D > 0 on [1e-5,.45]", True, f"{cnt} intervals")
cnt = positive_on(D, xDp, xk, Q("0.9"), 2)
ok("(ii) D > 0 on [.45,.90]", True, f"{cnt} intervals")
Hsmall = (A(a2) * A(xk).log() + A(b2 * (xk - 1)) + A(a1) * (A(e5).log() - A(xk).log()) + A(b1) * (A(e5) - A(xk))) / sN
ok("(ii) x D' < 0 on (0,1e-5]", 4 * A(a1) / sN * Hsmall + A((a1 + b1 * e5) ** 2 / a1**2) + 5 < 0)
V = [kF, a2**2, a2 * b2, b2**2 / 3]; w0 = [a2, b2]; X = [Q(0), Q(1)]
Fp = padd(scal(3, pmul(padd(pmul(X, der(V)), scal(-1, V)), padd(scal(N, X), scal(-1, V)))),
          scal(-5 * N, pmul(pmul([Q(-3), Q(2), Q(1)], X), V)))
W = scal(3 * N, pmul(pmul(X, V), w0))
S = padd(scal(4 / N, pmul(w0, pmul(W, W))), pmul(X, padd(pmul(der(Fp), W), scal(-1, pmul(Fp, der(W))))))
S = shift(S, Q("0.9"))
while S and S[-1] == 0: S.pop()
ok("(ii) x >= .90: derivative polynomial has positive coefficients in powers of x-.90", min(S) > 0, f"degree {len(S)-1}")
ok("(ii) D(1)=D'(1)=0 (exact: V(1)=N, F(1)=0)", sum(V) == N and sum(Fp) == 0)
# ---------------------------------------------------------------- (i): constant .18933
xs = [Q(s) for s in ("0", ".08", ".25", ".5", ".8", "1", "1.5", "2", "3", "4")]
ws = [Q(s) for s in (".254248", ".365123", ".476913", ".600668", ".729678", ".811045", "1.009007", "1.199330", "1.745", "2.205")]
C, d0, eta, extra = Q(".1389"), Q(".5848"), Q(".012247"), Q(".00783")
pc = []                               # pieces: (lo, hi, a, b)
for i in range(9):
    b = (ws[i + 1] - ws[i]) / (xs[i + 1] - xs[i]); pc.append([xs[i], xs[i + 1], ws[i] - b * xs[i], b])
pc[-1][1] = None
ok("(i) weight nondecreasing, all intercepts > 0 (H concave)", all(p[3] > 0 and p[2] > 0 for p in pc))
ks = []; Fv = Q(0)                    # G = a^2+ab x+b^2x^2/3 + k/x
for lo, hi, a, b in pc:
    ks.append(Fv - (a * a * lo + a * b * lo**2 + b * b * lo**3 / 3))
    if hi is not None: Fv = ks[-1] + a * a * hi + a * b * hi**2 + b * b * hi**3 / 3
gs = [None] * 9; i1 = 5               # H = g + a log x + b x, H(1)=0, continuity
gs[5] = -A(pc[5][3])
for i in range(6, 9): 
    x = pc[i][0]; gs[i] = gs[i-1] + A(pc[i-1][2] - pc[i][2]) * A(x).log() + A((pc[i-1][3] - pc[i][3]) * x)
for i in range(4, -1, -1):
    x = pc[i][1]; gs[i] = gs[i+1] + A(pc[i+1][2] - pc[i][2]) * A(x).log() + A((pc[i+1][3] - pc[i][3]) * x)
def J(x, i):
    a, b = pc[i][2], pc[i][3]; lx = x.log(); H = gs[i] + A(a) * lx + A(b) * x
    G = A(a * a) + A(a * b) * x + A(b * b / 3) * x * x + A(ks[i]) / x
    return A(C) * (x * x - 1) + A(d0) * (x - 1) - lx - H * H + G / 2 - A(eta) * H
def xJp(x, i):
    a, b = pc[i][2], pc[i][3]; H = gs[i] + A(a) * x.log() + A(b) * x; w = A(a) + A(b) * x
    G = A(a * a) + A(a * b) * x + A(b * b / 3) * x * x + A(ks[i]) / x
    return 2 * A(C) * x * x + A(d0) * x - 1 - (2 * H + A(eta)) * w + (w * w - G) / 2
f = lambda x, i: A(Q(".1815")) - J(x, i)
cnt = 0; e6 = Q(1, 10**6); best = None
for i, (lo, hi, a, b) in enumerate(pc):
    x0 = max(lo, e6); end = hi if hi is not None else Q(100)
    while x0 < end:
        x1 = min(2 * x0, end); cnt += positive_on(f, xJp, x0, x1, i); x0 = x1
ok("(i) J < .1815 on [1e-6,100]", True, f"{cnt} intervals")
ok("(i) x J' > 0 on (0,1e-6]", -2 * (gs[0] + A(pc[0][2]) * A(e6).log() + A(pc[0][3] * e6)) * A(ws[0]) - 1 - A(eta) * A(pc[0][2] + pc[0][3] * e6) > 0)
a, b = pc[8][2], pc[8][3]
c1 = 2 * gs[8] + A(eta) + 2 * A(a) * A(100).log() > 0
c2 = A(2 * C - 5 * b * b / 3 + (d0 + a * b / 2) / 100 + abs(ks[8]) / (2 * Q(100) ** 3)) < 0
ok("(i) J' < 0 for x >= 100", c1 and c2)
m0 = 1 / (6 * C)
v1 = A(m0).log() / 2 - Q(1, 2).numerator * arb(1) / 2 + A(3 * C)
r = ((A(d0) ** 2 + 8 * A(C)).sqrt() - A(d0)) / (4 * A(C))
v2 = r.log() - A(C) * (r * r - 1) - A(d0) * (r - 1)
s = A(m0).sqrt(); v3 = s.log() - A(C) * (s * s - 1) - A(d0) * (s - 1)
ok("(i) log(m^2+v/3)/2 <= C(m^2+v-1)+d0(m-1)+.00783", v1 < A(extra) and v2 < A(extra) and v3 < A(extra), f"{float(v1):.7f} {float(v2):.7f} {float(v3):.7f}")
ok("(i) .1815+.00783 = .18933", Q(".1815") + extra == Q(".18933"))
hG = (2 * arb.pi() * arb(1).exp()).log() / 2
ok("(i) log(2 pi e)/2-.18933 > 1.2296 and log(2 pi e)-2(1.2296) < .37868", hG - A(Q(".18933")) > A(Q("1.2296")) and 2 * hG - A(Q("2.4592")) < A(Q(".37868")))
import math
xs_ = [10 ** (-6 + 8 * i / 40000) for i in range(40001)]
def idx(x): return max(i for i in range(9) if float(pc[i][0]) <= x)
print("numerical sup J =", max((float(J(arb(x), idx(x))), x) for x in xs_[::20]))
print("ALL PASS")
