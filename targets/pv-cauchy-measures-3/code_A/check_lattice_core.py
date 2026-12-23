# Curated by Paata Ivanisvili
"""Solver shared by check_lattice.py and check_theorem6.py (see the first file)."""
import numpy as np

def solve(p, e, l, m, n=10):
    J = len(p)
    th = (np.arange(n) + .5) * np.pi / n                      # source nodes (Gauss-Chebyshev)
    ph = np.arange(1, n) * np.pi / n                          # collocation nodes
    c, x = np.cos(th), np.cos(ph)
    A = np.zeros((J * n, J * n), complex); b = np.zeros(J * n, complex)
    for j in range(J):
        z = p[j] + l[j] * e[j] * x
        for k in range(J):
            w = p[k] + l[k] * e[k] * c
            A[j * n:j * n + n - 1, k * n:(k + 1) * n] = (1 / (z[:, None] - w[None, :])) * l[j]
        A[j * n + n - 1, j * n:(j + 1) * n] = 1
        b[j * n + n - 1] = m[j]
    u = np.linalg.solve(A, b).reshape(J, n)                   # masses at the nodes: Q_j(cos th) = n * u
    return c, u * n

