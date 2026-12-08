"""More families for the flat-basis test of constructor_A §7.4 (weight 1_{3I}); output tc_more.txt."""
import numpy as np
import mpmath as mp
import gs_test
mp.mp.dps = 320
gs_test.DPS = mp.mp.dps
import tc_optimize as T

rng = np.random.default_rng(1)
e = mp.mpf('0.05')
fams = []
n = 16
fams.append(("three clusters n=16, gaps n", [e * j for j in range(n)] + [n + e * j for j in range(n)]
             + [2 * n + e * j for j in range(n)]))
fams.append(("clusters 32+8, gap 8", [e * j for j in range(32)] + [8 + e * j for j in range(8)]))
fams.append(("clusters 24+24, gap 12, spacing 0.3", [mp.mpf('0.3') * j for j in range(24)]
             + [mp.mpf('0.3') * 23 + 12 + mp.mpf('0.3') * j for j in range(24)]))
r = np.sort(rng.uniform(0, 24, 48))
fams.append(("random 48 in [0,24]", [mp.mpf(float(x)) for x in r]))
r = np.sort(rng.uniform(0, 96, 48))
fams.append(("random 48 in [0,96]", [mp.mpf(float(x)) for x in r]))
for name, xis in fams:
    V = T.onb_on_grid(xis, 201)
    opt, U = T.optimise(V, iters=3000)
    Vf = T.onb_on_grid(xis, 1601)
    lb = np.sqrt((np.abs(Vf) ** 2).sum(axis=1).max() / len(xis))
    print(f"N={len(xis)} {name:38s}: GS={np.abs(Vf).max():.4f} optimised(coarse)={opt:.4f} "
          f"same U on fine grid={np.abs(Vf @ U).max():.4f} lower bound={lb:.4f}", flush=True)
