# Curated by Paata Ivanisvili
# Lemma 8delta: hostile search at fixed c: one long component and k short ones on both sides (the shape suggested by the bathtub argument), quotient measure/mu_d for d >= .03.
import sys, time, numpy as np
from defect import mu, level, mk
from martin import Martin
rng = np.random.default_rng(12); lim = float(sys.argv[1]); out = []
def ratio(l, g, c): S = mk(l, g); M = Martin(S); d = 1-2*M.max(); return (1+level(S, c, M))/mu(max(d, 0.), c), d
for c in (1.3, 2., 4.):
    best = (0,)
    for k in (2, 4, 8):
        t0 = time.time(); n = 2*k+1; l = np.full(n, .01); l[k] = 1.; g = np.full(n-1, .02); cur = (0, 0)
        while time.time()-t0 < lim/9:
            l2, g2 = l*np.exp(rng.normal(0, .15, n)), g*np.exp(rng.normal(0, .15, n-1))
            if cur[0] == 0: l2, g2 = l, g
            r = ratio(l2, g2, c)
            if r[1] >= .03 and r[0] > cur[0]: cur, l, g = r, l2, g2
            elif cur[0] == 0: l = l*np.where(np.arange(n) == k, 1, 1.3)
        best = max(best, (float(cur[0]), float(cur[1]), n))
    out.append((c,)+tuple(round(x, 5) for x in best))
print('hostile search, d >= .03: (c, largest measure/mu_d, d, number of components):', out)
