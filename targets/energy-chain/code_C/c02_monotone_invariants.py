"""c02: for non-decreasing data with sqrt(f) <= u_0(0) (f const), which properties persist?
  (P1) u_j'(t) <= 0 for all j,t       (every site non-increasing in time)
  (P2) u_{j+1}(t) >= u_j(t)           (monotone in j)
Report max_{j,t} u_j'(t) and min_{j,t} (u_{j+1}-u_j).
"""
import numpy as np
from numba import njit
from coreC import rk4_step, rhs

dt = 0.005
rng = np.random.default_rng(2)


@njit(cache=True)
def track(u0, s, dt, ns, jmax):
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    du = np.empty(N)
    maxdu = -1e300; mindiff = 1e300; jd = 0; td = 0.0; jm = 0; tm = 0.0
    for n in range(ns + 1):
        rhs(u, s, du)
        for j in range(jmax):
            if du[j] > maxdu:
                maxdu = du[j]; jd = j; td = n * dt
            if u[j + 1] - u[j] < mindiff:
                mindiff = u[j + 1] - u[j]; jm = j; tm = n * dt
        if n < ns:
            rk4_step(u, s, dt, k1, k2, k3, k4, tmp)
    return maxdu, jd, td, mindiff, jm, tm


N = 500
T = 60.0
ns = int(T / dt)
res = []
for trial in range(200):
    kind = trial % 3
    if kind == 0:
        L = rng.integers(5, 60)
        inc = rng.random(L) ** 3
        prof = np.cumsum(inc); prof = prof / prof[-1] * rng.uniform(0.3, 1.0)
        u0 = np.full(N, prof[-1]); u0[:L] = prof
    elif kind == 1:
        a, b = sorted(rng.random(2))
        L = rng.integers(1, 40)
        u0 = np.full(N, b); u0[:L] = a
    else:
        k = rng.integers(2, 6)
        lv = np.sort(rng.random(k))
        u0 = np.full(N, lv[-1]); pos = 0
        for m in range(k):
            w = rng.integers(1, 12)
            u0[pos:pos + w] = lv[m]; pos += w
    s = u0[0] * rng.random()
    out = track(u0, s, dt, ns, N - 80)
    res.append(out + (kind, s))
res = np.array(res)
print("max_{j,t} u_j' over all runs: %.3e" % res[:, 0].max())
i = np.argmax(res[:, 0]); print("   worst run:", res[i])
print("min_{j,t} (u_{j+1}-u_j) over all runs: %.3e" % res[:, 3].min())
i = np.argmin(res[:, 3]); print("   worst run:", res[i])
