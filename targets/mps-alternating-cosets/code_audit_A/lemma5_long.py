# Curated by Paata Ivanisvili
"""Lemma 5, saturation in the number of the junctions: the worst family (all exponents close to 3/4) and the jump 1/2, up to 15 junctions, k in the middle of the chain; the points y are the same in the common part."""
import numpy as np
from genfun import *
for kind, al in (('plus', .26), ('half', .5)):
    out = []
    for s in (6, 8, 10, 12, 14, 16):
        L = [2**i for i in range(s)]; c = Chain(L, [1 + al]*(s - 1)).setk(s//2); rng = np.random.default_rng(1); pm = c.p1[-1]
        y = np.concatenate([p + sg*10**np.linspace(-2, np.log10(max(p/2.2, .1)), 5) for p in c.p for sg in (-1, 1)] + [-10**rng.uniform(-1, np.log10(1.8*pm), 150)]); z = c.zeros(-c.M + 0., 4.2*pm); d = dist(y, z); ok = d > 1e-7; y, d = y[ok], d[ok]
        r = np.exp(c.S(y)[0])/(d*c.w(y)*(1 + 2.0**-c.k*np.abs(y))**-2); out.append(f"{s - 1}: {r.min():.1e} to {r.max():.1e}")
    print(kind, " junctions: quotient   ", ";  ".join(out), flush=True)
