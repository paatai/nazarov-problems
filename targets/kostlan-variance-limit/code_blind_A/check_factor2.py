"""Evidence-only sanity check of the constant in H1 for m = 2.

H1 predicts  Var N(f_n) / n  ->  2 |S^2| sigma^2_BF(2) = 8 pi sigma^2_BF(2).

Part "bf":     Monte Carlo estimate of sigma^2_BF(2) = lim Var N_BF(Lambda_L) / L^2, where N_BF(Lambda_L) counts nodal
               components contained in the box (clusters of either sign not touching the box boundary; 4-connectivity for
               positive and 8-connectivity for negative cells, a matching pair).
Part "sphere": Monte Carlo of Var N(f_n) / n for Kostlan on S^2 (sign clusters on the convex-hull triangulation of
               Fibonacci points; N = #clusters - 1).

Usage:  python3 check_factor2.py bf     > bf.json
        python3 check_factor2.py sphere > sphere.json
"""
import json
import math
import sys

import numpy as np
import scipy.ndimage as ndi


def bf_counts(L, h, nsamp, seed, pad=8.0):
    rng = np.random.default_rng(seed)
    n = int(round((L + 2 * pad) / h))
    T = n * h
    x = np.arange(n) * h
    x = np.minimum(x, T - x)
    # q * q = exp(-|x|^2/2) for q(x) = (2/pi)^{1/2} exp(-|x|^2) in dimension 2
    q = math.sqrt(2 / math.pi) * np.exp(-(x[:, None] ** 2 + x[None, :] ** 2))
    qhat = np.fft.rfft2(q)
    i0 = int(round(pad / h))
    i1 = i0 + int(round(L / h))
    s4 = ndi.generate_binary_structure(2, 1)
    s8 = ndi.generate_binary_structure(2, 2)
    counts = np.empty(nsamp, dtype=np.int64)
    for k in range(nsamp):
        w = rng.standard_normal((n, n))
        f = np.fft.irfft2(np.fft.rfft2(w) * qhat, s=(n, n)) * h
        g = f[i0:i1, i0:i1]
        c = 0
        for mask, st in ((g > 0, s4), (g <= 0, s8)):
            lab, nl = ndi.label(mask, structure=st)
            border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
            c += nl - int(np.count_nonzero(border))
        counts[k] = c
    return counts


def fibonacci_sphere(npts):
    i = np.arange(npts) + 0.5
    z = 1 - 2 * i / npts
    r = np.sqrt(1 - z * z)
    phi = math.pi * (3 - math.sqrt(5)) * i
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], axis=1)


def sphere_counts(n, npts, nsamp, seed, batch=50):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import ConvexHull

    rng = np.random.default_rng(seed)
    P = fibonacci_sphere(npts)
    tri = ConvexHull(P).simplices
    e = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [0, 2]]])
    e = np.unique(np.sort(e, axis=1), axis=0)
    alphas = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
    lgn = math.lgamma(n + 1)
    M = np.empty((npts, len(alphas)), dtype=np.float32)
    for j, (a, b, c) in enumerate(alphas):
        coef = math.exp(0.5 * (lgn - math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(c + 1)))
        M[:, j] = (coef * P[:, 0] ** a * P[:, 1] ** b * P[:, 2] ** c).astype(np.float32)
    counts = []
    done = 0
    while done < nsamp:
        bsz = min(batch, nsamp - done)
        F = M @ rng.standard_normal((len(alphas), bsz)).astype(np.float32)
        for k in range(bsz):
            s = F[:, k] > 0
            keep = s[e[:, 0]] == s[e[:, 1]]
            ee = e[keep]
            A = coo_matrix((np.ones(len(ee)), (ee[:, 0], ee[:, 1])), shape=(npts, npts))
            ncomp, _ = connected_components(A, directed=False)
            counts.append(ncomp - 1)
        done += bsz
    return np.array(counts)


def summary(c):
    c = np.asarray(c, dtype=float)
    k = len(c)
    v = c.var(ddof=1)
    m4 = np.mean((c - c.mean()) ** 4)
    se_v = math.sqrt(max(m4 - v * v * (k - 3) / (k - 1), 0) / k)
    return {"nsamp": k, "mean": c.mean(), "var": v, "se_var": se_v}


if __name__ == "__main__":
    part = sys.argv[1]
    res = {}
    if part == "bf":
        h = 0.25
        for L, ns in ((32, 1500), (64, 1500), (128, 800)):
            s = summary(bf_counts(L, h, ns, seed=1000 + L))
            s["L"] = L
            s["h"] = h
            s["var_over_area"] = s["var"] / L ** 2
            s["se_var_over_area"] = s["se_var"] / L ** 2
            res[f"L{L}"] = s
            print(json.dumps(s), file=sys.stderr, flush=True)
    elif part == "sphere":
        for n, npts, ns in ((24, 12000, 1500), (48, 20000, 1500)):
            s = summary(sphere_counts(n, npts, ns, seed=2000 + n))
            s["n"] = n
            s["npts"] = npts
            s["var_over_n"] = s["var"] / n
            s["se_var_over_n"] = s["se_var"] / n
            res[f"n{n}"] = s
            print(json.dumps(s), file=sys.stderr, flush=True)
    print(json.dumps(res, indent=1))
