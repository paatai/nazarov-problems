# Curated by Paata Ivanisvili
# Sanity check for the optional strengthening (all p > 2): the choice of L and Q = 2L gives Q ~ M^((p-2)/2),
# and the thinning argument uses only theta >= 1/2.
import math
print("Curated by Paata Ivanisvili")
for p in (2.5, 3.0, 3.7, 4.0, 5.0, 7.3):
    out = []
    for M in (10**2, 10**3, 10**4, 10**5):
        L = 1
        lo, hi = 1, 10**14
        def ok(L):
            d = (2.0 * M * L) ** (2.0 / p - 1)
            return d >= 1 or L * math.log1p(-d) <= -math.log(2)
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid): hi = mid
            else: lo = mid + 1
        L = lo
        out.append(2 * L / M ** ((p - 2) / 2))
    print("p =", p, " Q / M^((p-2)/2) for M = 1e2..1e5:", ["%.3f" % x for x in out])
