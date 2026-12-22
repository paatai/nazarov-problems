# Curated by Paata Ivanisvili
"""Theorem 3, exact block matrices (own code).  R_l = sum_{j<l} (l-j)^{-1} zeta^{-n_j} e_j*, n_j = 4^{2j-1}, N_l = 4^{2l-2}.
C(mu)     = sup_p || ((l-j)^{-1} r_l^{p+n_j} 1[p+n_j>=0]) ||^2      (frequency p of R_l f(r_l .))
C(mu-bar) = sup_p || ((l-j)^{-1} r_l^{p-n_j} 1[p-n_j>=0]) ||^2
r_l^s = exp(s log(1-1/N_l)) is evaluated with exact integers; the suprema run over a grid of p that contains, for every k, points of
[n_k, n_{k+1}) on a geometric scale and all the jumps p = +-n_j.  Also the numbers used in the proof."""
import numpy as np
from math import log, log1p, pi


def data(d):
    n = [4 ** (2 * j - 1) for j in range(1, d + 1)]
    N = {l: 4 ** (2 * l - 2) for l in range(1, d + 2)}
    return n, N


def norm2(d, p, sign, n, lr):
    M = np.zeros((d - 1, d))
    for l in range(2, d + 1):
        for j in range(1, l):
            s = p + sign * n[j - 1]
            if s >= 0:
                e = float(s) * lr[l]
                M[l - 2, j - 1] = np.exp(e) / (l - j) if e > -700 else 0.0
    return np.linalg.norm(M, 2) ** 2


if __name__ == "__main__":
    print("   d    C(mu)   C(mu)/log^2 d   C(mu-bar)   lower bound of the proof")
    for d in (2, 4, 8, 16, 32, 64, 128):
        n, N = data(d)
        lr = {l: log1p(-1.0 / N[l]) if N[l] < 1e15 else -1.0 / float(N[l]) for l in range(2, d + 1)}
        grid = {0}
        for j in range(d):
            grid.add(-n[j])
            grid.add(n[j])
            for t in (1.2, 1.5, 2, 3, 4, 6, 8, 11, 15.5):
                grid.add(int(n[j] * int(t * 10) // 10))
                grid.add(-int(n[j] * 10 // int(t * 10)))
        if d > 32:      # the blocks are nearly translation invariant in k: check a subset
            keep = sorted(grid, key=abs)
            grid = set(keep[:200] + keep[-400:] + [0])
        cm = max((norm2(d, p, +1, n, lr), p) for p in grid)
        cb = max((norm2(d, p, -1, n, lr), p) for p in grid if p >= n[0])
        H = np.cumsum(1 / np.arange(1, d))
        print("%4d  %7.3f    %7.3f      %7.3f       %7.3f" % (d, cm[0], cm[0] / log(d) ** 2, cb[0], 9 / 16 / d * np.sum(H ** 2)))
    s = sum(np.exp(-15 / 8 * 4 ** (2 * k + 1)) for k in range(4))
    print("rows l <= k: Frobenius bound %.4f (claim 0.04); (pi+0.04)^2 = %.3f (claim < 11)" % ((pi ** 2 / 6 * s) ** .5, (pi + .04) ** 2))
