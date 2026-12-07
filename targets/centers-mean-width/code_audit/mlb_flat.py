"""Attempt to break the open lemma MLB (d = 3) in the flat limit of prismatoids.

K_R = conv(R P_0 x {0}, R P_1 x {1}), R -> infinity.  Lateral area density at height t is
lambda(t) = R^2 [(1-t) alpha + t beta] + O(R), alpha = int |h_1 - h_0| dS_{P_0}, beta = int |h_1 - h_0| dS_{P_1}, so
<c(dK_R), e_1>  ->  F = (alpha/6 + beta/3 + A_1) / (A_0 + (alpha + beta)/2 + A_1).
T = 1 for every R iff w_{P_1}(omega) > w_{P_0}(omega) for some omega.  MLB (d = 3) predicts F >= 1/4.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize

OM = np.linspace(0, 2 * np.pi, 7200, endpoint=False)
U = np.stack([np.cos(OM), np.sin(OM)], 1)


def hull(P):
    if len(P) == 2 or np.linalg.matrix_rank(P - P.mean(0), tol=1e-12 * (1 + np.abs(P).max())) < 2:
        d = P - P.mean(0)
        _, _, Vt = np.linalg.svd(d)
        e = Vt[0]
        pr = d @ e
        a, b = P[np.argmin(pr)], P[np.argmax(pr)]
        return np.array([a, b]), 0.0
    h = ConvexHull(P)
    return P[h.vertices], h.volume


def edges(V):
    """edge lengths and outer normals of a convex polygon (ccw) or a segment (two edges)."""
    m = len(V)
    if m == 2:
        e = V[1] - V[0]
        L = np.linalg.norm(e)
        n = np.array([e[1], -e[0]]) / L
        return np.array([L, L]), np.array([n, -n])
    E = np.roll(V, -1, 0) - V
    L = np.linalg.norm(E, axis=1)
    N = np.stack([E[:, 1], -E[:, 0]], 1) / L[:, None]
    return L, N


def F(P0, P1):
    V0, A0 = hull(P0)
    V1, A1 = hull(P1)
    L0, N0 = edges(V0)
    L1, N1 = edges(V1)
    h0 = lambda N: (N @ V0.T).max(1)
    h1 = lambda N: (N @ V1.T).max(1)
    alpha = np.sum(L0 * np.abs(h1(N0) - h0(N0)))
    beta = np.sum(L1 * np.abs(h1(N1) - h0(N1)))
    return (alpha / 6 + beta / 3 + A1) / (A0 + (alpha + beta) / 2 + A1)


def widths(V):
    pr = V @ U.T
    return pr.max(0) - pr.min(0)


def objective(z, n0, n1):
    P0 = z[:2 * n0].reshape(n0, 2)
    P1 = z[2 * n0:2 * n0 + 2 * n1].reshape(n1, 2)
    sx, sy, extra = z[-3:]
    P0 = P0 * np.exp([sx, sy])
    w0 = widths(P0)
    w1 = widths(P1)
    r = (w1 / w0).max()
    if not np.isfinite(r) or r <= 0:
        return 1.0
    P1 = P1 * (1 + np.exp(extra)) / r  # some width of P_1 exceeds the corresponding width of P_0
    try:
        return F(P0, P1)
    except Exception:
        return 1.0


def check_wedge():
    for tau in [1.0, 0.01]:
        P0 = np.array([[-1, -tau], [1, -tau], [1, tau], [-1, tau]])
        P1 = np.array([[-1.0001, 0], [1.0001, 0]])
        print("   rectangle -> segment along long side, tau=%g: F = %.6f (expect -> 1/4)" % (tau, F(P0, P1)))
    th = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    P0 = np.stack([np.cos(th), np.sin(th)], 1)
    P1 = np.array([[-1.001, 0], [1.001, 0]])
    print("   disk -> segment (kappa = 1.001): F = %.6f (expect (pi+2)/(6 pi) = %.6f)" % (F(P0, P1), (np.pi + 2) / (6 * np.pi)))


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rng = np.random.default_rng(seed)
    print("Flat-limit functional F (MLB, d = 3, predicts F >= 1/4):")
    check_wedge()
    best = (1.0, None)
    for (n0, n1) in [(3, 2), (4, 2), (5, 2), (3, 3), (4, 3), (4, 4), (6, 3), (6, 2)]:
        bl = 1.0
        for start in range(12):
            z0 = np.concatenate([rng.normal(size=2 * n0 + 2 * n1), rng.normal(size=3)])
            res = minimize(objective, z0, args=(n0, n1), method="Nelder-Mead",
                           options=dict(maxiter=6000, maxfev=6000, xatol=1e-10, fatol=1e-12))
            bl = min(bl, res.fun)
            if res.fun < best[0]:
                best = (res.fun, (n0, n1, res.x))
        print("   n0=%d n1=%d: min F = %.6f" % (n0, n1, bl))
    print("overall min F = %.6f" % best[0])
