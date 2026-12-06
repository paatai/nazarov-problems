"""Core tools (constructor B) for Nazarov's chain
    u_0' = f - u_0 u_1,  u_j' = u_{j-1}^2 - u_j u_{j+1}  (j >= 1),
written with the virtual site u_{-1} = sqrt(f).  Array u[0..N-1]; right closure u_N := u_{N-1}
(transparent for constants; runs are long enough that nothing reaches the end anyway).

Excess functional  S(t) = max_{0<=i<=j} sum_{k=i}^j (u_k^2 - 1)  (Kadane, with argmax window).
Its upper Dini derivative at a maximizing window (i,j) is  2 u_{i-1}^2 u_i - 2 u_j^2 u_{j+1}.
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
def kadane(u, nmax, base2):
    """max_{i<=j<nmax} sum_{k=i}^j (u_k^2 - base2); returns (value, i, j). Empty window not allowed."""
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
def window_rate(u, s, i, j):
    """d/dt of sum_{k=i}^j u_k^2 : 2 u_{i-1}^2 u_i - 2 u_j^2 u_{j+1} (u_{-1}=s)."""
    um1 = s if i == 0 else u[i - 1]
    return 2.0 * um1 * um1 * u[i] - 2.0 * u[j] * u[j] * u[j + 1]


@njit(cache=True)
def run_track(u0, svals, dt, nmax, every):
    """Integrate with u_{-1}=svals[n] on step n. Every `every` steps record
    t, S, i, j, rate_left, rate_right, max u. Returns (u_final, records)."""
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    ns = svals.shape[0]
    nrec = ns // every + 1
    rec = np.zeros((nrec, 7))
    r = 0
    for n in range(ns + 1):
        if n % every == 0 and r < nrec:
            S, i, j = kadane(u, nmax, 1.0)
            s = svals[min(n, ns - 1)]
            um1 = s if i == 0 else u[i - 1]
            rec[r, 0] = n * dt; rec[r, 1] = S; rec[r, 2] = i; rec[r, 3] = j
            rec[r, 4] = 2.0 * um1 * um1 * u[i]
            rec[r, 5] = 2.0 * u[j] * u[j] * u[j + 1]
            rec[r, 6] = u[:nmax].max()
            r += 1
        if n < ns:
            rk4_step(u, svals[n], dt, k1, k2, k3, k4, tmp)
    return u, rec


@njit(cache=True)
def run_snaps(u0, svals, dt, every):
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
