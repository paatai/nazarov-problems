"""D02: self-shift difference for the zero-data, f=1 trajectory.
w_j(t) = u_{j+1}(t+1/2) solves the chain with forcing g(t) = u_0(t+1/2)^2, data u_{j+1}(1/2).
e = w - u ; Z_j = sum_{k>=j} (w_k^2 - u_k^2) (integrated energy difference).
Checks the exact identity  Z_j' = a_j (Z_{j-1}-Z_j) + b_j (Z_j - Z_{j+1}),
a_j = u_j + w_j, b_j = (u_{j-1}^2 + w_{j-1}^2)/(u_j + w_j),  and records decay rates.
"""
import numpy as np
from coreD import run_snaps_const

T = 50.0
dt = 0.0025
every = 4            # snapshot spacing 0.01
N = int(3.2 * T) + 140
nsteps = int(round((T + 0.5) / dt))
U = run_snaps_const(np.zeros(N), 1.0, dt, nsteps, every)
h = every * dt
times = np.arange(U.shape[0]) * h
k = int(round(0.5 / h))
Uu = U[:-k]          # u(t)
W = U[k:, 1:]        # w_j(t) = u_{j+1}(t+1/2), j = 0..N-2
Uu = Uu[:, :-1]
tt = times[:-k]
E = W - Uu
Z = np.cumsum((W ** 2 - Uu ** 2)[:, ::-1], axis=1)[:, ::-1]

# decay of sup|e|, sup|Z|, Z_0
for t0 in (5, 10, 15, 20, 25, 30, 35, 40, 45):
    n = int(round(t0 / h))
    print(f"t={t0:4.1f} sup|e|={np.abs(E[n]).max():.3e} at j={np.abs(E[n]).argmax():3d} (front~{2*t0:.0f})"
          f"  sup|Z|={np.abs(Z[n]).max():.3e}  Z0={Z[n,0]: .3e}")

# identity check (finite differences, central)
n = int(round(30 / h))
a = Uu[n] + W[n]
b = np.zeros_like(a)
b[1:] = (Uu[n, :-1] ** 2 + W[n, :-1] ** 2) / np.maximum(a[1:], 1e-300)
Zp = (Z[n + 1] - Z[n - 1]) / (2 * h)
rhs = np.zeros_like(a)
rhs[1:-1] = a[1:-1] * (Z[n, :-2] - Z[n, 1:-1]) + b[1:-1] * (Z[n, 1:-1] - Z[n, 2:])
jmax = 70
err = np.abs(Zp[1:jmax] - rhs[1:jmax]).max()
print("identity check at t=30, sites 1..69: max |Z' - rhs| =", f"{err:.2e}", " (scale", f"{np.abs(Zp[1:jmax]).max():.2e})")

# fit decay rate of sup|e| on [20,45]
ts = np.arange(20, 45.01, 0.5)
vals = [np.abs(E[int(round(t / h))]).max() for t in ts]
rate = -np.polyfit(ts, np.log(vals), 1)[0]
print(f"fitted decay rate of sup_j|e_j(t)| on [20,45]: {rate:.4f}")
vals0 = [abs(Uu[int(round(t / h)), 0] - 1) for t in ts]
print(f"fitted decay rate of |u_0(t)-1| on [20,45]: {-np.polyfit(ts, np.log(np.maximum(vals0,1e-300)), 1)[0]:.4f}")
valsZ = [np.abs(Z[int(round(t / h))]).max() for t in ts]
print(f"fitted decay rate of sup_j|Z_j(t)| on [20,45]: {-np.polyfit(ts, np.log(valsZ), 1)[0]:.4f}")
