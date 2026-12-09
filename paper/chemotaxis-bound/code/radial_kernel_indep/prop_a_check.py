"""Hostile audit B: numerical test of Proposition A,
    sup_{t>=1} E_{r0}[(t - tau)^{-1/2}; tau < t] <= 25 gamma^{1/4},  tau = hitting time of r1.
For r0 > 1, tau = tau_1 + sigma' (independent). We compute
  * the density of tau_1 for every start z0 = r0^2 at once, from the backward equation of z = R^2 on [1, Zmax]:
    du/dt = 4 z u_zz - nu u_z, u(t,1) = 1, nu = gamma/2 - 4 (geometric grid in z, Peclet <= 0.5, BDF2);
  * the density f_1 of sigma' with hitting_check.run (rim chain);
  * G(v) = int_0^v (v-w)^{-1/2} f_1(w) dw by product integration, and E[G(t - tau_1)].
Usage: python prop_a_check.py"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.signal import fftconvolve
from hitting_check import run, build

r1 = 2 ** -0.5


def tau1_density(g, z0s, tmax, dt, eps_fac=2.0):
    nu = g / 2 - 4
    eps = eps_fac / nu
    Zmax = 1.6 * max(z0s) + 50
    z = [1.0]
    while z[-1] < Zmax:
        z.append(z[-1] * (1 + eps) if z[-1] > 1 / eps else z[-1] + 1.0 * eps * max(z[-1], 1))
    z = np.array(z)
    logmu = -(g / 8) * np.log(z)            # speed density mu(z) = z^{-gamma/8}
    logp = np.log(4 * z) + logmu            # p = 4 z mu
    hs = np.diff(z)
    logc = 0.5 * (logp[1:] + logp[:-1]) - np.log(hs)
    w = np.empty_like(z)
    w[1:-1] = 0.5 * (z[2:] - z[:-2])
    w[0] = 0.5 * hs[0]
    w[-1] = 0.5 * hs[-1]
    logM = logmu + np.log(w)
    up = np.exp(logc - logM[:-1])
    dn = np.exp(logc - logM[1:])
    N = len(z)
    n = N - 1
    main = np.zeros(n)
    lower = np.zeros(n - 1)
    upper = np.zeros(n - 1)
    for k in range(n):
        i = k + 1
        main[k] -= dn[i - 1]
        if i - 1 >= 1:
            lower[k - 1] = dn[i - 1]
        if i <= N - 2:
            main[k] -= up[i]
            upper[k] = up[i]
    L = sp.diags([lower, main, upper], [-1, 0, 1], format="csc")
    bvec = np.zeros(n)
    bvec[0] = dn[0]
    I = sp.identity(n, format="csc")
    lu1 = spla.splu((I - dt * L).tocsc())
    lu2 = spla.splu((I - (2 / 3) * dt * L).tocsc())
    idx = [int(np.argmin(abs(z[1:] - z0))) for z0 in z0s]
    u_prev = np.zeros(n)
    u = lu1.solve(u_prev + dt * bvec)
    ts = [dt]
    F = [(L @ u + bvec)[idx]]
    t = dt
    for _ in range(int(round(tmax / dt)) - 1):
        u_new = lu2.solve((4 * u - u_prev) / 3 + (2 / 3) * dt * bvec)
        u_prev, u = u, u_new
        t += dt
        ts.append(t)
        F.append((L @ u + bvec)[idx])
    return np.array(ts), np.array(F), z[1:][idx], N


def half_integral(f, dw, vc, vmax, nfar=4000):
    """G(v) = int_0^v (v - w)^{-1/2} f(w) dw for f given at w_j = j*dw (support inside [0, vc)).
    v <= vc: product integration (f piecewise constant on cells), FFT convolution;
    v > vc: plain quadrature (kernel smooth there). Returns (vgrid, G)."""
    nv = int(vc / dw) + 1
    fe = np.zeros(nv)
    fe[:min(nv, len(f))] = f[:min(nv, len(f))]
    m = np.arange(nv)
    lo = np.maximum(m - 0.5, 0) * dw
    hi = (m + 0.5) * dw
    a = 2 * (np.sqrt(hi) - np.sqrt(lo))
    Gn = fftconvolve(fe, a)[:nv]
    vn = m * dw
    vf = np.linspace(vc, vmax, nfar)[1:]
    ws = (np.arange(len(f)) * dw)[::10]
    fs = f[::10] * dw * 10
    Gf = np.array([np.sum((v - ws) ** -0.5 * fs) for v in vf])
    return np.concatenate((vn, vf)), np.concatenate((Gn, Gf))


if __name__ == "__main__":
    for g in (1000.0, 1e4):
        nu = g / 2 - 4
        # f_1 on a fine uniform grid
        fine, coarse, dt1 = 0.01, 0.05, 2e-3 / g
        tmax1 = 30 * np.log(g) / g
        r0g, _, _, _ = build(g, fine, coarse)
        i1 = int(np.argmin(abs(r0g - 1.0)))
        _, _, _, T1, F1 = run(g, fine, coarse, tmax1, dt1, [], i1 - 1)
        f1 = np.concatenate(([0.0, 0.0], F1))   # f_1 at w = 0, dt1, 2 dt1, ...
        Ts = [0.5, 0.8, 1.0, 1.2, 2.0]
        z0s = [1 + nu * T for T in Ts]
        sd = 2 * np.sqrt(2) / np.sqrt(g)
        dt = sd / 200
        ts, F, zz, N = tau1_density(g, z0s, 1.0 + 2.0 * max(Ts) + 0.5, dt)
        vc = 1.5 * tmax1
        vmax = 1.0 + 2.0 * max(Ts) + 0.5
        vgrid, G = half_integral(f1, dt1, vc, vmax)
        print(f"gamma={g:7.0f}: z-grid N={N}, rim grid N={len(r0g)}, mass(f_1)={np.trapezoid(F1, T1):.5f}, "
              f"max G = {G.max():.2f} (vs (E sigma')^-1/2 = {(np.trapezoid(T1 * F1, T1)) ** -0.5:.2f}), gamma^(1/4)={g ** 0.25:.3f}")
        for k, T in enumerate(Ts):
            ftau = F[:, k]
            mass = np.trapezoid(ftau, ts)
            mean = np.trapezoid(ts * ftau, ts) / mass
            sdev = np.sqrt(np.trapezoid((ts - mean) ** 2 * ftau, ts) / mass)
            best = (0.0, None)
            best1 = 0.0
            for t in np.linspace(1.0, max(1.0, mean + 6 * sdev), 400):
                # E[G(t - tau_1)] = int G(t - w1) f_tau1(w1) dw1
                v = t - ts
                Gv = np.interp(v, vgrid, G, left=0.0, right=0.0)
                val = np.trapezoid(Gv * ftau, ts)
                if val > best[0]:
                    best = (val, t)
                # tau_1 alone (sigma' = 0), for comparison
                vv = np.where(v > 0, v, np.inf)
                best1 = max(best1, np.trapezoid(np.where(v > 2 * dt, vv ** -0.5, 0.0) * ftau, ts))
            print(f"   T={T:4.1f} (z0={zz[k]:.1f}): mass={mass:.5f} mean tau_1={mean:.4f} sd={sdev:.4f} (Lemma 3.1 sd ~ {sd * T:.4f});"
                  f" sup_t>=1 E[(t-tau)^-1/2] = {best[0]:.3f} = {best[0] / g ** 0.25:.3f} g^1/4 at t={best[1]:.4f}"
                  f"  [claim <= 25 g^1/4; tau_1 alone: {best1 / g ** 0.25:.3f} g^1/4]")
