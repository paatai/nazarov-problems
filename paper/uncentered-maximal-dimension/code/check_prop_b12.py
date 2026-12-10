"""Sanity check of Proposition B12 (constructor B) on random planar voxel sets.

For U = int V (V a union of unit cells in the middle of a 2^K x 2^K grid) and alpha = 1/2, build the cover of the proof:
maximal dense dyadic squares P (|P cap V| >= alpha |P|); Q_P = closed P if it meets a non-V cell, otherwise P enlarged by
d = dist_inf(P, non-V cells) towards a nearest non-V cell.  Check: every Q_P meets a non-V closed cell (so Q_P is not inside
U), every V cell is covered, and sum |Q_P| <= 2 |V|.  Prints the worst ratio sum|Q_P| / |V| per family of random sets.

    python3 check_prop_b12.py [n_sets_per_family] [seed]
"""
import sys, json
import numpy as np

K = 7
N = 1 << K                       # grid N x N, V inside [N/4, 3N/4)^2 so the outer frame is non-V


def cover(V):
    alpha = 0.5
    nonV = np.argwhere(~V)
    cov = np.zeros(V.shape, int)
    mass = 0
    ok_touch = True
    dense = {}
    for k in range(K + 1):
        s = 1 << k
        dense[k] = V.reshape(N // s, s, N // s, s).sum(axis=(1, 3)) >= alpha * s * s
    above = {K: np.zeros((1, 1), bool)}                    # above[k][a, b]: some strict ancestor is dense
    for k in range(K - 1, -1, -1):
        par = dense[k + 1] | above[k + 1]
        above[k] = np.repeat(np.repeat(par, 2, axis=0), 2, axis=1)
    for k in range(K + 1):
        s = 1 << k
        for (a, b) in np.argwhere(dense[k] & ~above[k]):   # maximal dense dyadic squares
            assert k == K or not dense[k + 1][a // 2, b // 2]
            i, j = a * s, b * s                            # P = [i, i+s) x [j, j+s)
            gx = np.maximum.reduce([nonV[:, 0] - (i + s), i - (nonV[:, 0] + 1), np.zeros(len(nonV), int)])
            gy = np.maximum.reduce([nonV[:, 1] - (j + s), j - (nonV[:, 1] + 1), np.zeros(len(nonV), int)])
            dist = np.maximum(gx, gy)
            t = int(np.argmin(dist)); d = int(dist[t]); cx, cy = nonV[t]
            if d == 0:
                x0, y0, side = i, j, s                     # closed P already meets a non-V cell
            else:
                assert d < s, "d >= l contradicts maximality"
                x0 = i - d if cx + 1 <= i else i
                y0 = j - d if cy + 1 <= j else j
                side = s + d
            # Q = [x0, x0+side] x [y0, y0+side] must meet the closed non-V cell (cx, cy)
            meets = (x0 <= cx + 1) and (cx <= x0 + side) and (y0 <= cy + 1) and (cy <= y0 + side)
            ok_touch &= bool(meets)
            mass += side * side
            cov[max(x0, 0):min(x0 + side, N), max(y0, 0):min(y0 + side, N)] += 1
    covered = bool((cov[V] >= 1).all())
    return mass / V.sum(), ok_touch, covered


def families(rng):
    m0, m1 = N // 4, 3 * N // 4
    W = m1 - m0
    def embed(B):
        V = np.zeros((N, N), bool); V[m0:m1, m0:m1] = B; return V
    yield "bernoulli", embed(rng.random((W, W)) < rng.uniform(0.5, 0.97))
    B = np.zeros((W, W), bool)
    for _ in range(rng.integers(1, 12)):
        a, b = rng.integers(0, W, 2); h, w = rng.integers(1, W // 2, 2)
        B[a:a + h, b:b + w] = True
    yield "rectangles", embed(B)
    B = np.ones((W, W), bool)
    for _ in range(rng.integers(1, 40)):
        a, b = rng.integers(0, W, 2); B[a, b] = False
    yield "swiss_cheese", embed(B)
    a0, b0 = rng.integers(0, 8, 2); h, w = rng.integers(W // 2, W - 8, 2)
    B = np.zeros((W, W), bool); B[a0:a0 + h, b0:b0 + w] = True
    yield "offset_square", embed(B)


if __name__ == "__main__":
    nsets = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    worst = {}
    all_ok = True
    for _ in range(nsets):
        for name, V in families(rng):
            if V.sum() == 0:
                continue
            r, t, c = cover(V)
            all_ok &= t and c and r <= 2.0 + 1e-12
            worst[name] = max(worst.get(name, 0.0), r)
    print(json.dumps(dict(grid=N, sets_per_family=nsets, alpha=0.5, worst_ratio=worst, bound=2.0, all_checks_pass=bool(all_ok))))
