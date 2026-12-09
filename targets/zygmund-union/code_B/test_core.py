import numpy as np, math, time
from zyg import *
G = 1 << 12
grid = Grid(G)
m = 0.25; mc = int(m * G)
S = np.array([0, 1], dtype=np.int64)
arc = np.zeros(G, bool); arc[:mc] = True
M = grid.gram(S, grid.fhat(arc)); w, V = bottom(M)
print("two-point arc:", w[0], "beta:", beta(m))
# exactness of cell integrals: compare sum over E of cell integrals with quadratic form
rng = np.random.default_rng(0)
S = np.unique(rng.integers(0, 1000, 30)).astype(np.int64)
C = rng.standard_normal((len(S), 1)) + 1j * rng.standard_normal((len(S), 1))
mask = rng.random(G) < 0.3
ci = grid.cell_integrals(S, C)
M = grid.gram(S, grid.fhat(mask))
q = (C.conj().T @ M @ C).real[0, 0]
print("cell-integral check:", ci[mask].sum(), q, abs(ci[mask].sum() - q))
print("total:", ci.sum(), np.sum(np.abs(C) ** 2))
t = time.time()
best = alternate(grid, S, arc, mc)
print("alternate:", best[0], n_arcs(best[1]), time.time() - t)
