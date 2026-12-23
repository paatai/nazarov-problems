"""Hostile audit A: numerical check of the Morse inequalities for mean counts (Theorem 5.1), signs and normalisation.

Field: random trigonometric sums approximating the Bargmann-Fock field (sigma = 1, Lambda = I), sampled on a grid and
extended linearly over the Freudenthal triangulation; exact union-find counts (jump_table_pl.Mesh).
P_ES = p_d - p_{d-1}, P_LS = p_d - p_{d-1} - p_0, from the law of H_u.
Components contained in the open cube of side 2R (the count of the theorem).  Theorem 5.1:
(E N(l) - E N(l'))/vol >= int_l^l' P du - C(1+|l|)^{d-1}(l'-l)/R; two cube sizes show the size of the boundary term.
For the densities themselves (no boundary term) see density_check_fft.py.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B mean_count_check.py
"""

import math
import time

import numpy as np

from jump_table_pl import Mesh, field


def index_integrals(d, levels, rng, n=300000):
    a = rng.standard_normal((n, d, d))
    lam = np.linalg.eigvalsh((a + np.transpose(a, (0, 2, 1))) / math.sqrt(2))
    out = np.zeros((d + 1, len(levels) - 1))
    for j in range(len(levels) - 1):
        us = np.linspace(levels[j], levels[j + 1], 11)
        w = np.ones(11)
        w[1:-1:2], w[2:-1:2] = 4, 2
        for u, ww in zip(us, w):
            sh = lam - u
            det, ind = np.abs(np.prod(sh, axis=1)), np.count_nonzero(sh < 0, axis=1)
            for k in range(d + 1):
                out[k, j] += ww * (us[1] - us[0]) / 3 * (det * (ind == k)).mean() * math.exp(-u * u / 2)
    return out * (2 * math.pi) ** (-(d + 1) / 2)


def boxes(d, h, ns, samples, levels, rng, I):
    for n, m in zip(ns, samples):
        mesh = Mesh(d, n)
        vol = ((n - 1) * h) ** d
        N = {"ES": np.zeros((m, len(levels))), "LS": np.zeros((m, len(levels)))}
        for s in range(m):
            f = field(mesh.coords, h, rng)
            for j, l in enumerate(levels):
                N["ES"][s, j], N["LS"][s, j] = mesh.n_es(f >= l), mesh.n_ls(f >= l)
        print(f"d = {d}, side 2R = {(n - 1) * h:g}, spacing {h}, {m} samples")
        for name, P in (("ES", I[d] - I[d - 1]), ("LS", I[d] - I[d - 1] - I[0])):
            diff = (N[name][:, :-1] - N[name][:, 1:]) / vol
            mean, se = diff.mean(axis=0), diff.std(axis=0, ddof=1) / math.sqrt(m)
            print(f"  {name}: " + "; ".join(f"[{levels[j]:g},{levels[j+1]:g}] {mean[j]:+.5f}({se[j]:.5f}) vs {P[j]:+.5f}"
                                            for j in range(len(levels) - 1)))


if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(20261223)
    lev = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    I2, I3 = index_integrals(2, lev, rng), index_integrals(3, lev, rng)
    boxes(2, 0.25, (51, 101), (300, 100), lev, rng, I2)
    boxes(3, 0.3, (21, 41), (150, 30), lev, rng, I3)
    print(f"{time.time() - t0:.0f} s")
