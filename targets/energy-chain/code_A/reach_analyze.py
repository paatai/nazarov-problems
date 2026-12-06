import numpy as np, glob
W = np.concatenate([np.load(f) for f in glob.glob("reach_*.npy")])
a, b, c, d = W.T  # u_{j-1}, u_j, u_{j+1}, u_{j+2}
print("n windows", W.shape[0], "max u_j", b.max())
bins = np.linspace(0, 1.5, 16)
print("max u_j given u_{j+1} in bin:")
for lo, hi in zip(bins[:-1], bins[1:]):
    m = (c >= lo) & (c < hi)
    if m.any():
        print(f"  u_(j+1) in [{lo:.1f},{hi:.1f}): max u_j = {b[m].max():.3f}")
print("max u_j given u_{j-1} in bin:")
for lo, hi in zip(bins[:-1], bins[1:]):
    m = (a >= lo) & (a < hi)
    if m.any():
        print(f"  u_(j-1) in [{lo:.1f},{hi:.1f}): max u_j = {b[m].max():.3f}")
print("max u_j given max(u_{j-1},u_{j+1}) in bin:")
mx = np.maximum(a, c)
for lo, hi in zip(bins[:-1], bins[1:]):
    m = (mx >= lo) & (mx < hi)
    if m.any():
        print(f"  max nb in [{lo:.1f},{hi:.1f}): max u_j = {b[m].max():.3f}")
# windows with u_j > 1.3: stats of neighbours
m = b > 1.3
print("u_j>1.3: count", m.sum())
print("  u_{j-1} range", a[m].min(), a[m].max())
print("  u_{j+1} range", c[m].min(), c[m].max())
print("  u_{j+2} range", d[m].min(), d[m].max())
print("  u_{j-1}^2 - u_j u_{j+1} range", (a[m]**2 - b[m]*c[m]).min(), (a[m]**2 - b[m]*c[m]).max())
