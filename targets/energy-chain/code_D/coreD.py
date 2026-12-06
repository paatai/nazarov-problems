"""Core integrator (constructor D) for Nazarov's chain
    u_0' = f - u_0 u_1,  u_j' = u_{j-1}^2 - u_j u_{j+1}  (j >= 1),
virtual site u_{-1} = sqrt(f).  Array u[0..N-1], copy closure u_N := u_{N-1}.
Single-threaded numba RK4 (keep CPU use low: the machine is shared).
"""
import os
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numba import njit


@njit(cache=True)
def rhs(u, s, out):
    N = u.shape[0]
    out[0] = s * s - u[0] * u[1]
    for j in range(1, N - 1):
        out[j] = u[j - 1] * u[j - 1] - u[j] * u[j + 1]
    out[N - 1] = u[N - 2] * u[N - 2] - u[N - 1] * u[N - 1]


@njit(cache=True)
def rk4_step(u, s, dt, k1, k2, k3, k4, tmp):
    N = u.shape[0]
    rhs(u, s, k1)
    for i in range(N):
        tmp[i] = u[i] + 0.5 * dt * k1[i]
    rhs(tmp, s, k2)
    for i in range(N):
        tmp[i] = u[i] + 0.5 * dt * k2[i]
    rhs(tmp, s, k3)
    for i in range(N):
        tmp[i] = u[i] + dt * k3[i]
    rhs(tmp, s, k4)
    for i in range(N):
        u[i] += dt / 6.0 * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i])


@njit(cache=True)
def run_snaps_const(u0, s, dt, nsteps, every):
    """Constant sqrt-forcing s; snapshots every `every` steps (row 0 = data)."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nrec = nsteps // every + 1
    out = np.zeros((nrec, N))
    r = 0
    for n in range(nsteps + 1):
        if n % every == 0 and r < nrec:
            out[r] = u
            r += 1
        if n < nsteps:
            rk4_step(u, s, dt, k1, k2, k3, k4, tmp)
    return out


@njit(cache=True)
def run_sup_const(u0, s, dt, nsteps, jmax):
    """sup_{j<jmax,t} u_j(t), its site and step, and per-site maxima, final state."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    persite = np.zeros(N)
    best = 0.0; bj = 0; bn = 0
    for j in range(jmax):
        persite[j] = u[j]
        if u[j] > best:
            best = u[j]; bj = j
    for n in range(nsteps):
        rk4_step(u, s, dt, k1, k2, k3, k4, tmp)
        for j in range(jmax):
            if u[j] > persite[j]:
                persite[j] = u[j]
            if u[j] > best:
                best = u[j]; bj = j; bn = n + 1
    return best, bj, bn, persite, u


def zero_data_run(T, dt=0.005, N=None, every=None, s=1.0):
    """Zero data, f = s^2, up to time T. Returns times, snapshots."""
    if N is None:
        N = int(3.2 * s * T) + 120
    nsteps = int(round(T / dt))
    if every is None:
        every = max(1, int(round(0.05 / dt)))
    snaps = run_snaps_const(np.zeros(N), s, dt, nsteps, every)
    times = np.arange(snaps.shape[0]) * every * dt
    return times, snaps
