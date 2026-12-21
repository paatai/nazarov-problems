"""Paired Monte Carlo test of the big-bump mechanism for the Kostlan ensemble on S^2.
Evidence only (constructor_A.md, Section 11); no step of the proof uses it.

For c on the sphere, f_n = bg + f_n(c) K_c with K_c(x) = (c.x)^n and bg independent of f_n(c) ~ N(0,1)
(bg is f_n conditioned on f_n(c) = 0).  For a level y put Phi(y) = E N(bg + y K_c) = E[N(f_n) | f_n(c) = y].
Each sample draws one bg and counts N(bg + y K_c) for all y in the list and N(f_n) itself, so the paired
differences D(y) = N(bg + y K_c) - N(f_n) share the background and have small variance; their mean is
Phi(y) - E N(f_n).  The big-bump lemma predicts Phi(y) - E N(f_n) <= -1 for large y, decreasing roughly like
-(area of the two caps {y (c.x)^n > 1}) * (component density), i.e. linearly in log y on S^2.

Sampling: (x.y)^n = sum_{l = n mod 2} w_l P_l(x.y) with
  w_l = (2l+1) 2^l n! ((n+l)/2)! / (((n-l)/2)! (n+l+1)!),
so f_n = sum_l sqrt(w_l) g_l with independent random spherical harmonics g_l (E g_l(x) g_l(y) = P_l(x.y)).
Counting on a latitude-longitude grid: N = #{f>0 domains, 8-conn.} + #{f<0 domains, 4-conn.} - 1
(on S^2 every component is a circle, so #domains = N + 1), with seam and pole identifications.
The point c = (1,0,0) (theta = pi/2, phi = 0) is a grid point (Nt odd), so f_n(c) is read off the grid.
Usage: python3 bigbump_s2.py n samples seed [res] [workers] [comma-separated list of y]
"""
import sys
import time
from math import lgamma, log
from multiprocessing import Pool

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import sph_harm_y

YS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 1024.0]


def weights(n):
    ls, lw = [], []
    for l in range(n % 2, n + 1, 2):
        lw.append(log(2 * l + 1) + l * log(2) + lgamma(n + 1) + lgamma((n + l) // 2 + 1)
                  - lgamma((n - l) // 2 + 1) - lgamma(n + l + 2))
        ls.append(l)
    w = np.exp(np.array(lw))
    keep = w > 1e-15
    return np.array(ls)[keep], w[keep]


def count_components(mask, structure, wrap_diag):
    lab, nl = ndimage.label(mask, structure=structure)
    if nl == 0:
        return 0
    rows, cols = [], []
    Nt, Np = mask.shape
    a, b = lab[:, 0], lab[:, -1]
    m = (a > 0) & (b > 0)
    rows += list(a[m]); cols += list(b[m])
    if wrap_diag:
        for sh in (1, -1):
            bb = np.roll(b, sh)
            mm = (a > 0) & (bb > 0)
            mm[0 if sh == 1 else -1] = False
            rows += list(a[mm]); cols += list(bb[mm])
    half = Np // 2
    for r in (0, Nt - 1):
        a, b = lab[r, :half], lab[r, half:]
        m = (a > 0) & (b > 0)
        rows += list(a[m]); cols += list(b[m])
    if rows:
        g = coo_matrix((np.ones(len(rows)), (np.array(rows) - 1, np.array(cols) - 1)), shape=(nl, nl))
        return connected_components(g, directed=False)[0]
    return nl


S8 = np.ones((3, 3), dtype=int)
S4 = ndimage.generate_binary_structure(2, 1)


def nodal_count(F):
    return count_components(F > 0, S8, True) + count_components(F < 0, S4, False) - 1


class Sampler:
    def __init__(self, n, res):
        self.n = n
        self.ls, self.w = weights(n)
        lmax = int(self.ls.max())
        Nt = int(np.ceil(res * np.sqrt(n) * np.pi))
        self.Nt = Nt + 1 - Nt % 2
        self.Np = 2 * self.Nt
        assert lmax < self.Np // 2
        self.th = (np.arange(self.Nt) + 0.5) * np.pi / self.Nt
        self.ph = np.arange(self.Np) * 2 * np.pi / self.Np
        self.ic, self.jc = self.Nt // 2, 0
        scale = np.sqrt(self.w * 4 * np.pi / (2 * self.ls + 1))
        self.tab = []
        for mu in range(lmax + 1):
            sel = self.ls >= mu
            Ls = self.ls[sel]
            P = np.array([sph_harm_y(int(l), mu, self.th, 0.0).real for l in Ls])
            fac = 1.0 if mu == 0 else np.sqrt(2.0)
            self.tab.append((sel, fac * scale[sel][:, None] * P))
        cx = np.sin(self.th)[:, None] * np.cos(self.ph)[None, :]
        self.K = cx ** n

    def sample(self, rng):
        X = np.zeros((self.Nt, self.Np // 2 + 1), dtype=complex)
        L = len(self.ls)
        A = rng.standard_normal((len(self.tab), L))
        B = rng.standard_normal((len(self.tab), L))
        for mu, (sel, T) in enumerate(self.tab):
            c = A[mu, sel] @ T
            if mu == 0:
                X[:, 0] = self.Np * c
            else:
                s = B[mu, sel] @ T
                X[:, mu] = self.Np * (c - 1j * s) / 2
        return np.fft.irfft(X, n=self.Np, axis=1)


def worker(args):
    n, res, M, seed, ys = args
    smp = Sampler(n, res)
    rng = np.random.default_rng(seed)
    out = np.empty((M, len(ys) + 1), dtype=int)
    for k in range(M):
        F = smp.sample(rng)
        fc = F[smp.ic, smp.jc]
        bg = F - fc * smp.K
        out[k, 0] = nodal_count(F)
        for i, y in enumerate(ys):
            out[k, i + 1] = nodal_count(bg + y * smp.K)
    return out


def main():
    n, M, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = float(sys.argv[4]) if len(sys.argv) > 4 else 6.0
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    ys = [float(v) for v in sys.argv[6].split(",")] if len(sys.argv) > 6 else YS
    t0 = time.time()
    chunks = [(n, res, M // nw + (1 if i < M % nw else 0), seed * 1000 + i, ys) for i in range(nw)]
    with Pool(nw) as pool:
        out = np.concatenate(pool.map(worker, chunks))
    dt = time.time() - t0
    base = out[:, 0]
    print(f"n={n} res={res:g} M={len(out)} time={dt:.0f}s  mean N(f_n) = {base.mean():.3f} "
          f"(per unit area {base.mean() / (4 * np.pi * n):.5f})", flush=True)
    print("         y    Phi(y)-EN   s.e.    cap radius sqrt(2 log y)  predicted -(2 pi r^2)(EN/area)")
    for i, y in enumerate(ys):
        d = out[:, i + 1] - base
        r2 = 2 * log(y) if y > 1 else 0.0
        pred = -2 * np.pi * r2 * base.mean() / (4 * np.pi * n)
        print(f"{y:10.3g}  {d.mean():9.3f}  {d.std(ddof=1) / np.sqrt(len(d)):6.3f}   {np.sqrt(r2):8.3f}"
              f"                 {pred:8.3f}", flush=True)


if __name__ == "__main__":
    main()
