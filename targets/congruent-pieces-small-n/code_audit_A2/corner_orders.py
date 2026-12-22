# Curated by Paata Ivanisvili
# Control of Lemma 4.3 together with Section 2: the corner search of corner_all.py for ALL cyclic orders (up to reflection) of the possible
# sets of angles of pentagons (Proposition 3.3): {60,120,x,y,z}, x+y+z = 360, x,y,z multiples of STEP degrees, {30,90,120,135,165}, {60,90,105,135,150}.
import sys, itertools
from scipy.optimize import linprog
from corner_all import Search
STEP = int(sys.argv[1]) if len(sys.argv) > 1 else 5
def orders(a):
    seen = set()
    for p in itertools.permutations(a[1:]):
        t = (a[0],) + p
        r = [t[i:] + t[:i] for i in range(5)]
        r += [tuple(reversed(q)) for q in r]
        m = min(r)
        if m not in seen: seen.add(m); yield list(m)
sets = [[30, 90, 120, 135, 165], [60, 90, 105, 135, 150]]
for z in range(STEP, 180, STEP):
    for y in range(STEP, z + 1, STEP):
        x = 360 - y - z
        if 0 < x <= y: sets.append([60, 120, x, y, z])
n, alive, big = 0, [], 0
for a in sets:
    for o in orders(a):
        s = Search(o, 12); r = s.start(); n += 1; big = max(big, s.best if not r else 0)
        if r: alive.append(o)
print("sets of angles %d, cyclic orders %d; every branch ends for %d orders (at most %d pieces placed)" % (len(sets), n, n - len(alive), big))
# The survivors must be the orders that Lemma 4.3 excludes by a count along a WHOLE side S of the triangle (not visible near one corner):
# A: 60 is the smallest angle and occurs once, between 120 and 120: a side with an end 60 has the ends (60,120), so S has at least as many ends 120
#    as ends 60; but S starts and ends with 60, and a vertex on S with 120 is {60,120};
# B: 30,90,120,135,165 with 30 between 120 and one of 135, 165: every side on S starts with 30 and ends with 120.
# C: by the balance (1.1) of the angles (linear program over all types of vertices) some angles do not occur at corners of the triangle and half
#    vertices, only 60 can fill a corner, and every angle 60 has such a neighbour; but both neighbours of the angle in the corner lie on the boundary.
def types(vals, tau):
    out = []
    def go(i, rest, c):
        if i == len(vals):
            if rest == 0: out.append(tuple(c))
            return
        for m in range(rest // vals[i] + 1): go(i + 1, rest - m * vals[i], c + [m])
    go(0, tau, [])
    return out
def never_low(o):
    vals = sorted(set(o)); mult = [o.count(v) for v in vals]
    T = [(t, 60) for t in types(vals, 60)] + [(t, 180) for t in types(vals, 180)] + [(t, 360) for t in types(vals, 360)]
    A = [[t[j] for t, _ in T] + [-mult[j]] for j in range(len(vals))] + [[1 if tau == 60 else 0 for _, tau in T] + [0]]
    b = [0] * len(vals) + [3]
    res = set()
    for j, v in enumerate(vals):
        r = linprog([-t[j] if tau < 360 else 0 for t, tau in T] + [0], A_eq=A, b_eq=b, bounds=[(0, None)] * (len(T) + 1), method="highs")
        if r.status == 2 or (r.status == 0 and -r.fun < 1e-7): res.add(v)       # infeasible, or maximum 0
    return res
def kindC(o):
    bad = never_low(o)
    ok = [v for v in set(o) if v <= 60 and v not in bad]
    return ok == [60] and all(o[i - 1] in bad or o[(i + 1) % 5] in bad for i in range(5) if o[i] == 60)
def kind(o):
    if 60 in o:
        i = o.index(60)
        return "A" if o.count(60) == 1 and o[i - 1] == 120 and o[(i + 1) % 5] == 120 and min(o) == 60 else "?"
    i = o.index(30)
    return "B" if sorted((o[i - 1], o[(i + 1) % 5])) in ([120, 135], [120, 165]) else "?"
k = [kind(o) for o in alive]
k = ["C" if q == "?" and kindC(o) else q for o, q in zip(alive, k)]
print("orders that survive the local search: %d; kind A %d, kind B %d, kind C %d, other %d" % (len(alive), k.count("A"), k.count("B"), k.count("C"), k.count("?")))
print([(q, o) for o, q in zip(alive, k)])
