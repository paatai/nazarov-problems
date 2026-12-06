"""Sharpness of the per-circle lemma on one circle (Proposition 3.4, Section 6).  Evidence only.  Output: aligned.txt.

m zeros at the origin and M zeros at (1-d) e^{i theta_j}, theta_j = pi ((2L-1) j + 1)/(m + M/2), j = 1..M, the
configuration of Proposition 3.4.  Away from the theta_j, F(theta) ~ (m + M/2) theta + pi #{j : theta_j < theta}, and the
jumps of size pi of F all cover (0, pi) mod 2 pi; as d -> 0, liminf (1 - X(1)) >= mu/(2 + mu), mu = M/m, and the bins
in (0, pi) lose the fraction mu/(2 + mu) of their mass.  The columns dobs and exc are delta_obs and the largest relative
excess of nu_1 on B equal bins, computed exactly for the piecewise linear interpolant of F as in percircle.py, for
(J, B), (2J, B) and (2J, 4096); 'bound' is delta of Lemma 3.2 for K = 9, eta = 0.14.
"""
import math

import numpy as np

from percircle import deficiency, lemma_bound


def run(m, M, d, L, J=1 << 22, B=64):
    th = np.array([math.pi * ((2 * L - 1) * j + 1) / (m + M / 2.0) for j in range(1, M + 1)])
    Z = (1 - d) * np.exp(1j * th)
    res, N = deficiency(Z, m, 1.0, J, B)
    d_b, Np, M_ = lemma_bound(Z, m, 1.0)
    return res, d_b


if __name__ == "__main__":
    lines = ["%5s %4s %8s %3s %10s %11s %11s %13s %10s %8s" % ("m", "M", "d", "L", "mu/(2+mu)", "dobs(J,64)",
                                                              "dobs(2J,64)", "dobs(2J,4096)", "exc(2J,64)", "bound")]
    change_J = 0.0
    for m, M, d, L in [(200, 10, 1e-4, 5), (200, 20, 1e-4, 5), (400, 40, 1e-4, 5), (200, 20, 1e-3, 5), (200, 20, 1e-2, 5)]:
        res, d_b = run(m, M, d, L)
        mu = M / m
        change_J = max(change_J, abs(res[0][0] - res[1][0]))
        lines.append("%5d %4d %8.0e %3d %10.4f %11.6f %11.6f %13.6f %10.6f %8.4f"
                     % (m, M, d, L, mu / (2 + mu), res[0][0], res[1][0], res[2][0], res[1][1], d_b))
        print(lines[-1])
    lines.append("J = 2^22, B = 64; theta_j as in Proposition 3.4, whose hypothesis (L - 1) M < m - 1/2 holds in every row")
    lines.append("largest change of dobs(., 64) from J to 2J points: %.1e" % change_J)
    text = "\n".join(lines)
    with open("aligned.txt", "w") as fh:
        fh.write(text + "\n")
