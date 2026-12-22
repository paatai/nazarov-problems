"""Theorem 5 end to end, double precision (illustration, not part of the proof).

For a multiset Xi the groups Xi_i are those of Section 3 for eps = 1/4.  In every group an orthonormal basis of
H(Xi_i) in L^2(I_1), I_1 = [-1/2,3/2], is computed by the stable recursion of code_blind_A/check_flat_exponentials.py.
All these functions together are orthonormal for <v,u>_* = sum_i int_{I_1} v_i conj(u_i).  Then the absorption matrix
of Theorem 2 is applied.  Printed:
  r            number of groups;            sum T_i/N   (Theorem 6(a): bounded);
  start        max sup_I |f| of the functions in the single groups,    mean sup^2 = average of sup_I|f|^2;
  final        max sup_I |u_j| of the final basis (an upper bound sum_j |O_ij| sup|f_j| is printed too).
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_blind_A"))
from check_absorption import absorption_matrix
from check_flat_exponentials import legendre_table
from check_split import groups


class Grid:
    """Legendre grid on I_1 = [-1/2, 3/2]"""
    def __init__(self, M):
        t, w = np.polynomial.legendre.leggauss(M)
        self.M, self.x, self.w = M, 0.5 + t, w
        P = legendre_table(t, M)
        self.coef = (P[:M] * w) * ((2 * np.arange(M) + 1) / 2)[:, None]
        ant = np.zeros((M, M))
        ant[0] = t + 1
        for k in range(1, M):
            ant[k] = (P[k + 1] - P[k - 1]) / (2 * k + 1)
        self.S = ant.T @ self.coef

    def evaluate(self, x):
        return legendre_table(x - 0.5, self.M - 1).T @ self.coef


def onb(grid, xi):
    N = len(xi)
    Q = np.zeros((grid.M, N), complex)
    for j in range(N):
        e = np.exp(1j * xi[j] * grid.x)
        f = e if j == 0 else e * (grid.S @ (np.conj(e) * Q[:, j - 1]))
        for _ in range(3):
            f = f - Q[:, :j] @ (Q[:, :j].conj().T @ (grid.w * f))
        Q[:, j] = f / np.sqrt((grid.w * abs(f) ** 2).sum())
    assert np.abs(Q.conj().T @ (grid.w[:, None] * Q) - np.eye(N)).max() < 1e-8
    return Q


def run(name, pts, nx=6000):
    pts = sorted(pts)
    g = groups(pts, 0.25, n=12000)
    r = max(g) + 1
    x = np.linspace(0, 1, nx)
    F, T, N = [], 0.0, sum(m for _, m in pts)
    for i in range(r):
        P = [(p, m) for (p, m), h in zip(pts, g) if h == i]
        n, diam = sum(m for _, m in P), P[-1][0] - P[0][0]
        c = (P[0][0] + P[-1][0]) / 2
        T += max(n, diam)
        xi = np.concatenate([[p - c] * m for p, m in P])
        grid = Grid(int(1.2 * diam + 6 * n + 60))
        Q = onb(grid, xi)
        F.append((grid.evaluate(x) @ Q) * np.exp(1j * c * x)[:, None])
    F = np.hstack(F)
    M = np.abs(F).max(0)
    O, A0 = absorption_matrix(M)
    U = F @ O.T
    print(f"{name:44s} N={N:4d} r={r:3d} sum T/N={T / N:6.2f}  start={M.max():6.2f} mean sup^2={np.mean(M ** 2):6.2f}"
          f"  final={np.abs(U).max():6.2f} (bound {(np.abs(O) @ M).max():6.2f})", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(8)
    run("one point, multiplicity 40", [(0.0, 40)])
    run("multiplicities 40 and 1, distance 2000", [(0.0, 40), (2000.0, 1)])
    run("+-10*2^j, multiplicity 2^j/8, j=3..8", [(s * 10.0 * 2 ** j, max(1, 2 ** j // 8)) for j in range(3, 9) for s in (-1, 1)])
    for t in range(6):
        k = 25
        P = rng.uniform(-6000, 6000, k)
        m = np.minimum(40, np.ceil(rng.pareto(0.9, k))).astype(int)
        run(f"random clusters, heavy-tailed mult. ({t})", list(zip(map(float, P), map(int, m))))
    for dens in (0.004, 0.02):
        P = np.sort(rng.uniform(-3000, 3000, int(6000 * dens)))
        run(f"random points, density {dens}", [(float(p), 1) for p in P])
