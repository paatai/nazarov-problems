# Curated by Paata Ivanisvili
# Hostile audit of Theorem L2, last step. Independent rigorous check in ball arithmetic (python-flint, 80 bits), adaptive bisection.
# Variables: d = |E| in [0.75,0.87], beta = B/d in [0,1], h = g/(1-d) in [0,1];  B = beta d, A = (1-beta) d, g = h(1-d), a = (1-h)(1-d), b = a+A.
# Claim: max(D1,D2,LS) > 0 everywhere, where
#   D1 = log(4/d) - phi(A/b), D2 = log(4/d) - phi(B), LS = sigma(d) - (1-(2/pi)asin sqrt X) gamma,
#   phi(r) = 2log((1+sqrt(1-r))/sqrt r), sigma(d) = log4 - 2log(1+sqrt(1-d)), X = B a/((1-B)(1-a)), gamma = arccosh(1+2g/d).
# Lower bounds on a box: only the following elementary monotonicity is used (proved in the report):
#   phi decreasing; A/b = N/(N+a), N=(1-beta)d, a=(1-h)(1-d); X increasing in B and in a; gamma increasing in g/d; sigma increasing in d.
from flint import arb, ctx
import sys
ctx.prec = 80
Q = lambda p, q=1: arb(p) / arb(q)
LOG4 = arb(4).log(); PI = arb.pi()
def phi(r):  # r a positive ball <= 1
    s = 1 - r
    s = s if s > 0 else arb(0).union(s.abs_upper())
    return 2 * ((1 + s.sqrt()) / r.sqrt()).log()
def lower(d0, d1, b0, b1, h0, h1):
    """guaranteed lower bound (as arb) of max(D1,D2,LS) on the box, and which one"""
    T = (4 / d1).log(); best = None
    # D1: N/(N+a) >= Nmin/(Nmin+amax)
    N = (1 - b1) * d0; am = (1 - h0) * (1 - d0)
    if N > 0:
        v = T - phi(N / (N + am)); best = (v, 1)
    B = b0 * d0
    if B > 0:
        v = T - phi(B)
        if best is None or v > best[0]: best = (v, 2)
    a = (1 - h1) * (1 - d1); X = B * a / ((1 - B) * (1 - a))
    u = 2 * h1 * (1 - d0) / d0; gam = (1 + u + (u * (u + 2)).sqrt()).log() if u > 0 else arb(0)
    w = 1 - 2 / PI * X.sqrt().asin() if X > 0 else arb(1)
    sig = LOG4 - 2 * (1 + (1 - d0).sqrt()).log()
    v = sig - w * gam
    if best is None or v > best[0]: best = (v, 3)
    return best
from fractions import Fraction as F
def ar(x): return arb(x.numerator) / arb(x.denominator)
def run(target):
    cnt = 0; mn = None; used = {1: 0, 2: 0, 3: 0}; stack = []
    for i in range(12):
        for j in range(20):
            for k in range(20):
                stack.append((F(75, 100) + F(i, 100), F(75, 100) + F(i + 1, 100), F(j, 20), F(j + 1, 20), F(k, 20), F(k + 1, 20)))
    while stack:
        bx = stack.pop(); v, w = lower(*[ar(x) for x in bx]); cnt += 1
        if v > target:
            used[w] += 1; lo = float(v.lower()); mn = lo if mn is None else min(mn, lo); continue
        d0, d1, b0, b1, h0, h1 = bx
        if min(b1 - b0, h1 - h0) < F(1, 10 ** 5): return ("FAIL", bx, v)
        dm, bm, hm = (d0 + d1) / 2, (b0 + b1) / 2, (h0 + h1) / 2
        ds = [(d0, dm), (dm, d1)] if d1 - d0 > F(1, 2000) else [(d0, d1)]
        for dd in ds:
            for bb in ((b0, bm), (bm, b1)):
                for hh in ((h0, hm), (hm, h1)): stack.append(dd + bb + hh)
    return ("OK", cnt, "accepted boxes by D1,D2,LS:", used, "smallest guaranteed margin", mn)
if __name__ == "__main__":
    for tg in ("0", "0.05", "0.07"): print("target margin", tg, run(arb(tg)), flush=True)
    d = Q(87, 100); print("d=0.87: phi =", phi(d), " sigma =", LOG4 - 2 * (1 + (1 - d).sqrt()).log())
