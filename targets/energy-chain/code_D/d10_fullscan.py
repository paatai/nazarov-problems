"""D10: max eigenvalue of the normalized Z-energy matrix (final weight) at every snapshot t in [4, 39.5],
and running suprema sup_{s >= T0} for several T0."""
import numpy as np
import d06_zq as Z

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
nmax = Z.U.shape[0] - Z.k - 1
ns = np.arange(int(round(4.0 / Z.h)), nmax)
ev = np.array([Z.maxeig(Z.prep(n), vals, k1, k2, q)[0] for n in ns])
ts = ns * Z.h
np.save("d10_scan.npy", np.vstack([ts, ev]).astype(np.float32))
for T0 in [4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 15.0, 20.0, 30.0]:
    m = ev[ts >= T0].max()
    print(f"sup over t in [{T0:4.1f}, {ts[-1]:.2f}] of lambda_max: {m: .5f}")
i = np.argmax(ev[ts >= 10.0]); print("argmax for T0=10 at t =", ts[ts >= 10.0][i])
