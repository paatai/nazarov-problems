# Curated by Paata Ivanisvili
# Hill climbing over the frequencies (evidence only): is there a frequency set whose best gain on a set G, |G| = x, exceeds that of one cluster (Chebyshev type)?
import numpy as np, sys
sys.argv = sys.argv[:1]
from gain_search import alternate, start_sets
rng = np.random.default_rng(4)
def V(t, w): return np.exp(1j * np.outer(t - .5, w))
def gain(w, x, G0=None, N=700):
    t = (np.arange(N) + .5) / N; b = (-1, None)
    for G in ([G0] if G0 is not None else []) + [start_sets(t, x, 'end')] + ([] if G0 is not None else [start_sets(t, x, 'mid'), start_sets(t, x, 'blocks')]):
        g, G1, _ = alternate(V(t, w), x, G, it=8)
        if g > b[0]: b = (g, G1)
    return b
print("Curated by Paata Ivanisvili")
for x in (.1,):
    for n in (5, 7):
        ref = gain(np.arange(n) * (.8 if n == 5 else 1.2), x)[0]; out = []
        for F in (15, 60, 200):
            for rep in range(2):
                w = np.sort(rng.uniform(0, F, n)); g, G = gain(w, x); g0 = g; step = .3
                for it in range(80):
                    w2 = w.copy(); k = rng.integers(n)
                    w2[k] = rng.uniform(0, F) if rng.random() < .3 else w[k] + rng.normal() * step * F / n
                    w2 = np.sort(np.clip(w2, 0, F))
                    if np.diff(w2).min() < (.4 if n == 5 else 1.): continue
                    g2, G2 = gain(w2, x, G)
                    if g2 > g: w, g, G = w2, g2, G2
                    elif it % 25 == 24: step *= .6
                out.append((g, F, g0, np.round(w, 1)))
        out.sort(key=lambda z: -z[0])
        print(f"x={x} n={n}: one tight cluster {ref:.3f}; best of 6 climbs {out[0][0]:.3f} (window {out[0][1]}, start {out[0][2]:.3f}), frequencies {out[0][3]};"
              f" best in the windows 15/60/200: " + "/".join(f"{max(o[0] for o in out if o[1]==F):.3f}" for F in (15, 60, 200)), flush=True)
