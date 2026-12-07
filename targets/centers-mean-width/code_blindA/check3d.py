"""3D sanity checks for claims A2/A3 (evidence only).

Steiner point of a polytope: sum over vertices of (angular defect / 4 pi) * vertex.
Random polytopes: test s_1 <= (1+T)/2, c_1 >= T/3, s_1 - c_1 < 2/3, where T = largest peak
time of the section widths t -> w_{K_t}(v), v on a grid of directions in u^perp (grid in t:
the exact breakpoints, i.e. vertex abscissae, where the concave piecewise-linear widths peak).
Wedge family K = conv({0} x [-R,R] x [0,M], {1} x {0} x [-H, M+H]):
expect s_1 - c_1 -> 2/3 (R fixed, H -> oo, M/H -> oo) and s_1 - b_1 -> 3/4 (also R -> oo, H/R -> oo).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(7)


def hull_data(P):
    h = ConvexHull(P)
    return h


def steiner3(P, h):
    defect = {i: 2 * np.pi for i in h.vertices}
    for simp in h.simplices:
        for k in range(3):
            i, j, l = simp[k], simp[(k + 1) % 3], simp[(k + 2) % 3]
            a, b = P[j] - P[i], P[l] - P[i]
            ang = np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b)
            defect[i] -= ang
    s = np.zeros(3)
    tot = 0.0
    for i, d in defect.items():
        s += d / (4 * np.pi) * P[i]
        tot += d
    assert abs(tot - 4 * np.pi) < 1e-8, tot
    return s


def centroid3(P, h):
    o = P[h.vertices].mean(0)
    V = 0.0
    m = np.zeros(3)
    for simp in h.simplices:
        a, b, c = P[simp]
        vol = abs(np.linalg.det(np.c_[a - o, b - o, c - o])) / 6
        V += vol
        m += vol * (o + a + b + c) / 4
    return m / V


def bcentroid3(P, h):
    A = 0.0
    m = np.zeros(3)
    for simp in h.simplices:
        a, b, c = P[simp]
        ar = np.linalg.norm(np.cross(b - a, c - a)) / 2
        A += ar
        m += ar * (a + b + c) / 3
    return m / A


def sections(P, h, ts):
    edges = set()
    for simp in h.simplices:
        for k in range(3):
            i, j = sorted((simp[k], simp[(k + 1) % 3]))
            edges.add((i, j))
    E = np.array(sorted(edges))
    A, B = P[E[:, 0]], P[E[:, 1]]
    out = []
    for t in ts:
        pts = [P[np.abs(P[:, 0] - t) < 1e-12][:, 1:]]
        m = (np.minimum(A[:, 0], B[:, 0]) < t) & (np.maximum(A[:, 0], B[:, 0]) > t)
        lam = (t - A[m, 0]) / (B[m, 0] - A[m, 0])
        pts.append((A[m] + lam[:, None] * (B[m] - A[m]))[:, 1:])
        out.append(np.vstack(pts))
    return out


def peak_T(P, h, nv=720):
    ts = np.unique(P[:, 0])
    secs = sections(P, h, ts)
    phis = np.linspace(0, np.pi, nv, endpoint=False)
    vs = np.c_[np.cos(phis), np.sin(phis)]
    W = np.array([[(S @ v).max() - (S @ v).min() for S in secs] for v in vs])  # nv x nt
    T = 0.0
    for row in W:
        M = row.max()
        T = max(T, ts[np.where(row >= M * (1 - 1e-12))[0].max()])
    return T


def normalize(P):
    Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    P = P @ Q
    a, b = P[:, 0].min(), P[:, 0].max()
    P = P - np.array([a, 0, 0])
    return P / (b - a)


worst = dict(sc=-1, sT=-1, cT=-1, sb=-1)
for it in range(400):
    n = rng.integers(4, 14)
    kind = rng.integers(3)
    if kind == 0:
        P = rng.normal(size=(n, 3)) @ rng.normal(size=(3, 3))
    elif kind == 1:
        P = rng.uniform(size=(n, 3)) * 10 ** rng.uniform(-1.5, 2.5, 3)
    else:
        P = rng.exponential(size=(n, 3)) ** 3
    P = normalize(P)
    try:
        h = hull_data(P)
    except Exception:
        continue
    P = P[h.vertices]
    h = hull_data(P)
    s, c, b = steiner3(P, h), centroid3(P, h), bcentroid3(P, h)
    T = peak_T(P, h)
    worst["sc"] = max(worst["sc"], s[0] - c[0])
    worst["sb"] = max(worst["sb"], s[0] - b[0])
    worst["sT"] = max(worst["sT"], s[0] - (1 + T) / 2)
    worst["cT"] = max(worst["cT"], T / 3 - c[0])
print("max s1-c1      :", worst["sc"], "(claim < 2/3)")
print("max s1-b1      :", worst["sb"], "(claim B_3 <= 1)")
print("max s1-(1+T)/2 :", worst["sT"], "(claim <= 0; T from a direction grid, so slightly optimistic)")
print("max T/3-c1     :", worst["cT"], "(claim <= 0)")


def wedge(R, H, M):
    return np.array([[0, -R, 0], [0, R, 0], [0, -R, M], [0, R, M], [1, 0, -H], [1, 0, M + H]], float)


print("wedge family, R=1 (A2):")
for H in [10, 100, 1000]:
    P = wedge(1.0, H, H * H)
    h = hull_data(P)
    s, c, b = steiner3(P, h), centroid3(P, h), bcentroid3(P, h)
    print(f"  H={H:5d}: s1={s[0]:.6f} c1={c[0]:.6f} s1-c1={s[0]-c[0]:.6f} (-> 2/3)")
print("wedge family, R=n, H=n^2, M=n^3 (A3):")
for nn in [10, 30, 100, 300]:
    P = wedge(float(nn), float(nn) ** 2, float(nn) ** 3)
    h = hull_data(P)
    s, c, b = steiner3(P, h), centroid3(P, h), bcentroid3(P, h)
    print(f"  n={nn:4d}: s1={s[0]:.6f} b1={b[0]:.6f} s1-b1={s[0]-b[0]:.6f} (-> 3/4)")
