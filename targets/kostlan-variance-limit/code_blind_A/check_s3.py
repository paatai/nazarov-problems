"""Evidence-only: Monte Carlo of Var N(f_n) / n^{3/2} for Kostlan on S^3.

Sign clusters of the PL interpolation on the convex-hull triangulation of uniform random points on S^3; N = #clusters - 1.
H1 predicts the limit 4 pi^2 sigma^2_BF(3).

Usage: python3 check_s3.py > s3.json                     (n = 8, 12)
       python3 check_s3.py 16:80000:600 20:110000:400 > s3b.json
"""
import json
import math
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull


def s3_counts(n, npts, nsamp, seed, batch=25):
    rng = np.random.default_rng(seed)
    P = rng.standard_normal((npts, 4))
    P /= np.linalg.norm(P, axis=1, keepdims=True)
    simp = ConvexHull(P).simplices
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    e = np.concatenate([simp[:, list(p)] for p in pairs])
    e = np.unique(np.sort(e, axis=1), axis=0)
    alphas = [(a, b, c, n - a - b - c) for a in range(n + 1) for b in range(n + 1 - a) for c in range(n + 1 - a - b)]
    lgn = math.lgamma(n + 1)
    M = np.empty((npts, len(alphas)), dtype=np.float32)
    for j, al in enumerate(alphas):
        coef = math.exp(0.5 * (lgn - sum(math.lgamma(x + 1) for x in al)))
        col = coef * np.ones(npts)
        for i, x in enumerate(al):
            col = col * P[:, i] ** x
        M[:, j] = col.astype(np.float32)
    counts = []
    done = 0
    while done < nsamp:
        bsz = min(batch, nsamp - done)
        F = M @ rng.standard_normal((len(alphas), bsz)).astype(np.float32)
        for k in range(bsz):
            s = F[:, k] > 0
            ee = e[s[e[:, 0]] == s[e[:, 1]]]
            A = coo_matrix((np.ones(len(ee)), (ee[:, 0], ee[:, 1])), shape=(npts, npts))
            ncomp, _ = connected_components(A, directed=False)
            counts.append(ncomp - 1)
        done += bsz
    return np.array(counts, dtype=float), len(e)


if __name__ == "__main__":
    res = {}
    runs = [tuple(int(x) for x in a.split(":")) for a in sys.argv[1:]] or [(8, 30000, 800), (12, 40000, 800)]
    for n, npts, ns in runs:
        c, ne = s3_counts(n, npts, ns, seed=4000 + n)
        v = c.var(ddof=1)
        m4 = np.mean((c - c.mean()) ** 4)
        se_v = math.sqrt(max(m4 - v * v * (ns - 3) / (ns - 1), 0) / ns)
        s = {"n": n, "npts": npts, "edges": ne, "nsamp": ns, "mean": c.mean(), "var": v, "se_var": se_v,
             "var_over_n32": v / n ** 1.5, "se_var_over_n32": se_v / n ** 1.5}
        res[f"n{n}"] = s
        print(json.dumps(s), file=sys.stderr, flush=True)
    print(json.dumps(res, indent=1))
