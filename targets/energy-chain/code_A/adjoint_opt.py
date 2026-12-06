"""Projected gradient ascent (continuous adjoint) to maximize u_m(T) over initial data in [0,1]^N
and forcing f(t) in [0,1] (piecewise constant per time step).
usage: python3 adjoint_opt.py seed T m iters
"""
import numpy as np, sys
from numba import njit
from chain import run


@njit(cache=True)
def rhs(u, f, out):
    N = u.shape[0]
    out[0] = f - u[0] * u[1]
    for j in range(1, N - 1):
        out[j] = u[j - 1] * u[j - 1] - u[j] * u[j + 1]
    out[N - 1] = u[N - 2] * u[N - 2]


@njit(cache=True)
def adj_rhs(u, lam, out):
    # out = -(dF/du)^T lam  (so that lam' = out when integrating backward in time with dt<0 ... we return
    # g = (dF/du)^T lam; adjoint eq: lam' = -g)
    N = u.shape[0]
    for k in range(N):
        g = -lam[k] * (u[k + 1] if k + 1 < N else 0.0)
        if k + 1 < N:
            g += lam[k + 1] * 2.0 * u[k]
        if k >= 1:
            g += -lam[k - 1] * u[k - 1]
        out[k] = g


@njit(cache=True)
def forward_store(u0, fv, dt):
    N = u0.shape[0]; ns = fv.shape[0]
    U = np.empty((ns + 1, N)); U[0] = u0
    u = u0.copy(); k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    for n in range(ns):
        f = fv[n]
        rhs(u, f, k1)
        tmp[:] = u + 0.5 * dt * k1; rhs(tmp, f, k2)
        tmp[:] = u + 0.5 * dt * k2; rhs(tmp, f, k3)
        tmp[:] = u + dt * k3; rhs(tmp, f, k4)
        u += dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        U[n + 1] = u
    return U


@njit(cache=True)
def backward(U, dt, m):
    ns = U.shape[0] - 1; N = U.shape[1]
    lam = np.zeros(N); lam[m] = 1.0
    gf = np.empty(ns)
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N); um = np.empty(N)
    for n in range(ns - 1, -1, -1):
        # integrate lam' = -g(u, lam) from t_{n+1} down to t_n
        u1 = U[n + 1]; u0 = U[n]
        um[:] = 0.5 * (u0 + u1)
        adj_rhs(u1, lam, k1)
        tmp[:] = lam + 0.5 * dt * k1; adj_rhs(um, tmp, k2)
        tmp[:] = lam + 0.5 * dt * k2; adj_rhs(um, tmp, k3)
        tmp[:] = lam + dt * k3; adj_rhs(u0, tmp, k4)
        lamnew = lam + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        # gradient wrt f on step n: integral of lam_0 over step (trapezoid)
        gf[n] = 0.5 * (lam[0] + lamnew[0]) * dt
        lam[:] = lamnew
    return lam, gf


if __name__ == "__main__":
    seed = int(sys.argv[1]); T = float(sys.argv[2]); m = int(sys.argv[3]); iters = int(sys.argv[4])
    rng = np.random.default_rng(seed)
    dt = 0.02; ns = int(T / dt)
    N = m + int(3.0 * T) + 40
    u0 = rng.random(N) * (rng.random() < 0.5)
    fv = rng.random(ns)
    best = 0
    step0, stepf = 0.05, 2.0
    for it in range(iters):
        U = forward_store(u0, fv, dt)
        # objective: max over t of u_m(t)  -> pick time of max, truncate
        tm = np.argmax(U[:, m])
        val = U[tm, m]
        if tm == 0:
            tm = ns
        lam, gf = backward(U[: tm + 1], dt, m)
        gfull = np.zeros(ns); gfull[:tm] = gf
        u0 = np.clip(u0 + step0 * lam / (np.abs(lam).max() + 1e-12), 0, 1)
        fv = np.clip(fv + stepf * gfull / (np.abs(gfull).max() + 1e-12) * 0.05, 0, 1)
        if val > best:
            best = val
        if it % 20 == 0:
            print(it, round(val, 5), "tmax", tm * dt, flush=True)
    # verify with independent integrator at smaller dt
    dt2 = 0.005; ns2 = int(T / dt2)
    f2 = np.repeat(fv, int(round(dt / dt2)))[:ns2]
    u, sm, gm = run(u0, f2, dt2, 10 ** 9)
    print("final verified max over sites<=m+5:", sm[: m + 6].max(), "site", np.argmax(sm[: m + 6]))
    np.savez(f"adj_{seed}_{m}_{int(T)}.npz", u0=u0, fv=fv, dt=dt)
    print("u0 first 60:", np.round(u0[:60], 2).tolist())
    fb = fv.reshape(-1, 25).mean(axis=1)
    print("f block means (0.5 time units):", np.round(fb, 2).tolist())
