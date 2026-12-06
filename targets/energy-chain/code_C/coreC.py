"""Core tools (constructor C) for Nazarov's chain
    u_0' = f - u_0 u_1,  u_j' = u_{j-1}^2 - u_j u_{j+1}  (j >= 1),
with virtual site u_{-1} = sqrt(f).  Array u[0..N-1], right closure u_N := u_{N-1}
(runs are long enough that nothing reaches the end).  Forcing: s = sqrt(f) piecewise constant
on steps of length dt (array svals, one value per RK step).
"""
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
def run_snaps(u0, svals, dt, every):
    """Snapshots every `every` steps (row 0 = data)."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    ns = svals.shape[0]
    nrec = ns // every + 1
    out = np.zeros((nrec, N))
    r = 0
    for n in range(ns + 1):
        if n % every == 0 and r < nrec:
            out[r] = u
            r += 1
        if n < ns:
            rk4_step(u, svals[n], dt, k1, k2, k3, k4, tmp)
    return out


@njit(cache=True)
def run_sup(u0, svals, dt, jmax):
    """Return (sup_{j<jmax, t} u_j(t), argmax j, argmax step, final u)."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    best = 0.0; bj = 0; bn = 0
    for j in range(jmax):
        if u[j] > best:
            best = u[j]; bj = j
    for n in range(svals.shape[0]):
        rk4_step(u, svals[n], dt, k1, k2, k3, k4, tmp)
        for j in range(jmax):
            if u[j] > best:
                best = u[j]; bj = j; bn = n + 1
    return best, bj, bn, u


@njit(cache=True)
def kadane(u, nmax, base2):
    """max_{i<=j<nmax} sum_{k=i}^j (u_k^2 - base2); returns (value, i, j)."""
    best = -1e300; bi = 0; bj = 0
    cur = -1e300; ci = 0
    for k in range(nmax):
        v = u[k] * u[k] - base2
        if cur < 0.0:
            cur = v; ci = k
        else:
            cur += v
        if cur > best:
            best = cur; bi = ci; bj = k
    return best, bi, bj


@njit(cache=True)
def psi_B(u, nmax):
    """Constructor B's Psi = max_{i<=j} [sum_{k=i}^j u_k(u_k-1) - u_{j+1}/2] (j+1 < nmax)."""
    best = -1e300
    cur = -1e300
    for j in range(nmax - 1):
        v = u[j] * (u[j] - 1.0)
        if cur < 0.0:
            cur = v
        else:
            cur += v
        # cur = best sum ending at j (Kadane on density u(u-1))
        val = cur - 0.5 * u[j + 1]
        if val > best:
            best = val
    return best


def front_data(N, L1=0, val=1.0):
    u = np.zeros(N)
    u[:L1] = val
    return u
