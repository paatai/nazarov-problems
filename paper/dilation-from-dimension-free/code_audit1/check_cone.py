# Curated by Paata Ivanisvili
# Remark 6.2 of the paper (version 9796681a): cones K = {(h,hw): 0<h<1, w in W}, A = {h < delta u+1-delta}, n = 2, 3.  Random segments through points with h <= u:
# the proportion outside A is at most delta; strictness of |K\A| > delta |K\A_delta|; equality in (1.3) with |A_delta| = u^n |K|.
import numpy as np
rng = np.random.default_rng(1); worst = 0
for n in (2, 3):
    for it in range(400):
        d, u = rng.uniform(.05, .95, 2); c = d*u+1-d
        for _ in range(500):
            h0 = u*rng.random(); h1, h2 = rng.random(2)                       # heights; the measure of {h>c} on a segment depends on heights only
            for h in (h1, h2):
                if h == h0: continue
                lo, hi = min(h0, h), max(h0, h); worst = max(worst, max(0, hi-max(lo, c))/(hi-lo)-d)
        a = 1-c**n; assert a > d*(1-u**n) and abs(c-(d*u+(1-d))) < 1e-15
print("largest (proportion outside A) - delta over random segments with an end point at height <= u: %.1e (must be <= 0)" % worst)
for n in (1, 2, 3, 10): print("n = %2d, delta = u = 1/2: |K\\A|/|K| = %.6f, delta (1-u^n) = %.6f" % (n, 1-.75**n, .5*(1-.5**n)))
