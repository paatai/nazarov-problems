"""Numerical sanity check (evidence only) of Lemma G in blind_reconstruction_B.md.

Discretize Q into N cells of equal mass; f_i, g_j in R^n are the cell values.
  LHS   = (1/N^2) sum_{i,j} |g_j . f_i|              (= <h_K(g)>_Q)
  K.L   = (1/N^2) max_{phi in {+-1}^N} sum_j |sum_i phi_i f_i . g_j|
Lemma G claims LHS <= sqrt(pi/2) * n * K.L.  We report the largest ratio LHS/(K.L)
found by random sampling plus a crude hill climb, for small n.
"""
import itertools
import math
import sys

import numpy as np


def ratio(F, G):
    N = F.shape[0]
    Gram = F @ G.T
    lhs = np.abs(Gram).sum() / N**2
    signs = np.array(list(itertools.product([-1.0, 1.0], repeat=N - 1)))
    signs = np.hstack([np.ones((signs.shape[0], 1)), signs])
    kl = np.abs(signs @ Gram).sum(axis=1).max() / N**2
    return lhs / kl


def search(n, N, trials, climb_steps, rng):
    best = 0.0
    for _ in range(trials):
        F = rng.standard_normal((N, n))
        G = rng.standard_normal((N, n))
        r = ratio(F, G)
        step = 0.3
        for _ in range(climb_steps):
            F2 = F + step * rng.standard_normal(F.shape)
            G2 = G + step * rng.standard_normal(G.shape)
            r2 = ratio(F2, G2)
            if r2 > r:
                F, G, r = F2, G2, r2
            else:
                step *= 0.995
        best = max(best, r)
    return best


def structured(n):
    """f uniform on {+-e_k}, g uniform on the vertices of the cube (small n)."""
    F = np.vstack([np.eye(n), -np.eye(n)])
    G = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    N = max(F.shape[0], G.shape[0])
    F = np.repeat(F, N // F.shape[0], axis=0)
    G = np.repeat(G, N // G.shape[0], axis=0)
    return F, G


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for n in (1, 2, 3, 4):
        best = search(n, N, trials=6, climb_steps=300, rng=rng)
        print(f"n={n} N={N}: max ratio found {best:.4f}; bound sqrt(pi/2)*n = {math.sqrt(math.pi/2)*n:.4f}; sqrt(n)={math.sqrt(n):.3f}")
    for n in (2, 3):
        F, G = structured(n)
        if F.shape[0] == G.shape[0] and F.shape[0] <= 16:
            print(f"structured n={n}: ratio {ratio(F, G):.4f}")
