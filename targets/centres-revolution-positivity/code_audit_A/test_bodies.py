# Curated by Paata Ivanisvili
# Hostile audit A: direct tests of Theorem 1 (N121) for d >= 3 (the plane: test_plane.cpp).
#  polytopes in R^3: s = sum of (angle defect/4pi)*vertex, mean width = (1/4pi) sum length*(exterior dihedral angle)
#  bodies of revolution in R^d: one-dimensional integrals.
import numpy as np, sys
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def data3(P):
    H = ConvexHull(P); V = H.points; defect = np.full(len(V), 0.0); used = np.zeros(len(V), bool); defect[H.vertices] = 2 * np.pi
    cen = V[H.vertices].mean(0); vol = 0; c = np.zeros(3); edges = {}
    for f, eq in zip(H.simplices, H.equations):
        A = V[f]
        for i in range(3):
            u = A[(i + 1) % 3] - A[i]; v = A[(i + 2) % 3] - A[i]
            defect[f[i]] -= np.arctan2(np.linalg.norm(np.cross(u, v)), u @ v)
            e = tuple(sorted((f[i], f[(i + 1) % 3]))); edges.setdefault(e, []).append(eq[:3])
        t = abs(np.linalg.det(A - cen)) / 6; vol += t; c += t * (A.sum(0) + cen) / 4
    s = (defect[:, None] * V).sum(0) / (4 * np.pi)
    w = sum(np.linalg.norm(V[a] - V[b]) * np.arctan2(np.linalg.norm(np.cross(n1, n2)), n1 @ n2) for (a, b), (n1, n2) in edges.items()) / (4 * np.pi)
    return s, c / vol, w


def q3(x):
    try: s, c, w = data3(x.reshape(-1, 3)); return np.linalg.norm(s - c) / w
    except Exception: return 0


print("R^3: |s-c|/(mean width), bound 1/2")
s, c, w = data3(np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float)); print("  cube (s = c = centre, mean width 3/2):", s, c, w)
pool = []
for t in range(600):
    n = rng.integers(4, 12); P = rng.normal(size=(n, 3)) * 10 ** rng.uniform(-2.5, 0, 3); pool.append((q3(P), P))
pool.sort(key=lambda x: -x[0]); best = pool[0][0]; top = best
for q, P in pool[:3]:
    r = minimize(lambda x: -q3(x), P.ravel(), method='Nelder-Mead', options=dict(maxiter=900, xatol=1e-9, fatol=1e-12, adaptive=True)); top = max(top, -r.fun)
print(f"  random {best:.6f}, optimised {top:.6f}", 'ok' if top <= 0.5 else 'VIOLATION')

sys.stdout.flush()
print("bodies of revolution in R^d: (s_u - c_u)/mean width against C_d; profile = random concave polygon")
from scipy.special import gamma


def rev(d, y, r):
    """profile points (y_i, r_i), y increasing from 0 to 1, r concave >= 0: s_u, c_u, mean width"""
    p = np.arctan2(-(np.diff(r)), np.diff(y))          # outer normal of an edge: angle from the equatorial direction, (r,y)-plane: normal ~ (dy, -dr)
    ang = np.concatenate([[-np.pi / 2], p, [np.pi / 2]])
    N = 4000; tot_s = tot_h = 0
    dens = lambda t: np.cos(t) ** (d - 2); nor = np.sqrt(np.pi) * gamma((d - 1) / 2) / gamma(d / 2)
    for i in range(len(y)):
        a, b = ang[i], ang[i + 1]
        if b <= a: continue
        x, wt = np.polynomial.legendre.leggauss(60); t = (a + b) / 2 + (b - a) / 2 * x; wt = wt * (b - a) / 2
        tot_s += (wt * dens(t)).sum() * y[i] / nor; tot_h += (wt * dens(t) * (y[i] * np.sin(t) + r[i] * np.cos(t))).sum() / nor
    v0 = v1 = 0
    x, wt = np.polynomial.legendre.leggauss(12)
    for i in range(len(y) - 1):
        yy = (y[i] + y[i + 1]) / 2 + (y[i + 1] - y[i]) / 2 * x; ww = wt * (y[i + 1] - y[i]) / 2; rr = r[i] + (r[i + 1] - r[i]) * (yy - y[i]) / (y[i + 1] - y[i])
        v0 += (ww * rr ** (d - 1)).sum(); v1 += (ww * yy * rr ** (d - 1)).sum()
    return tot_s, v1 / v0, 2 * tot_h


for d in (2, 3, 4, 5, 6):
    gd = gamma(d / 2) / (np.sqrt(np.pi) * gamma((d + 1) / 2)); C = (d - 1) / (2 * (d + 1) * gd); best = -9
    for t in range(500):
        n = rng.integers(2, 7); y = np.concatenate([[0], np.sort(rng.random(n - 2)), [1]]) if n > 2 else np.array([0., 1.])
        sl = np.sort(rng.normal(size=n - 1) * 10 ** rng.uniform(-3, 1))[::-1]; r = np.concatenate([[0], np.cumsum(sl * np.diff(y))]); r -= min(r[0], r[-1]); r += (rng.random() < .5) * 10 ** rng.uniform(-3, 0)
        if min(np.diff(y)) < 1e-9 or r.max() <= 0: continue
        s, c, w = rev(d, y, r); best = max(best, abs(s - c) / w / C)
    print(f"  d = {d}: C_d = {C:.6f}, largest quotient/C_d = {best:.6f}", 'ok' if best <= 1 else 'VIOLATION')
