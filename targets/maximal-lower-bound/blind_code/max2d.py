r"""Exact strong maximal function M_S chi_E at sample points (n = 2).

For a pixel set, the average over [x1,x2]x[y1,y2] is, in each edge coordinate
separately, a linear-fractional (hence monotone) function on each pixel interval;
so the supremum over boxes containing z is attained with every edge on a pixel
line or through z (degenerate limits are covered by pixel-column boxes).
We enumerate all such boxes exactly.

Checks (blind_reconstruction.md, Steps 4 and 5):
  (a) z in an active level-i hole H:  M(z) <= min(1, D_i + lam_i / d_H(z));
  (b) z outside Q0:  M(z) <= (D_0 + lam_0 (1 + 1/r)) / ((1+X)(1+Y)).
"""
import numpy as np
from swiss import build
from check_lemma import prefix

rng = np.random.default_rng(7)


def S_at(S2, xs, ys):
    """Bilinear (exact) prefix integral at all pairs (xs[a], ys[b])."""
    P = S2.shape[0] - 1
    xs = np.clip(np.asarray(xs, float), 0, P)
    ys = np.clip(np.asarray(ys, float), 0, P)
    i0 = np.minimum(np.floor(xs).astype(int), P - 1)
    j0 = np.minimum(np.floor(ys).astype(int), P - 1)
    fx = (xs - i0)[:, None]
    fy = (ys - j0)[None, :]
    return ((1 - fx) * (1 - fy) * S2[i0][:, j0] + fx * (1 - fy) * S2[i0 + 1][:, j0]
            + (1 - fx) * fy * S2[i0][:, j0 + 1] + fx * fy * S2[i0 + 1][:, j0 + 1])


def cands(z, P):
    if z < 0:
        return np.array([z]), np.arange(1, P + 1, dtype=float)
    if z > P:
        return np.arange(0, P, dtype=float), np.array([z])
    lo = np.concatenate([np.arange(0, int(np.floor(z)) + 1, dtype=float), [z]])
    hi = np.concatenate([[z], np.arange(int(np.ceil(z)), P + 1, dtype=float)])
    return np.unique(lo), np.unique(hi)


def MS(S2, z):
    P = S2.shape[0] - 1
    xl, xr = cands(z[0], P)
    yl, yr = cands(z[1], P)
    xs = np.concatenate([xl, xr])
    ys = np.concatenate([yl, yr])
    V = S_at(S2, xs, ys)  # (len xs, len ys)
    nxl, nyl = len(xl), len(yl)
    T = V[nxl:, :][None, :, :] - V[:nxl, :][:, None, :]  # (nxl, nxr, ny)
    T = T.reshape(-1, len(ys))
    I = T[:, nyl:][:, None, :] - T[:, :nyl][:, :, None]  # (nxpairs, nyl, nyr)
    I = I.reshape(T.shape[0], -1)
    wx = (xr[None, :] - xl[:, None]).reshape(-1)
    wy = (yr[None, :] - yl[:, None]).reshape(-1)
    area = wx[:, None] * wy[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(area > 1e-12, I / area, 0.0)
    return float(r.max())


def run(m, N, nh=300, no=150, p=2.0):
    Sw = build(2, m, N)
    P, k, G = Sw['P'], Sw['k'], Sw['G']
    S2 = prefix(Sw['E'].astype(float))
    lev = Sw['level']
    D, lam = Sw['D'], Sw['lam']
    worst_hole, nontriv = 0.0, 0
    # stratified Monte Carlo of int_{holes} M^p, level by level
    est = {}
    for i in range(1, k + 1):
        pts = np.argwhere(lev == i)
        vals = []
        for _ in range(nh // k):
            q = pts[rng.integers(len(pts))]
            z = q + rng.random(2)
            Mz = MS(S2, z)
            c = np.floor(z / G[i]) * G[i]
            d = min(z[0] - c[0], c[0] + G[i] - z[0], z[1] - c[1], c[1] + G[i] - z[1]) / P
            bound = min(1.0, D[i] + lam[i] / d) if lam[i] > 0 else 1.0
            worst_hole = max(worst_hole, Mz / bound)
            nontriv += bound < 1
            vals.append(Mz ** p)
        area_i = (lev == i).mean()
        est[i] = (area_i, float(np.mean(vals)), D[i] ** p)
    worst_out = 0.0
    for _ in range(no):
        while True:
            z = rng.uniform(-1.0 * P, 2.0 * P, size=2)
            if not (0 <= z[0] <= P and 0 <= z[1] <= P):
                break
        Mz = MS(S2, z)
        X = max(0.0, -z[0], z[0] - P) / P
        Y = max(0.0, -z[1], z[1] - P) / P
        r = max(X, Y)
        bound = (D[0] + lam[0] * (1 + 1 / r)) / ((1 + X) * (1 + Y))
        worst_out = max(worst_out, Mz / bound)
    return Sw, worst_hole, nontriv, worst_out, est


if __name__ == '__main__':
    p = 2.0
    for m, N in [(2, [2, 2, 2]), (3, [2, 2]), (2, [4, 4]), (4, [2, 2])]:
        Sw, wh, nt, wo, est = run(m, N, p=p)
        E = Sw['E'].mean()
        print(f"m={m} N={N} P={Sw['P']} |E|={E:.4f}")
        print(f"   holes: max M/bound = {wh:.4f}  (bound<1 at {nt} sampled points)")
        print(f"   outside: max M/bound = {wo:.4f}")
        tot = 0.0
        for i, (a, mean, Dp) in est.items():
            print(f"   level {i}: hole area {a:.4f}, mean M^p {mean:.4f}, D_i^p {Dp:.4f}")
            tot += a * mean
        print(f"   int_holes M^p / |E| ~ {tot / E:.4f} ; 1/(p-1) = {1 / (p - 1):.4f}")
