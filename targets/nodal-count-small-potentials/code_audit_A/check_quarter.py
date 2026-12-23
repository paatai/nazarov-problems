# Curated by Paata Ivanisvili
"""Eigenfunctions of Pi_n V Pi_n that are odd in two coordinates: D = 4 * (number of nodal domains in the open quarter of the sphere cut out by the
two coordinate planes).  The quarter contains no exact crossing, so this count does not depend on how crossings on the planes are treated."""
import sys, numpy as np
import scipy.ndimage as ndi
from sphere_nodal import *
from main_counts import eigen
n = int(sys.argv[1]); eps = float(sys.argv[2]); ppw = int(sys.argv[3])
B, mu, vec = eigen(n, [(1.0, (0, 2, 0)), (2.0, (0, 0, 2)), (eps, (4, 0, 0))], 1.0, 0)
s = 1 + 3 / 8 * eps
for j in np.nonzero((mu > s + 0.02) & (mu < s + 0.15))[0]:
    k, c = vec[j]
    if bin(k).count("1") != 2: continue
    N = int(4 * np.ceil(ppw * n / 4)); th = (np.arange(N // 2) + 0.5) * 2 * np.pi / N
    Fc, Fs = fourier_rows(B, c[:, None], th); f = grid_values(Fc[0], Fs[0], N, dtype=np.float64)
    odd = [i for i in range(3) if k >> i & 1]
    lon = np.arange(N)                                # longitudes (lon + 1/2) 2 pi / N
    q = N // 4
    if odd == [1, 2]: g = f[: N // 4, : N // 2]       # x2 > 0, x3 > 0
    elif odd == [0, 2]: g = np.roll(f, q, axis=1)[: N // 4, : N // 2]   # x1 > 0, x3 > 0
    else: g = f[:, : q]                                # x1 > 0, x2 > 0
    # labels with resolution of alternating cells by a finer local interpolation (bilinear saddle value)
    pos = g > 0; lp, kp = ndi.label(pos); ln, kn = ndi.label(~pos); lab = np.where(pos, lp, ln + kp); d = DSU(kp + kn + 1)
    alt = (pos[:-1, :-1] == pos[1:, 1:]) & (pos[1:, :-1] == pos[:-1, 1:]) & (pos[:-1, :-1] != pos[1:, :-1])
    for a, b in zip(*np.nonzero(alt)):
        a00, a01, a10, a11 = g[a, b], g[a, b + 1], g[a + 1, b], g[a + 1, b + 1]
        v = (a00 * a11 - a01 * a10) / (a00 + a11 - a01 - a10)
        if (v > 0) == (a00 > 0): d.union(lab[a, b], lab[a + 1, b + 1])
        else: d.union(lab[a, b + 1], lab[a + 1, b])
    # poles: the rows next to a pole inside the quarter are joined if they have one sign (the pole itself lies on the boundary of the quarter for odd x1 or x2)
    quarter = len({d.find(i) for i in range(1, kp + kn + 1)})
    print(f"n={n} mu-saddle={mu[j]-s:.4f} class={k} odd in x{[i+1 for i in odd]}: quarter count {quarter}, 4 x = {4*quarter}; full-sphere counter {count(B, c, ppw)[0]}", flush=True)
