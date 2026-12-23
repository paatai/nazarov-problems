"""Curated by Paata Ivanisvili
Paper audit 1, check 6: Lemma 5.1 (reduction of the pentagons to (P1)-(P4)) on grids of angles; evidence, the proof was read line by line.
For all {60,120,x,y,z} with x+y+z = 360 on the grid and for the two other sets of Proposition 4.2: which corners of Q can be low in a balanced
collection of vertex types (exactly three corner types)?  Linear programs over ALL types.  Then all cyclic orders are listed that satisfy (2.5),
Lemma 2.2 and the counting of ends on the sides of Delta (the argument of (5.1)): the sides on the boundary form three paths from a corner type to a corner type."""
import itertools, sys, time
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
t0 = time.time()
def types(w, T):
    out = []; k = len(w)
    def rec(i, rest, cur):
        if i == k - 1:
            if rest % w[i] == 0: out.append(tuple(cur + [rest // w[i]]))
            return
        for c in range(rest // w[i] + 1): rec(i + 1, rest - c * w[i], cur + [c])
    order = sorted(range(k), key=lambda i: -w[i]); ww = [w[i] for i in order]; save = w; w = ww; rec(0, T, [])
    return [tuple(m[order.index(i)] for i in range(k)) for m in out]
def lowset(w, u):
    """indices of the corners that can be low, u = 60 degrees; None if the angles are not balanced at all"""
    k = len(w); C, H, F = types(w, u), types(w, 3 * u), types(w, 6 * u)
    if not C: return None, C, H
    A = np.array([[m[j] - m[0] for m in C + H + F] for j in range(1, k)] + [[1] * len(C) + [0] * (len(H) + len(F))], float); b = [0.] * (k - 1) + [3.]
    low = set()
    for j in range(k):
        c = np.array([-float(m[j]) for m in C + H] + [0.] * len(F)); r = linprog(np.sign(c), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        if r.status == 2: return None, C, H
        if r.status == 3 or -r.fun > 1e-7: low.add(j)
    return low, C, H
def orders(w, low, C, H, u):
    """cyclic orders (first corner fixed, up to reflection) that pass the tests"""
    k = len(w); good = []
    for p in itertools.permutations(range(1, k)):
        if p[0] > p[-1]: continue
        cyc = (0,) + p; nb = {cyc[i]: (cyc[i - 1], cyc[(i + 1) % k]) for i in range(k)}
        if not any(w[j] < 1.5 * u and min(w[i] for i in nb[j]) <= 1.5 * u for j in range(k)): continue                    # Lemma 2.2
        sides = [(cyc[i], cyc[(i + 1) % k]) for i in range(k) if cyc[i] in low and cyc[(i + 1) % k] in low]                 # sides that may lie on the boundary
        # a corner of Delta: type m in C; the two outer corners have sides on the boundary; (2.5) for single pieces
        starts = set()
        for m in C:
            js = [j for j in range(k) if m[j]]
            if sum(m) == 1:
                if all(i in low for i in nb[js[0]]): starts |= set(js)
            else: starts |= {j for j in js if any(j in s for s in sides)}
        if not starts: continue
        # path on a side of Delta: from a start corner to a start corner; at a half vertex the end j is followed by a corner i with m_i + m_j in a half type
        follow = {j: {i for m in H for i in range(k) if (m[i] and m[j] and (i != j or m[j] >= 2))} for j in range(k)}
        seen = set(); stack = list(starts); ok = False
        while stack:
            j = stack.pop()
            if j in seen: continue
            seen.add(j)
            for s in sides:
                if j in s:
                    e = s[1] if s[0] == j else s[0]
                    if e in starts: ok = True
                    stack += [i for i in follow[e]]
        if ok: good.append(tuple(cyc))
    return good
def words(w, cyc, low, u):
    """(5.1): if all corners of Delta are {60} and 60,120 occur at half vertices only in {60,120},{60,60,60}: some boundary side has more ends 60 than 120"""
    C, H = types(w, u), types(w, 3 * u); six = [j for j in range(len(w)) if w[j] == u]; tw = [j for j in range(len(w)) if w[j] == 2 * u]
    if any(sum(m) != 1 for m in C): return True
    if any(any(m[j] for j in six + tw) and not (sum(m[j] for j in six) + 2 * sum(m[j] for j in tw) == 3) for m in H): return True
    k = len(w); S = [(cyc[i], cyc[(i + 1) % k]) for i in range(k)]
    return any(all(e in low for e in s) and sum(e in six for e in s) > sum(e in tw for e in s) for s in S)
res = {}
for step in [Fr(x) for x in (sys.argv[1:] or ["5", "15/2", "6", "4"])]:
    u = int(60 / step); n = 0; lowx = []; surv = {}
    for x in range(int(12 / step) if step < 6 else 1, 2 * u + 1):
        for y in range(x, 3 * u):
            z = 6 * u - x - y
            if z < y or z >= 3 * u: continue
            w = [u, 2 * u, x, y, z]; n += 1; low, C, H = lowset(w, u)
            if low is None: continue
            deg = tuple(str(a * step) for a in w)
            if not ({x, y, z} & {u, 2 * u}) and (low & {2, 3, 4}): lowx.append(deg)
            for c in orders(w, low, C, H, u):
                if words(w, c, low, u): surv.setdefault(tuple(str(w[i] * step) for i in c), 1)
    P1 = [s for s in surv if any((s * 2)[i:i + 3] in (("60", "60", "120"), ("120", "60", "60")) for i in range(5)) and s.count("60") == 2]; rest = [s for s in surv if s not in P1]
    print("step %s: %d angle sets; sets with x,y,z not in {60,120} where one of them can be low: %s; surviving orders: (P1) %d, others %s   (%.0f s)" % (step, n, lowx, len(P1), rest, time.time() - t0), flush=True)
for al in ((60, 90, 105, 135, 150), (30, 90, 120, 135, 165)):
    w = [a // 15 for a in al]; low, C, H = lowset(w, 4); print(al, "can be low:", sorted(al[j] for j in low), " surviving orders:", [tuple(al[i] for i in c) for c in orders(w, low, C, H, 4)] if low else None)
