"""Blind reconstruction C (N029), evidence only.

Computes rho_U(y) = int_U 1_{B(c)}(y) |B(c)|^{-1} dc, B(c) = c + [-delta(c), delta(c)]^n,
delta(c) = dist_inf(c, R^n \\ U), for U = int V, V = [0, L]^n minus some closed unit cells (holes),
through l^inf polar coordinates centred at y:
    rho_U(y) = sum over the 2n faces of [-1,1]^n of int_{[-1,1]^{n-1}} du int_0^R (2 g(r))^{-n} r^{n-1} dr,
where theta(u) is the point of the face, g(r) = delta(y + r theta) and R is the root of g(r) = r
(g(r) - r is non-increasing, so bisection is valid). The cone measure on a face is du.
Checks: equality rho = kappa_n at the centre of a cube and in the configuration of R5;
rho >= kappa_n at random points of voxel sets with holes; int rho = |U| on the unit square.
"""
import itertools
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(12)


def composite_gl(a, b, panels):
    edges = np.linspace(a, b, panels + 1)
    xs, ws = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        xs.append(0.5 * (hi - lo) * GL_X + 0.5 * (hi + lo))
        ws.append(0.5 * (hi - lo) * GL_W)
    return np.concatenate(xs), np.concatenate(ws)


def kappa(n):
    u, w = composite_gl(0, 1, 40)
    return float(np.sum(w * n * u ** (n - 1) / (1 + u)))


def make_delta(L, holes):
    holes = np.asarray(holes, dtype=float).reshape(-1, len(holes[0]) if len(holes) else 1)

    def delta(c):  # c: (..., n)
        box = np.min(np.minimum(c, L - c), axis=-1)
        d = np.maximum(box, 0.0)
        for a in holes:
            dist = np.max(np.maximum(np.maximum(a - c, c - (a + 1)), 0.0), axis=-1)
            d = np.minimum(d, dist)
        return d
    return delta


def directions(n, panels, nodes_scale=1):
    """Points theta on the faces of [-1,1]^n with cone-measure weights."""
    u1, w1 = composite_gl(-1, 1, panels)
    thetas, weights = [], []
    if n == 1:
        return np.array([[1.0], [-1.0]]), np.array([1.0, 1.0])
    grids = np.meshgrid(*([u1] * (n - 1)), indexing="ij")
    wgrid = np.ones_like(grids[0])
    for k in range(n - 1):
        wgrid = wgrid * np.meshgrid(*([w1] * (n - 1)), indexing="ij")[k]
    U = np.stack([g.ravel() for g in grids], axis=-1)
    W = wgrid.ravel()
    for i in range(n):
        for s in (1.0, -1.0):
            th = np.empty((U.shape[0], n))
            others = [j for j in range(n) if j != i]
            th[:, i] = s
            th[:, others] = U
            thetas.append(th)
            weights.append(W)
    return np.concatenate(thetas), np.concatenate(weights)


def rho(y, delta, L, n, dir_panels=16, rad_panels=8, chunk=4096):
    y = np.asarray(y, dtype=float)
    TH, WT = directions(n, dir_panels)
    total = 0.0
    rmin = []
    for start in range(0, len(TH), chunk):
        th = TH[start:start + chunk]
        wt = WT[start:start + chunk]
        lo = np.zeros(len(th))
        hi = np.full(len(th), 2.0 * L + 1.0)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            gm = delta(y + mid[:, None] * th)
            ok = gm >= mid
            lo = np.where(ok, mid, lo)
            hi = np.where(ok, hi, mid)
        R = lo
        rmin.append(R.min())
        t, tw = composite_gl(0.0, 1.0, rad_panels)
        r = R[:, None] * t[None, :]
        g = delta(y[None, None, :] + r[:, :, None] * th[:, None, :])
        integrand = r ** (n - 1) / (2.0 * g) ** n
        J = R * np.sum(tw[None, :] * integrand, axis=1)
        total += np.sum(wt * J)
    return total, min(rmin)


def r5_config(n, r, m):
    L = 2 * m + 1
    holes = []
    for i in range(n):
        for s in (+1, -1):
            a = [m] * n
            a[i] = m + s * r
            holes.append(a)
    y = [m + 0.5] * n
    return L, holes, y


def main():
    rng = np.random.default_rng(7)
    for n in (2, 3):
        k = kappa(n)
        print(f"===== n = {n}, kappa_n = {k:.12f}")
        dp = 16 if n == 2 else 6
        # open unit cube, centre
        L, holes = 1.0, []
        val, _ = rho([0.5] * n, make_delta(L, [[-10.0] * n]), L, n, dir_panels=dp)
        print(f"open cube, centre:           rho = {val:.12f}   rho - kappa = {val - k:+.2e}")
        # R5 configurations
        for (r, m) in ([(1, 1), (1, 3), (2, 2), (3, 5)] if n == 2 else [(1, 1), (2, 3)]):
            L, holes, y = r5_config(n, r, m)
            val, _ = rho(y, make_delta(L, holes), L, n, dir_panels=dp)
            print(f"R5 config r={r} m={m} (L={L}):  rho = {val:.12f}   rho - kappa = {val - k:+.2e}")
        # random points in voxel sets with holes
        if n == 2:
            sets = {
                "8x8, 3 holes": (8, [[2, 5], [5, 2], [3, 3]]),
                "16x16, 2 holes 4 apart": (16, [[6, 7], [10, 7]]),
                "6x6, checker holes": (6, [[1, 1], [1, 3], [3, 1], [3, 3], [2, 4], [4, 2]]),
            }
            npts = 150
        else:
            sets = {
                "5x5x5, 2 holes": (5, [[1, 2, 2], [3, 2, 2]]),
                "4x4x4, corner hole": (4, [[0, 0, 0], [2, 1, 3]]),
            }
            npts = 25
        for name, (L, holes) in sets.items():
            delta = make_delta(float(L), holes)
            vals = []
            while len(vals) < npts:
                y = rng.uniform(0, L, n)
                if delta(y[None, :])[0] <= 1e-3:
                    continue
                val, _ = rho(y, delta, float(L), n, dir_panels=dp)
                vals.append((val, y))
            vmin, ymin = min(vals, key=lambda p: p[0])
            print(f"{name:26s}: {npts} random points, min rho = {vmin:.6f} at y = {np.round(ymin, 3)}"
                  f"  (min rho / kappa = {vmin / k:.6f})")
    # int rho = |U| on the unit square (midpoint grid, log singularity at the boundary)
    n = 2
    delta = make_delta(1.0, [[-10.0, -10.0]])
    N = 24
    xs = (np.arange(N) + 0.5) / N
    acc = 0.0
    for a in xs[: N // 2]:
        for b in xs[: N // 2]:
            acc += rho([a, b], delta, 1.0, n, dir_panels=6, rad_panels=4)[0]
    print(f"unit square: midpoint-grid integral of rho ({N}x{N}) = {4 * acc / N**2:.4f} (exact value |U| = 1;"
          f" the grid misses part of the log singularity at the boundary)")


if __name__ == "__main__":
    main()
