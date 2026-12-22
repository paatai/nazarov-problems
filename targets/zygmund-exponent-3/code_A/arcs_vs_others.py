# Curated by Paata Ivanisvili
"""For greedy B_2-sets (Mian-Chowla prefixes, and greedy sets from a random start), compare the arc with the best
set found by alternating descent from random starts.  Output: mu * (-log lambda_min) for the arc and for the best
other local minimum.  Evidence only."""
import math
import numpy as np
import extremal_sets as X

X.M = 1 << 14
X.x = np.arange(X.M) / X.M
rng = np.random.default_rng(11)
X.rng = rng


def greedy_random(k, top):
    a, diffs = [0], set()
    cand = list(range(1, top)); rng.shuffle(cand)
    for c in cand:
        d = {abs(c - b) for b in a}
        if len(d) == len(a) and not (d & diffs):
            a.append(c); diffs |= d
            if len(a) == k:
                break
    return np.array(sorted(a))


sets = [("Mian-Chowla 20", X.mian_chowla(20)), ("Mian-Chowla 28", X.mian_chowla(28)),
        ("greedy random 20 in [0,800)", greedy_random(20, 800))]
for name, L in sets:
    for mu in (0.1, 0.05, 0.03):
        lam_arc, _ = X.descend(X.arc(mu), L, mu)
        best = None
        for tr in range(14):
            start = X.random_arcs(mu, int(rng.integers(2, 10))) if tr % 2 else X.cantor(mu, int(rng.integers(2, 5)), 0.15)
            lam, m = X.descend(start, L, mu)
            if X.components(m) > 1 and (best is None or lam < best[0]):
                best = (lam, X.components(m))
        b = f"{-mu*math.log(best[0]):.3f} ({best[1]} comps)" if best else "none"
        print(f"{name} (span {L.max()-L.min()}), mu={mu}: arc {-mu*math.log(lam_arc):.3f}, best multi-component {b}", flush=True)
