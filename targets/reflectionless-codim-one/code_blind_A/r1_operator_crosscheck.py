"""Cross-check of the discretisation in r1_periodic_graph_lsq.py.

Compares the spectral matrix value of T(h sigma)(zeta(s0)) with an independent brute-force principal value:
a midpoint rule on a grid symmetric about s0 (t = s0 + (j + 1/2) * Delta), whose symmetric pairing cancels the 1/(s-t)
singularity, refined by Richardson extrapolation.  Evidence only.
Run: nice -n 10 python3 r1_operator_crosscheck.py
"""
import numpy as np
from r1_periodic_graph_lsq import operator_matrix


def brute_pv(s0, a, A, dA, h, n):
    delta = 2 * np.pi / n
    t = s0 - np.pi + (np.arange(n) + 0.5) * delta
    z0 = s0 + 1j * a * A(s0)
    z = t + 1j * a * A(t)
    dz = 1 + 1j * a * dA(t)
    vals = h(t) * np.abs(dz) * 0.5 / np.tan((z0 - z) / 2)
    return np.conj(vals.sum() * delta)


def main():
    A = lambda t: np.sin(t) + 0.5 * np.cos(3 * t)
    dA = lambda t: np.cos(t) - 1.5 * np.sin(3 * t)
    ddA = lambda t: -np.sin(t) - 4.5 * np.cos(3 * t)
    h = lambda t: 1.0 + 0.3 * np.cos(2 * t)
    for a in (0.1, 0.4):
        N = 256
        M = operator_matrix(N, a, A, dA, ddA)
        t = 2 * np.pi * np.arange(N) / N
        Th = M @ h(t)
        for idx in (0, 37, 101):
            s0 = t[idx]
            b1 = brute_pv(s0, a, A, dA, h, 2 ** 16)
            b2 = brute_pv(s0, a, A, dA, h, 2 ** 17)
            rich = (4 * b2 - b1) / 3
            print(f"a={a} s0={s0:.4f}: spectral {Th[idx]:.10f}  brute {rich:.10f}  |diff| = {abs(Th[idx]-rich):.2e}")


if __name__ == "__main__":
    main()
