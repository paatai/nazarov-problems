"""Multiscale "diagonal Swiss cheese" sets E in [0,1)^n, n in {1,2}.

Parameters: m >= 2 (rho = 1/m), N = [N_1, ..., N_k] (positive integers).
Real scales: ell_1 = 1/N_1, g_i = ell_i/m, ell_{i+1} = g_i/N_{i+1}.
Level-i cells: half-open cubes of side ell_i on the grid ell_i Z^n.
Each level-i cell is cut into m^n subcubes of side g_i; the level-i holes of the
cell are the subcubes with index (a, a) (n = 2) or index 0 (n = 1).
P_i = union of level-i holes over all level-i cells of [0,1)^n.
E = [0,1)^n minus (P_1 u ... u P_k).

Everything is represented on the pixel grid of side g_k (exact).
"""
import numpy as np


def scales(m, N):
    k = len(N)
    G = [None] * (k + 1)  # hole side in pixels
    L = [None] * (k + 1)  # cell side in pixels
    G[k] = 1
    L[k] = m
    for i in range(k - 1, 0, -1):
        G[i] = N[i] * L[i + 1]  # N[i] is N_{i+1} (0-based list)
        L[i] = m * G[i]
    Ptot = N[0] * L[1]
    L[0] = Ptot
    G[0] = Ptot
    return G, L, Ptot


def build(n, m, N):
    k = len(N)
    G, L, Ptot = scales(m, N)
    idx = np.arange(Ptot)
    sub = {}
    for i in range(1, k + 1):
        sub[i] = (idx % L[i]) // G[i]
    level = np.zeros((Ptot,) * n, dtype=np.int32)  # 0 = in E, else active hole level
    for i in range(k, 0, -1):  # finer first, coarser overwrite -> smallest level wins
        if n == 1:
            hole = sub[i] == 0
        else:
            hole = sub[i][:, None] == sub[i][None, :]
        level[hole] = i
    E = level == 0
    rho = 1.0 / m
    D = [(1 - rho) ** (k - i) for i in range(k + 1)]
    ell = [L[i] / Ptot for i in range(k + 1)]
    g = [G[i] / Ptot for i in range(k + 1)]
    lam = [2 * rho * sum(ell[j] for j in range(i + 1, k + 1)) for i in range(k + 1)]
    return dict(n=n, m=m, N=list(N), k=k, G=G, L=L, P=Ptot, level=level, E=E,
                D=D, ell=ell, g=g, lam=lam, rho=rho)


def periodic_holes(S, i):
    """Boolean array of P_i (holes of level i placed in every level-i cell)."""
    n, Ptot, G, L = S['n'], S['P'], S['G'], S['L']
    idx = np.arange(Ptot)
    s = (idx % L[i]) // G[i]
    if n == 1:
        return s == 0
    return s[:, None] == s[None, :]


if __name__ == '__main__':
    for n in (1, 2):
        S = build(n, 3, [2, 2, 2])
        meas = S['E'].mean()
        print(n, S['P'], meas, (1 - 1 / 3) ** 3)
