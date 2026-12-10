"""Adversarial test of Conjecture 2.1 on small cubes (general real g, not only symmetric):
      sum_i ||D_i g||_p^p <= k ||g||_p^p   for deg g <= k, p >= 2.
Maximises R(g) = sum_i ||D_i g||_p^p / (k ||g||_p^p) over P^n_k (full Walsh basis, analytic gradient,
L-BFGS-B from random and structured starts).  Reports max R; Conjecture 2.1 says R <= 1.
Also reports the theorem-1.3 bound m k / k = m for p = 2m, m odd.
Usage: python3 conj21_cube.py n p_list [starts]
"""
import sys
import itertools
import numpy as np
from scipy.optimize import minimize


def setup(n):
    X = np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)
    N = len(X)
    idx = np.arange(N)
    flips = [idx ^ (1 << (n - 1 - i)) for i in range(n)]  # flipping coordinate i toggles bit (n-1-i)
    return X, flips


def basis(X, k):
    n = X.shape[1]
    cols = []
    for d in range(k + 1):
        for S in itertools.combinations(range(n), d):
            cols.append(np.prod(X[:, list(S)], axis=1) if S else np.ones(len(X)))
    return np.array(cols).T


def make_obj(B, flips, p):
    N = B.shape[0]

    def f(c):
        g = B @ c
        num, grad_num = 0.0, np.zeros(N)
        for fl in flips:
            d = (g - g[fl]) / 2
            ad = np.abs(d)
            num += np.sum(ad ** p)
            grad_num += ad ** (p - 1) * np.sign(d)
        den = np.sum(np.abs(g) ** p)
        grad_den = np.abs(g) ** (p - 1) * np.sign(g)
        val = np.log(num) - np.log(den)
        grad = p * (B.T @ grad_num) / num - p * (B.T @ grad_den) / den
        return -val, -grad

    return f


def main():
    n = int(sys.argv[1])
    ps = [float(t) for t in sys.argv[2].split(",")]
    nst = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    rng = np.random.default_rng(7)
    X, flips = setup(n)
    for p in ps:
        for k in range(1, n):
            B = basis(X, k)
            f = make_obj(B, flips, p)
            best = -np.inf
            starts = [rng.standard_normal(B.shape[1]) for _ in range(nst)]
            # structured: top-degree-heavy, and "edge-concentrated" (projection of a point mass)
            c = rng.standard_normal(B.shape[1]); c[: B.shape[1] // 2] *= 0.01; starts.append(c)
            starts.append(B[0, :].copy())  # reproducing kernel at the vertex (1,...,1)
            for c0 in starts:
                res = minimize(f, c0, jac=True, method="L-BFGS-B", options={"maxiter": 2000})
                best = max(best, -res.fun)
            R = np.exp(best) / k
            print(f"n={n} p={p} k={k}: max sum_i||D_i g||_p^p/(k||g||_p^p) = {R:.5f}", flush=True)


if __name__ == "__main__":
    main()
