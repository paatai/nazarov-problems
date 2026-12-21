#!/usr/bin/env python3
"""Evidence only: persistence P{N(f_n) = 0} for Kostlan's ensemble on S^2, small even n (K2: speed n^{m/2} = n).

f(x) = sum_{|alpha|=n} (n!/alpha!)^{1/2} xi_alpha x^alpha.  For even n, f(-x) = f(x), so N(f) = 0 iff f has constant sign
on the closed upper hemisphere.  Test: constant sign on a Fibonacci grid of the upper hemisphere (two resolutions, to see
that missed small ovals do not matter); stage 1 on a coarse subgrid to discard most samples cheaply.
Check at n = 2: N = 0 iff the 3x3 GOE matrix A (f = x^T A x) is definite; compared with eigvalsh on the same draws.
Run with:  nice -n 10 python3 m2_persistence.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import itertools
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(122126)


def hemisphere_grid(G):
    """Fibonacci points on the closed upper hemisphere z >= 0 (G points)."""
    k = np.arange(G)
    z = (k + 0.5) / G
    phi = k * math.pi * (3 - math.sqrt(5))
    rr = np.sqrt(1 - z * z)
    return np.stack([rr * np.cos(phi), rr * np.sin(phi), z], axis=1)


def design(n, X):
    alphas = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
    w = np.array([math.exp(0.5 * (gammaln(n + 1) - sum(gammaln(t + 1) for t in al))) for al in alphas])
    P = np.stack([w[i] * X[:, 0] ** al[0] * X[:, 1] ** al[1] * X[:, 2] ** al[2] for i, al in enumerate(alphas)], axis=1)
    return alphas, P


def persistence(n, samples, G_fine, G_coarse=96, batch=50000):
    X1 = hemisphere_grid(G_coarse)
    X2 = hemisphere_grid(G_fine)
    X3 = hemisphere_grid(4 * G_fine)
    alphas, P1 = design(n, X1)
    _, P2 = design(n, X2)
    _, P3 = design(n, X3)
    D = len(alphas)
    hits2 = hits3 = 0
    done = 0
    while done < samples:
        b = min(batch, samples - done)
        xi = rng.standard_normal((b, D))
        v = xi @ P1.T
        keep = np.all(v > 0, axis=1) | np.all(v < 0, axis=1)
        if keep.any():
            xk = xi[keep]
            v2 = xk @ P2.T
            k2 = np.all(v2 > 0, axis=1) | np.all(v2 < 0, axis=1)
            hits2 += int(k2.sum())
            if k2.any():
                v3 = xk[k2] @ P3.T
                hits3 += int((np.all(v3 > 0, axis=1) | np.all(v3 < 0, axis=1)).sum())
        done += b
    return hits2 / samples, hits3 / samples


def goe_check(samples=1_000_000):
    """n = 2: f = x^T A x, A_ii ~ N(0,1), A_ij ~ N(0,1/2): N(f) = 0 iff A definite."""
    a = rng.standard_normal((samples, 6))
    A = np.zeros((samples, 3, 3))
    A[:, 0, 0], A[:, 1, 1], A[:, 2, 2] = a[:, 0], a[:, 1], a[:, 2]
    for (i, j), c in zip([(0, 1), (0, 2), (1, 2)], [3, 4, 5]):
        A[:, i, j] = A[:, j, i] = a[:, c] / math.sqrt(2)
    ev = np.linalg.eigvalsh(A)
    p = np.mean(np.all(ev > 0, axis=1) | np.all(ev < 0, axis=1))
    return p


def main():
    print("m=2 Kostlan persistence P{N(f_n)=0}, n even")
    p_goe = goe_check()
    print("  n=2 eigenvalue check: P{A definite} = %.5f ; closed form 2(pi - 2 sqrt 2)/(4 pi) = %.5f" % (
        p_goe, 2 * (math.pi - 2 * math.sqrt(2)) / (4 * math.pi)))
    print("  n    samples    G_fine  P(grid G)    P(grid 4G)   -log P / n")
    for n, S in [(2, 1_000_000), (4, 2_000_000), (6, 4_000_000), (8, 8_000_000), (10, 16_000_000),
                 (12, 32_000_000)]:
        G = max(400, 60 * n * n)
        p2, p3 = persistence(n, S, G)
        lp = -math.log(p3) / n if p3 > 0 else float("nan")
        print("  %-4d %-10d %-7d %.3e    %.3e    %.3f" % (n, S, G, p2, p3, lp), flush=True)


if __name__ == "__main__":
    main()
