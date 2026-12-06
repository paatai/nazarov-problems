"""Sharpness check for Remark (i) after Lemma 3.2: M zeros just inside |z|=1 whose pi-jumps all start at the same value
x0 = 0 (mod 2pi) of F.  Away from the jumps F(theta) ~ (m + M/2) theta + pi * #{j : theta_j < theta}, so we choose
theta_j = (2 pi L j - pi (j-1)) / (m + M/2)  (j = 1..M), and expect the directions in (0, pi) to lose a fraction ~ mu/2,
mu = M/m.  Evidence only.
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
    print("%5s %4s %8s %4s %10s %10s %10s %10s" % ("m", "M", "d", "L", "mu/2", "def_obs", "excess", "bound"))
    for m, M, d, L in [(200, 10, 1e-4, 5), (200, 20, 1e-4, 5), (400, 40, 1e-4, 5), (200, 20, 1e-3, 5), (200, 20, 1e-2, 5)]:
        d_obs, exc, d_b = run(m, M, d, L)
        print("%5d %4d %8.0e %4d %10.4f %10.4f %10.4f %10.4f" % (m, M, d, L, M / m / 2, d_obs, exc, d_b))
