"""Traveling-wave profile U(xi), u_j(t)=U(j-2t), from f=1, zero data; quantities along the wave."""
import numpy as np
from chain import run_snap

dt = 0.001
T = 80.0
N = 260
ns = int(T / dt)
snaps = run_snap(np.zeros(N), np.ones(ns), dt, 1)
j = 120
# U(j - 2t): use site j, times where the front passes (t in [50, 70])
ts = np.arange(snaps.shape[0]) * dt
sel = (ts > 50) & (ts < 70)
xi = j - 2 * ts[sel]
U = snaps[sel, j]
Um1 = snaps[sel, j - 1]; Up1 = snaps[sel, j + 1]; Up2 = snaps[sel, j + 2]; Um2 = snaps[sel, j - 2]
k = np.argmax(U)
print("peak U =", U[k], "at xi =", xi[k])
print("at peak: u_{j-2},u_{j-1},u_j,u_{j+1},u_{j+2} =", Um2[k], Um1[k], U[k], Up1[k], Up2[k])
print("max u_j u_{j+1} =", (U * Up1).max(), " max flux u_j^2 u_{j+1} =", (U**2 * Up1).max(),
      " max inflow u_{j-1}^2 u_j=", (Um1**2 * U).max())
print("max u_j^2+u_{j+1}^2 =", (U**2 + Up1**2).max(), " max u_{j-1}^2+u_j^2+u_{j+1}^2 =", (Um1**2 + U**2 + Up1**2).max())
print("max of u_j - u_{j-1} =", (U - Um1).max(), " max of u_j/u_{j-1} where u_{j-1}>0.5:", (U / Um1)[Um1 > 0.5].max())
# profile samples
for x0 in np.arange(-6, 4, 0.5):
    i = np.argmin(np.abs(xi - (xi[k] + x0)))
    print(f"xi-xi_peak={x0:5.1f}: U={U[i]:.4f}")
# excess energy: max window sum of (u^2-1) over sites at times
best = 0
for s in snaps[int(50 / dt): int(51 / dt): 10]:
    e = s ** 2 - 1
    # max subarray sum (Kadane)
    cur = 0; m = 0
    for v in e[:N - 20]:
        cur = max(0, cur + v); m = max(m, cur)
    best = max(best, m)
print("max over a period of sup_{i<=j} sum_{k=i}^j (u_k^2-1) =", best)
