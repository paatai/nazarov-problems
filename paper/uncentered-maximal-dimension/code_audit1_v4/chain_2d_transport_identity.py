r"""Paper audit 1 (version 4): is the positive "transport excess" of code/chain_2d.py a grid-model effect?

This replays code/chain_2d.py exactly (same seed, same sequence of random calls, same levels) and, at every level that
chain_2d.py processes, also evaluates the transport integral through the transport identity of Lemma 6.1,

    int (f - t) rho  =  int_U ( <f>_{S(c)} - t ) dc ,     S(c) = c + delta(c) [-1,1]^2 ,

by midpoint quadrature in c (k x k points per cell of U).  For the piecewise-constant f of chain_2d.py the averages over
the continuum squares S(c) are exact (bilinear interpolation of the node summed-area table is exact for such f).
The extra computations use no random numbers, so the replayed run reproduces the numbers of chain_2d_out.txt.

If Q := int_U (<f>_{S(c)} - t) dc > 0 at a level, the positive excess is a property of the grid model itself: U is the
level set of the maximal function over grid-aligned squares only, so a continuum square S(c) touching the complement of
U can have average > t.  In the continuum model with U = {M_1 f > t} every S(c) has average <= t and Q <= 0 exactly.
Evidence only.
"""
import time
import numpy as np
from scipy.ndimage import maximum_filter1d
from scipy.spatial import cKDTree
from scipy.interpolate import RegularGridInterpolator

rng = np.random.default_rng(31415)
N = 112
L = 7.0
h = 2 * L / N
xc = -L + h * (np.arange(N) + 0.5)
X, Y = np.meshgrid(xc, xc, indexing="ij")
KAPPA2 = 2 - 2 * np.log(2)
GLX, GLW = np.polynomial.legendre.leggauss(32)
KSUB = 8


def random_f():
    f = np.zeros((N, N))
    for _ in range(int(rng.integers(1, 5))):
        c = rng.uniform(-1.5, 1.5, 2)
        w = rng.uniform(0.3, 1.2, 2)
        a = rng.uniform(0.3, 1.0)
        e = rng.uniform(0.4, 2.0)
        r = np.maximum(np.abs(X - c[0]) / w[0], np.abs(Y - c[1]) / w[1]) if rng.random() < 0.5 else \
            np.sqrt(((X - c[0]) / w[0]) ** 2 + ((Y - c[1]) / w[1]) ** 2)
        f += a * np.clip(1 - r, 0, None) ** e
    if rng.random() < 0.5:
        f = np.minimum(f, rng.uniform(0.4, 0.9) * f.max())
    return f


def maximal_aligned(f):
    S = np.zeros((N + 1, N + 1))
    S[1:, 1:] = f.cumsum(0).cumsum(1)
    M = f.copy()
    for s in range(1, N + 1):
        A = (S[s:, s:] - S[:-s, s:] - S[s:, :-s] + S[:-s, :-s]) / (s * s)
        P = np.full((N, N), -np.inf)
        P[: N - s + 1, : N - s + 1] = A
        o = (s - 1) // 2
        P = maximum_filter1d(P, size=s, axis=0, mode="constant", cval=-np.inf, origin=o)
        P = maximum_filter1d(P, size=s, axis=1, mode="constant", cval=-np.inf, origin=o)
        M = np.maximum(M, P)
    return M


def cone_dirs(m):
    side = rng.integers(0, 4, m)
    u = rng.uniform(-1, 1, m)
    th = np.empty((m, 2))
    th[side == 0] = np.c_[np.ones((side == 0).sum()), u[side == 0]]
    th[side == 1] = np.c_[-np.ones((side == 1).sum()), u[side == 1]]
    th[side == 2] = np.c_[u[side == 2], np.ones((side == 2).sum())]
    th[side == 3] = np.c_[u[side == 3], -np.ones((side == 3).sum())]
    return th


def rho_at(points, tree, n_rays=64):
    P = points.shape[0]
    th = cone_dirs(P * n_rays).reshape(P, n_rays, 2)
    Y0 = np.repeat(points[:, None, :], n_rays, axis=1)

    def delta(Z):
        d, _ = tree.query(Z.reshape(-1, 2), k=1, p=np.inf)
        return np.maximum(d - h / 2, 0.0).reshape(Z.shape[:-1])

    lo = np.zeros((P, n_rays))
    hi = np.full((P, n_rays), 4 * L)
    for _ in range(46):
        mid = 0.5 * (lo + hi)
        ok = delta(Y0 + mid[..., None] * th) >= mid
        lo = np.where(ok, mid, lo)
        hi = np.where(ok, hi, mid)
    sstar = lo
    s = 0.5 * (GLX + 1)[None, None, :] * sstar[..., None]
    w = 0.5 * GLW[None, None, :] * sstar[..., None]
    g = delta(Y0[:, :, None, :] + s[..., None] * th[:, :, None, :])
    integrand = 2 * s / np.maximum(g, 1e-300) ** 2
    return (w * integrand).sum(-1).mean(-1)


def sample_cells(mask, m):
    idx = np.argwhere(mask)
    pick = idx[rng.integers(0, len(idx), m)]
    pts = np.c_[xc[pick[:, 0]], xc[pick[:, 1]]] + h * (rng.random((m, 2)) - 0.5)
    return pts, pick


def transport_identity(f, U, t, tree):
    """Q = int_U (<f>_{S(c)} - t) dc by midpoint quadrature; also max of <f>_{S(c)} - t and the bad fraction."""
    nodes = -L + h * np.arange(N + 1)
    Snode = np.zeros((N + 1, N + 1))
    Snode[1:, 1:] = f.cumsum(0).cumsum(1) * h * h
    F = RegularGridInterpolator((nodes, nodes), Snode, method="linear")

    def Fc(x, y):
        return F(np.c_[np.clip(x, -L, L), np.clip(y, -L, L)])

    cells = np.argwhere(U)
    off = (np.arange(KSUB) + 0.5) / KSUB - 0.5
    ox, oy = np.meshgrid(off, off, indexing="ij")
    cx = (xc[cells[:, 0]][:, None] + h * ox.ravel()[None, :]).ravel()
    cy = (xc[cells[:, 1]][:, None] + h * oy.ravel()[None, :]).ravel()
    d, _ = tree.query(np.c_[cx, cy], k=1, p=np.inf)
    dl = np.maximum(d - h / 2, 0.0)
    integ = Fc(cx + dl, cy + dl) - Fc(cx - dl, cy + dl) - Fc(cx + dl, cy - dl) + Fc(cx - dl, cy - dl)
    avg = integ / (2 * dl) ** 2
    wq = (h / KSUB) ** 2
    Q = np.sum(avg - t) * wq
    return Q, np.max(avg - t), np.mean(avg > t)


t0 = time.time()
out = []
for trial in range(5):
    f = random_f()
    M = maximal_aligned(f)
    assert np.all(M >= f - 1e-12)
    for frac in [0.15, 0.3, 0.5, 0.7, 0.85, 0.95]:
        t = frac * f.max()
        U = M > t
        E = f > t
        if U[0].any() or U[-1].any() or U[:, 0].any() or U[:, -1].any():
            continue
        if U.sum() < 30 or (U & ~E).sum() == 0:
            continue
        comp = np.argwhere(~U)
        tree = cKDTree(np.c_[xc[comp[:, 0]], xc[comp[:, 1]]])
        areaU, areaE = U.sum() * h * h, E.sum() * h * h
        D = areaU - areaE
        m = 160
        if D > 0:
            pD, cD = sample_cells(U & ~E, m)
            rD = rho_at(pD, tree)
            fD = f[cD[:, 0], cD[:, 1]]
        else:
            rD, fD = np.zeros(1), np.zeros(1)
        pE, cE = sample_cells(E, m)
        rE = rho_at(pE, tree)
        fE = f[cE[:, 0], cE[:, 1]]
        lhs_tr = areaE * np.mean((fE - t) * rE)
        rhs_tr = D * np.mean((t - fD) * rD)
        se_tr = np.sqrt(areaE ** 2 * np.var((fE - t) * rE) / m + D ** 2 * np.var((t - fD) * rD) / m)
        Q, mx, bad = transport_identity(f, U, t, tree)
        out.append((trial, frac, U.sum(), lhs_tr - rhs_tr, se_tr, Q, mx, bad))
        print(f"trial {trial} t/max={frac:.2f} |U|={U.sum():5d}  MC excess={lhs_tr - rhs_tr:+.4f} (se {se_tr:.4f})  "
              f"identity Q={Q:+.5f}  max(<f>_S(c)-t)={mx:+.5f} (t={t:.4f})  frac(c: <f>_S(c)>t)={bad:.4f}", flush=True)

out = np.array(out, dtype=float)
print()
print(f"levels: {len(out)}; levels with MC excess > 0: {int(np.sum(out[:, 3] > 0))}; "
      f"levels with identity Q > 0: {int(np.sum(out[:, 5] > 0))}; levels with some <f>_S(c) > t: {int(np.sum(out[:, 6] > 0))}")
print(f"total time {time.time() - t0:.0f}s")
