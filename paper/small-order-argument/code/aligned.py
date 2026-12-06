"""Sharpness of the per-circle lemma on one circle (Section 6).  Evidence only.  Output: aligned.txt.

m zeros at the origin and M zeros just inside |z| = 1 (relative distance d), placed so that their jumps of size pi
all start at the same value x0 = 0 (mod 2pi) of F.  Away from the jumps F(theta) ~ (m + M/2) theta + pi #{j : theta_j < theta},
so we take theta_j = (2 pi L j - pi (j-1))/(m + M/2), j = 1..M.  The directions in (0, pi) are then expected to lose a
fraction about mu/2 of their mass, mu = M/m.  'def_obs' is 1 - B * (smallest bin mass), 'excess' is B * (largest bin
mass) - 1, and 'bound' is delta of Lemma 3.2 for K = 9, eta = 0.14.
"""
import math

import numpy as np

from percircle import deficiency, lemma_bound


def run(m, M, d, L, J=1 << 22, B=64):
    th = np.array([(2 * math.pi * L * j - math.pi * (j - 1)) / (m + M / 2.0) for j in range(1, M + 1)])
    Z = (1 - d) * np.exp(1j * th)
    d_obs, e_obs, N = deficiency(Z, m, 1.0, J=J, B=B)
    d_b, Np, M_ = lemma_bound(Z, m, 1.0)
    return d_obs, -e_obs, d_b


if __name__ == "__main__":
    lines = ["%5s %4s %8s %4s %10s %10s %10s %10s" % ("m", "M", "d", "L", "mu/2", "def_obs", "excess", "bound")]
    for m, M, d, L in [(200, 10, 1e-4, 5), (200, 20, 1e-4, 5), (400, 40, 1e-4, 5), (200, 20, 1e-3, 5), (200, 20, 1e-2, 5)]:
        d_obs, exc, d_b = run(m, M, d, L)
        lines.append("%5d %4d %8.0e %4d %10.4f %10.4f %10.4f %10.4f" % (m, M, d, L, M / m / 2, d_obs, exc, d_b))
    text = "\n".join(lines)
    print(text)
    with open("aligned.txt", "w") as fh:
        fh.write(text + "\n")
