"""Core simulator for Nazarov's chain
    u_0' = f(t) - u_0 u_1,   u_j' = u_{j-1}^2 - u_j u_{j+1}  (j >= 1),
written with a virtual coordinate u_{-1} = sqrt(f).  Truncation: u_{N} := 0 (N modes 0..N-1);
runs must stop before the front reaches the end (front speed <= ~2*amplitude).
RK4 with fixed step; forcing is piecewise constant on steps (f evaluated per step).
"""
import numpy as np
from numba import njit


@njit(cache=True)
def rhs(u, s, out):
    # s = sqrt(f) = virtual u_{-1}
    N = u.shape[0]
    out[0] = s * s - u[0] * u[1]
    for j in range(1, N - 1):
        out[j] = u[j - 1] * u[j - 1] - u[j] * u[j + 1]
    out[N - 1] = u[N - 2] * u[N - 2]


@njit(cache=True)
def run(u0, fvals, dt, record_every):
    """fvals[k] = f on step k. Returns final u, running max per site, global max time series."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = fvals.shape[0]
    sitemax = u.copy()
    nrec = nsteps // record_every + 1
    gmax = np.empty(nrec)
    gmax[0] = u.max()
    r = 1
    for n in range(nsteps):
        s = np.sqrt(fvals[n])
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
            u[i] += dt / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
            if u[i] > sitemax[i]:
                sitemax[i] = u[i]
        if (n + 1) % record_every == 0 and r < nrec:
            gmax[r] = u.max()
            r += 1
    return u, sitemax, gmax


@njit(cache=True)
def run_snap(u0, fvals, dt, snap_every):
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = fvals.shape[0]
    nsnap = nsteps // snap_every + 1
    snaps = np.empty((nsnap, N))
    snaps[0] = u
    r = 1
    for n in range(nsteps):
        s = np.sqrt(fvals[n])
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
            u[i] += dt / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
        if (n + 1) % snap_every == 0 and r < nsnap:
            snaps[r] = u
            r += 1
    return snaps
