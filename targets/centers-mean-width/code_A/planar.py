"""Planar checks for claim C6: s(K) vs c(K) and c(dK), width normalization in direction e1.

For a convex polygon with x-projection [0,1]:
  s_x = 1/2 + (1/2pi) int_0^1 (arctan G' - arctan g') dx         (G upper, g lower boundary)
  s_x <= (1 + x0)/2,  c_x >= x0/2,  c_dx >= x0/2,   x0 = sup{x : f'(x) > 0}, f = G - g.
"""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize


def polygon(P):
    H = ConvexHull(P)
    return P[H.vertices]  # counterclockwise


def steiner(V):
    n = len(V)
    s = np.zeros(2)
    for i in range(n):
        a, b, c = V[i - 1], V[i], V[(i + 1) % n]
        e1, e2 = b - a, c - b
        ext = np.arctan2(e1[0] * e2[1] - e1[1] * e2[0], e1 @ e2)  # turning angle at b
        s += ext * b
    return s / (2 * np.pi)


def centroid(V):
    x, y = V[:, 0], V[:, 1]
    xn, yn = np.roll(x, -1), np.roll(y, -1)
    cr = x * yn - xn * y
    A = cr.sum() / 2
    return np.array([((x + xn) * cr).sum(), ((y + yn) * cr).sum()]) / (6 * A)


def bcentroid(V):
    W = np.roll(V, -1, axis=0)
    l = np.linalg.norm(W - V, axis=1)
    return ((V + W) / 2 * l[:, None]).sum(0) / l.sum()


def normalize(V):
    x0, x1 = V[:, 0].min(), V[:, 0].max()
    return (V - np.array([x0, 0])) / (x1 - x0)


def upper_lower(V, xs):
    """upper/lower boundary values and slopes at points xs in (0,1)."""
    n = len(V)
    G, g, Gp, gp = np.full(len(xs), -np.inf), np.full(len(xs), np.inf), np.zeros(len(xs)), np.zeros(len(xs))
    for i in range(n):
        a, b = V[i], V[(i + 1) % n]
        if abs(b[0] - a[0]) < 1e-15:
            continue
        lo, hi = min(a[0], b[0]), max(a[0], b[0])
        m = (xs > lo) & (xs < hi)
        slope = (b[1] - a[1]) / (b[0] - a[0])
        val = a[1] + slope * (xs[m] - a[0])
        up = m.copy()
        up[m] = val > G[m]
        G[up] = (a[1] + slope * (xs - a[0]))[up]
        Gp[up] = slope
        dn = m.copy()
        dn[m] = val < g[m]
        g[dn] = (a[1] + slope * (xs - a[0]))[dn]
        gp[dn] = slope
    return G, g, Gp, gp


def check(V, N=200001):
    V = normalize(V)
    xs = (np.arange(N) + 0.5) / N
    G, g, Gp, gp = upper_lower(V, xs)
    sx_formula = 0.5 + (np.arctan(Gp) - np.arctan(gp)).mean() / (2 * np.pi)
    fp = Gp - gp
    pos = np.where(fp > 1e-12)[0]
    x0 = xs[pos[-1]] + 0.5 / N if len(pos) else 0.0
    return steiner(V)[0], sx_formula, centroid(V)[0], bcentroid(V)[0], x0


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    worst = dict(form=0, s_bound=-1, c_bound=-1, cb_bound=-1, sc=-1, scb=-1)
    for _ in range(3000):
        k = rng.integers(3, 12)
        P = rng.normal(size=(k, 2)) * np.exp(rng.normal(size=(1, 2)) * 2)
        R, _ = np.linalg.qr(rng.normal(size=(2, 2)))
        V = polygon(P @ R.T)
        sx, sxf, cx, cbx, x0 = check(V, N=20001)
        worst["form"] = max(worst["form"], abs(sx - sxf))
        worst["s_bound"] = max(worst["s_bound"], sx - (1 + x0) / 2)
        worst["c_bound"] = max(worst["c_bound"], x0 / 2 - cx)
        worst["cb_bound"] = max(worst["cb_bound"], x0 / 2 - cbx)
        worst["sc"] = max(worst["sc"], sx - cx, cx - sx)
        worst["scb"] = max(worst["scb"], sx - cbx, cbx - sx)
    print("3000 random polygons (grid N=20001 for the formula):")
    print(f"  max |s_x - formula|        = {worst['form']:.2e}   (grid error only)")
    print(f"  max s_x - (1+x0)/2         = {worst['s_bound']:.4f}  (claim <= 0)")
    print(f"  max x0/2 - c_x             = {worst['c_bound']:.4f}  (claim <= 0)")
    print(f"  max x0/2 - c_dx            = {worst['cb_bound']:.4f}  (claim <= 0)")
    print(f"  max |s_x - c_x|            = {worst['sc']:.4f}  (claim < 1/2)")
    print(f"  max |s_x - c_dx|           = {worst['scb']:.4f}  (claim < 1/2)")

    print("\nwide trapezoids (0,+-H),(1,+-H(1+delta)), H*delta -> inf, delta -> 0:")
    for H, dl in [(1e2, 1e-1), (1e4, 1e-2), (1e6, 1e-3), (1e8, 1e-4)]:
        V = np.array([[0, -H], [1, -H * (1 + dl)], [1, H * (1 + dl)], [0, H]])
        print(f"  H={H:g}, delta={dl:g}: s_x - c_x = {steiner(V)[0] - centroid(V)[0]:.6f},"
              f"  s_x - c_dx = {steiner(V)[0] - bcentroid(V)[0]:.6f}")

    # local optimization over polygons with 6 vertices (log-scale y-coordinates allowed)
    def neg(z, which):
        P = z.reshape(-1, 2)
        try:
            V = normalize(polygon(P))
        except Exception:
            return 0.0
        s = steiner(V)[0]
        return -(s - (centroid(V)[0] if which == 0 else bcentroid(V)[0]))

    for which in (0, 1):
        best = -1
        for rep in range(40):
            z0 = (rng.normal(size=(6, 2)) * np.array([1, 10 ** rng.uniform(0, 3)])).ravel()
            r = minimize(neg, z0, args=(which,), method="Nelder-Mead", options=dict(maxiter=20000, xatol=1e-10, fatol=1e-12))
            best = max(best, -r.fun)
        print(f"Nelder-Mead, 6-gons, 40 starts: max {'s-c' if which == 0 else 's-c_d'} = {best:.6f} (claim sup 1/2, not attained)")
