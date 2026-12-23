# Curated by Paata Ivanisvili
"""Monte Carlo illustration of P1 in dimension 3 (blind reconstruction A; evidence only).

Field: covariance exp(-|x|^2/2), periodized, on a periodic grid (FFT), with PL interpolation on the periodic Freudenthal
triangulation. Two counts are made:
  (T) all components of {F >= l} and {F = l} on the torus (no boundary, so P1 should hold without error term);
  (B) the components not touching the boundary of a cube inside the torus (P1 with its boundary term -C R^{d-1} delta).
Both are compared with the bulk bound of P1, int_l^{l+delta} (p_3 - p_2 - 1{LS} p_0) du, with p_k computed by Monte Carlo over
the conditional Hessian -u I + Z.
"""
import math
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from jump_table_test import Grid, offsets


class Torus:
    def __init__(self, N, d=3):
        self.N, self.d = N, d
        idx = np.arange(N ** d).reshape((N,) * d)
        offs = offsets(d)
        M = N ** d
        self.M = M
        sh = {tuple(o): np.roll(idx, tuple(-o), axis=tuple(range(d))).ravel() for o in offs}
        eid = {tuple(o): i * M for i, o in enumerate(offs)}      # edge v -> v + e_S has number eid[S] + v
        self.ea = np.concatenate([np.arange(M) for _ in offs])
        self.eb = np.concatenate([sh[tuple(o)] for o in offs])
        T = []
        for s in offs:
            for t in offs:
                if np.all(s <= t) and np.any(s < t):
                    v = np.arange(M)
                    T.append(np.stack([eid[tuple(s)] + v, eid[tuple(t)] + v, eid[tuple(t - s)] + sh[tuple(s)]]))
        self.tri = np.concatenate(T, axis=1)

    def count_es(self, above):
        k = above[self.ea] & above[self.eb]
        g = coo_matrix((np.ones(k.sum()), (self.ea[k], self.eb[k])), shape=(self.M, self.M))
        _, lab = connected_components(g, directed=False)
        return len(np.unique(lab[above]))

    def count_ls(self, above):
        cut = above[self.ea] != above[self.eb]
        E = len(cut)
        c = cut[self.tri]
        rows, cols = [], []
        for i, j in ((0, 1), (0, 2), (1, 2)):
            k = c[i] & c[j]
            rows.append(self.tri[i][k])
            cols.append(self.tri[j][k])
        r, co = np.concatenate(rows), np.concatenate(cols)
        g = coo_matrix((np.ones(len(r)), (r, co)), shape=(E, E))
        _, lab = connected_components(g, directed=False)
        return len(np.unique(lab[cut]))


def field(N, h, rng):
    x = np.minimum(np.arange(N), N - np.arange(N)) * h
    g = np.exp(-x ** 2 / 2)
    cov = g[:, None, None] * g[None, :, None] * g[None, None, :]
    lam = np.maximum(np.fft.fftn(cov).real, 0)
    z = rng.normal(size=(N, N, N)) + 1j * rng.normal(size=(N, N, N))
    f = np.fft.fftn(np.sqrt(lam) * z) / N ** 1.5
    return f.real, f.imag


def p_all(us, rng, n=200000):
    A = rng.normal(size=(n, 3, 3))
    Z = (A + np.transpose(A, (0, 2, 1))) / math.sqrt(2)
    ev = np.linalg.eigvalsh(Z)
    out = []
    for u in us:
        e = ev - u
        ind = (e < 0).sum(axis=1)
        det = np.abs(np.prod(e, axis=1))
        phi = math.exp(-u * u / 2) / math.sqrt(2 * math.pi)
        out.append([(2 * math.pi) ** (-1.5) * phi * np.mean(det * (ind == k)) for k in range(4)])
    return np.array(out)


def main():
    rng = np.random.default_rng(7)
    N, h, n, samples = 48, 0.4, 32, 30
    torus, grid = Torus(N), Grid(n, 3)
    volT, volB = (N * h) ** 3, ((n - 1) * h) ** 3
    levels = [-1.0, 0.0, 1.0, 1.5, 2.0, 2.5, 3.0]
    rec = {"T": [], "B": []}
    for _ in range(samples):
        for f in field(N, h, rng):
            v, w = f.ravel(), f[:n, :n, :n].ravel()
            rec["T"].append([[torus.count_es(v >= t), torus.count_ls(v >= t)] for t in levels])
            rec["B"].append([[grid.count_es(w >= t), grid.count_ls(w >= t)] for t in levels])
    T, B = np.array(rec["T"]) / volT, np.array(rec["B"]) / volB
    print(f"torus side {N*h:.1f}, inner cube side {(n-1)*h:.1f}, grid step {h}, {len(T)} fields")
    for i in range(len(levels) - 1):
        a, b = levels[i], levels[i + 1]
        us = np.linspace(a, b, 21)
        p = p_all(us, rng)
        w = np.full(21, (b - a) / 20)
        w[[0, -1]] /= 2
        low = [float(w @ (p[:, 3] - p[:, 2])), float(w @ (p[:, 3] - p[:, 2] - p[:, 0]))]
        line = f"levels {a:4.1f} -> {b:4.1f}:"
        for j, name in enumerate(("ES", "LS")):
            dT, dB = T[:, i, j] - T[:, i + 1, j], B[:, i, j] - B[:, i + 1, j]
            line += (f"  {name}: torus {dT.mean():9.5f} +- {dT.std(ddof=1)/math.sqrt(len(dT)):.5f}, P1 bulk bound {low[j]:9.5f}, "
                     f"cube {dB.mean():9.5f};")
        print(line)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
