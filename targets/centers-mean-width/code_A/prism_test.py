"""Prismatoids K = conv(P0 x {0}, P1 x {1}) in R^3 (sections K_t = (1-t)P0 + tP1), exact formulas:
  s_x = E_omega Phi_3(h1 - h0),  c_x = (A0 + 2 V01 + 3 A1) / (4 (A0 + V01 + A1)),  p = sigma(w1 > w0).
Tests the missing lemma ML (c_x >= p/2 - 1/6) and searches for s_x - c_x > 2/3 (conjecture S_3 = 2/3).
"""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import differential_evolution

NOM = 4096
OM = (np.arange(NOM) + 0.5) / NOM * 2 * np.pi
W = np.stack([np.cos(OM), np.sin(OM)], 1)


def Phi3(a):
    return 0.5 * (1 + a / np.sqrt(1 + a * a))


def hull(P):
    if len(P) <= 2:
        return P
    try:
        return P[ConvexHull(P).vertices]
    except Exception:
        return P


def area(V):
    if len(V) < 3:
        return 0.0
    x, y = V[:, 0], V[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def mixed_area(V0, V1):
    # V(P0,P1) = 1/2 sum_edges(P0) |e| h_{P1}(n_e); if P0 is degenerate use symmetry
    if len(V0) < 3:
        V0, V1 = V1, V0
        if len(V0) < 3:
            # two segments: area(P0+P1) = |det|
            e0, e1 = V0[-1] - V0[0], V1[-1] - V1[0]
            return 0.5 * abs(e0[0] * e1[1] - e0[1] * e1[0])
    tot = 0.0
    n = len(V0)
    orient = np.sign(np.dot(V0[:, 0], np.roll(V0[:, 1], -1)) - np.dot(V0[:, 1], np.roll(V0[:, 0], -1)))
    for i in range(n):
        e = V0[(i + 1) % n] - V0[i]
        nrm = np.array([e[1], -e[0]]) * orient
        L = np.linalg.norm(e)
        if L == 0:
            continue
        nrm /= L
        tot += L * np.max(V1 @ nrm)
    return 0.5 * tot


def evaluate(P0, P1):
    V0, V1 = hull(P0), hull(P1)
    h0, h1 = (W @ V0.T).max(1), (W @ V1.T).max(1)
    w0 = h0 + (-W @ V0.T).max(1)
    w1 = h1 + (-W @ V1.T).max(1)
    sx = Phi3(h1 - h0).mean()
    A0, A1, V01 = area(V0), area(V1), mixed_area(V0, V1)
    cx = (A0 + 2 * V01 + 3 * A1) / (4 * (A0 + V01 + A1))
    p = (w1 > w0).mean()
    return sx, cx, p


def box(lx, ly, th, tx=0.0, ty=0.0):
    c, s = np.cos(th), np.sin(th)
    R = np.array([[c, -s], [s, c]])
    B = np.array([[lx, ly], [-lx, ly], [-lx, -ly], [lx, -ly]])
    return B @ R.T + np.array([tx, ty])


if __name__ == "__main__":
    # wedge as a prismatoid: P0 = [-L,L]x[-1,1], P1 = [-(L+a),L+a]x{0}
    for k in [10, 100, 1000]:
        sx, cx, p = evaluate(box(k * k, 1, 0), np.array([[-(k * k + k), 0.0], [k * k + k, 0.0]]))
        print(f"wedge k={k}: s-c = {sx - cx:.6f}, ML slack c - (p/2 - 1/6) = {cx - (p / 2 - 1 / 6):.6f}")

    rng = np.random.default_rng(11)
    worst_ml, best = 1.0, -1.0

    def rpoly():
        k = rng.integers(1, 7)
        th = rng.uniform(0, 2 * np.pi, k)
        P = np.stack([np.cos(th), np.sin(th)], 1) * np.exp(rng.normal(size=(1, 2)) * 3)
        c, s = np.cos(rng.uniform(0, np.pi)), np.sin(rng.uniform(0, np.pi))
        return P @ np.array([[c, -s], [s, c]]).T * np.exp(rng.normal() * 3) + rng.normal(size=(1, 2)) * np.exp(rng.normal() * 3)

    for _ in range(20000):
        P0, P1 = rpoly(), rpoly()
        if len(P0) + len(P1) < 4:
            continue
        sx, cx, p = evaluate(P0, P1)
        if not np.isfinite(cx):
            continue
        worst_ml = min(worst_ml, cx - (p / 2 - 1 / 6))
        best = max(best, sx - cx, cx - sx)
    print(f"20000 random multi-scale prismatoids: min ML slack = {worst_ml:.5f} (ML says >= 0); max |s-c| = {best:.5f}")

    # differential evolution over box/box prismatoids with log-scale sides, rotations, translations
    def neg(z):
        l0x, l0y, l1x, l1y, th0, th1, tx, ty = z
        sx, cx, p = evaluate(box(np.exp(l0x), np.exp(l0y), th0), box(np.exp(l1x), np.exp(l1y), th1, tx, ty))
        return -(sx - cx)

    bounds = [(-3, 14)] * 4 + [(0, np.pi)] * 2 + [(-50, 50)] * 2
    r = differential_evolution(neg, bounds, seed=3, maxiter=400, popsize=40, tol=1e-12, polish=True)
    print(f"DE over box/box prismatoids: max s-c = {-r.fun:.6f} (conjectured sup 2/3 = {2/3:.6f}); params {np.round(r.x, 3)}")

    # triangle/segment and triangle/triangle prismatoids with log-scale coordinates
    def tri(z):
        a, b, c, d, e, f = z
        return np.array([[np.sinh(a), np.sinh(b)], [np.sinh(c), np.sinh(d)], [np.sinh(e), np.sinh(f)]])

    def neg2(z):
        sx, cx, p = evaluate(tri(z[:6]), tri(z[6:]))
        return -(sx - cx) if np.isfinite(cx) else 0.0

    r2 = differential_evolution(neg2, [(-14, 14)] * 12, seed=5, maxiter=400, popsize=30, tol=1e-12, polish=True)
    print(f"DE over triangle/triangle prismatoids: max s-c = {-r2.fun:.6f}")
