"""Hostile audit C (evidence only): the Whitney discretisation of Corollary C2, built literally, n = 2.

U = int V for a planar voxel set V. Maximal good dyadic squares P_j (cl P in U, l(P) <= eps*dist_inf(cl P, R^2 \\ U)) are found
top-down (the first good square on each dyadic chain), down to side 2^-kmin. For each: p_j, r_j = l/2,
Q_j = closed square of centre p_j and half-side delta(p_j) + 2 r_j, lambda_j = kappa_2^-1 int_{P_j} (2 delta(c))^-2 dc
(Gauss-Legendre). Checks: (b) Q_j contains a point outside U; (c) sum_j lambda_j 1_{Q_j}(y) >= 1 at random y with
delta(y) >= d0 (only squares of side > eps*d0/(4(1+eps)) can matter there, so the truncation is harmless); (d) the per-square
mass factor lambda_j |Q_j| / |P_j| <= kappa_2^-1 ((1+eps)/(1-eps/2))^2.
Usage: nice -n 10 timeout 300 python3 whitney_check.py > whitney_check.txt
"""
import numpy as np
from rho_indep import Vox

K2 = 2 - 2 * np.log(2)


def box_dist(lo1, hi1, lo2, hi2):
    """l_inf distance between closed boxes [lo1,hi1] and [lo2,hi2] (arrays of boxes allowed in the second)."""
    g = np.maximum(np.maximum(lo2 - hi1, lo1 - hi2), 0.0)
    return g.max(axis=-1)


def whitney(S, eps, kmin, top):
    comp_lo = S.lo
    comp_hi = S.lo + 1.0
    out = []
    stack = [(np.array([0.0, 0.0]), top)]
    while stack:
        a, l = stack.pop()
        d = box_dist(a, a + l, comp_lo, comp_hi).min()
        inside = np.all(a >= 0) and np.all(a + l <= np.array(S.V.shape))
        if inside and d > 0 and l <= eps * d:
            out.append((a, l))
        elif l > 2.0 ** -kmin:
            h = l / 2
            for dx in (0, h):
                for dy in (0, h):
                    stack.append((a + np.array([dx, dy]), h))
    return out


def run(name, V, eps, kmin=6, d0=0.25, npts=3000, rng=None):
    rng = np.random.default_rng(rng)
    S = Vox(V, 'inf')
    top = float(2 ** int(np.ceil(np.log2(max(V.shape)))))
    W = whitney(S, eps, kmin, top)
    xg, wg = np.polynomial.legendre.leggauss(6)
    P = np.array([w[0] for w in W]); L = np.array([w[1] for w in W])
    pc = P + L[:, None] / 2
    dp = S.delta(pc)
    R = dp + L                                   # half-side delta(p_j) + 2 r_j
    lam = np.empty(len(W))
    for j, (a, l) in enumerate(W):
        X, Y = np.meshgrid(a[0] + l * (xg + 1) / 2, a[1] + l * (xg + 1) / 2, indexing='ij')
        d = S.delta(np.stack([X.ravel(), Y.ravel()], 1))
        lam[j] = (l / 2) ** 2 * np.sum(np.outer(wg, wg).ravel() * (2 * d) ** -2.0) / K2
    # (b): the nearest complement point of p_j lies in Q_j (Q_j contains B(p_j))
    okb = np.all(dp <= R)
    # (d)
    fac = lam * (2 * R) ** 2 / L ** 2
    bound = ((1 + eps) / (1 - eps / 2)) ** 2 / K2
    # (c)
    cells = np.argwhere(V)
    Y = cells[rng.integers(0, len(cells), 4 * npts)] + rng.random((4 * npts, 2))
    dY = S.delta(Y)
    Y = Y[dY >= d0][:npts]
    cov = np.array([lam[np.abs(y[None] - pc).max(axis=1) <= R].sum() for y in Y])
    print("%s eps=%.3f: %d Whitney squares (side >= 2^-%d), covered fraction of |U| = %.4f | (b) ok=%s | "
          "(d) max factor %.4f <= bound %.4f: %s | (c) min coverage over %d points with delta>=%.2f: %.4f (>=1: %s), "
          "mass of truncated family / |covered| = %.4f"
          % (name, eps, len(W), kmin, (L ** 2).sum() / V.sum(), okb, fac.max(), bound, fac.max() <= bound + 1e-12,
             len(Y), d0, cov.min(), cov.min() >= 1 - 1e-9, (lam * (2 * R) ** 2).sum() / (L ** 2).sum()), flush=True)


rng = np.random.default_rng(3)
V1 = np.ones((16, 16), bool); V1[7, 4] = False; V1[7, 11] = False; V1[12:, 12:] = False
run("16^2 two holes + notch", V1, 0.5, rng=rng)
run("16^2 two holes + notch", V1, 0.25, rng=rng)
V2 = rng.random((12, 12)) < 0.8
run("random 12^2 dens .8", V2, 0.5, rng=rng)
