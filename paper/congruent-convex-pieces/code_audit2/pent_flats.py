# Curated by Paata Ivanisvili
"""Paper audit 2: Proposition 4.2 by another method (unit of angle 60 degrees, exact arithmetic).
Flats of the arrangement {T.a = 6}, T a multiset of three labels, inside {sum a = 9}: every angle vector lies in the smallest flat that
contains it, and the set of ALL three-corner types of this flat must have fractional packing number > 1.  All flats are listed (no minimal
families), packing numbers are decided by exact dual vectors.  For the one-parameter flats the corner relations with at most 24 corners are
solved; balance is decided by an exact simplex method (phase 1, Bland's rule), so that both answers come with exact certificates."""
import itertools, sys
from fractions import Fraction as F
k = 5; T3 = list(itertools.combinations_with_replacement(range(k), 3)); vec = {t: tuple(t.count(j) for j in range(k)) for t in T3}
def rref(rows):
    M = [[F(x) for x in r] for r in rows]; r = 0; piv = []
    for c in range(k+1):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        if c == k: return None                                        # inconsistent
        M[r], M[p] = M[p], M[r]; q = M[r][c]; M[r] = [x/q for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                q = M[i][c]; M[i] = [x-q*y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    return tuple(tuple(x) for x in M[:r])
def implied(fl, t):                                                    # does T.a = 6 hold on the flat ?
    v = [F(x) for x in vec[t]]+[F(6)]
    for R in fl:
        c = next(j for j in range(k) if R[j] != 0)
        if v[c] != 0: q = v[c]; v = [x-q*y for x, y in zip(v, R)]
    return all(x == 0 for x in v)
def simplex_feasible(A, b):
    """exact phase 1: is there y >= 0 with A y = b (b >= 0)?  returns ('yes', y) or ('no', u) with u.A <= 0 and u.b > 0"""
    m, n = len(A), len(A[0]); T = [[F(x) for x in A[i]]+[F(int(i == j)) for j in range(m)]+[F(b[i])] for i in range(m)]; B = [n+i for i in range(m)]
    z = [sum(T[i][j] for i in range(m)) for j in range(n+m+1)]
    for j in range(n, n+m): z[j] -= 1
    while True:
        e = next((j for j in range(n) if z[j] > 0), None)
        if e is None: break
        l = min((i for i in range(m) if T[i][e] > 0), key=lambda i: (T[i][-1]/T[i][e], B[i]))
        q = T[l][e]; T[l] = [x/q for x in T[l]]
        for i in range(m):
            if i != l and T[i][e] != 0: q = T[i][e]; T[i] = [x-q*y for x, y in zip(T[i], T[l])]
        q = z[e]; z = [x-q*y for x, y in zip(z, T[l])]; B[l] = e
    if z[-1] == 0:
        y = [F(0)]*n
        for i in range(m):
            if B[i] < n: y[B[i]] = T[i][-1]
        return 'yes', y
    return 'no', [z[n+i]+1 for i in range(m)]
def packing_gt1(ts):
    """max sum z, sum z_T T <= 1 is <= 1 iff there is u >= 0, sum u = 1, u.T >= 1 for all T: decide exactly"""
    if not ts: return False
    # variables u_0..u_4, slacks: u.T - slack = 1
    n = len(ts); A = [[1]*k+[0]*n]+[[*vec[t]]+[-int(i == j) for j in range(n)] for i, t in enumerate(ts)]; b = [1]*(n+1)
    return simplex_feasible(A, b)[0] == 'no'
base = rref([[1]*k+[9]]); flats = {base}; layer = {base}
while layer:
    new = set()
    for fl in layer:
        for t in T3:
            if implied(fl, t): continue
            g = rref(list(fl)+[list(vec[t])+[6]])
            if g is not None and g not in flats: new.add(g)
    flats |= new; layer = new
print('flats of the arrangement:', {5-1-(len(f)-1): sum(1 for g in flats if len(g) == len(f)) for f in flats}, '(dimension: number)')
def par(fl):                                                           # one-dimensional flat: a = A + B t
    piv = [next(j for j in range(k) if R[j] != 0) for R in fl]; f = next(j for j in range(k) if j not in piv); A = [F(0)]*k; B = [F(0)]*k; B[f] = F(1)
    for R, c in zip(fl, piv): A[c] = R[k]; B[c] = -R[f]
    lo, hi = F(-10**6), F(10**6)
    for a, b in zip(A, B):
        for c0, c1 in ((a, b), (3-a, -b)):
            if c1 > 0: lo = max(lo, -c0/c1)
            elif c1 < 0: hi = min(hi, -c0/c1)
            elif c0 <= 0: return None
    return (A, B, lo, hi) if lo < hi else None
lines = {}; cnt = {}; points = set()
for fl in flats:
    ts = [t for t in T3 if implied(fl, t)]; d = k-len(fl)
    if d == 4 or not packing_gt1(ts): continue
    if d >= 2:                                                         # must force two coordinates 1 and 2
        const = {R[k] for R in fl if sum(1 for x in R[:k] if x != 0) == 1}
        if any(not 0 < x < 3 for x in const): continue                 # outside the open box
        assert {F(1), F(2)} <= const, fl; cnt[d, '60 and 120'] = cnt.get((d, '60 and 120'), 0)+1; continue
    if d == 0:
        a = [R[k] for R in fl]
        if all(0 < x < 3 for x in a) and min(a) <= 1:
            points.add(tuple(sorted(a)))
        continue
    q = par(fl)
    if q is None: continue
    A, B, lo, hi = q
    if min(min(a+b*lo for a, b in zip(A, B)), min(a+b*hi for a, b in zip(A, B))) >= 1 and not any(b == 0 and a <= 1 for a, b in zip(A, B)): continue
    co = {a for a, b in zip(A, B) if b == 0}
    if F(1) in co and F(2) in co: cnt[1, '60 and 120'] = cnt.get((1, '60 and 120'), 0)+1; continue
    key = tuple(sorted([(a+b*lo, a+b*hi) for a, b in zip(A, B)])); key2 = tuple(sorted((y, x) for x, y in key)); lines[min(key, key2)] = q
print('flats with packing number > 1 that force 60 and 120:', cnt, '; other one-parameter flats up to renaming:', len(lines))
for key in sorted(lines): print('   end values', ' '.join('%s..%s' % (x, y) for x, y in key))
def types(al, tau):
    out = []
    def rec(j, rem, m):
        if j == k-1:
            q = rem/al[j]
            if q.denominator == 1: out.append(m+[int(q)])
            return
        c = 0
        while c*al[j] <= rem: rec(j+1, rem-c*al[j], m+[c]); c += 1
    rec(0, F(tau), []); return out
def balanced(al):
    C = types(al, 1)
    if not C: return None
    H = types(al, 3)+types(al, 6); cols = C+H                          # sum y_m m = y0 (1,..,1), sum over corner types = 1
    A = [[m[j] for m in cols]+[-1] for j in range(k)]+[[1]*len(C)+[0]*len(H)+[0]]
    r, y = simplex_feasible(A, [0]*k+[1])
    if r == 'no':
        w = [-x for x in y[:k]]
        assert all(sum(p*q for p, q in zip(w, m)) >= 0 for m in H) and all(sum(p*q for p, q in zip(w, m)) > 0 for m in C) and sum(w) <= 0
    return r == 'yes'
# the special points of the lines (more three-corner types) are covered, since every line is treated for all t
tested = {}
for A, B, lo, hi in lines.values():
    cand = set()
    for i in range(k):
        for j in range(k):
            for r in range(1, 25):
                for s in range(0, 25-r):
                    a, b = r*A[i]+s*A[j], r*B[i]+s*B[j]
                    if b == 0: assert a != 1; continue
                    t = (1-a)/b
                    if lo < t < hi: cand.add(t)
    for t in cand:
        al = tuple(sorted(a+b*t for a, b in zip(A, B)))
        if al not in tested: tested[al] = balanced(al)
for al in points:
    if al not in tested: tested[al] = balanced(al)
print('angle sets with a corner relation (at most 24 corners):', sum(v is not None for v in tested.values()), '; balanced:')
for al in sorted(a for a, v in tested.items() if v): print('   ', [str(60*x) for x in al], '(60 and 120)' if 1 in al and 2 in al else '')
