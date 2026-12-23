# Curated by Paata Ivanisvili
"""Floating point test of the flat model for non-smooth bodies (evidence only); polytopes on the sphere: polytope_sections.cpp.

Flat model: Phi convex, piecewise linear, Phi - |y|^2/2 periodic:  F = min_i( |y-a_i|^2/2 - b_i ),
    G = F + S(grad F x grad F)/2,  S = Fourier multiplier (xi^perp, T^ xi^perp)/|xi|^2.   Printed: |F-mean|_2/|G-mean|_2.
"""
import numpy as np

rng = np.random.default_rng(1)


def flat(n, a, b, Lbox=1.0):
    y = Lbox * np.arange(n) / n
    Y1, Y2 = np.meshgrid(y, y, indexing="ij")
    F = np.full((n, n), np.inf); G1 = np.zeros((n, n)); G2 = np.zeros((n, n))
    for (p, q), bb in zip(a, b):
        d1 = (Y1 - p + Lbox / 2) % Lbox - Lbox / 2
        d2 = (Y2 - q + Lbox / 2) % Lbox - Lbox / 2
        v = (d1 ** 2 + d2 ** 2) / 2 - bb
        m = v < F
        F[m] = v[m]; G1[m] = d1[m]; G2[m] = d2[m]
    k = 2 * np.pi * np.fft.fftfreq(n, Lbox / n)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    K = K1 ** 2 + K2 ** 2; K[0, 0] = 1
    ff = lambda h: np.fft.fft2(h)
    S = np.real(np.fft.ifft2((ff(G1 * G1) * K2 ** 2 - 2 * ff(G1 * G2) * K1 * K2 + ff(G2 * G2) * K1 ** 2) / K))
    G = F + S / 2
    return (F - F.mean()).std() / (G - G.mean()).std()


def part_A():
    n = 512
    print("one facet per cell (square lattice): ratio %.4f" % flat(n, [(0.5, 0.5)], [0.0]))
    best = 0
    for N in (2, 3, 5, 10, 30, 100):
        r = []
        for _ in range(25):
            a = rng.random((N, 2)); b = rng.random(N) * rng.choice([0, 0.3, 1.0]) / N * 0.3
            r.append(flat(n, a, b))
        print("    N = %3d facets per cell: ratio between %.4f and %.4f" % (N, min(r), max(r)), flush=True)
        best = max(best, max(r))
    print("    largest ratio %.4f" % best)


if __name__ == "__main__":
    part_A()
