"""Hostile audit E, evidence only: independent computation of sup_y p_2(x, y) for |x| = r0 (exact angular-mode sum).

p_2(x, r e^{i theta_x}) = (1/2pi) sum_{l in Z} D^(l)_2(r0, r) = sup_theta p_2(x, r e^{i theta}),
D^(l)_t(r0, r) = E_{r0}[e^{-l^2 A_t}; R_t in dr]/(r dr).
Discretisation (different from blind D's code): vertex-centred finite volumes in mass variables U_i, Scharfetter-Gummel
conductances (log m linear on each edge), trapezoidal lumped masses, BDF2 in time (one backward-Euler start step).
One thread. Usage: python3 peaks_bdf2.py GAMMA DT r0_1 r0_2 ...
"""
import sys
import time
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu

R1 = 2 ** -0.5


def H(r, g):
    r = np.asarray(r, float)
    return np.where(r < R1, g / 8 * (1 - np.log(2)), np.where(r < 1, g / 4 * (np.log(r) + 1 - r ** 2), -g / 4 * np.log(r)))


def grid(g, rmax):
    hl = min(0.002, 0.04 / np.sqrt(g))
    pts = [np.linspace(5e-3, 0.6, 120), np.arange(0.6, 1.25, hl), np.arange(1.25, 4.0, 0.008), np.arange(4.0, rmax, 0.03)]
    return np.unique(np.concatenate(pts))


def generator(g, r):
    lm = np.log(r) + H(r, g)
    h = np.diff(r)
    dl = np.diff(lm)
    fac = np.where(np.abs(dl) > 1e-10, -np.expm1(-dl) / np.where(np.abs(dl) > 1e-10, dl, 1.0), 1 - dl / 2)
    logc = -(np.log(h) - lm[:-1] + np.log(fac))          # log conductance
    half = np.zeros(len(r))
    half[:-1] += h / 2
    half[1:] += h / 2
    logM = lm + np.log(half)
    up = np.exp(logc - logM[1:])     # coefficient of U_{i+1} in dU_i
    lo = np.exp(logc - logM[:-1])    # coefficient of U_i in dU_{i+1}
    d = np.zeros(len(r))
    d[:-1] -= np.exp(logc - logM[:-1])
    d[1:] -= np.exp(logc - logM[1:])
    rdr = r * half                    # int r dr over the dual cell
    return lo, d, up, rdr


def main():
    g = float(sys.argv[1])
    dt = float(sys.argv[2])
    r0s = np.array([float(v) for v in sys.argv[3:]])
    r = grid(g, r0s.max() + 8)
    N = len(r)
    lo, d0, up, rdr = generator(g, r)
    js = [int(np.argmin(np.abs(r - x))) for x in r0s]
    nst = int(round(2.0 / dt))
    S = np.zeros((N, len(js)))
    t0 = time.time()
    for l in range(3000):
        G = diags([lo, d0 - l * l / r ** 2, up], [-1, 0, 1], format="csc")
        I = diags([np.ones(N)], [0], format="csc")
        be = splu((I - dt * G).tocsc())
        bd = splu((I - (2 * dt / 3) * G).tocsc())
        U0 = np.zeros((N, len(js)))
        U0[js, np.arange(len(js))] = 1.0
        U1 = be.solve(U0)
        for _ in range(nst - 1):
            U0, U1 = U1, bd.solve((4 * U1 - U0) / 3)
        w = 1.0 if l == 0 else 2.0
        dens = w * U1 / rdr[:, None]
        S += dens
        rel = (dens.max(0) / S.max(0)).max()
        if l % 20 == 0:
            print(f"#   l={l} rel={rel:.2e} ({time.time() - t0:.0f}s)", flush=True)
        if l > 0 and rel < 1e-7:
            break
    print(f"# gamma={g:g} dt={dt:g} N={N} modes={l + 1}")
    print("#     r0   sup_y p_2   r_argmax   /g^(1/2)   /(g^(1/2) log g)")
    best = 0
    for k, x in enumerate(r0s):
        p = S[:, k] / (2 * np.pi)
        sel = r > 0.3
        i = np.argmax(p[sel])
        best = max(best, p[sel][i])
        print(f"{x:8.3f} {p[sel][i]:11.4f} {r[sel][i]:9.4f} {p[sel][i] / g ** 0.5:9.4f} {p[sel][i] / (g ** 0.5 * np.log(g)):10.5f}",
              flush=True)
    print(f"# max over r0: {best:.4f}  /g^(1/2) = {best / g ** 0.5:.4f}")


if __name__ == "__main__":
    main()
