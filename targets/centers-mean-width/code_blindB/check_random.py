"""Evidence-only random tests in R^3 (blind reconstruction B).

(a) Tetrahedra: |<c - c(dT), u>| <= w_T(u)/6 for all u (proved in blind_reconstruction_B.md §4.4), hence ratio < 1/3.
(b) Random polytopes and a crude hill climb on |c - c(dK)| / wbar (conditional value 2 D_3 = 0.36701) and on
    |c - c(dK)| / diam (D_3 = 0.18350).
"""
import numpy as np
from polytope3d import centers_and_width, diam

D3 = 1 - np.sqrt(2 / 3)


def tetra_centers(V):
    S = V.sum(axis=0)
    c = S / 4
    areas = np.array([0.5 * np.linalg.norm(np.cross(*(np.delete(V, i, 0)[1:] - np.delete(V, i, 0)[0]))) for i in range(4)])
    w = areas / areas.sum()
    cb = (S - w @ V) / 3
    return c, cb, w


def part_a(rng, N=20000):
    worst = 0.0
    worst_w = 0.0
    for k in range(N):
        scales = np.exp(rng.uniform(-6, 0, size=3))
        V = rng.standard_normal((4, 3)) * scales
        c, cb, w = tetra_centers(V)
        worst_w = max(worst_w, w.max())
        U = rng.standard_normal((64, 3))
        U = np.vstack([U, (c - cb)])
        U /= np.linalg.norm(U, axis=1, keepdims=True)
        P = V @ U.T
        r = np.abs((c - cb) @ U.T) / (P.max(0) - P.min(0))
        worst = max(worst, r.max())
    print(f"(a) {N} random tetrahedra: max |<c-cb,u>|/w(u) = {worst:.6f} (bound 1/6 = {1/6:.6f}); max face weight = {worst_w:.6f} (bound 1/2)")


def ratio(V):
    try:
        c, cb, w, vol, ar = centers_and_width(V)
    except Exception:
        return 0.0, 0.0
    if vol <= 1e-14:
        return 0.0, 0.0
    g = np.linalg.norm(c - cb)
    return g / w, g / diam(V)


def part_b(rng):
    best_w, best_d = 0.0, 0.0
    for k in range(3000):
        m = rng.integers(4, 30)
        scales = np.exp(rng.uniform(-5, 0, size=3))
        V = rng.standard_normal((m, 3)) * scales
        if rng.random() < 0.5:
            V = rng.random((m, 3)) ** rng.uniform(0.2, 5, size=3) * scales
        rw, rd = ratio(V)
        best_w, best_d = max(best_w, rw), max(best_d, rd)
    print(f"(b1) 3000 random polytopes: max |c-cb|/wbar = {best_w:.5f}, max |c-cb|/diam = {best_d:.5f}")

    # hill climb in log-coordinates around thin configurations
    overall = 0.0
    for trial in range(12):
        m = int(rng.integers(5, 9))
        V = rng.standard_normal((m, 3)) * np.array([1.0, 0.05, 0.01])
        cur, _ = ratio(V)
        step = 0.3
        for it in range(1500):
            W = V + step * rng.standard_normal(V.shape) * np.abs(V).max(axis=0) * 0.1
            if rng.random() < 0.2:
                W = W * np.exp(rng.normal(0, 0.3, size=3))
            r, _ = ratio(W)
            if r > cur:
                V, cur = W, r
            else:
                step *= 0.999
        overall = max(overall, cur)
        ext = V.max(axis=0) - V.min(axis=0)
        print(f"   hill climb {trial:2d} (m={m}): ratio {cur:.5f}; extents {np.round(ext/ext.max(),5)}")
    print(f"(b2) best hill-climb ratio |c-cb|/wbar = {overall:.5f} (conditional sup 2D_3 = {2*D3:.5f}, not attained)")


if __name__ == "__main__":
    rng = np.random.default_rng(12345)
    part_a(rng)
    part_b(rng)
