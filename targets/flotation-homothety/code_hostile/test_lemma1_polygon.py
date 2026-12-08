"""Lemma 1(b) in the non-smooth case: for symmetric polygons h_{K_delta} = t (every cutting line supports K_delta),
tested by (i) chord midpoints m(theta0) lying in K_delta and (ii) an LP for h_{K_delta} with many half-planes.
Control: a triangle (non-symmetric), where the identity must fail for delta close to |K|/2."""
import numpy as np
from scipy.optimize import brentq, linprog


def clip(P, n, t):
    """polygon P (ccw, (m,2)) intersected with {<x,n> >= t}."""
    out = []
    m = len(P)
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        fa, fb = a @ n - t, b @ n - t
        if fa >= 0:
            out.append(a)
        if fa * fb < 0:
            out.append(a + (b - a) * (fa / (fa - fb)))
    return np.array(out) if out else np.zeros((0, 2))


def area(P):
    if len(P) < 3:
        return 0.0
    x, y = P[:, 0], P[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - y * np.roll(x, -1))


def tfun(P, th, delta):
    n = np.array([np.cos(th), np.sin(th)])
    hp, hm = (P @ n).max(), (-(P @ n)).max()
    return brentq(lambda t: area(clip(P, n, t)) - delta, -hm + 1e-14, hp - 1e-14, xtol=1e-14)


def chord_mid(P, th, t):
    """midpoint of the chord {<x,e(th)>=t} of polygon P."""
    n = np.array([np.cos(th), np.sin(th)])
    pts = []
    m = len(P)
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        fa, fb = a @ n - t, b @ n - t
        if fa * fb < 0:
            pts.append(a + (b - a) * (fa / (fa - fb)))
        elif fa == 0:
            pts.append(a)
    pts = np.array(pts)
    tvec = np.array([-np.sin(th), np.cos(th)])
    u = pts @ tvec
    return t * n + 0.5 * (u.max() + u.min()) * tvec


def test(P, frac, N=1440, name=""):
    A = area(P)
    delta = frac * A
    phis = np.linspace(0, 2 * np.pi, N, endpoint=False)
    T = np.array([tfun(P, ph, delta) for ph in phis])
    E = np.stack([np.cos(phis), np.sin(phis)], 1)
    worst_mid, worst_lp = -np.inf, 0.0
    for j in range(0, N, 12):
        m = chord_mid(P, phis[j], T[j])
        worst_mid = max(worst_mid, np.max(E @ m - T))        # <= 0 means m in K_delta (on the grid)
        res = linprog(-E[j], A_ub=E, b_ub=T, bounds=[(None, None)] * 2, method="highs")
        if res.status == 2:
            print(f"{name:10s} D={frac:.3f}: K_delta empty (LP infeasible)")
            return
        worst_lp = max(worst_lp, T[j] - (-res.fun))           # t - h_{K_delta} (grid relaxation)
    print(f"{name:10s} D={frac:.3f}: max_j max_phi(<m_j,e(phi)> - t(phi)) = {worst_mid:+.2e};"
          f"  max_j (t - h_Kdelta)(theta_j) = {worst_lp:.2e}")


square = np.array([[1, -1], [1, 1], [-1, 1], [-1, -1]], float)
hexa = np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3)] for k in range(6)])
skew = np.array([[2.0, 0.3], [0.4, 1.1], [-1.3, 0.9], [-2.0, -0.3], [-0.4, -1.1], [1.3, -0.9]])
tri = np.array([[0, 0], [1, 0], [0, 1]], float)
import sys
fracs = (0.05, 0.2, 0.4, 0.49)
shapes = [(square, "square"), (hexa, "hexagon"), (skew, "sym.hexagon"), (tri, "triangle")]
if len(sys.argv) > 1 and sys.argv[1] == "tri49":
    fracs, shapes = (0.49,), [(tri, "triangle")]
for frac in fracs:
    for P, nm in shapes:
        test(P, frac, name=nm)
