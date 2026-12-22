"""Curated by Paata Ivanisvili

Sanity checks for the criterion (T) of audit_hostile_B.md: the number
    B_i(N,b,delta) = #{k' in Z^{n-i}: the section of Z^n cap (N W + b) over k'
                        is not empty, the real section of W has inradius < delta}
divided by N^{n-i} delta^gamma, n = 3, i = 1, 2.  No proof depends on this.

W1: union of 12 random simplices in R^3 (non-convex polyhedron), gamma = 1.
W2: union of 60 rotated cubes of side 0.35 (interior cone condition), gamma = 1.
W3: the cusp 0 < x3 < 1, |x1| < x3^3, |x2| < x3^2: predicted exponents
    i = 1, axes as given: thin set {x3 < delta^(1/3)}, area ~ int x3^2 = delta,
    so gamma = 1; i = 2 (sections by x3 = const): gamma = 1/3.
For unions we use max_alpha inradius(K_alpha section) <= inradius(section of W),
so the printed numbers are upper bounds for B_i.
"""
import sys
import numpy as np
from scipy.optimize import linprog

sys.stdout.reconfigure(line_buffering=True)
rng = np.random.default_rng(7)


def simplex_halfspaces(V):
    c = V.mean(axis=0)
    A, d = [], []
    for j in range(4):
        P = np.delete(V, j, axis=0)
        nu = np.cross(P[1] - P[0], P[2] - P[0])
        nu /= np.linalg.norm(nu)
        t = nu @ P[0]
        if nu @ c > t:
            nu, t = -nu, -t
        A.append(nu)
        d.append(t)
    return np.array(A), np.array(d)


def cube_halfspaces(z, Q, h):
    A = np.vstack([Q, -Q])
    d = np.concatenate([Q @ z + h, -(Q @ z) + h])
    return A, d


def bodies_W1():
    out = []
    while len(out) < 12:
        V = rng.uniform(-1, 1, (4, 3))
        A, d = simplex_halfspaces(V)
        if (d - A @ V.mean(axis=0)).min() > 0.08:
            out.append((A, d))
    return out


def bodies_W2():
    out = []
    for _ in range(60):
        Q, _r = np.linalg.qr(rng.normal(size=(3, 3)))
        out.append(cube_halfspaces(rng.uniform(-0.8, 0.8, 3), Q, 0.175))
    return out


def rows_of_body(A, d, Y2, Y3):
    """interval of x1 over (x2,x3): returns lo, hi arrays (lo>hi if empty)"""
    lo = np.full(Y2.shape, -np.inf)
    hi = np.full(Y2.shape, np.inf)
    for a, t in zip(A, d):
        r = t - a[1] * Y2 - a[2] * Y3
        if abs(a[0]) < 1e-14:
            hi = np.where(r > 0, hi, -np.inf)
        elif a[0] > 0:
            hi = np.minimum(hi, r / a[0])
        else:
            lo = np.maximum(lo, r / a[0])
    return lo, hi


def plane_inradius(A, d, y3):
    r = d - A[:, 2] * y3
    nn = np.hypot(A[:, 0], A[:, 1])
    res = linprog([0, 0, -1], A_ub=np.column_stack([A[:, 0], A[:, 1], nn]), b_ub=r,
                  bounds=[(None, None), (None, None), (0, None)], method="highs")
    return res.x[2] if res.status == 0 else -1.0


def count(bodies, N, b, deltas):
    k = np.arange(-2 * N, 2 * N + 1)
    Y2, Y3 = np.meshgrid((k - b[1]) / N, (k - b[2]) / N, indexing="ij")
    best = np.full(Y2.shape, -1.0)
    nonempty = np.zeros(Y2.shape, dtype=bool)
    for A, d in bodies:
        lo, hi = rows_of_body(A, d, Y2, Y3)
        ok = hi > lo
        best = np.where(ok, np.maximum(best, (hi - lo) / 2), best)
        first = np.floor(np.where(ok, N * lo + b[0], 0)) + 1
        nonempty |= ok & (first < np.where(ok, N * hi + b[0], 0))
    b1 = [int((nonempty & (best < dl)).sum()) for dl in deltas]
    pl_nonempty = nonempty.any(axis=0)
    b2 = [0] * len(deltas)
    for q, y3 in enumerate((k - b[2]) / N):
        if not pl_nonempty[q]:
            continue
        r = max(plane_inradius(A, d, y3) for A, d in bodies)
        for s, dl in enumerate(deltas):
            b2[s] += r < dl
    return b1, b2


def cusp_count(N, b, deltas):
    k = np.arange(-2 * N, 2 * N + 1)
    y2 = (k - b[1]) / N
    y3 = (k - b[2]) / N
    b1 = [0] * len(deltas)
    b2 = [0] * len(deltas)
    for t in y3[(y3 > 0) & (y3 < 1)]:
        h1, h2 = t ** 3, t ** 2
        rows = np.abs(y2) < h2
        m = np.floor(-N * h1 + b[0]) + 1
        ne = bool(m < N * h1 + b[0])
        if not ne or not rows.any():
            continue
        for s, dl in enumerate(deltas):
            b1[s] += int(rows.sum()) * (h1 < dl)
            b2[s] += min(h1, h2) < dl
    return b1, b2


def main():
    for name, bodies in (("W1", bodies_W1()), ("W2", bodies_W2())):
        print(name, " N, delta = N^-1/4, N^-1/2, N^-1:  B_1/(N^2 delta) | B_2/(N delta)   (max over 3 random b)")
        for N in (32, 64, 128):
            dl = [N ** -0.25, N ** -0.5, 1.0 / N]
            r1 = np.zeros(3)
            r2 = np.zeros(3)
            for _ in range(3):
                b1, b2 = count(bodies, N, rng.uniform(0, 1, 3), dl)
                r1 = np.maximum(r1, np.array(b1) / (N ** 2 * np.array(dl)))
                r2 = np.maximum(r2, np.array(b2) / (N * np.array(dl)))
            print(f"  {N:4d} ", np.round(r1, 3), "|", np.round(r2, 3))
    print("W3  N:  B_1/(N^2 delta) | B_2/(N delta^(1/3))")
    for N in (64, 256, 1024, 4096):
        dl = [N ** -0.25, N ** -0.5, 1.0 / N]
        b1, b2 = cusp_count(N, rng.uniform(0, 1, 3), dl)
        print(f"  {N:4d} ", np.round(np.array(b1) / (N ** 2 * np.array(dl)), 3), "|",
              np.round(np.array(b2) / (N * np.array(dl) ** (1 / 3)), 3))


main()
