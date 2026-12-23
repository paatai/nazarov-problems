# Curated by Paata Ivanisvili
# K = {2,5}: the best measure changes between M = 0.627 and M = 0.628 and V jumps there (numerical evidence for V_K^- < V_K^+).
# A: branch of measures with three atoms, followed from the best measure found at M = 0.62.
# B: the best measure with two atoms (all angles and weights are scanned, then refined).
import numpy as np
from scipy.optimize import minimize
from check_maximizers import minimizer, best, grid
K = [2, 5]; n = 6
def V(v): return np.sqrt((abs(np.exp(1j * np.outer(grid, np.arange(6))) @ v) ** 2).max())
def unp(x, M):
    t = np.concatenate([[0.0], x[:n - 1]]); y = x[n - 1:]; p = y * y
    return t, M * p / p.sum()
def branch(x, M):
    r = minimize(lambda y: -np.log(minimizer(*unp(y, M), K)[1]), x, method="BFGS", options=dict(gtol=1e-10, maxiter=600))
    v, c = minimizer(*unp(r.x, M), K); return r.x, c, V(v)
def two(M):
    f = lambda s, a: minimizer(np.array([0.0, s]), M * np.array([a, 1 - a]), K)[1]
    S = np.linspace(0.5, np.pi, 100); A = np.linspace(0.05, 0.95, 61)
    T = np.array([[f(s, a) for a in A] for s in S]); i, j = np.unravel_index(T.argmax(), T.shape)
    r = minimize(lambda x: -f(*x), [S[i], A[j]], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=2000))
    v, c = minimizer(np.array([0.0, r.x[0]]), M * np.array([r.x[1], 1 - r.x[1]]), K); return r.x, c, V(v)
xa = best(0.62, K, [], 20)[2].x
for M in (0.624, 0.626, 0.627, 0.628, 0.629, 0.631):
    xa, ca, Va = branch(xa, M); x, cb, Vb = two(M)
    c = best(M, K, [], 15)[2].fun
    print(f"M={M:.3f}  A: cost^2={ca:.6f} V={Va:.4f} | B: cost^2={cb:.6f} V={Vb:.4f}, angle {x[0]:.4f}, weights {x[1]:.4f}/{1-x[1]:.4f} | best of 15 random starts: {np.exp(-c):.6f}", flush=True)
