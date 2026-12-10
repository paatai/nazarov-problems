r"""Hostile audit D: independent 2D check of the chain behind Theorem D4 (K = square, uncentered M_1). Evidence only.

f >= 0 piecewise constant on the cells of an N x N grid (h = cell side), f = random continuous bumps sampled at cell
centres, half of them with flat tops.  Mf = uncentered maximal function over grid-aligned squares (exact for those
squares: summed-area table + trailing-window maxima); it is a lower approximation of the continuum Mf.
For levels t: U = {Mf > t}, E = {f > t} (unions of cells), D = |U \ E|, Phi = int (f - t)_+, phi = |E|.
Coverage of the continuum transport (third pass): delta(x) = (min_q |x - q|_inf - h/2)_+ over complement cell centres q
(exact l_inf distance to the union of closed complement cells), and, by polar coordinates for K = [-1,1]^2,
  rho(y) = E_theta int_0^{s*(theta)} 2 s delta(y + s theta)^{-2} ds,  theta ~ cone measure of the boundary of K,
  s* = sup{s : delta(y + s theta) >= s}  (bisection; delta(y+s theta) - s is non-increasing).
Checks per level: min rho on U vs kappa_2; A2 := int_U rho^2 / |U| (Lemma D1 says <= ||M_0||_{2->2}^2);
D2 first inequality  int_{U\E} rho >= kappa_2 Phi / t;  transport inequality int (f-t) rho <= 0 (only approximately
true here, because Mf is the grid-aligned one); per-level gain t D / Phi on good levels Phi >= eta t phi.
Then L^p ratios ||Mf||_p^p / ||f||_p^p against the D4 bound with A_K^2 <= (1+sqrt 2)^4 (M_0^cube <= strong maximal
function <= composition of the two 1D uncentered operators, each of norm 1+sqrt 2 on L^2).
"""
import time
import numpy as np
from scipy.ndimage import maximum_filter1d
from scipy.spatial import cKDTree

rng = np.random.default_rng(31415)
N = 112
L = 7.0                      # domain [-L, L]^2
h = 2 * L / N
xc = -L + h * (np.arange(N) + 0.5)
X, Y = np.meshgrid(xc, xc, indexing="ij")
KAPPA2 = 2 - 2 * np.log(2)
GLX, GLW = np.polynomial.legendre.leggauss(32)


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
        A = (S[s:, s:] - S[:-s, s:] - S[s:, :-s] + S[:-s, :-s]) / (s * s)   # top-left corners 0..N-s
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
    """Coverage rho_U at the given points (polar formula, exact delta)."""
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


t0 = time.time()
rows = []
lp_rows = []
for trial in range(5):
    f = random_f()
    M = maximal_aligned(f)
    assert np.all(M >= f - 1e-12)
    for p in [1.5, 2.0, 4.0, 10.0]:
        Rp = np.sum(M ** p) / np.sum(f ** p)
        A2up = (1 + np.sqrt(2)) ** 4
        bound = 1 + KAPPA2 ** 2 / (KAPPA2 ** 2 + 16 * (p - 1) ** 2 * A2up)
        lp_rows.append((trial, p, Rp, bound))
    for frac in [0.15, 0.3, 0.5, 0.7, 0.85, 0.95]:
        t = frac * f.max()
        U = M > t
        E = f > t
        if U[0].any() or U[-1].any() or U[:, 0].any() or U[:, -1].any():
            continue
        if U.sum() < 30 or (U & ~E).sum() == 0:
            print(f"trial {trial} t/max={frac:.2f} skipped: |U|={U.sum()} cells, |U-E|={(U & ~E).sum()} cells "
                  f"(grid artefact: aligned squares only)", flush=True)
            continue
        comp = np.argwhere(~U)
        tree = cKDTree(np.c_[xc[comp[:, 0]], xc[comp[:, 1]]])
        areaU, areaE = U.sum() * h * h, E.sum() * h * h
        D = areaU - areaE
        Phi = np.clip(f - t, 0, None).sum() * h * h
        phi = areaE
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
        int_UmE_rho = D * rD.mean()
        A2 = (D * np.mean(rD ** 2) + areaE * np.mean(rE ** 2)) / areaU
        mass = (D * rD.mean() + areaE * rE.mean()) / areaU          # should be ~1 (int rho = |U|)
        lhs_tr = areaE * np.mean((fE - t) * rE)                       # int_E (f-t) rho
        rhs_tr = D * np.mean((t - fD) * rD)                           # int_{U\E} (t-f) rho
        se_tr = np.sqrt(areaE ** 2 * np.var((fE - t) * rE) / m + D ** 2 * np.var((t - fD) * rD) / m)
        ratio_D2 = int_UmE_rho / (KAPPA2 * Phi / t)
        good2 = Phi >= t * phi / 2           # eta = 1/2 (p = 2)
        rows.append((trial, frac, U.sum(), E.sum(), min(rD.min(), rE.min()), mass, A2, ratio_D2,
                     lhs_tr - rhs_tr, se_tr, t * D / Phi, good2))
        print(f"trial {trial} t/max={frac:.2f} |U|={U.sum():5d} |E|={E.sum():5d} min rho={rows[-1][4]:.4f} "
              f"mass/|U|={mass:.3f} intrho^2/|U|={A2:.3f} D2-ratio={ratio_D2:.3f} "
              f"transport excess={lhs_tr - rhs_tr:+.4f} (se {se_tr:.4f}) tD/Phi={t * D / Phi:.3f} good(p=2)={good2} "
              f"[{time.time() - t0:.0f}s]", flush=True)

rows = np.array(rows, dtype=float)
print()
print(f"levels with |U| >= 30 cells and D > 0: {len(rows)};  kappa_2 = {KAPPA2:.4f}")
print(f"min over levels of min rho (sampled)            = {rows[:, 4].min():.4f}  (Theorem coverage: >= kappa_2)")
print(f"range of int rho / |U| (MC)                     = [{rows[:, 5].min():.3f}, {rows[:, 5].max():.3f}]  (exact: 1)")
print(f"max over levels of int_U rho^2 / |U|            = {rows[:, 6].max():.3f}  (D1: <= ||M_0||_2^2 <= {(1 + np.sqrt(2)) ** 4:.2f})")
print(f"min over levels of int_(U-E) rho / (k2 Phi/t)   = {rows[:, 7].min():.3f}  (D2 first inequality: >= 1)")
print(f"max transport excess / s.e.                     = {np.max(rows[:, 8] / rows[:, 9]):.2f}  (<= 0 up to MC and grid error)")
g = rows[:, 11] > 0
print(f"min t D / Phi over good levels (eta = 1/2)      = {rows[g, 10].min():.3f}")
print()
for (trial, p, Rp, bound) in lp_rows:
    print(f"trial {trial} p={p:5.1f}  ||Mf||_p^p/||f||_p^p = {Rp:.4f}   D4 bound (A_K^2 <= 33.97) = {bound:.6f}  ok={Rp >= bound}")
print(f"total time {time.time() - t0:.0f}s")
