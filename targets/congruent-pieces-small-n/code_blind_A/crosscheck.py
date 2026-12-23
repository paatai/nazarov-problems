# Curated by Paata Ivanisvili
# Independent brute-force check of Statement 2: all multisets of k angles that are multiples of STEP degrees,
# 0 < angle < 180, sum (k-2)*180; condition (C) decided by a floating LP; compare with the claimed lists.
import sys, itertools, numpy as np
from scipy.optimize import linprog
k = int(sys.argv[1]); STEP = int(sys.argv[2])
CLAIM = {3: {(30, 45, 105), (12, 72, 96), (30, 40, 110)},
         4: {(30, 90, 120, 120), (60, 60, 90, 150), (15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150),
             (60, 75, 90, 135), (20, 80, 120, 140), (40, 60, 100, 160), (60, 72, 96, 132)},
         5: {(30, 90, 120, 135, 165), (60, 90, 105, 135, 150)}}


def claimed(a):
    a = tuple(sorted(a))
    if a in CLAIM[k]:
        return True
    if k == 3:
        return 60 in a or 120 in a
    r = list(a)
    if 60 in r and 120 in r:
        r.remove(60); r.remove(120)
        return sum(r) == (k - 3) * 180
    return False


def rels(a):
    out = []

    def rec(i, rem, cur, t):
        if i == k:
            if rem == 0:
                out.append((cur, t))
            return
        c = 0
        while c * a[i] <= rem:
            rec(i + 1, rem - c * a[i], cur + [c], t)
            c += 1
    for t in (60, 180, 360):
        rec(0, t, [], t)
    return out


def passes(a):
    G = rels(a)
    if not any(t == 60 for m, t in G):
        return False
    A = np.array([m + [t / 60] for m, t in G], float).T
    b = np.array([1.0] * k + [3.0 * (k - 2)])
    c = np.array([-1.0 if t == 60 else 0.0 for m, t in G])
    r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * len(G), method='highs')
    return r.status == 0 and -r.fun > 1e-9


def multisets(k, S, lo):
    if k == 1:
        if lo <= S < 180:
            yield (S,)
        return
    for a in range(lo, 180, STEP):
        if a * k > S:
            break
        for rest in multisets(k - 1, S - a, a):
            yield (a,) + rest


tot = 0; good = 0; bad = []
for a in multisets(k, (k - 2) * 180, STEP):
    tot += 1
    p = passes(a)
    good += p
    if p and not claimed(a):
        bad.append(a)
print(f'k={k} step={STEP}: {tot} angle multisets, {good} satisfy (C), of these outside the claimed list: {len(bad)}', bad[:10])
