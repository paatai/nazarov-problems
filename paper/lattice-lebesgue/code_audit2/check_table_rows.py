"""Paper auditor 2: the Table 1 rows N = 256, 384 of Section 8.

The grid mean of |F_A| is computed by a two-stage transform (FFT along k2 for the 3N+1 nonempty rows, then column blocks along k1),
so that fine grids fit in memory.  Unshifted grids with M = f(3N+1) emulate code/example_o.py; half-shifted grids are a cross-check.
The square is compared with Fejer's exact value ||{0,...,N}||^2 (N + 1 odd).  Single-threaded.
"""
import math

import numpy as np

from check_numerics import lattice_WO, lattice_square, lattice_linear


def fejer_odd(l):
    return 1.0 / l + (2 / math.pi) * sum(math.tan(math.pi * k / l) / k for k in range(1, (l - 1) // 2 + 1))


def grid_norm(pts, M, shift=0.5, chunk=256):
    P = np.array(pts, dtype=np.int64)
    R = P[:, 0] - P[:, 0].min()
    C = P[:, 1] - P[:, 1].min()
    n1 = R.max() + 1
    c = np.zeros((n1, M), dtype=np.complex128)
    np.add.at(c, (R, C), np.exp(2j * np.pi * (R + C) * shift / M))
    G = np.fft.fft(c, axis=1)
    del c
    tot = 0.0
    for j0 in range(0, M, chunk):
        blk = np.zeros((M, min(chunk, M - j0)), dtype=np.complex128)
        blk[:n1, :] = G[:, j0:j0 + chunk]
        tot += np.abs(np.fft.fft(blk, axis=0)).sum()
    return tot / (M * M)


if __name__ == "__main__":
    for N in [256, 384]:
        sets = {"square": lattice_square(N), "W_O": lattice_WO(N), "lin": lattice_linear(N)}
        print(f"N={N}: exact square {fejer_odd(N + 1) ** 2:.5f}", flush=True)
        for label, M, shift in [("f=4 unshifted", 4 * (3 * N + 1), 0.0), ("f=8 unshifted", 8 * (3 * N + 1), 0.0),
                                ("f=16 unshifted", 16 * (3 * N + 1), 0.0), ("M=16384 half-shifted", 16384, 0.5)]:
            v = {k: grid_norm(s, M, shift) for k, s in sets.items()}
            print(f"  {label:22s} M={M:5d}: square {v['square']:.4f}  W_O {v['W_O']:.4f}  lin {v['lin']:.4f}", flush=True)
