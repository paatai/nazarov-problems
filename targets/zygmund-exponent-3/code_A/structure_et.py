# Curated by Paata Ivanisvili
"""Structure of the best sets found for Erdos-Turan blocks: where are the components?"""
import math, sys
import numpy as np
import extremal_sets as X

X.M = 1 << 14
X.x = np.arange(X.M) / X.M
rng = np.random.default_rng(7)
X.rng = rng


def comps(mask):
    M = len(mask)
    starts = np.where(mask & ~np.roll(mask, 1))[0]
    out = []
    for s in starts:
        e = s
        while mask[(e + 1) % M]:
            e += 1
        out.append((s / M, (e - s + 1) / M))
    return out


for p, mu in ((23, 0.05), (23, 0.016), (23, 0.008), (31, 0.012), (31, 0.006)):
    L = X.erdos_turan(p)
    lam_arc = max(np.linalg.eigvalsh(X.matrix(X.arc(mu), L))[0], 1e-300)
    best = (None, None)
    for tr in range(18):
        start = X.random_arcs(mu, int(rng.integers(1, 12))) if tr % 2 else (rng.random(X.M) < mu)
        lam, m = X.descend(start, L, mu)
        if best[0] is None or lam < best[0]:
            best = (lam, m)
    lam, m = best
    cs = comps(m)
    pos = sorted(round((c + l / 2) * 2 * p, 2) for c, l in cs)
    print(f"ET p={p} span={L.max()} mu={mu}: mu*(-log lam) arc {-mu*math.log(lam_arc):.3f}, best {-mu*math.log(lam):.3f}, "
          f"{len(cs)} comps; centres times 2p (mod 2p): {pos[:14]}; lengths*2p: {sorted(round(l*2*p,3) for c,l in cs)[:14]}",
          flush=True)
