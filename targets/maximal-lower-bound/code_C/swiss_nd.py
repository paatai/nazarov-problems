r"""n-dimensional multiscale "Latin-hypercube Swiss cheese" E in Q0 = [0,1)^n (constructor_C.md, Sec. 3).

Parameters: n >= 1, m >= 2 (rho = 1/m), N = [N_1, ..., N_k] (positive integers).
Real scales: ell_1 = 1/N_1, g_i = ell_i/m, ell_{i+1} = g_i/N_{i+1}.
Level-i cells: half-open cubes of side ell_i on the grid ell_i Z^n inside Q0.
Each level-i cell is cut into m^n subcubes of side g_i, indexed by a in {0..m-1}^n;
the holes of the cell are the subcubes with a_1 + ... + a_n = 0 (mod m)
(so every axis-parallel line of subcubes contains exactly one hole).
P_i = union of the holes of all level-i cells, E = Q0 minus (P_1 u ... u P_k).

Everything is represented exactly on the pixel grid of side g_k (P pixels per unit length).
level[x] = 0 if pixel x lies in E, else the smallest i with x in P_i (the level of its active hole).
"""
import numpy as np


def scales(m, N):
    """Pixel sizes: G[i] = hole side g_i, L[i] = cell side ell_i (in pixels); P = 1/g_k."""
    k = len(N)
    G = [0] * (k + 1)
    L = [0] * (k + 1)
    G[k] = 1
    L[k] = m
    for i in range(k - 1, 0, -1):
        G[i] = N[i] * L[i + 1]      # N[i] is N_{i+1} (0-based list)
        L[i] = m * G[i]
    P = N[0] * L[1]
    L[0] = G[0] = P
    return G, L, P


def hole_mask(n, m, G, L, P, i):
    """Boolean array of P_i: sub-index sum = 0 mod m."""
    idx = np.arange(P)
    s = (idx % L[i]) // G[i]
    tot = np.zeros((P,) * n, dtype=np.int64)
    for ax in range(n):
        shape = [1] * n
        shape[ax] = P
        tot = tot + s.reshape(shape)
    return (tot % m) == 0


def build(n, m, N):
    k = len(N)
    G, L, P = scales(m, N)
    level = np.zeros((P,) * n, dtype=np.int8)
    for i in range(k, 0, -1):           # coarser levels overwrite finer ones
        level[hole_mask(n, m, G, L, P, i)] = i
    rho = 1.0 / m
    D = [(1 - rho) ** (k - i) for i in range(k + 1)]
    ell = [L[i] / P for i in range(k + 1)]
    g = [G[i] / P for i in range(k + 1)]
    lam = [2 * rho * sum(ell[j] for j in range(i + 1, k + 1)) for i in range(k + 1)]
    return dict(n=n, m=m, N=list(N), k=k, G=G, L=L, P=P, level=level, E=(level == 0),
                D=D, ell=ell, g=g, lam=lam, rho=rho)


def check_structure(S):
    """Exact checks of (F2) line property, (F3) measure, (F4) active-hole measure."""
    n, m, k, P, G, L = S['n'], S['m'], S['k'], S['P'], S['G'], S['L']
    out = {}
    out['measure_E'] = (S['E'].mean(), (1 - 1 / m) ** k)
    # E_{i} measures and active-hole measures rho |E_{i-1}|
    lev = S['level']
    Eprev = 1.0
    act = []
    for i in range(1, k + 1):
        a = (lev == i).mean()
        act.append((a, Eprev / m))
        Eprev *= (1 - 1 / m)
    out['active_hole_measure'] = act
    # line property: along every axis, inside every level-i cell, each pixel line meets P_i in exactly G_i pixels
    worst = 0
    for i in range(1, k + 1):
        H = hole_mask(n, m, G, L, P, i).astype(np.int64)
        for ax in range(n):
            # sum over each cell-segment of length L_i along axis ax
            sh = list(H.shape)
            newshape = sh[:ax] + [P // L[i], L[i]] + sh[ax + 1:]
            cnt = H.reshape(newshape).sum(axis=ax + 1)
            worst = max(worst, int(np.abs(cnt - G[i]).max()))
    out['line_property_max_deviation_pixels'] = worst
    return out


if __name__ == '__main__':
    for n, m, N in [(1, 3, [2, 2, 2]), (2, 3, [2, 2]), (3, 2, [1, 2, 2]), (3, 3, [1, 2]),
                    (3, 4, [1, 2]), (3, 2, [2, 2, 2]), (4, 2, [1, 2])]:
        S = build(n, m, N)
        r = check_structure(S)
        print(f"n={n} m={m} N={N} P={S['P']}: |E|={r['measure_E'][0]:.6f} (exact {r['measure_E'][1]:.6f}); "
              f"active-hole measures {[(round(float(a), 6), round(float(b), 6)) for a, b in r['active_hole_measure']]}; "
              f"line-property max deviation = {r['line_property_max_deviation_pixels']} px")
