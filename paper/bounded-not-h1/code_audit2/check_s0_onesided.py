"""Audit 2: Proposition A of addendum_s0.md.  Same coupling L (|L| = m) as in check_s0.py, but the negative spectrum stays away from 0:
A = diag(R^{-2j} ; -(1/2+1/(2j+2))), j < N.  Prediction: min |kappa|_{K_s}/[x]_s stays bounded below as N grows, also for s close to 1/2.
For comparison the two-sided operator of check_s0.py at the same s.  Evidence only."""
import math
import check_s0 as c
from mpmath import mp, mpf, nstr
m, R = 0.99, 10
old = c.build
def onesided(N, R, m):
    a, M = old(N, R, m)
    for j in range(N): a[2*j+1] = -(mpf(1)/2+mpf(1)/(2*j+2))
    return a, M
print("m = %s, R = %s;  min |kappa|/[x]_s for N = 6, 12, 18, 24" % (m, R))
for s in ('0.51', '0.52', '0.55', '0.7'):
    for name, b in (("one-sided", onesided), ("two-sided", old)):
        c.build = b; v = []
        for N in (6, 12, 18, 24):
            mp.dps = int(2*N*math.log10(R))+70
            v.append(nstr(c.ratios(N, R, m, [s])[0][0], 4))
        print("  s = %-5s %s: %s" % (s, name, v), flush=True)
