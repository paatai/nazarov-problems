"""Hostile audit B: end-to-end numerical test of Theorem P at the rim.
For r0 > 1 and target r1 (continuity of paths, strong Markov at tau = tau_{r1}):
    D_t(r0, r1) = int_0^t D_{t-s}(r1, r1) P_{r0}(tau in ds),   D_u(r1, r1) = e^{H(0)} q_u(r1, r1),
with tau = tau_1 + sigma'. Pieces: D_u(r1, r1) from the eigen-decomposition of kernel_check (its exact
cumulative integral A(u) = int_0^u D is used for product integration), the tau_1 density from
prop_a_check.tau1_density and the sigma' density from hitting_check.run.
Compares sup_{t>=1} D_t(r0, r1)/(2 pi) with Theorem P (rim step: (40 + 212.5 g^{1/4})/(2 pi); stated: 320 + 34 g^{1/4}).
Usage: python e2e_check.py"""
import numpy as np
from scipy.signal import fftconvolve
from kernel_check import grid, Hrel
from hitting_check import run, build
from prop_a_check import tau1_density

r1 = 2 ** -0.5


def rim_eigen(g, h0):
    r = grid(g, h0)
    logm = np.log(r) + Hrel(r, g)
    hs = np.diff(r)
    logc = 0.5 * (logm[1:] + logm[:-1]) - np.log(hs)
    w = np.empty_like(r)
    w[1:-1] = 0.5 * (r[2:] - r[:-2])
    w[0] = 0.5 * hs[0]
    w[-1] = 0.5 * hs[-1]
    logM = logm + np.log(w)
    off = np.exp(logc - 0.5 * (logM[1:] + logM[:-1]))
    diag = np.zeros_like(r)
    diag[:-1] -= np.exp(logc - logM[:-1])
    diag[1:] -= np.exp(logc - logM[1:])
    lam, U = np.linalg.eigh(np.diag(diag) + np.diag(off, 1) + np.diag(off, -1))
    i = int(np.argmin(abs(r - r1)))
    return lam, U[i] ** 2 / np.exp(logM[i]), r[i], len(r)


def cumA(lam, c, u):
    u = np.asarray(u, float)[:, None]
    lam = np.minimum(lam, 0.0)[None, :]
    small = np.abs(lam) < 1e-12
    val = np.where(small, u, np.expm1(lam * u) / np.where(small, 1.0, lam))
    return val @ c


if __name__ == "__main__":
    for g in (1000.0, 1e4):
        lam, c, rr, Nk = rim_eigen(g, min(0.02 * g ** -0.5, 2e-3))
        nu = g / 2 - 4
        sd = 2 * np.sqrt(2) / np.sqrt(g)
        dt = sd / 400
        Ts = [0.8, 0.9, 1.0, 1.1, 1.2]
        ts, F, zz, Nz = tau1_density(g, [1 + nu * T for T in Ts], 1.6, dt)
        fine, coarse, dt1 = 0.01, 0.05, 2e-3 / g
        r0g, _, _, _ = build(g, fine, coarse)
        i1 = int(np.argmin(abs(r0g - 1.0)))
        _, _, _, T1, F1 = run(g, fine, coarse, 30 * np.log(g) / g, dt1, [], i1 - 1)
        # sigma' masses in cells [j dt - dt/2, j dt + dt/2]
        cell = np.floor(T1 / dt + 0.5).astype(int)
        P1 = np.bincount(cell, weights=F1 * dt1)
        n = len(ts)
        m = np.arange(n)
        Ah = cumA(lam, c, (m + 0.5) * dt)
        wts = np.empty(n)
        wts[0] = Ah[0]
        wts[1:] = np.diff(Ah)
        print(f"gamma={g:7.0f}: kernel grid N={Nk} (node {rr:.6f}), z-grid N={Nz}, mass(sigma')={P1.sum():.5f}, "
              f"D_u(r1,r1) at u=1e-3,1e-2,1: " + " ".join(f"{np.diff(cumA(lam, c, [u * 0.999, u * 1.001]))[0] / (0.002 * u):.3f}" for u in (1e-3, 1e-2, 1.0)))
        out = []
        for k, T in enumerate(Ts):
            ftau = fftconvolve(F[:, k], P1)[:n]          # density of tau at ts
            D = fftconvolve(ftau, wts)[:n]                # D_t(r0, r1) at ts
            sel = ts >= 1.0
            j = int(np.argmax(D[sel]))
            out.append((T, D[sel][j], ts[sel][j], np.trapezoid(ftau, ts)))
        for T, Dmax, tmax, mass in out:
            print(f"   T={T:3.1f}: mass(tau<=1.6)={mass:.4f}  sup_t>=1 D_t(r0,r1)/(2pi) = {Dmax / (2 * np.pi):.3f} "
                  f"= {Dmax / (2 * np.pi) / g ** 0.25:.4f} g^1/4  at t={tmax:.4f}")
        best = max(o[1] for o in out) / (2 * np.pi)
        print(f"   worst over these starts: {best:.3f}; Theorem P rim step bound (40+212.5 g^1/4)/2pi = "
              f"{(40 + 212.5 * g ** 0.25) / (2 * np.pi):.1f}; stated bound 320+34 g^1/4 = {320 + 34 * g ** 0.25:.1f}")
