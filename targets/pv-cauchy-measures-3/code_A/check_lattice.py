# Curated by Paata Ivanisvili
"""Supplement, positive solutions in the plane: exact elementary solution with prescribed masses on given segments.
Unknown density on segment j: d_j(theta) = (1/pi) Q_j(cos theta) dtheta, Q_j a polynomial; C = 0 on all segments, masses m_j.
Part 1: long straight lattice, compare Q_j in the middle with the periodic formula.
Part 2: a curved chain with irregular masses, graded lengths near a defect and tiny segments in the defect:
        real part and angle error of Q_j/m_j on every segment."""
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

s = 1.0
for ratio in (.2, .6, .9):
    J = 121
    l = np.full(J, ratio / 2)
    c, Q = solve(np.arange(J) - J // 2 + 0j, np.ones(J, complex), l, np.ones(J), 14)
    X = l[0] * c
    Q0 = np.pi * np.cos(np.pi * X) * np.sqrt((l[0] ** 2 - X ** 2) / (np.sin(np.pi * l[0]) ** 2 - np.sin(np.pi * X) ** 2))
    print(f'lattice, length/period {ratio}: max |Q - Q_formula| in the middle = {np.abs(Q[J // 2] - Q0).max():.1e},  Q in [{Q0.min():.2f}, {Q0.max():.2f}]')

rng = np.random.default_rng(1)
for N in (6, 12, 24, 48):
    J = 24 * N; R = 40 * J                                     # arc of a large circle: slowly turning chain
    ang = (np.arange(J) - (J - 1) / 2) / R
    p = R * (np.exp(1j * (ang - np.pi / 2)) + 1j); e = np.exp(1j * ang)
    edges = np.clip(2 * np.arange(J + 1) / J - 1, -1, 1)
    m = np.diff(np.arcsin(edges)) * J / np.pi * (1 + .1 / N * rng.uniform(-1, 1, J))   # cell masses of the arcsine solution
    depth = np.minimum(np.arange(J), np.arange(J)[::-1]).astype(float)
    bad = J // 3; m[bad] *= 3; m[bad + 1] *= .2                # a defect
    depth = np.minimum(depth, np.minimum(np.abs(np.arange(J) - bad), np.abs(np.arange(J) - bad - 1)))
    l = .45 * np.where(depth >= 1, np.clip(depth / N, 0, 1), 1e-3)
    c, Q = solve(p, e, l, m, 10)
    q = Q / m[:, None]; core = depth >= N
    print(f'chain, N={N}: min Re Q/m = {q.real.min():.3f}, max |arg Q/m| = {np.abs(np.angle(q)).max():.4f}; core: {q[core].real.min():.3f}, {np.abs(np.angle(q[core])).max():.4f}')
