"""Floating-point checker of the invariance condition for the forced triple-class region defined by the
bilinear interpolants of grid values G (2D) and G0 (1D):
   window j>=1 at a boundary point c = G(b,d):  D = (b^2 - c d) - G_b (a^2 - b c) - G_d (c^2 - d e) <= 0
   for all admissible a (generic, or a in [0,1] if b <= G0(c)) and admissible e;
   window j=0 at u0 = G0(u1):  D0 = (1 - u0 u1) - G0'(u1) (u0^2 - u1 u2) <= 0  for admissible u2.
Gradients: those of the cell containing the sample point (sample points strictly inside cells, plus
both one-sided versions on edges).  Reports the distribution of D over realisable points.
usage: python3 check_forced.py file.npz [samples_per_cell] [nsamp_adm]
"""
import numpy as np, sys
from numba import njit, prange

dat = np.load(sys.argv[1]); G = dat['G']; G0 = dat['G0']; h = float(dat['h']); n = G.shape[0]
spc = int(sys.argv[2]) if len(sys.argv) > 2 else 4
nad = int(sys.argv[3]) if len(sys.argv) > 3 else 1000


@njit(cache=True)
def interp(G, x, y, h, n):
    if x < 0: x = 0.0
    if y < 0: y = 0.0
    fx = x / h; fy = y / h
    i = int(fx); k = int(fy)
    if i >= n - 1: i = n - 2; fx = n - 1.0
    if k >= n - 1: k = n - 2; fy = n - 1.0
    tx = fx - i; ty = fy - k
    return (G[i, k] * (1 - tx) * (1 - ty) + G[i + 1, k] * tx * (1 - ty) + G[i, k + 1] * (1 - tx) * ty
            + G[i + 1, k + 1] * tx * ty)


@njit(cache=True)
def interp_1d(A, x, h, n):
    if x < 0: x = 0.0
    fx = x / h; i = int(fx)
    if i >= n - 1: return A[n - 1]
    t = fx - i
    return A[i] * (1 - t) + A[i + 1] * t


@njit(cache=True, parallel=True)
def check(G, G0, h, n, spc, nad):
    A = np.empty(n); E = np.empty(n)
    for i in range(n):
        A[i] = max(G[:, i].max(), G0[i])
        E[i] = G[i, :].max()
    m = max(G.max(), G0.max())
    nc = min(int(m / h) + 1, n - 1)       # cells covering [0, m]
    Dmax = np.full((nc, nc), -1e9)
    for ci in prange(nc):
        for ck in range(nc):
            g00 = G[ci, ck]; g10 = G[ci + 1, ck]; g01 = G[ci, ck + 1]; g11 = G[ci + 1, ck + 1]
            for si in range(spc + 1):
                tx = si / spc
                for sk in range(spc + 1):
                    ty = sk / spc
                    b = (ci + tx) * h; d = (ck + ty) * h
                    c = g00 * (1 - tx) * (1 - ty) + g10 * tx * (1 - ty) + g01 * (1 - tx) * ty + g11 * tx * ty
                    Gb = ((g10 - g00) * (1 - ty) + (g11 - g01) * ty) / h
                    Gd = ((g01 - g00) * (1 - tx) + (g11 - g10) * tx) / h
                    Ab = interp_1d(A, b, h, n); Ed = interp_1d(E, d, h, n)
                    alo = 1e9; ahi = -1.0
                    for s in range(nad + 1):
                        a = Ab * s / nad
                        if interp(G, a, c, h, n) >= b - 1e-12:
                            if a < alo: alo = a
                            if a > ahi: ahi = a
                    if b <= interp_1d(G0, c, h, n) + 1e-12:
                        if 0.0 < alo: alo = 0.0
                        if 1.0 > ahi: ahi = 1.0
                    if ahi < 0: continue
                    elo = 1e9; ehi = -1.0
                    for s in range(nad + 1):
                        e = Ed * s / nad
                        if interp(G, c, e, h, n) >= d - 1e-12:
                            if e < elo: elo = e
                            if e > ehi: ehi = e
                    if ehi < 0: continue
                    a = alo if Gb >= 0 else ahi
                    e = ehi if Gd >= 0 else elo
                    D = (b * b - c * d) - Gb * (a * a - b * c) - Gd * (c * c - d * e)
                    if D > Dmax[ci, ck]: Dmax[ci, ck] = D
    # G0 condition
    D0 = np.full(n - 1, -1e9)
    for k in range(min(nc, n - 1)):
        for s0 in range(spc + 1):
            t = s0 / spc
            y = (k + t) * h
            x = G0[k] * (1 - t) + G0[k + 1] * t
            G0p = (G0[k + 1] - G0[k]) / h
            Ey = interp_1d(E, y, h, n)
            elo = 1e9; ehi = -1.0
            for s in range(nad + 1):
                e = Ey * s / nad
                if interp(G, x, e, h, n) >= y - 1e-12:
                    if e < elo: elo = e
                    if e > ehi: ehi = e
            if ehi < 0: continue
            e = ehi if G0p >= 0 else elo
            Dz = (1.0 - x * y) - G0p * (x * x - y * e)
            if Dz > D0[k]: D0[k] = Dz
    return Dmax, D0


Dmax, D0 = check(G, G0, h, n, spc, nad)
real = Dmax > -1e8
v = Dmax[real]
print("cells realisable:", real.sum(), " max D = %.4f" % v.max())
for q in [0.5, 0.9, 0.99, 0.999]:
    print("  quantile %.3f of D: %.4f" % (q, np.quantile(v, q)))
print("  #cells with D>0:", (v > 0).sum(), " D>0.05:", (v > 0.05).sum(), " D>0.2:", (v > 0.2).sum())
idx = np.argsort(Dmax.ravel())[::-1][:12]
for t in idx:
    ci, ck = np.unravel_index(t, Dmax.shape)
    print("   cell b=%.3f d=%.3f  G=%.3f  D=%.4f" % (ci * h, ck * h, G[ci, ck], Dmax[ci, ck]))
r0 = D0 > -1e8
print("G0 condition: max D0 = %.4f at y=%.3f" % (D0[r0].max(), np.argmax(np.where(r0, D0, -1e9)) * h))
