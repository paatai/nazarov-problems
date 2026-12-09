"""N6: the Korenovskyy-Lerner-Stokolos example E = [0,1]^2 minus [1/2,1]^2 (an L-shape), level t.

Local operator M_{Q0} (squares inside Q0 = [0,1]^2) versus global operator M (all squares).  We compute lower bounds for
|{M 1_E > t}| by maximising the density over a grid of squares (s, a, b) containing each sample point, and report
t |{M 1_E > t}| / |E|.  A value < 1 for the local operator means the local restricted reverse weak-type bound with constant
1/t fails for this E (the KLS obstruction); only lower bounds on the level set are computed, so values >= 1 are rigorous up to
the quadrature of the level-set area, values < 1 are evidence (refined with finer grids).
Output: kls_local_vs_global.json.
"""
import json, math
import numpy as np


def overlap_quarter(a, b, s):
    ox = np.clip(np.minimum(a + s, 1.0) - np.maximum(a, 0.5), 0, None)
    oy = np.clip(np.minimum(b + s, 1.0) - np.maximum(b, 0.5), 0, None)
    return ox * oy


def overlap_E(a, b, s):
    ox = np.clip(np.minimum(a + s, 1.0) - np.maximum(a, 0.0), 0, None)
    oy = np.clip(np.minimum(b + s, 1.0) - np.maximum(b, 0.0), 0, None)
    return ox * oy - overlap_quarter(a, b, s)


def max_density(x, y, local, ns=160, nu=41):
    best = 0.0
    smax = 1.0 if local else 6.0
    for s in np.concatenate([np.linspace(0.005, 1.0, ns), np.linspace(1.0, smax, 40)[1:] if not local else []]):
        u = np.linspace(0, 1, nu)
        A, B = np.meshgrid(x - s * u, y - s * u, indexing="ij")
        if local:
            ok = (A >= -1e-12) & (A + s <= 1 + 1e-12) & (B >= -1e-12) & (B + s <= 1 + 1e-12)
            if not ok.any():
                continue
        else:
            ok = np.ones_like(A, bool)
        d = overlap_E(A, B, s) / (s * s)
        m = d[ok].max()
        best = max(best, m)
    return best


def level_area(t, local, h):
    xs = np.arange(h / 2, (1.0 if local else 2.5), h) - (0.0 if local else 0.75)
    pts = [(x, y) for x in xs for y in xs]
    area_E = 0.75
    cnt = 0
    for (x, y) in pts:
        inE = (0 <= x <= 1 and 0 <= y <= 1) and not (x > 0.5 and y > 0.5)
        if inE or max_density(x, y, local) > t:
            cnt += 1
    return cnt * h * h, area_E


if __name__ == "__main__":
    out = []
    for t in [0.8, 0.875, 0.95]:
        for local, h in [(True, 1 / 64), (False, 1 / 32)]:
            A, aE = level_area(t, local, h)
            row = {"t": t, "local": local, "grid_h": h, "level_area_lower": A, "t*area/|E|": t * A / aE}
            out.append(row)
            print(row, flush=True)
            json.dump(out, open("kls_local_vs_global.json", "w"), indent=1)
