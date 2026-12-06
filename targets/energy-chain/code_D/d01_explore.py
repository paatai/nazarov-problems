"""D01: structure of the zero-data, f=1 trajectory.
- wake deviation |u_j - 1| as a function of distance behind the front
- per-site maxima M_j
- shift relation u_{j+1}(t+1/2) - u_j(t)
- monotonicity tests of a few candidate quantities
"""
import numpy as np
from coreD import zero_data_run

T = 60.0
dt = 0.0025
times, U = zero_data_run(T, dt=dt, every=20)   # snapshot spacing 0.05
N = U.shape[1]
print("N", N, "snaps", U.shape)

# front position: first site where u < 0.5
def front(u):
    idx = np.where(u < 0.5)[0]
    return idx[0] if len(idx) else len(u)

fr = np.array([front(u) for u in U])
print("front position at t=10,20,40,60:", [fr[int(t / 0.05)] for t in (10, 20, 40, 60)])

# per-site maxima
M = U.max(axis=0)
print("per-site max M_j for j=0..12:", np.round(M[:13], 5))
print("M_j j=20,40,60,80,100:", [round(M[j], 7) for j in (20, 40, 60, 80, 100)])

# wake deviation at final time vs distance behind front
uf = U[-1]
F = fr[-1]
for d in (2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 60, 80):
    j = F - d
    if j >= 0:
        print(f"d={d:3d}  u={uf[j]:.12f}  |u-1|={abs(uf[j]-1):.3e}")

# max over the strip 1.44 t <= j <= 2t - L of |u-1|
for L in (5, 10, 20):
    worst = 0.0
    for n, t in enumerate(times):
        if t < 10:
            continue
        lo = int(t / np.log(2))
        hi = fr[n] - L
        if hi > lo:
            worst = max(worst, np.abs(U[n, lo:hi] - 1).max())
    print(f"strip [t/ln2, front-{L}] worst |u-1| over t in [10,60]: {worst:.3e}")

# shift relation: u_{j+1}(t+1/2) vs u_j(t)
k = int(round(0.5 / 0.05))
D = U[k:, 1:] - U[:-k, :-1]
for t0 in (5, 10, 20, 40):
    n = int(t0 / 0.05)
    print(f"t={t0}: max_j |u_(j+1)(t+1/2) - u_j(t)| = {np.abs(D[n]).max():.3e}")
