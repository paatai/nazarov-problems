"""Curated by Paata Ivanisvili

Recomputation with 60 digits of one random set of exact_sharp.py (its number is given on the command line; the sets with the most
negative margin in double precision were 56 and 111).  The end points of A^sharp are refined by bisection from the double precision
values, then the smallest margin of mu(A) >= mu(A^sharp)^delta is computed; see exact_sharp.py for the reduction.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, exact_sharp as X
from mpmath import mp, mpf, exp, log, sinh, asinh, expm1, log1p, nstr
mp.dps = 60
target = int(sys.argv[1]); rng = np.random.default_rng(777)
for it in range(target + 1):
    delta = float(rng.uniform(0.05, 0.95)); B = X.random_B(rng, 5)
Dd = X.dstar(B, delta); vd, arg = X.worst(B, Dd, delta)
print(f"set {target}: delta {delta}, {len(B)} intervals, double precision margin {vd:.3e} at {arg}", flush=True)
de = mpf(delta); Bm = sorted((mpf(b), mpf(e)) for b, e in B); Mm = sorted((1 - e, 1 - b) for b, e in Bm)
def mass(S, s, ref):
    t = mpf(0)
    for p, q in S:
        if q > p: t += exp(s * (p - ref)) * expm1(s * (q - p)) / s
    return t
def marg(P, a, b, s):
    ref = max(q for p, q in P) if s > 0 else min(p for p, q in P)
    P, a, b = mass(P, s, ref), mass(a, s, ref), mass(b, s, ref); r = (a + b) / P
    if r < mpf("1e-20"): return a / (a + b) - (1 - de) + de * (1 - de) * r / 2
    return (a / P - expm1((1 - de) * log1p(r))) / r if r < 1000 else log1p(a / P) - (1 - de) * log1p(r)
def smin(P, a, b):
    f = lambda t: marg(P, a, b, sinh(t)); T = [mpf(k) / 2 for k in range(-26, 27) if k]; v = [f(t) for t in T]; best = min(v)
    for i in sorted(range(len(T)), key=lambda i: v[i])[:2]:
        lo, hi = T[max(i - 1, 0)], T[min(i + 1, len(T) - 1)]
        for _ in range(28):
            ts = [lo + (hi - lo) * k / 6 for k in range(7) if lo + (hi - lo) * k / 6 != 0]; w = [f(t) for t in ts]; k = w.index(min(w)); best = min(best, w[k]); lo, hi = ts[max(k - 1, 0)], ts[min(k + 1, len(ts) - 1)]
    return best
def cond(x, B):
    out = mpf(9)
    for b, e in B:
        if b < x:
            ins = [(p, min(q, x)) for p, q in B if b <= p < x]; fr, y = [], b
            for p, q in ins: fr.append((y, p)); y = q
            fr.append((y, x)); m = smin([(x, mpf(1))], fr, ins); out = min(out, m)
            if out < 0: return out
    return out
def refine(x0, B):
    """threshold near the double precision value x0"""
    if x0 in (0.0, 1.0): return mpf(x0)
    h = mpf("1e-13"); a, b = mpf(x0) - h, mpf(x0) + h
    assert cond(b, B) >= 0 > cond(a, B)
    for _ in range(40):
        m = (a + b) / 2
        a, b = (a, m) if cond(m, B) >= 0 else (m, b)
    return b
D = []
for p, q in Dd:
    D.append((refine(p, Bm), 1 - refine(1 - q, Mm))); print("   component", nstr(D[-1][0], 20), nstr(D[-1][1], 20), flush=True)
best = mpf(9); used = sorted(Bm + D)
for a0 in sorted(set(p for p, q in used)):
    for b0 in sorted(set(q for p, q in used)):
        cut = lambda S: [(max(u, a0), min(v, b0)) for u, v in S if min(v, b0) > max(u, a0)]
        P, Bb = cut(D), cut(Bm)
        if b0 > a0 and P and Bb:
            fr, y = [], a0
            for u, v in sorted(P + Bb): fr.append((y, u)); y = max(y, v)
            fr.append((y, b0)); best = min(best, smin(P, fr, Bb))
print("   smallest margin with 60 digits:", nstr(best, 5)); print("DONE")
