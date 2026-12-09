#!/usr/bin/env python3
"""Soundness test of the stored family that does not use the child relation.
(1) [exact] provable first-level gap: for every rho, S(rho) misses (a+rho*b, min(1-a, rho*(1-b))).
    Check that no F_i meets this gap for rho = e_i or rho = e_{i+1}.
(2) [numerical, float64, tolerance 1e-10] S(rho) lies in the level-(n,m) cover
    U_{u,v} [t_u + rho s_v, t_u + rho s_v + a^n + rho b^m]; check F_i inside this cover at rho = e_i, e_{i+1}."""
import json
import sys
from fractions import Fraction as Fr

import numpy as np

path = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
m = int(sys.argv[3]) if len(sys.argv) > 3 else 9
only_multi = len(sys.argv) > 4 and sys.argv[4] == 'multi'
d = json.load(open(path), parse_float=Fr)
a = Fr(d['a']); b = Fr(d['b'])
edges = d['edges']; cells = d['cells']; N = len(cells)

# (1) exact first-level gap test
bad1 = 0; cells_with_gap = 0
for i in range(N):
    for rho in (edges[i], edges[i + 1]):
        lo = a + rho * b; hi = min(1 - a, rho * (1 - b))
        if lo < hi:
            cells_with_gap += 1
            for p, q in cells[i]:
                if p < hi and q > lo:
                    bad1 += 1
print(f'(1) exact first-level gap test: (cell,edge) pairs where the gap is non-empty: {cells_with_gap}; '
      f'pairs where some F_i meets the gap: {bad1}')
ivals = [i for i in range(N) if any(a + r * b < min(1 - a, r * (1 - b)) for r in (edges[i], edges[i + 1]))]
if ivals:
    print(f'    cells with that gap: {ivals[0]}..{ivals[-1]}  rho in [{float(edges[ivals[0]]):.6f},{float(edges[ivals[-1]+1]):.6f}]')

# (1b) exact level-(4,5) cover test at both edges of every cell
import itertools


def wv(w, r):
    return sum(((1 - r) * r ** j for j, x in enumerate(w) if x), Fr(0))


T45 = [wv(u, a) for u in itertools.product((0, 1), repeat=4)]
S45 = [wv(v, b) for v in itertools.product((0, 1), repeat=5)]
bad1b = 0
for i in range(N):
    for rho in (edges[i], edges[i + 1]):
        w = a ** 4 + rho * b ** 5
        ivs = sorted((t + rho * s, t + rho * s + w) for t in T45 for s in S45)
        cover = []
        for lo, hi in ivs:
            if cover and lo <= cover[-1][1]:
                cover[-1] = (cover[-1][0], max(cover[-1][1], hi))
            else:
                cover.append((lo, hi))
        for p, q in cells[i]:
            if not any(lo <= p and q <= hi for lo, hi in cover):
                bad1b += 1
print(f'(1b) exact level-(4,5) cover test at {2 * N} (cell,edge) pairs: components of F_i not inside the cover: {bad1b}')

# (2) numerical level-cover test
af = float(a); bf = float(b)


def pts(r, k):
    p = np.zeros(1)
    for j in range(k):
        p = np.concatenate([p, p + (1 - r) * r ** j])
    return p


T = pts(af, n); S = pts(bf, m)
tol = 1e-10
bad2 = []
tested = 0
for i in range(N):
    if only_multi and len(cells[i]) == 1:
        continue
    for rho in (float(edges[i]), float(edges[i + 1])):
        L = (T[:, None] + rho * S[None, :]).ravel(); L.sort()
        R = np.maximum.accumulate(L + af ** n + rho * bf ** m)
        gi = np.nonzero(L[1:] > R[:-1] + tol)[0]
        tested += 1
        for k in gi:
            glo, ghi = R[k], L[k + 1]
            for p, q in cells[i]:
                if float(p) < ghi - tol and float(q) > glo + tol:
                    bad2.append((i, rho, glo, ghi, float(p), float(q)))
print(f'(2) level-({n},{m}) cover test at {tested} (cell,edge) pairs: violations {len(bad2)}')
for v in bad2[:10]:
    print('    ', v)
