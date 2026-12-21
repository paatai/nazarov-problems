"""Evidence-only: Monte Carlo estimate of sigma^2_BF(3) = lim Var N_BF(Lambda_L) / L^3 for the 3D Bargmann-Fock field.

H1 predicts Var N(f_n) / n^{3/2} -> 2 |S^3| sigma^2_BF(3) = 4 pi^2 sigma^2_BF(3); compare with the S^3 Monte Carlo value
0.013-0.015 quoted in problems/N094-.../problem.tex.  Counting: clusters of either sign not touching the box boundary,
6-connectivity for positive and 26-connectivity for negative cells (a matching pair).

Usage: python3 check_bf3d.py > bf3d.json
"""
import json
import math
import sys

import numpy as np
import scipy.ndimage as ndi


def bf3_counts(L, h, nsamp, seed, pad=6.0):
    rng = np.random.default_rng(seed)
    n = int(round((L + 2 * pad) / h))
    T = n * h
    x = np.arange(n) * h
    x = np.minimum(x, T - x)
    r2 = x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2
    q = (2 / math.pi) ** 0.75 * np.exp(-r2)
    qhat = np.fft.rfftn(q)
    i0 = int(round(pad / h))
    i1 = i0 + int(round(L / h))
    s6 = ndi.generate_binary_structure(3, 1)
    s26 = ndi.generate_binary_structure(3, 3)
    counts = np.empty(nsamp, dtype=np.int64)
    for k in range(nsamp):
        w = rng.standard_normal((n, n, n))
        f = np.fft.irfftn(np.fft.rfftn(w) * qhat, s=(n, n, n)) * h ** 1.5
        g = f[i0:i1, i0:i1, i0:i1]
        c = 0
        for mask, st in ((g > 0, s6), (g <= 0, s26)):
            lab, nl = ndi.label(mask, structure=st)
            faces = np.concatenate([lab[0].ravel(), lab[-1].ravel(), lab[:, 0].ravel(), lab[:, -1].ravel(),
                                    lab[:, :, 0].ravel(), lab[:, :, -1].ravel()])
            border = np.unique(faces)
            c += nl - int(np.count_nonzero(border))
        counts[k] = c
    return counts


if __name__ == "__main__":
    res = {}
    h = 0.25
    for L, ns in ((12, 600), (18, 500), (24, 300)):
        c = bf3_counts(L, h, ns, seed=3000 + L).astype(float)
        v = c.var(ddof=1)
        m4 = np.mean((c - c.mean()) ** 4)
        se_v = math.sqrt(max(m4 - v * v * (ns - 3) / (ns - 1), 0) / ns)
        s = {"L": L, "h": h, "nsamp": ns, "mean": c.mean(), "var": v, "se_var": se_v,
             "var_over_vol": v / L ** 3, "se_var_over_vol": se_v / L ** 3}
        res[f"L{L}"] = s
        print(json.dumps(s), file=sys.stderr, flush=True)
    print(json.dumps(res, indent=1))
