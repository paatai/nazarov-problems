# Curated by Paata Ivanisvili
"""Lemma 5 of constructor_A.md: the ratio |S_k(y)| / (delta(y) w(y) (1+2^-k|y|)^-2) must stay between two constants that do not depend on the number s of the junctions.  Evidence only."""
import numpy as np
from genfun import *
rng = np.random.default_rng(1)
for kind in ('half', 'plus', 'minus', 'random', 'short'):
    for s in (4, 7, 10, 12):
        lo, hi, hm = 9e99, 0, 0
        for tr in range(2):
            L, G = dyadic(s, kind, rng); c = Chain(L, G); pm = c.p1[-1]
            for k in sorted({2, s//2, s - 1, s + 2}):
                c.setk(k); hm = max(hm, c.hmax); y = np.concatenate([10**rng.uniform(-2, np.log10(4*pm), 120), -10**rng.uniform(-2, np.log10(1.9*pm), 160)] + [p + rng.choice([-1, 1], 14)*10**rng.uniform(-3, np.log10(p/2), 14) for p in c.p])
                z = c.zeros(-c.M + 0., 4.2*pm); y = y[(y > -c.M*.9) & (y < 4*pm)]; d = dist(y, z); ok = d > 1e-9; y, d = y[ok], d[ok]
                r = np.exp(c.S(y)[0])/(d*c.w(y)*(1 + 2.0**-k*np.abs(y))**-2); lo, hi = min(lo, r.min()), max(hi, r.max())
        print(f"{kind:7s} junctions={s-1:2d}: ratio between {lo:.2e} and {hi:.2e};  max |h| = {hm:.2f};  sum of the exponents {c.al.sum():+.2f}", flush=True)
