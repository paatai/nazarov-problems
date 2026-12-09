"""Evidence only: max of R = sup_I|r|/||r|| per regime, as a function of D/(n+1)."""
import sys
import numpy as np
from explore_ratio import sup_ratio, consts

L = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
lo = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
hi = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
npt = int(sys.argv[4]) if len(sys.argv) > 4 else 60
bL, m, M = consts(L)
print(f"L={L}: b_L={bL:.5f}, (mM)^(1/4)={(m*M)**0.25:.5f}, (M/m)^(1/2)={np.sqrt(M/m):.5f}")
for n in [2, 3, 4, 6, 8, 12, 16, 24, 32, 48]:
    best = (0, 0)
    out = []
    for x in np.linspace(lo, hi, npt):
        D = x * (n + 1)
        R = sup_ratio(n, D, L)
        out.append((x, R))
        if R > best[0]:
            best = (R, x)
    print(f"n={n:3d} max R={best[0]:.4f} at D/(n+1)={best[1]:.3f} ; R at ends: {out[0][1]:.4f}, {out[-1][1]:.4f}", flush=True)
