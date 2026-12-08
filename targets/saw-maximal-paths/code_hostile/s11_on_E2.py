"""Sanity check of the S11 test logic of random_S10_S11_MLB.py on Example E2 (R = 1 box)."""
import numpy as np
from saw_tools import Grid, enumerate_saws, box, is_saw
n, R = 10, 1
g = Grid(n + 4); P = enumerate_saws(n, g)
pi = [(0, 0), (1, 0), (2, 0), (3, 0)] + [(3, j) for j in range(1, 8)]
ones = {(0, 0), (1, 0), (2, 0), (3, 0), (3, 2), (3, 3)}
w = np.zeros(g.L ** 2, int)
for z in ones: w[g.idx(*z)] = 1
k, y, ys = 3, (3, 0), (2, 1)
B = box(y, R); piset = set(pi)
w2 = w.copy()
for z in B: w2[g.idx(*z)] = 1 if (z in piset and z != y) else 0
W, W2 = w[P].sum(1), w2[P].sum(1); M, M2 = W.max(), W2.max()
a, b = pi[k - 1], pi[k + 1]
iy, iys = g.idx(*y), g.idx(*ys)
cnt = dict(new=0, s11=0, s11_ok=0)
for sidx in np.nonzero(W2 == M2)[0]:
    sig = [g.xy(i) for i in P[sidx]]
    if y in sig or W[sidx] == M: continue
    if ys in sig:
        j = sig.index(ys)
        if 0 < j < n and {sig[j-1], sig[j+1]} == {a, b}: continue
    cnt['new'] += 1
    if a in sig and b in sig:
        ia, ib = sig.index(a), sig.index(b); lo, hi = min(ia, ib), max(ia, ib)
        if all(z in B and z not in piset and z != ys for z in sig[lo+1:hi]):
            cnt['s11'] += 1
            s = (hi - lo - 2) // 2
            rest = set(sig[:lo+1] + sig[hi:]) | {y}
            base = sig[:lo+1] + [y] + sig[hi:]
            cont = []
            def rec(cur, used, left):
                if left == 0: return True
                for d in ((1,0),(-1,0),(0,1),(0,-1)):
                    q = (cur[0]+d[0], cur[1]+d[1])
                    if q in rest or q in used: continue
                    used.add(q); cont.append(q)
                    if rec(q, used, left-1): return True
                    used.discard(q); cont.pop()
                return False
            if rec(sig[-1], set(), 2*s):
                st = base + cont
                cnt['s11_ok'] += int(is_saw(st) and len(st) == n+1 and sum(w[g.idx(*z)] for z in st) == M)
print(cnt)
