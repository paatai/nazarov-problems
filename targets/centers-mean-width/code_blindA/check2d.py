"""Planar sanity checks for claims A1/A2 (evidence only).

For random convex polygons K and random directions u (rotated to u = e1, K scaled so that
P_u K = [0,1]) compute s_1 (Steiner point), c_1 (centroid), b_1 (boundary centroid) and the
largest peak time T of the section width w(t), and test
  s_1 <= (1+T)/2,  c_1 >= T/2,  b_1 >= T/2,  s_1 - c_1 < 1/2,  s_1 - b_1 < 1/2,
plus the per-direction chord-midpoint inequality (HCL) used in the proof of b_1 >= T/2.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(12345)


def normalize(P, u):
    """Rotate u to e1, translate/scale so that x1 ranges over [0,1]."""
    u = u / np.linalg.norm(u)
    R = np.array([[u[0], u[1]], [-u[1], u[0]]])
    Q = P @ R.T
    a, b = Q[:, 0].min(), Q[:, 0].max()
    Q = (Q - np.array([a, 0.0])) / (b - a)
    return Q


def polygon(Q):
    h = ConvexHull(Q)
    return Q[h.vertices]  # counterclockwise


def steiner(V):
    n = len(V)
    s = np.zeros(2)
    for i in range(n):
        p, q, r = V[i - 1], V[i], V[(i + 1) % n]
        e1, e2 = q - p, r - q
        ang = np.arctan2(e1[0] * e2[1] - e1[1] * e2[0], e1 @ e2)  # turning angle = external angle
        s += ang / (2 * np.pi) * q
    return s


def centroid(V):
    x, y = V[:, 0], V[:, 1]
    xn, yn = np.roll(x, -1), np.roll(y, -1)
    cr = x * yn - xn * y
    A = cr.sum() / 2
    return np.array([((x + xn) * cr).sum(), ((y + yn) * cr).sum()]) / (6 * A)


def bcentroid(V):
    W = np.roll(V, -1, axis=0)
    L = np.linalg.norm(W - V, axis=1)
    return ((V + W) / 2 * L[:, None]).sum(0) / L.sum()


def width_fn(V, t):
    """Length of the vertical section at abscissa t (vectorized over t)."""
    n = len(V)
    lo = np.full_like(t, np.inf)
    hi = np.full_like(t, -np.inf)
    for i in range(n):
        p, q = V[i], V[(i + 1) % n]
        if abs(q[0] - p[0]) < 1e-15:
            m = np.abs(t - p[0]) < 1e-12
            lo[m] = np.minimum(lo[m], min(p[1], q[1]))
            hi[m] = np.maximum(hi[m], max(p[1], q[1]))
            continue
        a, b = sorted([p[0], q[0]])
        m = (t >= a - 1e-13) & (t <= b + 1e-13)
        y = p[1] + (t[m] - p[0]) * (q[1] - p[1]) / (q[0] - p[0])
        lo[m] = np.minimum(lo[m], y)
        hi[m] = np.maximum(hi[m], y)
    return hi - lo


def peak_time(V):
    # w is concave piecewise linear with breakpoints at vertex abscissae: max at a breakpoint
    ts = np.unique(np.clip(V[:, 0], 0, 1))
    w = width_fn(V, ts)
    M = w.max()
    return ts[np.where(w >= M * (1 - 1e-12))[0].max()]


def hcl_gap(V, alpha, T):
    """Mean over chords in direction (cos a, sin a) of (t-midpoint) minus T/2, via shear."""
    S = V.copy()
    S[:, 1] = V[:, 1] - V[:, 0] * np.tan(alpha)
    cs = np.linspace(S[:, 1].min(), S[:, 1].max(), 4001)[1:-1]
    mids = []
    n = len(S)
    for c in cs:
        xs = []
        for i in range(n):
            p, q = S[i], S[(i + 1) % n]
            if (p[1] - c) * (q[1] - c) <= 0 and p[1] != q[1]:
                xs.append(p[0] + (c - p[1]) * (q[0] - p[0]) / (q[1] - p[1]))
        mids.append((min(xs) + max(xs)) / 2)
    return np.mean(mids) - T / 2


def random_body():
    kind = rng.integers(4)
    n = rng.integers(3, 12)
    if kind == 0:
        P = rng.normal(size=(n, 2)) @ rng.normal(size=(2, 2))
    elif kind == 1:
        P = rng.uniform(size=(n, 2)) * np.array([1, 10 ** rng.uniform(-2, 3)])
    elif kind == 2:
        ang = np.sort(rng.uniform(0, 2 * np.pi, n))
        P = np.c_[np.cos(ang), np.sin(ang)] * np.array([1, 10 ** rng.uniform(-2, 3)])
        P = P @ np.array([[1, rng.normal() * 5], [0, 1]])
    else:
        P = rng.exponential(size=(n, 2)) ** 3
    return P


worst = dict(sc=-1, sb=-1, sT=-1, cT=-1, bT=-1, hcl=1e9)
for it in range(4000):
    P = random_body()
    th = rng.uniform(0, 2 * np.pi)
    try:
        V = polygon(normalize(P, np.array([np.cos(th), np.sin(th)])))
    except Exception:
        continue
    s, c, b = steiner(V), centroid(V), bcentroid(V)
    T = peak_time(V)
    worst["sc"] = max(worst["sc"], s[0] - c[0])
    worst["sb"] = max(worst["sb"], s[0] - b[0])
    worst["sT"] = max(worst["sT"], s[0] - (1 + T) / 2)
    worst["cT"] = max(worst["cT"], T / 2 - c[0])
    worst["bT"] = max(worst["bT"], T / 2 - b[0])
    if it < 300:
        for a in rng.uniform(-1.5, 1.5, 3):
            worst["hcl"] = min(worst["hcl"], hcl_gap(V, a, T))
print("max s1-c1          :", worst["sc"], "(claim < 1/2)")
print("max s1-b1          :", worst["sb"], "(claim < 1/2)")
print("max s1-(1+T)/2     :", worst["sT"], "(claim <= 0)")
print("max T/2-c1         :", worst["cT"], "(claim <= 0)")
print("max T/2-b1         :", worst["bT"], "(claim <= 0)")
print("min HCL mean gap   :", worst["hcl"], "(claim >= 0, up to quadrature error)")

# sharpness family: trapezoid (0,0),(0,M),(1,M+H),(1,-H)
for H in [10, 100, 1000, 10000]:
    M = H * H
    V = np.array([[0, 0], [1, -H], [1, M + H], [0, M]], float)
    s, c, b = steiner(V), centroid(V), bcentroid(V)
    print(f"trapezoid H={H:6d} M=H^2: s1={s[0]:.6f} c1={c[0]:.6f} b1={b[0]:.6f} "
          f"s1-c1={s[0]-c[0]:.6f} s1-b1={s[0]-b[0]:.6f}")
