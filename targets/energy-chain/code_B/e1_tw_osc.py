"""E1: oscillation of the maximal excess along the level-1 traveling front (f=1, zero data).
Also: X(t) = max_j S_{i0,j} for a fixed left end i0 inside the relaxed level-1 region, and the
time-derivative split (left inflow, right outflow) at the maximizing window."""
import numpy as np
from coreB import run_track, run_snaps, kadane

dt = 0.002
T = 70.0
N = 260
ns = int(T / dt)
sv = np.ones(ns)
u, rec = run_track(np.zeros(N), sv, dt, N - 20, 5)
t = rec[:, 0]; S = rec[:, 1]
sel = t > 40
print("S over t in [40,70]: min %.5f max %.5f" % (S[sel].min(), S[sel].max()))
# one period (1/2) statistics
for a in [40.0, 50.0, 60.0]:
    m = (t >= a) & (t < a + 0.5)
    print(f"t in [{a},{a+0.5}): S min {S[m].min():.5f} max {S[m].max():.5f}; window len range",
          int((rec[m, 3] - rec[m, 2]).min()) + 1, int((rec[m, 3] - rec[m, 2]).max()) + 1,
          "; rateL range %.4f..%.4f rateR range %.4f..%.4f" % (rec[m, 4].min(), rec[m, 4].max(), rec[m, 5].min(), rec[m, 5].max()))
# X(t) with left end fixed deep in the relaxed region
snaps = run_snaps(np.zeros(N), sv, dt, 5)
ts = np.arange(snaps.shape[0]) * dt * 5
i0 = 20
X = []
for k in range(snaps.shape[0]):
    if ts[k] < 40: continue
    e = snaps[k] ** 2 - 1
    c = np.cumsum(e[i0:N - 20])
    X.append((ts[k], c.max(), int(np.argmax(c)) + i0, e[i0:i0 + 30].sum()))
X = np.array(X)
print("X(t)=max_j S_{20,j}: min %.5f max %.5f (t in [40,70])" % (X[:, 1].min(), X[:, 1].max()))
print("excess of sites 20..49 (should be ~0 in relaxed region): range %.2e .. %.2e" % (X[:, 3].min(), X[:, 3].max()))
# detrended X: slope over [40,70]
p = np.polyfit(X[:, 0], X[:, 1], 1)
res = X[:, 1] - np.polyval(p, X[:, 0])
print("X linear fit slope %.5f ; oscillation amplitude (max-min of residual) %.5f" % (p[0], res.max() - res.min()))
# max of dX/dt
dX = np.diff(X[:, 1]) / np.diff(X[:, 0])
print("dX/dt range: %.4f .. %.4f" % (dX.min(), dX.max()))
np.save("e1_X.npy", X)
