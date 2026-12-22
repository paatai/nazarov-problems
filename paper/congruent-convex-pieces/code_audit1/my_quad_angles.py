"""Curated by Paata Ivanisvili
Paper audit 1, check 3: Proposition 4.1 (angles of quadrilaterals) on grids of angles; evidence, the proof was read line by line.
For all quadruples of multiples of a step (in degrees) with the sum 360 that allow a full vertex with exactly three corners and a corner of Delta: is there
a vector w with sum w <= 0, w.m >= 0 for all half and full types and w.m > 0 for all corner types?  If not, the rule (2.7) is applied.  Linear program with cutting planes; the
separation (the type with the smallest w.m) is an unbounded knapsack problem, solved by dynamic programming, so all types are covered."""
import sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
t0 = time.time()
def reach(al, T):
    r = np.zeros(T + 1, bool); r[0] = True
    for a in al:
        for s in range(a, T + 1): r[s] |= r[s - a]
    return r
def best(al, w, T):
    """type m with m.al = T and minimal w.m"""
    INF = 1e18; v = [INF] * (T + 1); ch = [-1] * (T + 1); v[0] = 0.
    for s in range(1, T + 1):
        for j, a in enumerate(al):
            if a <= s and v[s - a] + w[j] < v[s]: v[s] = v[s - a] + w[j]; ch[s] = j
    if v[T] >= INF / 2: return None, None
    m = [0] * len(al); s = T
    while s: m[ch[s]] += 1; s -= al[ch[s]]
    return v[T], m
def balanced(al, u):
    """u = 60 degrees in grid units; True if no separating vector exists"""
    k = len(al); cutsC, cutsF = [], []; w = [0.] * k
    for it in range(200):
        new = False
        for tau, L in ((1, cutsC), (3, cutsF), (6, cutsF)):
            val, m = best(al, w, tau * u)
            if m is None:
                if tau == 1: return False
                continue
            bound = s if (it and tau == 1) else 0.
            if m not in L and (it == 0 or val < bound - 1e-9): L.append(m); new = True
        if it and not new: return bool(s <= 1e-7)
        A = [[-float(x) for x in m] + [0.] for m in cutsF] + [[-float(x) for x in m] + [1.] for m in cutsC] + [[1.] * k + [0.]]
        res = linprog([0.] * k + [-1.], A_ub=A, b_ub=[0.] * len(A), bounds=[(-1, 1)] * k + [(None, None)], method="highs"); w = list(res.x[:k]); s = res.x[k]
        if s <= 1e-9: return True
    return None
def lowrule(al, u):
    """(2.7): if every corner of Delta is filled by one piece, then two other corners of Q must be low"""
    if reach([a for a in al if a != u], u)[u] or u not in al: return True                 # another type of corner is possible
    low = lambda a: a <= 3 * u and reach(al, 3 * u - a)[3 * u - a]
    return any(sum(1 for i in range(len(al)) if i != j and low(al[i])) >= 2 for j in range(len(al)) if al[j] == u)
def allowed(al):                                                                   # Proposition 4.1
    a = sorted(al)
    if 60 in a and 120 in a: return True
    return a in [[30, 90, 120, 120], [20, 80, 120, 140], [15, 90, 120, 135], [30, 45, 120, 165], [60, 60, 90, 150], [40, 60, 100, 160]]
for step in [Fr(x) for x in (sys.argv[1:] or ["5", "3", "15/4", "20/7", "12/5", "2", "3/2"])]:
    u = 60 / step; assert u.denominator == 1; u = int(u); n = 0; found = []; wrong = []; byrule = []
    for a in range(1, 3 * u):
        for b in range(a, 3 * u):
            for c in range(b, 3 * u):
                d = 6 * u - a - b - c
                if d < c: break
                if d >= 3 * u: continue
                S = {a, b, c, d}
                if not (2 * u in S or any(6 * u - 2 * x in S for x in S)): continue                # full vertex with three corners
                if a > u or not reach([a, b, c, d], u)[u]: continue
                n += 1; r = balanced([a, b, c, d], u); deg = [Fr(x) * step for x in (a, b, c, d)]
                if r is not False and not lowrule([a, b, c, d], u): byrule.append(deg); r = False
                if r is not False: found.append(deg)
                if (r is not False) and not allowed(deg): wrong.append(deg)
    sp = sorted({tuple(str(x) for x in f) for f in found if not (60 in f and 120 in f)})
    st = lambda L: [tuple(str(x) for x in f) for f in L]
    print("step %s: %d angle sets tested; excluded only by (2.7): %s; possible: %d, of these without {60,120}: %s; NOT IN PROPOSITION 4.1: %s   (%.0f s)" % (step, n, st(byrule), len(found), sp, st(wrong), time.time() - t0), flush=True)
