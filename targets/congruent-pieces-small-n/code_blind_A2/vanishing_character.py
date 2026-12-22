# Curated by Paata Ivanisvili
# For quadrilaterals with angles that are multiples of g degrees: directions are multiples of g; for every character chi of
# Z/(360/g) with chi(60)=-1, F = sum length*chi(direction) satisfies sum_j F(T_j) = 3L. If F vanishes identically on the
# closed quadrilaterals with these angles (exact: F lies in the row span of the two closing equations), no dissection exists.
from math import gcd
from itertools import permutations
from mpmath import mp, mpf, cos, sin, pi, matrix
mp.dps = 40
def dirs(ang):
    d = [0]
    for a in ang[1:]: d.append(d[-1] + 180 - a)
    return d
def rank_zero(rows, v):          # v in span of rows? (numerical rank with 40 digits; rows have 2 rows)
    M = matrix(3, len(v))
    for i, r in enumerate(rows + [v]):
        for j, x in enumerate(r): M[i, j] = x
    m = [[M[i, j] for j in range(len(v))] for i in range(3)]
    r = 0
    for c in range(len(v)):
        p = max(range(r, 3), key=lambda i: abs(m[i][c]), default=None)
        if p is None or abs(m[p][c]) < mpf(10)**-25: continue
        m[r], m[p] = m[p], m[r]
        for i in range(3):
            if i != r: f = m[i][c]/m[r][c]; m[i] = [a - f*b for a, b in zip(m[i], m[r])]
        r += 1
        if r == 3: return False
    return r == 2
sets = [(30,90,120,120),(15,90,120,135),(30,45,120,165),(20,80,120,140),(60,80,120,100),(60,90,120,90),(60,30,120,150),
        (60,60,120,120),(60,120,60,120),(60,120,80,100),(60,120,90,90),(60,120,150,30),(60,120,100,80)]
print("Curated by Paata Ivanisvili")
for S in sets:
    orders = set()
    for p in permutations(S[1:]):
        o = (S[0],) + p; rev = (o[0],) + tuple(reversed(o[1:])); orders.add(min(o, rev))
    if S in [(60,80,120,100),(60,90,120,90),(60,30,120,150),(60,60,120,120),(60,120,60,120),(60,120,80,100),(60,120,90,90),(60,120,150,30),(60,120,100,80)]: orders = {S}
    g = 0
    for a in S: g = gcd(g, a)
    g = gcd(g, 60); m = 360//g
    for o in sorted(orders):
        d = dirs(o); rad = [mpf(x)*pi/180 for x in d]; R = [cos(t) for t in rad]; I = [sin(t) for t in rad]; found = []
        for k in range(m):     # chi(g degrees) = exp(2 pi i k/m)
            if (k*(60//g)) % m != m//2: continue
            vals = [(k*(x//g)) % m for x in d]; re = [cos(2*pi*v/m) for v in vals]; im = [sin(2*pi*v/m) for v in vals]
            if rank_zero([R, I], re) and rank_zero([R, I], im): found.append(k)
        print("  order %-22s unit %3d deg: %s" % (o, g, ("F=0 for chi(%d deg)=exp(2 pi i k/%d), k=%s -> no dissection for any n" % (g, m, found)) if found else "no vanishing character"))
