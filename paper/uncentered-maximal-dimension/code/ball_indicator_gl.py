"""Ball indicator in the ball basis: R_p(1_B) recomputed with Gauss-Legendre quadrature (Table 2 of the paper).

R_p(1_B) = int_0^1 p t^{p-1} R_t^n dt = int_0^oo p e^{-pL} R_{e^{-L}}^n dL  (Theorem D(c)), with R_t = R_of_t from
ball_indicator.py.  ball_indicator.py integrates with the trapezoid rule on 160 points in L; here we use composite
Gauss-Legendre quadrature with m = 20 and m = 40 nodes per panel up to Lmax = 40 + 2n log 2 (as in ball_indicator.py),
and the tail beyond Lmax with R_t^n ~ A/t.  At n = 1 the exact values are (p+1)/(p-1).
Output: ball_indicator_gl.txt (one JSON line per n).
Usage: python3 ball_indicator_gl.py [n ...]
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ball_indicator import R_of_t

PS = (1.5, 2.0, 4.0)


def edges(n):
    Lmax = 40.0 + 2.0 * n * math.log(2)
    e = [0, 1e-6, 1e-4, 1e-2, 0.1, 0.5, 1, 2, 4, 6, 10, 15, 20, 30]
    return [x for x in e if x < Lmax] + [Lmax]


def ratios(n, m):
    x, w = np.polynomial.legendre.leggauss(m)
    E = edges(n)
    tot = {p: 0.0 for p in PS}
    for a, b in zip(E[:-1], E[1:]):
        for xi, wi in zip(x, w):
            L = 0.5 * (b - a) * xi + 0.5 * (a + b)
            nlogR = n * math.log(R_of_t(n, math.exp(-L))[0])
            for p in PS:
                tot[p] += 0.5 * (b - a) * wi * math.exp(math.log(p) - p * L + nlogR)
    Lm = E[-1]
    A = math.exp(-Lm + n * math.log(R_of_t(n, math.exp(-Lm))[0]))
    for p in PS:
        tot[p] += p * A * math.exp(-(p - 1) * Lm) / (p - 1)
    return tot


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [1, 5, 20]
    lines = []
    for n in ns:
        r20, r40 = ratios(n, 20), ratios(n, 40)
        row = {"n": n,
               "ratio_p_m40": {str(p): float("%.6g" % r40[p]) for p in PS},
               "ratio_p_m20": {str(p): float("%.6g" % r20[p]) for p in PS},
               "max_rel_diff_m20_m40": float("%.1e" % max(abs(r20[p] / r40[p] - 1) for p in PS))}
        if n == 1:
            row["exact_n1"] = {str(p): round((p + 1) / (p - 1), 6) for p in PS}
        print(json.dumps(row), flush=True)
        lines.append(json.dumps(row))
        open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ball_indicator_gl.txt"), "w").write("\n".join(lines) + "\n")
