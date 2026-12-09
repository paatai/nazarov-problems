#!/usr/bin/env python3
"""[numerical, float64] Certificate-free falsification test for R2: the level-(k,l) cover
   U_{|U|=k,|V|=l} [t_U+s_V, t_U+s_V+a^k+b^l]  contains C_a+C_b,
so a gap of this cover inside [0.01,1.98997] would refute R2. No gap there is only a necessary condition."""
import sys
import numpy as np

a = 1413 / 5000; b = 751 / 2000
k = int(sys.argv[1]) if len(sys.argv) > 1 else 10
l = int(sys.argv[2]) if len(sys.argv) > 2 else 13


def level_points(r, n):
    pts = np.zeros(1)
    for j in range(n):
        pts = np.concatenate([pts, pts + (1 - r) * r ** j])
    return pts


T = level_points(a, k); S = level_points(b, l)
L = (T[:, None] + S[None, :]).ravel()
L.sort()
w = a ** k + b ** l
R = L + w
reach = np.maximum.accumulate(R)
gap_idx = np.nonzero(L[1:] > reach[:-1])[0]
gaps = [(reach[i], L[i + 1]) for i in gap_idx]
print(f'k={k} l={l} intervals={L.size} width a^k+b^l={w:.3e}')
print(f'number of gaps of the level cover in [0,2]: {len(gaps)}')
inside = [g for g in gaps if g[1] > 0.01 and g[0] < 1.98997]
print(f'gaps meeting [0.01,1.98997]: {len(inside)}')
for g in inside[:10]:
    print('   ', g)
left = [g for g in gaps if g[0] < 0.01]
print(f'gaps in [0,0.01): {len(left)}; largest-right-end gap below 0.01: '
      + (f'({left[-1][0]:.9f},{left[-1][1]:.9f})' if left else 'none'))
print('first 5 gaps:', [(round(x, 9), round(y, 9)) for x, y in gaps[:5]])
print('gaps with left end in (1.98997,2]:', len([g for g in gaps if g[0] > 1.98997]))
