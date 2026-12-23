# Curated by Paata Ivanisvili
# Toy test of the paragraph "Short intervals": a linear model on I=[0,L] with the same structure,
#   xi_i h_i' = sum_j B_ij(y) h_j - al_i(y) h_i,   B >= 0,  sum_i B_ij = al_j   (mass conservation).
# The cell scheme conserves the flux exactly.  F is computed by a direct linear solve, the minimal
# solution by the iteration F_{l+1} = F0 + T F_l.  Claim "h = 0": both agree, for every length L.
import numpy as np

rng = np.random.default_rng(7)


def run(L, nv=16, ny=60):
    half = nv // 2
    xi = np.concatenate([-(10 ** rng.uniform(-2, 0, half)), 10 ** rng.uniform(-2, 0, half)])
    dy = L / ny
    al0 = np.abs(xi) + rng.uniform(0.2, 1, nv)
    P = rng.uniform(0, 1, (nv, nv)) ** 3
    P /= P.sum(axis=0)
    mod = 1 + 0.5 * np.sin(5 * (np.arange(ny) + 0.5) / ny)
    al = mod[:, None] * al0[None, :]
    B = mod[:, None, None] * (P * al0[None, :])[None]
    ing = 10 ** rng.uniform(-1, 1, nv)
    ex = np.exp(-al * dy / np.abs(xi))
    fac = np.abs(xi) / (al * dy)
    N = ny * nv
    # avg = A*src + c, src = Bblock avg : build the linear map src -> cell averages by unit responses
    Tm = np.zeros((N, N))
    c = np.zeros(N)
    out_from_src = np.zeros((nv, N))
    out_from_bc = np.zeros(nv)
    for i in range(nv):
        order = range(ny) if xi[i] > 0 else range(ny - 1, -1, -1)
        edge_c = ing[i]
        edge_s = np.zeros(ny)
        for k in order:
            e, f, st = ex[k, i], fac[k, i], 1 / al[k, i]
            new_c = edge_c * e
            c[k * nv + i] = (edge_c - new_c) * f
            new_s = edge_s * e
            new_s[k] += st * (1 - e)
            row = (edge_s - new_s) * f
            row[k] += st
            Tm[k * nv + i, i::nv] = row
            edge_c, edge_s = new_c, new_s
        out_from_src[i, i::nv] = edge_s
        out_from_bc[i] = edge_c
    Bbig = np.zeros((N, N))
    for k in range(ny):
        Bbig[k * nv:(k + 1) * nv, k * nv:(k + 1) * nv] = B[k]
    M = Tm @ Bbig
    F = np.linalg.solve(np.eye(N) - M, c)
    rad = np.abs(np.linalg.eigvals(M)).max()
    G, mono, it = c.copy(), True, 0
    while it < 400000:
        G2 = c + M @ G
        mono &= bool((G2 >= G * (1 - 1e-12)).all()) and bool((G2 <= F * (1 + 1e-9)).all())
        done = np.abs(G2 - G).max() < 1e-13 * F.max()
        G, it = G2, it + 1
        if done:
            break
    out = out_from_bc + out_from_src @ (Bbig @ F)
    pos = xi > 0
    fl_left = (xi[pos] * ing[pos]).sum() + (xi[~pos] * out[~pos]).sum()
    fl_right = (xi[pos] * out[pos]).sum() + (xi[~pos] * ing[~pos]).sum()
    rho = F.reshape(ny, nv).sum(axis=1)
    X = max(ing[pos].sum() + out[~pos].sum(), ing[~pos].sum() + out[pos].sum())
    return rad, it, mono, np.abs(G - F).max() / F.max(), abs(fl_left - fl_right) / abs(fl_left), rho.max() / X


for L in (0.01, 0.05, 0.2, 1.0):
    r = run(L)
    print("L=%5.2f spectral radius %.4f iterations %6d monotone&<=F %s  |minimal-F|/|F| %.1e  flux error %.1e  sup rho/X %.3f" % ((L,) + r))
