"""Slab in the ball basis, recomputed with Gauss-Legendre quadrature (Section 7.1 of the paper).

lim_R R_p(f_R) = 2 int_0^1 p t^{p-1} R_t dt = 2 int_0^oo p e^{-pL} R_{e^{-L}} dL  (Remark 7.1), with R_t = R_of_t from
ball_slab.py.  ball_slab.py integrates with the trapezoid rule in L, which is about 0.3% too high at p = 4; here we use
composite Gauss-Legendre quadrature on the panels EDGES with m = 20 and m = 40 nodes per panel.  R_of_t loses accuracy
for L = log(1/t) above about 14 (at n = 800; about 16 at n = 1), while t R_t has converged to its limit A to about 1e-8 for
n >= 2 by L = 10 (A = 1 - t/2 at n = 1).  So the panels stop at L = 10 and the tail L > 10 uses R_t = A/t with
A = t R_t at L = 10.  At n = 1 the exact values are (p+1)/(p-1).
Output: ball_slab_gl.txt (one JSON line per n).
Usage: python3 ball_slab_gl.py [n ...]
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ball_slab import R_of_t

EDGES = [0, 1e-6, 1e-4, 1e-2, 0.1, 0.5, 1, 2, 3.5, 5, 7.5, 10]
PS = (1.5, 2.0, 4.0)


def ratios(n, m):
    x, w = np.polynomial.legendre.leggauss(m)
    tot = {p: 0.0 for p in PS}
    for a, b in zip(EDGES[:-1], EDGES[1:]):
        for xi, wi in zip(x, w):
            L = 0.5 * (b - a) * xi + 0.5 * (a + b)
            R = R_of_t(n, math.exp(-L))
            for p in PS:
                tot[p] += 0.5 * (b - a) * wi * p * math.exp(-p * L) * R
    Lm = EDGES[-1]
    A = math.exp(-Lm) * R_of_t(n, math.exp(-Lm))
    for p in PS:
        tot[p] += p * A * math.exp(-(p - 1) * Lm) / (p - 1)
    return {p: 2 * tot[p] for p in PS}


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 10, 100, 800]
    lines = []
    for n in ns:
        r20, r40 = ratios(n, 20), ratios(n, 40)
        row = {"n": n,
               "ratio_p_m40": {str(p): round(r40[p], 6) for p in PS},
               "ratio_over_sqrt_n_plus_2_m40": {str(p): round(r40[p] / math.sqrt(n + 2), 6) for p in PS},
               "ratio_p_m20": {str(p): round(r20[p], 6) for p in PS},
               "max_rel_diff_m20_m40": float("%.1e" % max(abs(r20[p] / r40[p] - 1) for p in PS))}
        if n == 1:
            row["exact_n1"] = {str(p): round((p + 1) / (p - 1), 6) for p in PS}
        print(json.dumps(row), flush=True)
        lines.append(json.dumps(row))
        open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ball_slab_gl.txt"), "w").write("\n".join(lines) + "\n")
