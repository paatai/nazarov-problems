"""Numerical check of Lemma D1 (same-angle crossing lemma) on random convex polygons.

h and rho are exact for polygons: h(theta) = max_j <v_j, e(theta)>, rho(psi) = min over facets with
<e(psi), n_i> > 0 of c_i / <e(psi), n_i>.  For random arcs U we compare S^-_U(h-1) and S^-_U(rho-1)
on a fine grid and check |difference| <= 2.  Evidence only.
"""
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(12345)
NGRID = 200000
th = np.linspace(0.0, 2 * np.pi, NGRID, endpoint=False)
E = np.stack([np.cos(th), np.sin(th)], axis=1)


def signchanges(vals, tol=1e-12):
    s = np.sign(vals[np.abs(vals) > tol])
    return int(np.count_nonzero(s[1:] != s[:-1]))


def body(nv, amp):
    ang = np.sort(rng.uniform(0, 2 * np.pi, nv))
    rad = 1.0 + amp * rng.uniform(-1, 1, nv)
    P = np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
    hull = ConvexHull(P)
    V = P[hull.vertices]
    nrm = hull.equations[:, :2]
    c = -hull.equations[:, 2]
    if np.min(c) <= 0:
        return None
    h = np.max(E @ V.T, axis=1)
    dots = E @ nrm.T
    with np.errstate(divide="ignore", invalid="ignore"):
        q = np.where(dots > 1e-14, c[None, :] / dots, np.inf)
    rho = np.min(q, axis=1)
    return h, rho


worst = 0
viol = 0
tests = 0
hist = {}
for trial in range(300):
    out = body(int(rng.integers(6, 60)), float(rng.uniform(0.01, 0.2)))
    if out is None:
        continue
    h, rho = out
    for _ in range(20):
        i0 = int(rng.integers(0, NGRID))
        L = int(rng.integers(NGRID // 200, NGRID // 2))
        idx = (i0 + np.arange(L)) % NGRID
        sh = signchanges(h[idx] - 1.0)
        sr = signchanges(rho[idx] - 1.0)
        d = sh - sr
        hist[d] = hist.get(d, 0) + 1
        tests += 1
        if abs(d) > 2:
            viol += 1
        worst = max(worst, abs(d))
print("tests", tests, "violations(|diff|>2)", viol, "max|diff|", worst)
print("histogram of S(h-1)-S(rho-1):", dict(sorted(hist.items())))
