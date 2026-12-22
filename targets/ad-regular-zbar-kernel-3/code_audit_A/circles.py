"""Curated by Paata Ivanisvili

Lemma 3.2 of the audited file on a set where C is really unbounded near the support (evidence only): the 4-corner Cantor set and a 3-corner set whose
maps turn by 0.7, natural measure, circles bd B(x,r), x in the set, r in [sigma, 1.4 sigma]. For each circle: the smallest K for which
|C(z) - V| <= K + kappa log(sigma/d(z)) on the circle (V = C at a point at distance about sigma from the set), and the mean of (sigma/d)^(1/2).
Printed: for several generations n (points of the circle are resolved down to the distance ratio^n) the K that serves 75 % of all r.
If the lemma holds, this K stays bounded when n grows, for every fixed kappa > 0; for kappa = 0 and for the worst r it need not.
"""
import numpy as np
from cumulants import cells, SETS
rng = np.random.default_rng(5)


def run(name, gens, sigma):
    pat = SETS[name]; ratio = pat[0][0]
    for n in gens:
        z, m = cells(pat, n); h = ratio ** n
        out = {0.0: [], 1 / 64: [], 1 / 32: [], 0.1: []}; T2 = []; worst = []
        for _ in range(60):
            x = z[rng.integers(len(z))]; r = sigma * rng.uniform(1, 1.4)
            th = np.arange(4000) * 2 * np.pi / 4000; p = x + r * np.exp(1j * th)
            step = 2 * np.pi * r / 4000
            while step > h / 3:                                       # refine near the set only
                d = np.array([abs(z - q).min() for q in p]); keep = d < 3 * step + h
                p = np.concatenate([p, *(x + r * np.exp(1j * (np.angle(p[keep] - x) + s * step / (4 * r))) for s in (-2, -1, 1, 2))]) if keep.any() else p
                step /= 4
            d = np.array([abs(z - q).min() for q in p])
            C = np.array([np.sum(m / (q - z)) for q in p])
            g = x + sigma * 2 * np.exp(1j * np.linspace(0, 6.28, 40)); dg = np.array([abs(z - q).min() for q in g]); V = np.sum(m / (g[dg.argmax()] - z))
            ok = d > 0.55 * h                                         # closer points see single atoms, not the measure
            for kap in out: out[kap].append(np.max(abs(C - V)[ok] - kap * np.log(np.maximum(sigma / d[ok], 1))))
        print(f"   {name}, sigma={sigma}, n={n}: K for 75 % of the circles: " + ", ".join(f"kappa={k:.3f}: {np.quantile(v, .75):.2f}" for k, v in out.items()) + f";  worst circle, kappa=0: {max(out[0.0]):.2f}")


if __name__ == "__main__":
    run("4-corner", (3, 4, 5, 6), 0.3)
    run("3-corner, turned by 0.7", (4, 5, 6, 7), 0.3)
