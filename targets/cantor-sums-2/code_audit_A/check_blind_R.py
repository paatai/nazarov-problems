# Curated by Paata Ivanisvili
"""Independent check (exact rational arithmetic, own code) of property (P) of blind_reconstruction_A.md, Section 4, for the set R that its program finds.
Property (P): for every slab k and every c in R_k one of the four maps sends (mu,c) into R for all mu in [M_k,M_{k+1}].
The program of Section 9 of that file is extracted and run; only its numbers M_k and its intervals R_k are used afterwards.  For every slab the closed
intervals of points c that one map sends into R are computed with exact rational end points; every interval of R_k is swept from left to right through them.
usage: python3 check_blind_R.py        (about 45 seconds, most of it for the program of the blind reconstruction)"""
import os, re
from fractions import Fraction as F
from bisect import bisect_left, bisect_right
txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blind_reconstruction_A.md')).read()
d = {'__name__': 'blind'}; import sys; sys.argv = ['x']; exec(re.search(r'```python\n(.*?)```', txt, flags=re.S).group(1), d); D = 10 ** 8; assert d['D'] == D; M = [F(v, D) for v in d['M']]; R = [[(F(l, D), F(r, D)) for l, r in Rk] for Rk in d['R']]; K = len(R); assert len(M) == K + 1
a, b = F(1413, 5000), F(751, 2000); al, be = (1 - a) / 2, (1 - b) / 2
def slabs(lo, hi):
    if lo < M[0] or hi > M[-1]: return None
    return range(max(bisect_left(M, lo) - 1, 0), min(bisect_right(M, hi), K))     # all slabs that meet [lo,hi]
def common(js):
    cur = R[js[0]]
    for j in js[1:]:
        new = []
        for l, r in cur:
            for x, y in R[j]:
                p, q = max(l, x), min(r, y)
                if p <= q: new.append((p, q))
        cur = new
    return cur
worst = None; tot = 0
for k in range(K):
    J = []; ja = slabs(M[k] / a, M[k + 1] / a); jb = slabs(b * M[k], b * M[k + 1])
    if ja is not None:
        for l, r in common(ja):
            for s in (1, -1): J.append((s * al + a * l, s * al + a * r))
    if jb is not None:
        for l, r in common(jb):
            J.append((l + be * M[k + 1], r + be * M[k])); J.append((l - be * M[k], r - be * M[k + 1]))
    J = sorted((p, q) for p, q in J if p <= q)
    for l, r in R[k]:
        assert l < r; tot += 1; p = l; ok = False
        while True:
            q = max((y for x, y in J if x <= p <= y), default=None)
            assert q is not None, ("point not covered", k, float(p))
            if q >= r: ok = True; break
            assert q > p, ("sweep stops", k, float(p)); p = q
        assert ok
one = [k for k in range(K) if M[k] <= 1 <= M[k + 1]]; I = [R[k] for k in one]; assert all(len(v) == 1 for v in I)
lo = max(v[0][0] for v in I); hi = min(v[0][1] for v in I)
for k in range(K): assert R[k] and max(abs(x) for y in R[k] for x in y) <= 2 * (1 + M[k + 1])     # bounded
print("property (P) holds for all %d slabs and %d intervals (exact rational arithmetic); mu = 1: c in [%.8f, %.8f], so C_a+C_b contains [%.8f, %.8f]; M_K b >= M_0: %s"
      % (K, tot, float(lo), float(hi), float(1 + lo), float(1 + hi), M[-1] * b >= M[0]))
