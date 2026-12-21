"""Hostile audit E: Delta = PSL(2,7) (order 168) acting on the projective line {0,...,6, oo=7}.
H = <x -> 2x> (order 3, fixes 0 and oo); F21 = stabiliser of oo. phi = conjugation by g with g(0) = oo, g(oo) not in {0, oo},
so that <H, phi(H)> = F21 is odd while <H, phi(H), phi^2(H)> = PSL(2,7): the loop groups pass through an odd group of
order 21 before becoming even. Certified P (explicit perfect matchings / Tutte-Berge barriers), all lemma checks of
hostile_E.py on every slab without a perfect matching, Corollary 10 in range one, Theorem 9 (ii)/(iii) otherwise.
Usage: python3 psl27_test.py LMAX
"""
import sys, time
from collections import Counter
sys.path.insert(0, '.')
from hostile_E import *

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
a = (1, 2, 3, 4, 5, 6, 0, 7)
b = (0, 2, 4, 6, 1, 3, 5, 7)
c = (7, 6, 3, 2, 5, 4, 1, 0)
D = FinGroup('PSL27', [a, b, c])
assert D.m == 168
h = D.idx[b]; H = D.subgroup([h]); assert len(H) == 3
F21 = D.subgroup([D.idx[a], h]); assert len(F21) == 21
gs = [x for x in range(D.m) if D.elems[x][0] == 7 and D.elems[x][7] not in (0, 7)]
print("PSL(2,7): order", D.m, "; candidates g with g(0)=oo, g(oo) not in {0,oo}:", len(gs))
t0 = time.time(); stats = Counter(); least_odd = Counter(); nonpm = 0; tight = 0
LEVELSETS = [[1], [1, 1], [3], [1, 3], [2, 3], [3, 5], [2, 5], [1, 2]]
for gi, g in enumerate(gs[:7]):
    ginv = D.inv[g]
    phi = tuple(D.mul[D.mul[g][x]][ginv] for x in range(D.m))
    Gm = Gamma(D, phi)
    for Ls in LEVELSETS:
        S = [(h, 0)]
        for j, k in enumerate(Ls):
            d = D.e if j == 0 else sorted(F21)[(7 * gi + 3 * j) % 21]
            S.append((d, k))
        S = Gm.symmetrize(S)
        if not Gm.generates(S):
            stats['not_generating'] += 1; continue
        ex = Example(Gm, S)
        chain = [len(Gm.loop_group(range(1, l + 1), 1, S)) for l in range(1, 5)]
        res = ex.analyse(list(range(1, LMAX + 1)))
        P = {l: res[l]['pm'] for l in res}
        for l in res:
            if not P[l]:
                nonpm += 1; tight += res[l]['C3_tight']
        odd_in_P = [l for l in P if P[l] and l % 2 == 1]
        assert not ex.LP and len(ex.H) == 3
        assert odd_in_P, ("no odd ell in P up to LMAX", gi, Ls)
        least_odd[min(odd_in_P)] += 1
        if ex.Q == [1]:
            for l in P:
                w = len(Gm.loop_group(range(1, l + 1), 1, S))
                assert P[l] == (l % 2 == 0 or w % 2 == 0), ("Corollary 10 violated", gi, Ls, l)
            stats['cor10_slabs'] += len(P)
        stats['examples'] += 1
        words = {l: res[l]['word'] for l in res if not P[l]}
        print("g#%d levels %s |W([1,l],1)| l=1..4: %s  P∩[1,%d]=%s  non-PM GE words %s" %
              (gi, Ls, chain, LMAX, [l for l in P if P[l]], words), flush=True)
print("examples", dict(stats), "least odd ell in P", dict(sorted(least_odd.items())))
print("non-PM slabs fully checked:", nonpm, "; (C3) tight:", tight, "; time %.1fs" % (time.time() - t0))
