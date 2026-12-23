# Volume scaling in the lattice model by cluster labelling (no exploration rule):
#  P(cluster of 0 reaches the boundary of the (2L+1)-box) ~ L^{-eta};  E|C_0 in box| ~ L^{2-2 eta};  P(|C_0|>=t) ~ t^{-eta/(2-eta)}
import numpy as np
from math import log
from scipy.ndimage import label

rng = np.random.default_rng(5)
eta = 0.157764320676
rows = []
print("L  n  P(arm)  E|C|/L^{2-2eta}  E|C| slope   median(|C|/L^2 * L^eta | arm)")
prev = None
for L, n in [(16, 20000), (32, 20000), (64, 12000), (128, 5000), (256, 1600), (512, 450)]:
    arm = vol = 0.0
    cond = []
    vols = []
    for _ in range(n):
        a, g = rng.random(2 * L + 1), rng.random(2 * L + 1)
        if a[L] <= g[L]:
            vols.append(0); continue
        M = a[:, None] > g[None, :]
        lab, _k = label(M)
        c = lab == lab[L, L]
        v = int(c.sum()); vols.append(v)
        t = c[0].any() or c[-1].any() or c[:, 0].any() or c[:, -1].any()
        arm += t; vol += v
        if t:
            cond.append(v)
    p, E = arm / n, vol / n
    sl = "" if prev is None else "%.3f / %.3f" % (-log(p / prev[1]) / log(L / prev[0]), log(E / prev[2]) / log(L / prev[0]))
    print("%4d %6d  %.4f  %.4f   %s   %.3f" % (L, n, p, E / L ** (2 - 2 * eta), sl, np.median(cond) / L**2 * L**eta), flush=True)
    prev = (L, p, E)
    if L == 256:
        V = np.array(vols)
        ts = [4, 16, 64, 256, 1024, 4096]
        q = [(V >= t).mean() for t in ts]
        print("     tail of |C_0| (box 256): ", " ".join("%d:%.4f" % (t, x) for t, x in zip(ts, q)), " slope 64->4096: %.4f (theory %.4f)" % (-log(q[5] / q[2]) / log(64), eta / (2 - eta)))
print("theory: arm slope %.4f, E|C| slope %.4f" % (eta, 2 - 2 * eta))
