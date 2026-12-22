# Curated by Paata Ivanisvili
# Optional remark (open item 4): the family S_{N,kr} with k-1 intermediate cubes above every marked cube P'.
# (1) exact Carleson constant by self-similarity (rational arithmetic); (2) brute force check in dimension 1
#     of condition (i), of the numbers of children and of the Carleson constant for few levels.
from fractions import Fraction as Fr
from itertools import product

def carleson(n, N, k, r, levels):
    """max over Q in S of (total measure of the cubes of S inside Q)/|Q|; levels = number of generations R_j."""
    rp = k * r; best = Fr(0); tot = Fr(0)     # tot = (measure of S inside a cube P' of the next generation)/|P'|
    for j in range(levels):                   # from the last generation upwards
        last = (j == 0)                       # P' of the last generation is not in S and has no added cubes
        dens = Fr(0) if last else tot / 4 ** n                 # cubes inside the P' per unit measure of cells
        add = Fr(0) if last else Fr(k - 1)                     # the added cubes cover the cells once for each m
        percell = dens + add
        if not last:                          # added cubes J_m: contain the levels m'<=m and the P'
            for m in range(1, k): best = max(best, Fr(m) + dens)
        s = Fr(1)                             # R_N^e alone, per unit measure of D_i
        best = max(best, s)
        for i in range(N - 1, 0, -1):
            # R_i^e (i>=2) or R (i=1): itself + cells in D_i minus D_{i+1} + D_{i+1}
            s = 1 + (1 - Fr(1, 2 ** n)) * percell + Fr(1, 2 ** n) * s
            best = max(best, s)
        tot = s
    return best

print("exact Carleson constants; bound (4/3)(k+1)")
for n, N, k, r in [(1, 4, 1, 4), (1, 4, 2, 4), (1, 6, 3, 4), (1, 8, 5, 5), (1, 8, 12, 4), (2, 4, 1, 4), (2, 5, 3, 4), (2, 5, 12, 4), (3, 4, 6, 4)]:
    lev = min(2 ** (n * (N - 1)), 400); c = carleson(n, N, k, r, lev); b = Fr(4, 3) * (k + 1)
    print("n=%d N=%d k=%2d r=%d levels=%3d  constant=%8.4f  bound=%8.4f  %s" % (n, N, k, r, lev, float(c), float(b), "ok" if c <= b else "FAIL"))

def brute(N, k, r, levels):
    rp = k * r; S = set()
    gen = [(Fr(0), Fr(1))]
    for j in range(levels):
        nxt = []
        for (a, l) in gen:
            S.add((a, l)); q = a + l / 2
            for i in range(2, N + 1):
                for e in (0, 1): S.add((q - l * e / 2 ** i, l / 2 ** i))
            for i in range(1, N):
                h = l / 2 ** (rp + i)
                for e in (0, 1):
                    lo, hi = ((q - l / 2 ** i, q - l / 2 ** (i + 1)) if e else (q + l / 2 ** (i + 1), q + l / 2 ** i))
                    b = lo
                    while b < hi:
                        p = (b + h / 4, h / 4); nxt.append(p)
                        if j + 1 < levels:
                            for m in range(1, k):
                                L = p[1] * 2 ** (m * r); S.add((L * (p[0] // L), L))
                        b += h
        gen = nxt
    # tree by sorting: intervals are nested or disjoint
    I = sorted(S, key=lambda t: (t[0], -t[1])); stack = []; ratio = 0; kids = {}; mass = {}
    for (a, l) in I:
        while stack and stack[-1][0] + stack[-1][1] <= a: stack.pop()
        if stack:
            t = stack[-1]; assert a + l <= t[0] + t[1]; ratio = max(ratio, t[1] / l); kids[t] = kids.get(t, 0) + 1
        for t in stack: mass[t] = mass.get(t, 0) + l
        mass[(a, l)] = mass.get((a, l), 0) + l; stack.append((a, l))
    return len(S), ratio, max(kids.values()), max(m / t[1] for t, m in mass.items())

print("brute force, n=1: size, max ratio (bound 2^(r+3)), max children (bound 2^(r+3)), Carleson constant")
for N, k, r, lev in [(3, 1, 4, 2), (3, 2, 4, 2), (4, 2, 4, 2), (3, 3, 2, 2), (3, 2, 3, 3)]:
    s, ra, ch, ca = brute(N, k, r, lev)
    print("N=%d k=%d r=%d levels=%d: %7d  %s <= %d  %d <= %d  %.4f <= %.4f; recursion %.4f" % (N, k, r, lev, s, ra, 2 ** (r + 3), ch, 2 ** (r + 3), float(ca), 4 * (k + 1) / 3, float(carleson(1, N, k, r, lev))))
