"""Hostile audit: independent lower bounds for t|{M 1_E > t}|/|E|, E = [0,1]^2 minus [1/2,1]^2 (KLS set),
local operator (squares inside [0,1]^2) and global operator (all squares).  Exact |Q cap E| by interval overlaps; the sup is
taken over a finite family of squares (side s on a log grid, x at relative position (alpha, beta) in the square), so the
computed level sets are subsets of the true ones and the ratios are lower bounds up to the sample-grid quadrature.
Output: kls_check.out (stdout), kls_check.json."""
import json
import numpy as np


def ov(a, b, lo, hi):
    return np.clip(np.minimum(b, hi) - np.maximum(a, lo), 0, None)


def dens(a, b, s):
    q = ov(a, a + s, 0, 1) * ov(b, b + s, 0, 1) - ov(a, a + s, 0.5, 1) * ov(b, b + s, 0.5, 1)
    return q / (s * s)


def level_measure(t, local, h):
    if local:
        xs = np.arange(h / 2, 1, h)
    else:
        xs = np.arange(-1.0 + h / 2, 2.0, h)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    X = X.ravel(); Y = Y.ravel()
    best = np.zeros_like(X)
    sides = np.exp(np.linspace(np.log(0.01), np.log(1.0 if local else 3.0), 70))
    fr = np.linspace(0, 1, 21)
    for s in sides:
        for al in fr:
            a = X - al * s
            for be in fr:
                b = Y - be * s
                d = dens(a, b, s)
                if local:
                    ok = (a >= -1e-12) & (b >= -1e-12) & (a + s <= 1 + 1e-12) & (b + s <= 1 + 1e-12)
                    d = np.where(ok, d, 0)
                best = np.maximum(best, d)
    return (best > t).sum() * h * h


if __name__ == "__main__":
    E = 0.75
    out = {}
    for t in (0.8, 0.875, 0.95):
        loc = level_measure(t, True, 1 / 100)
        glo = level_measure(t, False, 1 / 50)
        out[str(t)] = {"local_ratio_lb": round(t * loc / E, 4), "global_ratio_lb": round(t * glo / E, 4)}
        print(t, out[str(t)], flush=True)
    json.dump(out, open("kls_check.json", "w"), indent=1)
