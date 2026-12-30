# Curated by Paata Ivanisvili
# Is -L^{1+s} Markovian for graphs of segments?  L = trace on K of planar Brownian motion (both sides) w.r.t. equilibrium measure.
# Discretisation by reversible Markov chains, so that the jump rates of -L are >= 0 by construction.
# (A) The cross [-1,1] u [-i,i] exactly in the coordinate of the exterior conformal map: z^2 = cos(2 theta), the points theta of the circle are
#     glued by theta <-> -theta (leg 1), etc.; L is |D_theta| on glued functions. Grid of n points on the circle, rates 1/sin^2.
# (B) Local model of a vertex with sectors of the angles alpha_i: sector -> half-plane by z^{pi/alpha}, Cauchy kernel on its boundary line,
#     states = geometric cells on the legs. K = number of dyadic scales.
# (Only K <= 16: for more scales the masses vary by more than double precision allows; see star3.py for high precision.)
# Output: the largest s in the grid such that all off-diagonal entries of -L^{1+s} are >= 0.
import sys
import numpy as np

GRID = [0.9, 0.7, 0.5, 0.4, 0.3, 0.25, 0.2, 0.15, 0.12, 0.1, 0.08, 0.06, 0.05, 0.04, 0.03, 0.025, 0.02, 0.015, 0.01, 7e-3, 5e-3, 3e-3, 2e-3, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 1e-6]


def largest_s(W, mu):
    """W symmetric nonnegative weights (W_ab = E-weight between a and b), mu masses"""
    n = len(mu); sq = np.sqrt(mu)
    S = -W / np.outer(sq, sq)
    S[np.arange(n), np.arange(n)] = (W.sum(axis=1) - np.diag(W)) / mu
    w, V = np.linalg.eigh(S)
    w = np.where(w > 1e-12 * w[-1], w, 0.0)
    o = ~np.eye(n, dtype=bool)
    fail = None
    for s in GRID:
        P = (V * np.where(w > 0, np.where(w > 0, w, 1.0) ** (1 + s), 0)) @ V.T
        J = -P / np.outer(sq, sq)
        tol = 1e-13 * np.abs(P).max() / np.outer(sq, sq)
        bad = o & (J < -tol)
        if not bad.any():
            return s, fail
        k = np.unravel_index(np.argmin(np.where(o, J * np.sqrt(np.outer(mu, mu)), np.inf)), J.shape)
        fail = k
    return 0.0, fail


print('(A) the cross, exact gluing on the circle')
for n in (32, 64, 128, 256, 512, 1024):
    a = np.arange(n); th = 2 * np.pi * (a + 0.5) / n
    d = th[:, None] - th[None, :]
    k = np.where(np.eye(n, dtype=bool), 0, 1 / (4 * np.pi * np.sin(np.where(np.eye(n, dtype=bool), 1, d / 2)) ** 2)) * (2 * np.pi / n) ** 2
    leg = np.round(th / (np.pi / 2)).astype(int) % 4                 # nearest of the angles 0, pi/2, pi, 3pi/2 (the tips)
    c = leg * np.pi / 2
    eps = np.pi / 4 - np.abs((th - c + np.pi) % (2 * np.pi) - np.pi)  # conformal distance to the vertex
    lab = leg * n + np.round(eps * n / (2 * np.pi) - 0.5).astype(int)
    u, inv = np.unique(lab, return_inverse=True)
    assert len(u) == n // 2                                           # every point has exactly two sides
    G = np.zeros((len(u), n)); G[inv, a] = 1
    W = G @ k @ G.T; np.fill_diagonal(W, 0)
    mu = G.sum(axis=1) / n
    s, f = largest_s(W, mu)
    print(f'   n = {n:5d}, states {len(u):4d}: largest admissible s in the grid: {s:g}' + (f'; worst pair for the next s: legs {u[f[0]] // n}, {u[f[1]] // n}' if f is not None else ''))
    sys.stdout.flush()

print('(B) local models')
pi = np.pi
shapes = {'segment (pi, pi)': [1, 1], 'corner 90 degrees': [0.5, 1.5], 'corner 30 degrees': [1 / 6, 11 / 6], 'three legs at 120 degrees': [2 / 3] * 3,
          'letter T (pi/2, pi/2, pi)': [0.5, 0.5, 1], 'cross': [0.5] * 4, 'five legs': [0.4] * 5}
for h, name in [(h, nm) for h in (0.25, 0.12) for nm in shapes]:
    al = shapes[name]
    d = len(al); row = []
    for K in (4, 8, 16):
        N = int(np.ceil(K * np.log(2) / h))
        r = np.exp(-h * np.arange(N, -1, -1.0)); r = np.concatenate([[0.0], r])
        m = len(r) - 1
        W = np.zeros((d * m, d * m)); mu = np.zeros(d * m)
        for i, t in enumerate(al):                     # sector i between leg i and leg i+1
            p = 1 / t
            e = r ** p
            x = np.concatenate([-(e[1:] + e[:-1]) / 2, (e[1:] + e[:-1]) / 2]); l = np.concatenate([np.diff(e), np.diff(e)])
            idx = np.concatenate([i * m + np.arange(m), ((i + 1) % d) * m + np.arange(m)])
            D = (x[:, None] - x[None, :]) ** 2; np.fill_diagonal(D, np.inf)
            np.add.at(W, (idx[:, None] * np.ones((1, 2 * m), int), np.ones((2 * m, 1), int) * idx[None, :]), l[:, None] * l[None, :] / (np.pi * D))
            np.add.at(mu, idx, l)
        np.fill_diagonal(W, 0)
        s, f = largest_s(W, mu)
        row.append(f'K={K}: {s:g}' + (f' (legs {f[0] // m},{f[1] // m})' if f is not None else ''))
    print(f'   h={h} {name}: ' + ';  '.join(row)); sys.stdout.flush()
