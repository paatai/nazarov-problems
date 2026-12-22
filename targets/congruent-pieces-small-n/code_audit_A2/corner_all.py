# Curated by Paata Ivanisvili
# Control of Sections 2 and 3: filling of a corner (60 degrees) of a large equilateral triangle by copies of a convex polygon with
# PRESCRIBED ANGLES and UNKNOWN SIDES.  All side vectors are treated at once: whenever the comparison of two lengths is not determined,
# the search splits into <, =, >; a branch is kept only while a linear program finds admissible sides.  Overlaps of pieces that are not
# neighbours along the boundary are ignored, so the search tree contains every real filling.  "dead" = the tree is finite, i.e. no filling.
# Directions are exact (integers, degrees); the linear programs are in floating point (a control, not a proof).
import sys
from math import cos, sin, pi, sqrt
import numpy as np
from scipy.optimize import linprog
sys.setrecursionlimit(10000)
TOL = 1e-7

class Search:
    def __init__(self, ang, maxp):
        self.a, self.k, self.maxp = ang, len(ang), maxp
        k = self.k
        d = [0]
        for x in ang[1:]:
            d.append(d[-1] + 180 - x)
        self.close = np.array([[cos(pi * t / 180) for t in d], [sin(pi * t / 180) for t in d], [1.0] * k])
        self.fill = [False] * 361
        self.fill[0] = True
        for t in range(1, 361):
            self.fill[t] = any(t >= x and self.fill[t - x] for x in ang)
        self.nodes = self.lps = self.best = 0
        self.cache = {}

    def feasible(self, st):
        pos, eq, nn = st
        key = (frozenset(pos), frozenset(eq), frozenset(nn))
        if key in self.cache:
            return self.cache[key]
        self.lps += 1
        k = self.k
        A = [[-x for x in f] + [1.0] for f in pos] + [[-x for x in f] + [0.0] for f in nn]
        A += [[-1.0 if i == j else 0.0 for j in range(k)] + [1.0] for i in range(k)]
        E = [list(r) + [0.0] for r in self.close] + [list(f) + [0.0] for f in eq]
        b = [0, 0, 1] + [0] * len(eq)
        r = linprog([0.0] * k + [-1.0], A_ub=A, b_ub=[0.0] * len(A), A_eq=E, b_eq=b, bounds=[(0, None)] * k + [(None, 1)], method="highs")
        ok = r.status == 0 and -r.fun > TOL
        self.cache[key] = ok
        return ok

    def okangle(self, x):
        return x >= 0 and (self.fill[x] or (x >= 180 and self.fill[x - 180]))

    # state: E = edges (direction, form or None = infinite), A = unfilled angles at the vertices, X = positions (two forms) and birth, st = constraints
    def run(self, E, A, X, st, np_):
        """returns True if some branch reaches more than maxp pieces"""
        self.nodes += 1
        self.best = max(self.best, np_)
        for x in A:
            if not self.okangle(x):
                return False
        # straight vertices
        for i, x in enumerate(A):
            if x == 180:
                f, g = E[i][1], E[i + 1][1]
                h = None if f is None or g is None else tuple(round(p + q, 12) for p, q in zip(f, g))
                return self.run(E[:i] + [(E[i][0], h)] + E[i + 2:], A[:i] + A[i + 1:], X[:i] + X[i + 1:], st, np_)
        # zero angles: two edges on the same ray
        for i, x in enumerate(A):
            if x == 0:
                f, g = E[i][1], E[i + 1][1]
                if f is None and g is None:
                    return False
                res = False
                diff = None if f is None or g is None else tuple(round(q - p, 12) for p, q in zip(f, g))  # g - f
                neg = None if diff is None else tuple(-p for p in diff)
                pos, eq, nn = st
                if f is not None:  # f < g
                    s2 = st if g is None else (pos + (diff,), eq, nn)
                    if g is None or self.feasible(s2):
                        res |= self.run(E[:i] + [(E[i + 1][0], None if g is None else diff)] + E[i + 2:], A[:i - 1] + [A[i - 1] - 180] + A[i + 1:], X[:i] + X[i + 1:], s2, np_)
                if g is not None:  # f > g
                    s2 = st if f is None else (pos + (neg,), eq, nn)
                    if f is None or self.feasible(s2):
                        res |= self.run(E[:i] + [(E[i][0], None if f is None else neg)] + E[i + 2:], A[:i] + [A[i + 1] - 180] + A[i + 2:], X[:i] + X[i + 1:], s2, np_)
                if f is not None and g is not None:
                    s2 = (pos, eq + (diff,), nn) if any(abs(p) > 1e-10 for p in diff) else st
                    if self.feasible(s2):
                        res |= self.run(E[:i] + E[i + 2:], A[:i - 1] + [A[i - 1] + A[i + 1] - 360] + A[i + 2:], X[:i] + X[i + 2:], s2, np_)
                return res
        if np_ >= self.maxp:
            return True
        i = min(range(len(A)), key=lambda t: (A[t], X[t][2]))  # smallest angle, oldest vertex first (otherwise open pockets are never visited)
        phi, d, k, res = A[i], E[i + 1][0], self.k, False
        assert phi < 180
        for j in range(k):
            if self.a[j] > phi or not self.fill[phi - self.a[j]]:
                continue
            for direct in (True, False):
                sides = [(j + m) % k for m in range(k)] if direct else [(j - 1 - m) % k for m in range(k)]
                ends = [(j + 1 + m) % k for m in range(k)] if direct else [(j - 1 - m) % k for m in range(k)]
                D, P = [d % 360], [X[i][:2]]
                for m in range(k):
                    c, s = cos(pi * D[m] / 180), sin(pi * D[m] / 180)
                    px, py = list(P[m][0]), list(P[m][1])
                    px[sides[m]] += c
                    py[sides[m]] += s
                    P.append((tuple(round(q, 12) for q in px), tuple(round(q, 12) for q in py)))
                    D.append((D[m] + 180 - self.a[ends[m]]) % 360)
                nn = st[2]
                for m in range(1, k):  # inside the corner of 60 degrees
                    for f in (P[m][1], tuple(round(sqrt(3) * p - q, 12) for p, q in zip(*P[m]))):
                        if min(f) < -1e-10 and f not in nn:
                            nn = nn + (f,)
                s2 = (st[0], st[1], nn)
                if nn != st[2] and not self.feasible(s2):
                    continue
                unit = lambda t: tuple(1.0 if q == t else 0.0 for q in range(k))
                newE = [((D[m] + 180) % 360, unit(sides[m])) for m in range(k - 1, -1, -1)]
                newA = [phi - self.a[j]] + [360 - self.a[ends[m]] for m in range(k - 2, -1, -1)] + [0]
                newX = [X[i]] + [P[m + 1] + (np_ + 1,) for m in range(k - 2, -1, -1)] + [X[i]]
                res |= self.run(E[:i + 1] + newE + E[i + 1:], A[:i] + newA + A[i + 1:], X[:i] + newX + X[i + 1:], s2, np_ + 1)
                if res:
                    return True
        return res

    def start(self):
        z = (0.0,) * self.k
        return self.run([(240, None), (0, None)], [60], [(z, z, 0)], ((), (), ()), 0)

def report(name, ang, maxp=12):
    s = Search(ang, maxp)
    alive = s.start()
    print("%-34s %-26s %s   nodes %d, linear programs %d, largest number of pieces placed %d" % (name, ang, "alive (%d pieces)" % maxp if alive else "dead", s.nodes, s.lps, s.best), flush=True)
    return alive

if __name__ == "__main__":
    print("controls (must be alive)")
    c = [report("equilateral triangle", [60, 60, 60], 16), report("kite", [60, 90, 120, 90]), report("trapezoid", [60, 60, 120, 120]), report("trapezoid", [60, 90, 90, 120]), report("right triangle", [30, 60, 90])]
    assert all(c)
    print("pentagons")
    r = [report("P2", [60, 90, 120, 150, 120]), report("P3", [60, 90, 150, 120, 120]), report("P4 a,b,d,e,c", [30, 90, 135, 165, 120]), report("P4 a,b,e,d,c", [30, 90, 165, 135, 120]),
         report("P4 a,b,e,c,d", [30, 90, 165, 120, 135]), report("P4 a,b,d,c,e", [30, 90, 135, 120, 165])]
    n, big = 0, 0
    for y in range(121, 180):
        s = Search([120, 60, 60, y, 300 - y], 12)
        r.append(s.start())
        n += 1
        big = max(big, s.best)
    print("P1 with y = 121, ..., 179: %d cases, alive: %d, largest number of pieces placed %d" % (n, sum(r[6:]), big))
    print("other orders of the same angles (excluded by Lemma 4.3)")
    r += [report("P4 a,b,c,d,e", [30, 90, 120, 135, 165]), report("P4 a,b,c,e,d", [30, 90, 120, 165, 135])]
    print("quadrilaterals of Section 3")
    r += [report("60,60,90,150", [60, 60, 90, 150]), report("60,90,60,150", [60, 90, 60, 150]), report("60,40,160,100", [60, 40, 160, 100])]
    report("60,150,30,120 (3.1, not local)", [60, 150, 30, 120])
    print("all pentagons and 3.2, 3.3 dead:", not any(r))
