"""N2 (evidence only): half-time tau_C of the radial nonlinear system (1.4).

rho_1 radial, cell masses M1_i; rho_2 = theta*eta initially (eta = 1 on B_1, smooth cutoff on [1, 1.05]).
Drift of rho_1: grad Phi, d_r Phi(r) = -(chi/(2 pi r)) * (mass of rho_2 inside r)  (Newton).
Radial mass density m = 2 pi r rho_1 obeys m_t = (m_r - V' m)_r - eps rho_2 m with V = log r + Phi.
Scharfetter-Gummel fluxes, implicit Euler for rho_1 (reaction implicit), then rho_2 <- rho_2 exp(-eps rho_1 dt).
Parameters: theta = 1, chi = gamma, eps = 1 (so chi*gamma/eps = gamma^2 >= 1), M_0 = B*gamma,
rho_1(.,0) with radial mass density proportional to sin^2 on [L/2, L].
Prints tau_C, tau_C*gamma/L^2 and log(gamma).
"""
import sys
import numpy as np
from scipy.linalg import solve_banded


def bern(x):
    x = np.asarray(x, float)
    out = np.empty_like(x)
    small = np.abs(x) < 1e-8
    out[small] = 1 - x[small] / 2
    xs = x[~small]
    out[~small] = xs / np.expm1(xs)
    return out


def eta_fun(r):
    s = np.clip((1.05 - r) / 0.05, 0, 1)
    sm = s * s * (3 - 2 * s)
    return np.where(r <= 1, 1.0, sm)


def make_grid(g, L):
    w = 0.05 * g ** -0.5
    faces = [0.0]
    r = 0.0
    Rmax = 1.5 * L
    while r < Rmax:
        if r < 0.4:
            h = 0.01
        elif r < 1.1:
            h = min(0.002, max(w, 0.0005))
        elif r < 2.0:
            h = 0.004
        else:
            h = min(0.02, 0.004 + 0.01 * (r - 2.0))
        r += h
        faces.append(r)
    f = np.array(faces)
    for x in (0.5, 1.0, 1.05, L / 2, L):
        k = np.argmin(np.abs(f - x))
        f[k] = x
    return np.unique(f)


def run(g, L, B=20.0, nsteps_est=6000):
    theta, chi, eps = 1.0, float(g), 1.0
    M0 = B * g
    f = make_grid(g, L)
    c = 0.5 * (f[1:] + f[:-1])
    dr = np.diff(f)
    area = 2 * np.pi * c * dr
    n = len(c)
    rho2 = theta * eta_fun(c)
    m1 = np.where((c > L / 2) & (c < L), np.sin(np.pi * (c - L / 2) / (L / 2)) ** 2, 0.0)
    M1 = m1 * dr
    M1 *= M0 / M1.sum()
    D_target = np.pi * theta / 2
    rho2_0_mass = (rho2 * area).sum()
    tau_est = 0.5 * L ** 2 / g
    dt = tau_est / nsteps_est
    t = 0.0
    D_prev = 0.0
    h = np.diff(c)
    ff = f[1:-1]  # interior faces between cells i and i+1
    while t < 20 * tau_est + 5:
        m2_inside = np.concatenate(([0.0], np.cumsum(rho2 * area)))[1:-1]  # mass inside interior faces
        dPhi = -(chi / (2 * np.pi * ff)) * m2_inside
        dV = np.log(c[1:] / c[:-1]) + dPhi * h
        Bp = bern(-dV) / h
        Bm = bern(dV) / h
        diag = np.zeros(n)
        up = np.zeros(n)
        lo = np.zeros(n)
        diag[:-1] += Bp / dr[:-1]
        up[1:] += -Bm / dr[1:]
        diag[1:] += Bm / dr[1:]
        lo[:-1] += -Bp / dr[:-1]
        ab = np.zeros((3, n))
        ab[0, 1:] = dt * up[1:]
        ab[1, :] = 1 + dt * (diag + eps * rho2)
        ab[2, :-1] = dt * lo[:-1]
        M1 = solve_banded((1, 1), ab, M1)
        rho1 = M1 / area
        rho2 = rho2 * np.exp(-eps * rho1 * dt)
        t += dt
        D = rho2_0_mass - (rho2 * area).sum()
        if D >= D_target:
            return t - dt + dt * (D_target - D_prev) / (D - D_prev), n, dt
        D_prev = D
    return np.inf, n, dt


if __name__ == "__main__":
    Ls = [8.0, 16.0]
    gs = [64, 128, 256, 512, 1024]
    if len(sys.argv) > 1:
        gs = [int(x) for x in sys.argv[1:]]
    print("    L  gamma   tau_C      tau_C*gamma/L^2   log(gamma)   cells    dt")
    for L in Ls:
        for g in gs:
            tau, n, dt = run(g, L)
            print(f"{L:5.0f}  {g:5d}  {tau:.5f}   {tau * g / L ** 2:.4f}           {np.log(g):.3f}"
                  f"      {n}  {dt:.2e}", flush=True)
