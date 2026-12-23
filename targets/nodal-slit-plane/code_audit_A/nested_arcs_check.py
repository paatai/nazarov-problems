# Curated by Paata Ivanisvili
"""Exhaustive check of Step 2 of the supplement in audit_hostile_A.md on a grid of angles (exact integer arithmetic).
Families x_1 <= ... <= x_n <= y_n <= ... <= y_1 <= x_1 + m, x_1 = 0, angles in units of 2 pi/m.
P = {(x_j,y_j), (y_j,x_j)} mod m.  Claim: P + (b,b) = P (mod m) is possible only for 2b = 0 (mod m)."""
from itertools import combinations_with_replacement as cwr
for m, nmax in ((12, 5), (15, 4), (16, 4)):
    total, good = 0, {}
    for n in range(1, nmax + 1):
        for s in cwr(range(m + 1), 2 * n - 1):
            x, y = (0,) + s[:n - 1], s[n - 1:][::-1]
            P = {(a % m, b % m) for a, b in zip(x, y)} | {(b % m, a % m) for a, b in zip(x, y)}
            total += 1
            for b in range(1, m):
                if all(((u + b) % m, (v + b) % m) in P for u, v in P):
                    good[b] = good.get(b, 0) + 1
    print('m = %d, n <= %d: %d families; rotations b that leave some P invariant: %s' % (m, nmax, total, good or 'none'))
