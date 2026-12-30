# Curated by Paata Ivanisvili
"""n=3: the region of (k,s,c,r_*) excluded by a list of certificates (exact fractions only, no floating point).
usage: cover3.py list.txt verifier_output.txt
Coordinates.  k in [0,1] is defined by c=C(k)A, C(k)=2/(3(1-k+k^2/3)); s>=1; e=(1-1/c)/V in [0,infinity) for nonballs; r_*=min rho is not restricted by any certificate.
Root.  [0,1] x [1,13/10] x [0,infinity) contains every nonball: k in [0,1] because 1/3<=2A/(3c)<=1 (marginals: concave square root, value at 0 times h constant);
       s>=1 by <rho^5>=s^2<rho^3>, <rho^2>=1; s*l(k)<=min rho<1 and l(k)>=l(0)=sqrt(3/5), so s^2<5/3<(13/10)^2;  c>=1 by the Santalo inequality.
kinds: joint, empty = all e;   sect, ball = sector e0<=e<=e1 only."""
import sys, bisect
print("Curated by Paata Ivanisvili")
from fractions import Fraction as Fr
INF = Fr(10 ** 9)
assert Fr(13, 10) ** 2 * Fr(3, 5) > 1
T = open(sys.argv[1]).read().split("\n"); out = open(sys.argv[2] if sys.argv[2] != "-nocheck" else "/dev/null").read().split("\n"); B = []; ids = set()
for i, l in enumerate(T):
    if not l.startswith("CERT"): continue
    w = l.split(); kind = w[2]; b = tuple(Fr(t) for t in w[3:7]); assert w[1] not in ids, "double id"; ids.add(w[1]); e = (Fr(0), INF)
    if kind in ("sect", "ball"): v = T[i + 1].split(); e = (Fr(v[8]), INF if v[9] == "none" else Fr(v[9]))
    else: assert kind in ("joint", "empty"), kind
    assert b[0] < b[1] and b[2] < b[3] and e[0] < e[1]; B.append((w[1], kind, b, e))
ok = {l.split()[1] for l in out if l.startswith("cert ") and " ok" in l}; last = [l for l in out if l.startswith("verified")]
if "-nocheck" in sys.argv: ok, last = ids, ["verified %d of %d" % (len(ids), len(ids))]
assert ok == ids and last == ["verified %d of %d" % (len(ids), len(ids))], "the verifier output does not belong to this list"
if "-nocheck" in sys.argv: print("NOTE: the verifier output was not read in this run")
n = {k: sum(b[1] == k for b in B) for k in ("joint", "sect", "ball", "empty")}; print("%d certificates: %s" % (len(B), n))
ks = sorted({t for q in B for t in q[2][:2]} | {Fr(0), Fr(1)}); ss = sorted({t for q in B for t in q[2][2:]} | {Fr(1), Fr(13, 10)}); es = sorted({t for q in B for t in q[3]} | {Fr(0), INF})
ks = [t for t in ks if 0 <= t <= 1]; ss = [t for t in ss if 1 <= t <= Fr(13, 10)]; ix = bisect.bisect_left; cov = {}
for _, _, b, e in B:
    for i in range(ix(ks, b[0]), min(ix(ks, b[1]), len(ks) - 1)):
        for j in range(ix(ss, b[2]), min(ix(ss, b[3]), len(ss) - 1)): cov.setdefault((i, j), set()).update(range(ix(es, e[0]), ix(es, e[1])))
full = set(range(len(es) - 1)); un = {}                                    # un[(i,j)]= uncovered sectors
for i in range(len(ks) - 1):
    for j in range(len(ss) - 1):
        m = full - cov.get((i, j), set())
        if m: un[(i, j)] = frozenset(m)
f = lambda t: str(t) if t != INF else "infinity"; d = lambda t: ("%.6f" % float(t)).rstrip("0")
def runs(I):
    I = sorted(I); r = []
    for i in I:
        if r and r[-1][1] == i: r[-1][1] = i + 1
        else: r.append([i, i + 1])
    return r
if not un: print("THE WHOLE ROOT IS COVERED: no nonball exists for n=3."); sys.exit(0)
col = [frozenset((j, un[(i, j)]) for j in range(len(ss) - 1) if (i, j) in un) for i in range(len(ks) - 1)]; groups = []
for i, c in enumerate(col):
    if groups and groups[-1][2] == c: groups[-1][1] = i + 1
    else: groups.append([i, i + 1, c])
print("\nEXCLUDED for every c and every r_* (k-interval: set of s):")
for a, b, c in groups:
    good = runs(set(range(len(ss) - 1)) - {j for j, _ in c}); print("  k in [%s,%s] = [%s,%s]: s in %s" % (f(ks[a]), f(ks[b]), d(ks[a]), d(ks[b]), " u ".join("[%s,%s]" % (f(ss[p]), f(ss[q])) for p, q in good) or "none"))
# ---- the pairs (k,s) and e are not independent: e-range of a small rectangle from c=C(k)A, A_-<=A<=A_+, V_-<=V<=V_+ (derivation, Section 1), rational arithmetic rounded outward
from math import isqrt
N0 = 10 ** 12
def lo(x): return Fr((x.numerator * N0) // x.denominator, N0)
def hi(x): return Fr(-((-x.numerator * N0) // x.denominator), N0)
def rlo(x): x = lo(x); return Fr(isqrt(x.numerator * N0 * N0 // x.denominator), N0)
def rhi(x): return rlo(x) + Fr(2, N0)
I0 = lambda k: 1 - k + k * k / 3
def erange(k0, k1, u, v):
    """None if the rectangle contains no nonball, otherwise (e_min,e_max)"""
    L = u * rlo(I0(k0) / (5 * (Fr(1, 3) - k0 / 2 + k0 * k0 / 5))); b = (3 * I0(k1) - 1) / 2; h2 = 2 * (1 + 2 * b) / (1 + 2 * b + 3 * b * b + 4 * b ** 3); H = v * rhi(h2)
    if L >= 1 or h2 <= 1: return None
    L, H = lo(L), hi(H); g = lambda t: t + 1 / (1 + t); j = lambda t: (t + Fr(1, 2)) / (1 + t) ** 2; p, q = u * u - 1, v * v - 1; d0, d1 = g(H) - p * j(H), g(L) - q * j(L); assert d0 > 0 and d1 > 0
    V0, V1 = lo(p / d0), hi(q / d1); c0 = max(Fr(1), lo(2 / (3 * I0(k0)) * (1 + j(H) * V0))); c1 = hi(2 / (3 * I0(k1)) * (1 + j(L) * V1))
    if c1 < c0: return None
    return lo((1 - 1 / c0) / V1), (hi((1 - 1 / c1) / V0) if V0 > 0 else INF)
def open_part(k0, k1, u, v):
    r = erange(k0, k1, u, v)
    if r is None: return None
    I = sorted(e for _, _, b, e in B if b[0] <= k0 and k1 <= b[1] and b[2] <= u and v <= b[3]); x, gaps = r[0], []      # certificates that contain the whole rectangle
    for a, b in I:
        if a > x: gaps.append((x, min(a, r[1])))
        x = max(x, b)
        if x >= r[1]: break
    if x < r[1]: gaps.append((x, r[1]))
    return [g for g in gaps if g[0] < g[1]] or None
print("\nREMAINING SET, sharp form: s-interval, k-interval outside of which every (k,s) is excluded, sectors that are open there")
K0, K1, st = Fr(37, 100), Fr(45, 100), Fr(1, 2000); smax = max((ss[j + 1] for (i, j) in un), default=Fr(1)); T = [t for t in ss if t <= smax]; area = Fr(0)
assert all(ks[i + 1] <= K1 and ks[i] >= K0 for (i, j) in un), "open cells outside the scanned k-interval"
for a, b in zip(T, T[1:]):
    if not any(ss[j] == a for (i, j) in un): continue
    m = max(1, min(4, int((b - a) / Fr(1, 2000))))
    for q in range(m):
        u, v = a + (b - a) * q / m, a + (b - a) * (q + 1) / m; bad = []; G = []; k = K0
        while k < K1:
            o = open_part(k, k + st, u, v)
            if o: bad.append(k); G += o
            k += st
        if bad: area += (v - u) * len(bad) * st; e1 = max(g[1] for g in G); print("  s in [%.6f,%.6f]: k in [%.4f,%.4f], e in [%.2f,%s]" % (u, v, min(bad), max(bad) + st, min(g[0] for g in G), "infinity" if e1 == INF else "%.2f" % e1))
print("area of the remaining set in the (k,s)-plane: at most %.3e; everything outside is excluded for all c and all r_*" % float(area)); print("largest s in the remaining set: %s = %.4f" % (smax, float(smax)))
