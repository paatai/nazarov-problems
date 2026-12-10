"""Numerical sanity checks of the power-trick inequality (constructor B).

Claim (p = 2m, m odd, g real of degree <= k on {-1,1}^n):
    sum_i ||D_i g||_p^p <= m k ||g||_p^p,      ||Delta g||_p <= n (m k / n)^(1/p) ||g||_p.
Pointwise ingredient: |D_i g|^(2m) <= (D_i g^m)^2.

Checks: random g and adversarial local maximisation of
    R1(g) = sum_i ||D_i g||_p^p / (k ||g||_p^p)   and   R2(g) = ||Delta g||_p / (n ||g||_p)
over P_k for small n (full Walsh basis), plus the pointwise inequality.
Usage: python3 check_power_trick.py
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261210)


def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)


def walsh_basis(X, k):
    n = X.shape[1]
    cols, sets = [], []
    for d in range(k + 1):
        for S in itertools.combinations(range(n), d):
            cols.append(np.prod(X[:, list(S)], axis=1) if S else np.ones(len(X)))
            sets.append(S)
    return np.array(cols).T, sets


def flip_index(X, i):
    Y = X.copy()
    Y[:, i] *= -1
    # index of each row of Y in X (X is the lexicographic product of [1,-1])
    bits = (Y < 0).astype(int)
    n = X.shape[1]
    w = 2 ** np.arange(n - 1, -1, -1)
    return bits @ w


def quantities(g, flips, p):
    n = len(flips)
    Dg = [(g - g[f]) / 2 for f in flips]
    norm_p = np.mean(np.abs(g) ** p)
    sum_inf = sum(np.mean(np.abs(d) ** p) for d in Dg)
    Lap = sum(Dg)
    lap_ratio = np.mean(np.abs(Lap) ** p) ** (1 / p) / norm_p ** (1 / p)
    return sum_inf / norm_p, lap_ratio / n


def main():
    out = []
    for n in [4, 6, 8, 10]:
        X = cube(n)
        flips = [flip_index(X, i) for i in range(n)]
        for p in [6.0, 10.0, 4.0, 3.0]:
            m = p / 2
            for k in sorted(set([1, 2, max(1, n // 4), max(1, n // 3), n // 2])):
                B, _ = walsh_basis(X, k)

                def negR1(c):
                    g = B @ c
                    r1, _ = quantities(g, flips, p)
                    return -r1

                def negR2(c):
                    g = B @ c
                    _, r2 = quantities(g, flips, p)
                    return -r2

                best1, best2 = 0.0, 0.0
                for trial in range(6):
                    c0 = rng.standard_normal(B.shape[1])
                    if trial % 2 == 1:
                        c0[: B.shape[1] // 2] *= 0.05
                    r1 = -minimize(negR1, c0, method="L-BFGS-B", options={"maxiter": 400}).fun
                    r2 = -minimize(negR2, c0, method="L-BFGS-B", options={"maxiter": 400}).fun
                    best1, best2 = max(best1, r1), max(best2, r2)
                bound1 = m  # sum_i ||D_i g||^p <= m k ||g||^p  (claimed for m odd)
                bound2 = min(1.0, (m * k / n) ** (1 / p))
                line = (f"n={n:2d} p={p:4.1f} k={k:2d}  max sum_i||D_ig||^p/(k||g||^p)={best1 / k:.4f} "
                        f"(claim <= m={bound1:.1f} if m odd)  max ||Lap g||/(n||g||)={best2:.4f} "
                        f"(claim <= {(m * k / n) ** (1 / p):.4f} if m odd)")
                print(line, flush=True)
                out.append(line)
    # pointwise inequality |a-b|^(2m) <= 4^(m-1) (a^m-b^m)^2, m odd
    a = rng.standard_normal(10**6) * np.exp(rng.standard_normal(10**6))
    b = rng.standard_normal(10**6) * np.exp(rng.standard_normal(10**6))
    for m in [1, 3, 5, 7]:
        lhs = np.abs(a - b) ** (2 * m)
        rhs = 4.0 ** (m - 1) * (a ** m - b ** m) ** 2
        print(f"m={m}: max lhs/rhs over 1e6 random pairs = {np.max(lhs / rhs):.6f} (claim <= 1)")


if __name__ == "__main__":
    main()
