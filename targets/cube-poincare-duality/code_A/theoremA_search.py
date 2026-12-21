# Curated by Paata Ivanisvili
"""Adversarial numerical test (evidence only) of the strong form of the dual inequality (Theorem H of constructor_A.md),

    E ( |E g|^2 + |T g|^2 )^{q/2} <= E |g|^q ,     T g = grad Delta^{-1}(g - E g)   on {-1,1}^n .

For each (n, q) the ratio of the two sides is maximised by L-BFGS from random starts, for real-valued g.
Theorem H says that the maximum is 1 for 2 <= q <= 2.001 and every n (attained at constants and at c*x_j).
For q = 6 and q = 8 the strong form is false (values > 1 below); see strong_form_q6.py and, for the weaker form of Theorem A,
weak_form_search.py.
usage: python3 theoremA_search.py [nmax]
"""
import sys
import numpy as np
from scipy.optimize import minimize


def wht(a):
    """Unnormalised Walsh-Hadamard transform along axis 0."""
    a = a.copy()
    h, n = 1, a.shape[0]
    while h < n:
        a = a.reshape((n // (2 * h), 2, h) + a.shape[1:])
        a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape((n,) + a.shape[3:])
        h *= 2
    return a


class Cube:
    def __init__(self, n):
        self.n, self.N = n, 1 << n
        idx = np.arange(self.N)
        self.level = np.array([bin(i).count("1") for i in idx])
        self.has = np.array([[(i >> j) & 1 for j in range(n)] for i in idx], dtype=float)
        inv = np.zeros(self.N)
        inv[1:] = 1.0 / self.level[1:]
        # multipliers of (E g, T g): column 0 is the mean, column j the j-th component of T
        self.mult = np.hstack([(self.level == 0).astype(float)[:, None], self.has * inv[:, None]])

    def That(self, g):
        c = wht(g) / self.N
        return wht(self.mult * c[:, None])

    def adj(self, F):
        return wht((self.mult * (wht(F) / self.N)).sum(axis=1))


def ratio_and_grad(g, cube, q):
    N = cube.N
    F = cube.That(g)
    r2 = (F ** 2).sum(axis=1)
    A = (r2 ** (q / 2)).mean()
    B = (np.abs(g) ** q).mean()
    w = np.where(r2 > 0, r2 ** (q / 2 - 1), 0.0)
    gA = q * cube.adj(w[:, None] * F) / N
    gB = q * np.abs(g) ** (q - 1) * np.sign(g) / N
    return A / B, gA / B - A * gB / B ** 2


def main():
    rng = np.random.default_rng(20261221)
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for n in range(1, nmax + 1):
        cube = Cube(n)
        X = 1 - 2 * cube.has
        for q in [2.001, 2.01, 2.1, 2.5, 3.0, 4.0, 6.0, 8.0]:
            best, bg = 0.0, None
            for s in range(40 if n <= 5 else 16):
                kind = s % 4
                if kind == 0:
                    g0 = rng.standard_normal(cube.N)
                elif kind == 1:
                    g0 = rng.standard_t(1.5, size=cube.N)
                elif kind == 2:
                    g0 = np.sign(X @ rng.standard_normal(n) + 0.3 * rng.standard_normal()) + 0.05 * rng.standard_normal(cube.N)
                else:
                    g0 = 0.02 * rng.standard_normal(cube.N)
                    g0[rng.integers(cube.N)] += 1.0
                res = minimize(lambda g: tuple(-v for v in ratio_and_grad(g, cube, q)), g0, jac=True,
                               method="L-BFGS-B", options={"maxiter": 600})
                if -res.fun > best:
                    best, bg = -res.fun, res.x
            c = np.abs(wht(bg) / cube.N)
            top = np.sort(c)[::-1] / np.linalg.norm(c)
            print(f"n={n} q={q:6.3f} p={q/(q-1):6.4f} max ratio = {best:.12f}   two largest |Walsh coeff.|: {top[0]:.4f} {top[1]:.4f}", flush=True)


if __name__ == "__main__":
    main()
