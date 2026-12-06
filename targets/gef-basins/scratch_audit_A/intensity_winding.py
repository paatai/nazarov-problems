"""
Audit check of Theorem A3 by an independent method: winding numbers on a fine grid.

F(z) = f'(z) - conj(z) f(z) has a zero exactly at each critical point of U (a.s.), with
local index sign(det DF) = +1 at saddles and -1 at maxima (eq. (5.1) of constructor_A.md).
The winding number of F around each grid cell therefore counts saddles minus maxima in the cell;
cells with winding +1 / -1 are counted as saddles / maxima.  Zeros of f are counted by the winding
of f.  Expected densities (Lebesgue units): saddles 4/(3 pi)=0.42441, maxima 1/(3 pi)=0.10610,
zeros 1/pi=0.31831.  Numerics are evidence only.
"""
import sys
import numpy as np
from math import lgamma

N = 110
L = 3.5
H = 0.0125


def winding_counts(vals):
    a = np.angle(vals)

    def d(x, y):
        return np.angle(np.exp(1j * (y - x)))
    # cell (i,j) has corners (i,j),(i,j+1),(i+1,j+1),(i+1,j) ; axis0 = y, axis1 = x
    w = (d(a[:-1, :-1], a[:-1, 1:]) + d(a[:-1, 1:], a[1:, 1:]) + d(a[1:, 1:], a[1:, :-1]) + d(a[1:, :-1], a[:-1, :-1]))
    return np.rint(w / (2 * np.pi)).astype(int)


def main(nsamp, seed):
    rng = np.random.default_rng(seed)
    xs = np.arange(-L, L + 1e-12, H)
    X, Y = np.meshgrid(xs, xs)
    Z = X + 1j * Y
    area = (xs[-1] - xs[0]) ** 2
    scale = np.exp(np.array([-0.5 * lgamma(k + 1) for k in range(N + 1)]))
    w0 = np.exp(-0.5 * np.abs(Z) ** 2)
    res = []
    for s in range(nsamp):
        xi = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / np.sqrt(2)
        c = xi * scale
        f = np.zeros_like(Z)
        fp = np.zeros_like(Z)
        for k in range(N, -1, -1):
            fp = fp * Z + f
            f = f * Z + c[k]
        F = (fp - np.conj(Z) * f) * w0
        wF = winding_counts(F)
        wf = winding_counts(f * w0)
        res.append(((wF == 1).sum(), (wF == -1).sum(), (np.abs(wF) >= 2).sum(), (wf == 1).sum(), (np.abs(wf) >= 2).sum()))
    res = np.array(res, dtype=float)
    m = res.mean(0)
    se = res.std(0, ddof=1) / np.sqrt(nsamp)
    print(f'samples={nsamp}, window area={area:.3f}, grid step={H}')
    for name, i, exact in (('saddles', 0, 4 / (3 * np.pi)), ('maxima', 1, 1 / (3 * np.pi)), ('zeros', 3, 1 / np.pi)):
        print(f'  {name:8s}: density {m[i] / area:.5f} +- {se[i] / area:.5f}   (exact {exact:.5f})')
    print(f'  saddles - maxima: {(m[0] - m[1]) / area:.5f} +- {np.std(res[:, 0] - res[:, 1], ddof=1) / np.sqrt(nsamp) / area:.5f}'
          f'  (exact 1/pi = {1 / np.pi:.5f})')
    print(f'  cells with |winding F| >= 2: total {res[:, 2].sum():.0f}; |winding f| >= 2: {res[:, 4].sum():.0f}')


if __name__ == '__main__':
    if len(sys.argv) > 3:
        H = float(sys.argv[3])
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200, int(sys.argv[2]) if len(sys.argv) > 2 else 2026)
