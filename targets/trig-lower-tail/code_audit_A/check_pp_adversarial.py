"""Hostile audit of targets/trig-lower-tail/constructor_A.md, Lemma PP (evidence only), m = 2, cube and ball cutoffs.

Lemma PP: for phi in H_L and interior-disjoint closed unit cubes U in a + [0, 2 pi L]^m,
    sum_U sup_U |phi(./L)|^2 <= 4^m V_L ||phi||_2^2 .
We maximize the ratio sum_U sup_U |phi_L|^2 / (4^m V_L ||phi||^2) over phi by alternating maximization
(points x_U = argmax of |phi_L| on a sub-grid of each U; then phi = top eigenvector of the Gram matrix of the
point evaluations), from random starts and from a reproducing kernel, over the grid of unit cubes [0,n]^2,
n = floor(2 pi L), for several offsets a.
"""
import numpy as np

TWO_PI = 2.0 * np.pi


def basis_at(X, L, body):
    n = int(np.floor(L))
    a = np.arange(-n, n + 1)
    K = np.array(np.meshgrid(a, a, indexing="ij")).reshape(2, -1).T
    if body == "ball":
        K = K[(K ** 2).sum(axis=1) <= L * L + 1e-12]
    pos = K[(K[:, 0] > 0) | ((K[:, 0] == 0) & (K[:, 1] > 0))]
    ph = (X / L) @ pos.T
    return np.hstack([np.ones((len(X), 1)), np.sqrt(2) * np.cos(ph), np.sqrt(2) * np.sin(ph)])


def ratio_search(L, body, offset, sub=9, iters=30, starts=4, seed=0):
    rng = np.random.default_rng(seed)
    n = int(np.floor(TWO_PI * L))
    g = np.linspace(0, 1, sub)
    cx, cy = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    sx, sy = np.meshgrid(g, g, indexing="ij")
    X = np.stack([(cx.ravel()[:, None] + sx.ravel()[None, :]).ravel(),
                  (cy.ravel()[:, None] + sy.ravel()[None, :]).ravel()], axis=1) + offset
    E = basis_at(X, L, body)                      # rows: cube-major, sub*sub points per cube
    ncube, npt, D = n * n, sub * sub, E.shape[1]
    V = (TWO_PI * L) ** 2
    best = 0.0
    inits = [rng.standard_normal(D) for _ in range(starts)] + [basis_at(np.array([[offset + 0.5, offset + 0.5]]), L, body)[0]]
    for c in inits:
        c = c / np.linalg.norm(c)
        for _ in range(iters):
            vals = (E @ c).reshape(ncube, npt) ** 2
            arg = vals.argmax(axis=1)
            r = vals.max(axis=1).sum() / (16.0 * V)
            best = max(best, r)
            rows = E.reshape(ncube, npt, D)[np.arange(ncube), arg]
            w, U = np.linalg.eigh(rows.T @ rows)
            c = U[:, -1]
        vals = (E @ c).reshape(ncube, npt) ** 2
        best = max(best, vals.max(axis=1).sum() / (16.0 * V))
    return n, D, best


if __name__ == "__main__":
    print("Lemma PP adversarial search (m=2): body, L, #unit cubes, D, max ratio found over offsets  [lemma: <= 1]")
    for body in ("cube", "ball"):
        for L in (1.0, 1.5, 2.0, 3.0, 4.0):
            res = [ratio_search(L, body, off) for off in (0.0, 0.37)]
            n, D = res[0][0], res[0][1]
            print("  %-4s L=%.1f  cubes=%4d  D=%3d  max ratio=%.4f" % (body, L, n * n, D, max(r[2] for r in res)))
