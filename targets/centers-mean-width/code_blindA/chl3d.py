"""Evidence for remark 8.3 (open, not one of the claims). Chord lemma CHL_3 in R^3:
for chords of K parallel to u, K ∩ (y + R u) = y + [alpha(y), beta(y)] u, y in P = P_{u^perp} K,
  mean_{y in P} (alpha + beta)  >=  T/(d-1) = T/2 .
Monte Carlo over y (facet inequalities of the hull), T from check3d.peak_T. Random bodies + hill-climbing."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull
from check3d import peak_T

rng = np.random.default_rng(31)
Y = rng.uniform(size=(6000, 2))


def chl_gap(P):
    h = ConvexHull(P)
    nrm, off = h.equations[:, :3], h.equations[:, 3]
    lo, hi = P[:, 1:].min(0), P[:, 1:].max(0)
    y = lo + Y * (hi - lo)
    a1 = nrm[:, 0]
    rhs = -(off[None, :] + y @ nrm[:, 1:].T)  # a1 t <= rhs
    with np.errstate(divide="ignore", invalid="ignore"):
        q = rhs / a1[None, :]
    up = np.where(a1[None, :] > 1e-14, q, np.inf).min(1)
    dn = np.where(a1[None, :] < -1e-14, q, -np.inf).max(1)
    ok = (dn <= up) & np.all((np.abs(a1)[None, :] > 1e-14) | (rhs >= -1e-12), axis=1)
    if ok.sum() < 50:
        return None
    T = peak_T(P, h, nv=180)
    return (dn[ok] + up[ok]).mean() - T / 2


def ms(b):
    return np.sign(b) * np.expm1(np.minimum(np.abs(b), 25))


def prep(par):
    P = ms(par.reshape(-1, 3))
    a, b = P[:, 0].min(), P[:, 0].max()
    P = (P - [a, 0, 0]) / (b - a)
    h = ConvexHull(P)
    return P[h.vertices]


def f(par):
    try:
        g = chl_gap(prep(par))
        return 1e9 if g is None else g
    except Exception:
        return 1e9


if __name__ == "__main__":
    worst = 1e9
    for it in range(300):
        P = rng.normal(size=(rng.integers(4, 12), 3)) @ rng.normal(size=(3, 3))
        a, b = P[:, 0].min(), P[:, 0].max()
        g = chl_gap((P - [a, 0, 0]) / (b - a))
        if g is not None:
            worst = min(worst, g)
    print("random: min CHL_3 gap", worst)
    # wedge (equality case in the limit) as a check of the code
    R, H, M = 50.0, 2500.0, 125000.0
    W = np.array([[0, -R, 0], [0, R, 0], [0, -R, M], [0, R, M], [1, 0, -H], [1, 0, M + H]])
    print("wedge R=50,H=R^2,M=R^3: CHL_3 gap", chl_gap(W), "(expected ~0+)")
    for r in range(3):
        x = rng.normal(size=24) * 3
        fx = f(x)
        step = 1.0
        for k in range(600):
            y = x + step * rng.normal(size=24)
            fy = f(y)
            if fy < fx:
                x, fx, step = y, fy, step * 1.2
            else:
                step = max(step * 0.98, 1e-3)
        print(f"climb restart {r}: min gap {fx:.5f}", flush=True)
