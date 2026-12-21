"""Monte Carlo estimate of Var N(f_n) for the Kostlan ensemble on S^2 (N = number of nodal components).
Evidence only (constructor_A.md, Section 9); no step of the proof uses it.

Sampling: (x.y)^n = sum_{l = n mod 2} w_l P_l(x.y) with
  w_l = (2l+1) 2^l n! ((n+l)/2)! / (((n-l)/2)! (n+l+1)!),
so f_n = sum_l sqrt(w_l) g_l with independent random spherical harmonics g_l (E g_l(x) g_l(y) = P_l(x.y)).
Degrees with w_l < 1e-15 are dropped (total dropped weight is printed).
Counting on a latitude-longitude grid: N = #{f>0 domains, 8-conn.} + #{f<0 domains, 4-conn.} - 1
(on S^2 every component is a circle, so #domains = N + 1), with seam and pole identifications.
Grid spacing is 1/res in the rescaled metric of S^2(sqrt n).
Usage: python3 mc_kostlan_s2.py n samples seed [res] [workers]
"""
import sys
import time
from math import lgamma, log
from multiprocessing import Pool

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import sph_harm_y, eval_legendre


def weights(n):
    ls, lw = [], []
    for l in range(n % 2, n + 1, 2):
        lw.append(log(2 * l + 1) + l * log(2) + lgamma(n + 1) + lgamma((n + l) // 2 + 1)
                  - lgamma((n - l) // 2 + 1) - lgamma(n + l + 2))
        ls.append(l)
    w = np.exp(np.array(lw))
    keep = w > 1e-15
    return np.array(ls)[keep], w[keep], w[~keep].sum()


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


class Sampler:
    def __init__(self, n, res):
        self.n = n
        self.ls, self.w, self.dropped = weights(n)
        lmax = int(self.ls.max())
        self.Nt = int(np.ceil(res * np.sqrt(n) * np.pi))
        self.Np = 2 * self.Nt
        assert lmax < self.Np // 2
        self.th = (np.arange(self.Nt) + 0.5) * np.pi / self.Nt
        scale = np.sqrt(self.w * 4 * np.pi / (2 * self.ls + 1))
        self.tab = []
        for mu in range(lmax + 1):
            sel = self.ls >= mu
            Ls = self.ls[sel]
            P = np.array([sph_harm_y(int(l), mu, self.th, 0.0).real for l in Ls])
            fac = 1.0 if mu == 0 else np.sqrt(2.0)
            self.tab.append((sel, fac * scale[sel][:, None] * P))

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


S8 = np.ones((3, 3), dtype=int)
S4 = ndimage.generate_binary_structure(2, 1)


def worker(args):
    n, res, M, seed = args
    smp = Sampler(n, res)
    rng = np.random.default_rng(seed)
    out = np.empty(M, dtype=int)
    for k in range(M):
        F = smp.sample(rng)
        out[k] = count_components(F > 0, S8, True) + count_components(F < 0, S4, False) - 1
    return out


def main():
    n, M, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    ls, w, dropped = weights(n)
    t = np.linspace(-1, 1, 7)
    kerr = np.abs(sum(wi * eval_legendre(int(l), t) for l, wi in zip(ls, w)) - t ** n).max()
    t0 = time.time()
    chunks = [(n, res, M // nw + (1 if i < M % nw else 0), seed * 1000 + i) for i in range(nw)]
    with Pool(nw) as pool:
        out = np.concatenate(pool.map(worker, chunks))
    dt = time.time() - t0
    v = out.var(ddof=1)
    se = v * np.sqrt(2.0 / (len(out) - 1))
    area = 4 * np.pi * n
    print(f"n={n} res={res:g} M={len(out)} lmax={ls.max()} dropped_w={dropped:.1e} kernel_err={kerr:.1e}: "
          f"mean N = {out.mean():.3f} (mean/area = {out.mean() / area:.5f}), Var N = {v:.3f} +- {se:.3f}, "
          f"Var/n = {v / n:.4f} +- {se / n:.4f}, Var/area = {v / area:.5f}, time {dt:.0f}s", flush=True)


if __name__ == "__main__":
    main()
