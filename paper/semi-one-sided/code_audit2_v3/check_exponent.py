# Curated by Paata Ivanisvili
# Paper audit 2 of version 3: size of log|hat h(N)|/log rho for extremal functions with longer tails
# (combs with an exceptional index, and all sets of 6 of 12 cells).  Evidence only.
import itertools

from flint import ctx

import check_thmG as c

for i, k in ((1, [2, 4]), (1, [1, 2, 4]), (2, [1, 2, 4, 8]), (0, [1, 2])):
    F = c.comb(i, 32)
    for L in (-5, -10, -20):
        out = []
        for M in (20, 40, 80, 120):
            ctx.prec = 400
            stats = [9.0, None, 0]
            c.bounds(F, k, L, M, stats)
            out.append(round(stats[0], 4))
        print(f"comb 2^{i}, head {k}, rho=1e{L}, tail degree 20, 40, 80, 120: exponents {out}")

ctx.prec = 200
stats = [9.0, None, 0]
seen = set()
for s in itertools.combinations(range(12), 6):
    r = min(tuple(sorted((x + t) % 12 for x in s)) for t in range(12))
    if r not in seen:
        seen.add(r)
        c.bounds(c.Set(12, r), [1, 2, 4], -8, 40, stats)
print(f"sets of 6 of 12 cells up to rotation: {len(seen)}; rho=1e-8, head [1, 2, 4], tail degree 40: smallest exponent {stats[0]:.4f} for cells {stats[1][2]}")
print(f"checks: {c.COUNT}, failures: {c.FAIL}")
