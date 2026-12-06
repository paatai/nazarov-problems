r"""Exact strong maximal function M_S chi_A(z) in R^3 for a pixel set A (constructor_C.md, Sec. 10).

A is a boolean array of shape (P,P,P) on the unit-pixel grid of [0,P]^3 (A = 0 outside).
Exactness argument (Sec. 10.1 of constructor_C.md):
  * with all other edges fixed, the average over a box is a linear-fractional (hence monotone) function of
    one edge coordinate on every pixel interval, and is constant in an edge that stays inside the pixel
    interval of z together with the opposite edge; hence in directions 1 and 2 it suffices to take edges in
    {grid points} u {z_j};
  * in direction 3 the supremum over intervals containing z_3 equals the maximum of the one-sided averages
    (convex combination), and each one-sided average is maximized at a grid point.
So M_S chi_A(z) = max over a finite candidate family, computed below exactly (up to rounding).
"""
import numpy as np
from numba import njit, prange


def prefix3(A):
    P0, P1, P2 = A.shape
    S = np.zeros((P0 + 1, P1 + 1, P2 + 1))
    S[1:, 1:, 1:] = A.astype(np.float64).cumsum(0).cumsum(1).cumsum(2)
    return S


@njit(cache=True)
def tri(S, x, y, z):
    """Exact cumulative integral of the pixel function over [0,x]x[0,y]x[0,z] (clipped to the grid)."""
    P = S.shape[0] - 1
    x = min(max(x, 0.0), float(P))
    y = min(max(y, 0.0), float(P))
    z = min(max(z, 0.0), float(P))
    i = min(int(np.floor(x)), P - 1)
    j = min(int(np.floor(y)), P - 1)
    k = min(int(np.floor(z)), P - 1)
    fx = x - i
    fy = y - j
    fz = z - k
    c00 = S[i, j, k] * (1 - fx) + S[i + 1, j, k] * fx
    c01 = S[i, j, k + 1] * (1 - fx) + S[i + 1, j, k + 1] * fx
    c10 = S[i, j + 1, k] * (1 - fx) + S[i + 1, j + 1, k] * fx
    c11 = S[i, j + 1, k + 1] * (1 - fx) + S[i + 1, j + 1, k + 1] * fx
    c0 = c00 * (1 - fy) + c10 * fy
    c1 = c01 * (1 - fy) + c11 * fy
    return c0 * (1 - fz) + c1 * fz


@njit(cache=True)
def box_mass(S, x1, x2, y1, y2, z1, z2):
    return (tri(S, x2, y2, z2) - tri(S, x1, y2, z2) - tri(S, x2, y1, z2) - tri(S, x2, y2, z1)
            + tri(S, x1, y1, z2) + tri(S, x1, y2, z1) + tri(S, x2, y1, z1) - tri(S, x1, y1, z1))


@njit(cache=True)
def cands(zj, P):
    nlo = 0
    nup = 0
    for g in range(P + 1):
        if g < zj:
            nlo += 1
        elif g > zj:
            nup += 1
    lo = np.empty(nlo + 1)
    up = np.empty(nup + 1)
    a = 0
    b = 1
    up[0] = zj
    for g in range(P + 1):
        if g < zj:
            lo[a] = g
            a += 1
        elif g > zj:
            up[b] = g
            b += 1
    lo[nlo] = zj
    return lo, up


@njit(cache=True)
def ms_point(S, z1, z2, z3):
    P = S.shape[0] - 1
    lo1, up1 = cands(z1, P)
    lo2, up2 = cands(z2, P)
    n1l, n1u, n2l, n2u = len(lo1), len(up1), len(lo2), len(up2)
    X = np.concatenate((lo1, up1))
    Y = np.concatenate((lo2, up2))
    nT = P + 2
    T = np.empty(nT)
    for t in range(P + 1):
        T[t] = t
    T[P + 1] = z3
    V = np.empty((len(X), len(Y), nT))
    for ix in range(len(X)):
        for iy in range(len(Y)):
            for it in range(nT):
                V[ix, iy, it] = tri(S, X[ix], Y[iy], T[it])
    best = 0.0
    W = np.empty((len(Y), nT))
    H = np.empty(nT)
    for ia in range(n1l):
        a1 = lo1[ia]
        for ib in range(n1u):
            b1 = up1[ib]
            if b1 <= a1:
                continue
            for iy in range(len(Y)):
                for it in range(nT):
                    W[iy, it] = V[n1l + ib, iy, it] - V[ia, iy, it]
            for ja in range(n2l):
                a2 = lo2[ja]
                for jb in range(n2u):
                    b2 = up2[jb]
                    if b2 <= a2:
                        continue
                    for it in range(nT):
                        H[it] = W[n2l + jb, it] - W[ja, it]
                    Hz = H[P + 1]
                    m1 = 0.0
                    for t in range(P + 1):
                        if t < z3:
                            v = (Hz - H[t]) / (z3 - t)
                        elif t > z3:
                            v = (H[t] - Hz) / (t - z3)
                        else:
                            continue
                        if v > m1:
                            m1 = v
                    v = m1 / ((b1 - a1) * (b2 - a2))
                    if v > best:
                        best = v
    return best


@njit(cache=True, parallel=True)
def ms_points(S, Z):
    out = np.empty(Z.shape[0])
    for q in prange(Z.shape[0]):
        out[q] = ms_point(S, Z[q, 0], Z[q, 1], Z[q, 2])
    return out


# ---------------- 1D exact maximal function (for validation on product sets) ----------------
def m1d_point(a, z):
    """Exact uncentered maximal function of a 0/1 pixel vector a (length P) at real z."""
    P = len(a)
    c = np.concatenate([[0.0], np.cumsum(a, dtype=float)])

    def F(x):
        x = min(max(x, 0.0), P)
        i = min(int(np.floor(x)), P - 1)
        return c[i] + (x - i) * (c[i + 1] - c[i])
    Fz = F(z)
    best = 0.0
    for g in range(P + 1):
        if g < z:
            best = max(best, (Fz - F(g)) / (z - g))
        elif g > z:
            best = max(best, (F(g) - Fz) / (g - z))
    return best


if __name__ == '__main__':
    import time
    rng = np.random.default_rng(3)
    # Validation 1: product sets, M_S(chi_A x chi_B x chi_C) = M chi_A (x) M chi_B (x) M chi_C
    P = 24
    worst = 0.0
    for trial in range(4):
        a, b, c = [(rng.random(P) < 0.45) for _ in range(3)]
        A3 = a[:, None, None] & b[None, :, None] & c[None, None, :]
        S = prefix3(A3)
        Z = rng.uniform(-0.5 * P, 1.5 * P, size=(200, 3))
        Z[:100] = rng.uniform(0, P, size=(100, 3))
        t0 = time.time()
        got = ms_points(S, Z)
        ex = np.array([m1d_point(a, z[0]) * m1d_point(b, z[1]) * m1d_point(c, z[2]) for z in Z])
        worst = max(worst, np.abs(got - ex).max())
    print(f"product-set validation (P={P}, 800 points): max |M_S - product of 1D M| = {worst:.2e}")
    # Validation 2: random boxes containing z never exceed the computed value
    A3 = rng.random((P, P, P)) < 0.3
    S = prefix3(A3)
    Z = rng.uniform(-0.3 * P, 1.3 * P, size=(40, 3))
    got = ms_points(S, Z)
    exceed = -np.inf
    closest = np.inf
    for q, z in enumerate(Z):
        best = 0.0
        for _ in range(20000):
            w = P * np.exp(rng.uniform(np.log(1e-3), np.log(2.0), size=3))
            lo = z - rng.random(3) * w
            hi = lo + w
            v = box_mass(S, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2]) / np.prod(w)
            best = max(best, v)
        exceed = max(exceed, best - got[q])
        closest = min(closest, got[q] - best)
    print(f"random-box validation (random set, 40 points x 20000 boxes): max(random avg - M_S) = {exceed:.2e}; "
          f"min gap M_S - best random = {closest:.2e}")
