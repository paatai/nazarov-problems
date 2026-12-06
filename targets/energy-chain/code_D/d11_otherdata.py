"""D11: the Lyapunov inequality with the final weight along trajectories with other finitely supported data (f = 1).
The weight is re-centred at the front: x_j = j - 2t - x0, x0 = (front offset vs the zero-data orbit), front = last site with
u > 0.5 (linear interpolation)."""
import numpy as np
from coreD import run_snaps_const
import d06_zq as Z

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
T, dt, every = 40.0, 0.0025, 4
h = every * dt
k = int(round(0.5 / h))


def front(u):
    i = np.where(u > 0.5)[0].max()
    return i + (u[i] - 0.5) / (u[i] - u[i + 1])


def offset_series(U, ns):
    return np.array([front(U[n]) - 2 * n * h for n in ns])


ref = Z.U
nsr = np.arange(int(20 / h), int(39 / h), 50)
x_ref = offset_series(ref, nsr).mean()

rng = np.random.default_rng(0)
cases = {
    "ones j<=4": np.r_[np.ones(5), np.zeros(0)],
    "uniform[0,1] j<=20": rng.uniform(0, 1, 21),
    "0.5 for j<=10": 0.5 * np.ones(11),
    "ones j<=30": np.ones(31),
    "alternating 1,0 j<=19": np.array([1.0 if i % 2 == 0 else 0.0 for i in range(20)]),
}
for name, d in cases.items():
    N = int(3.2 * T) + 140 + len(d)
    u0 = np.zeros(N); u0[:len(d)] = d
    U = run_snaps_const(u0, 1.0, dt, int(round((T + 0.5) / dt)), every)
    nmax = U.shape[0] - k - 1
    offs = offset_series(U, np.arange(int(20 / h), int(39 / h), 50))
    x0 = offs.mean() - x_ref
    out = []
    for t0 in [10.0, 15.0, 20.0, 30.0, 39.0]:
        ns = range(int(round(t0 / h)), min(int(round((t0 + 0.5) / h)), nmax))
        evs = []
        for n in ns:
            P = Z.prep_state(U[n, :-1], U[n + k, 1:], U[n + k, 0] ** 2, n * h)
            P["x"] = P["x"] - x0
            evs.append(Z.maxeig(P, vals, k1, k2, q)[0])
        out.append(max(evs))
    print(f"{name:24s} offset x0={x0:+.4f} (spread {offs.std():.1e}); sup u={U.max():.4f}; "
          f"max eig at t0=10,15,20,30,39: " + " ".join(f"{v: .4f}" for v in out), flush=True)
