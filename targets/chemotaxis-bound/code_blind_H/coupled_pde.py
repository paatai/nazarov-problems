"""Coupled radial simulation of system (1.4) (evidence for R1/R2 along true trajectories).

  d_t rho1 = div(grad rho1 - rho1 grad Phi) - eps rho1 rho2,  d_t rho2 = -eps rho1 rho2,
  Phi = chi (-Delta)^{-1} rho2, d_r Phi = -mu/r, mu(r) = (chi/2pi) int_{B_r} rho2.

Finite volumes in r (Scharfetter-Gummel fluxes, exact for the Gibbs state e^Phi), implicit Euler for rho1
(drift and rho2 lagged), exact exponential update for rho2.  theta = 1, chi = gamma.
eta = 1 on B_1, cosine ramp to 0 on [1, 1.1]; rho1(.,0) = M0 * normalised sin^2 bump on [L/2, L], L = 8.
Checks along the run (t + w <= tau_C):
  R1: (D(t+w)-D(t)) * gamma / ((1-exp(-eps w)) M(1/2,t)) >= 1 for w = gamma/4 (proved for gamma >= 200),
  R2 (evidence only, proof needs gamma >= 1e4): (D(t+1)-D(t)) * gamma / ((1-exp(-eps)) M(1/2,t))
      compared with 2.07/(1+log 2 gamma).
Run: python3 coupled_pde.py   (one thread; each case < 2 min)
"""
import sys
import time
import numpy as np
from scipy.linalg import solve_banded


def Bfun(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = np.abs(z) < 1e-8
    out[small] = 1 - z[small] / 2
    zs = z[~small]
    out[~small] = zs / np.expm1(zs)
    return out


def simulate(gamma, eps, M0, L=8.0, h1=None, t_end=800.0, out_every=0.1):
    chi = gamma
    if h1 is None:
        h1 = min(0.0025, 0.035 / np.sqrt(gamma))
    n1 = int(round(1.3 / h1))
    faces = list(np.linspace(0.0, n1 * h1, n1 + 1))
    h = h1
    while faces[-1] < 2 * L:
        h = min(h * 1.02, 0.04)
        faces.append(faces[-1] + h)
    f = np.array(faces)
    c = 0.5 * (f[1:] + f[:-1])
    V = np.pi * (f[1:] ** 2 - f[:-1] ** 2)
    n = len(c)
    eta = np.where(c <= 1, 1.0, np.where(c < 1.1, 0.5 * (1 + np.cos(np.pi * (c - 1) / 0.1)), 0.0))
    rho2 = eta.copy()
    bump = np.where((c > L / 2) & (c < L), np.sin(np.pi * (c - L / 2) / (L / 2)) ** 2, 0.0)
    rho1 = M0 * bump / np.sum(bump * V)
    rho2_0_mass = np.sum(rho2 * V)
    hk = c[1:] - c[:-1]                # distance between centers across interior faces f[1:-1]
    fk = f[1:-1]
    inner = c < 0.5 - 1e-12
    t = 0.0
    times, Ds, Ms, Mtot = [0.0], [0.0], [np.sum(rho1 * V * inner)], [np.sum(rho1 * V)]
    next_out = out_every
    tauC = None
    while t < t_end - 1e-12:
        dt = 0.002 if t < 2 else (0.01 if t < 20 else 0.02)
        mu_f = (chi / (2 * np.pi)) * np.concatenate([[0.0], np.cumsum(rho2 * V)])
        v = -mu_f[1:-1] / fk                # d_r Phi at interior faces
        z = v * hk
        Bp = Bfun(z); Bm = Bfun(-z)
        a_k = 2 * np.pi * fk / hk
        diag = V / dt + eps * V * rho2
        diag[:-1] += a_k * Bm               # outer face of cell i: +2pi f B(-vh)/h
        diag[1:] += a_k * Bp                # inner face of cell i: +2pi f B(vh)/h
        upper = -a_k * Bp                   # coefficient of rho_{i+1} in row i
        lower = -a_k * Bm                   # coefficient of rho_{i-1} in row i
        ab = np.zeros((3, n))
        ab[0, 1:] = upper
        ab[1, :] = diag
        ab[2, :-1] = lower
        rho1 = solve_banded((1, 1), ab, V * rho1 / dt)
        rho1 = np.maximum(rho1, 0.0)
        rho2 = rho2 * np.exp(-eps * dt * rho1)
        t += dt
        if t >= next_out - 1e-9:
            D = rho2_0_mass - np.sum(rho2 * V)
            times.append(t); Ds.append(D); Ms.append(np.sum(rho1 * V * inner)); Mtot.append(np.sum(rho1 * V))
            next_out += out_every
            if tauC is None and D >= np.pi / 2:
                tauC = t
                break
    return np.array(times), np.array(Ds), np.array(Ms), np.array(Mtot), tauC, rho2_0_mass


def analyse(gamma, eps, M0, t_end):
    t0 = time.time()
    T, D, M, Mt, tauC, m20 = simulate(gamma, eps, M0, t_end=t_end)
    el = time.time() - t0
    print(f"\n--- gamma={gamma:.0f}, eps={eps:g}, M0={M0:g}, eps*M0={eps * M0:g}: tau_C={tauC}, "
          f"||rho2(0)||_1/pi={m20 / np.pi:.4f}, run {el:.1f}s", flush=True)
    print(f"    mass balance max| ||rho1|| - (M0 - D) | / M0 = {np.max(np.abs(Mt - (M0 - D))) / M0:.2e}")
    for tt in [0.5, 1, 2, 5, 10, 20, 50, 100, 200, 400]:
        if tt <= T[-1]:
            i = np.searchsorted(T, tt - 1e-9)
            print(f"    t={T[i]:7.2f}  D={D[i]:.4f}  M(1/2,t)/M0={M[i] / M0:.4f}")
    Tend = tauC if tauC is not None else T[-1]
    for w, label, thr in [(gamma / 4, "R1 (w=gamma/4)", 1.0), (1.0, "R2 (w=1)", 2.07 / (1 + np.log(2 * gamma)))]:
        k = int(round(w / (T[1] - T[0])))
        ok = np.where(T + w <= Tend + 1e-9)[0]
        ok = ok[ok + k < len(T)]
        ok = ok[M[ok] > 1e-6 * M0]
        if len(ok) == 0:
            print(f"    {label}: no admissible t (tau_C too small)")
            continue
        ratio = (D[ok + k] - D[ok]) * gamma / ((1 - np.exp(-eps * w)) * M[ok])
        j = np.argmin(ratio)
        print(f"    {label}: min over {len(ok)} times t of gamma*(D(t+w)-D(t))/((1-e^-eps w)M(1/2,t)) = "
              f"{ratio[j]:.3f} at t={T[ok][j]:.2f}  (claimed lower bound {thr:.3f}); median {np.median(ratio):.3f}",
              flush=True)


if __name__ == "__main__":
    analyse(200.0, 1e-4, 200.0, t_end=900.0)
    analyse(200.0, 1e-3, 20.0, t_end=900.0)
    analyse(1000.0, 1e-4, 300.0, t_end=900.0)
