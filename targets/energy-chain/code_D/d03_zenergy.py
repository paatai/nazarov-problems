"""D03: weighted energy for the integrated self-shift difference Z.
d/dt (1/2) sum rho_j Z_j^2 = Z^T M Z (+ boundary source), M tridiagonal:
  M_jj     = rho_j'/2 - rho_j (a_j - b_j)
  M_j,j+1  = (rho_{j+1} a_{j+1} - rho_j b_j)/2
Normalized N = D^{-1/2} M D^{-1/2}, D = diag(rho).  Strict Lyapunov <=> max eig N < 0.
Weights: rho_j = exp(phi(j - 2t)) / (u_j w_j)   (state-dependent factor 1/(u w)),
phi(x) = kappa * sqrt(1 + (x - x0)^2)  (V-shaped log-weight).
"""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from coreD import run_snaps_const

T = 40.0
dt = 0.0025
every = 4
N = int(3.2 * T) + 140
nsteps = int(round((T + 0.5) / dt))
U = run_snaps_const(np.zeros(N), 1.0, dt, nsteps, every)
h = every * dt
k = int(round(0.5 / h))


def form_at(n, kappa, x0, umin=1e-150, weight="uw"):
    t = n * h
    u = U[n, :-1].copy()
    w = U[n + k, 1:].copy()
    g = U[n + k, 0] ** 2           # forcing of w
    J = np.where((u > umin) & (w > umin))[0].max()
    u = u[:J + 2]; w = w[:J + 2]
    a = u + w
    b = np.empty_like(a)
    b[0] = (1.0 + g) / a[0]
    b[1:] = (u[:-1] ** 2 + w[:-1] ** 2) / a[1:]
    ud = np.empty_like(u); wd = np.empty_like(w)
    ud[0] = 1.0 - u[0] * u[1]; wd[0] = g - w[0] * w[1]
    ud[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
    wd[1:-1] = w[:-2] ** 2 - w[1:-1] * w[2:]
    u = u[:J + 1]; w = w[:J + 1]; a = a[:J + 1]; b = b[:J + 1]; ud = ud[:J + 1]; wd = wd[:J + 1]
    x = np.arange(J + 1) - 2 * t
    phi = kappa * np.sqrt(1 + (x - x0) ** 2)
    dphi = kappa * (x - x0) / np.sqrt(1 + (x - x0) ** 2)
    if weight == "uw":
        logrho = phi - np.log(u) - np.log(w)
        rdot = -2 * dphi - ud / u - wd / w          # rho'/rho
    elif weight == "u2":
        logrho = phi - 2 * np.log(u)
        rdot = -2 * dphi - 2 * ud / u
    else:
        logrho = phi
        rdot = -2 * dphi
    diag = 0.5 * rdot - (a - b)
    Dl = logrho[1:] - logrho[:-1]
    off = 0.5 * (np.exp(Dl / 2) * a[1:] - np.exp(-Dl / 2) * b[:-1])
    ev, vec = eigh_tridiagonal(diag, off, select="i", select_range=(J, J))
    return ev[0], vec[:, 0], x, diag, off


if __name__ == "__main__":
    weight = sys.argv[1] if len(sys.argv) > 1 else "uw"
    best = None
    for kappa in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
        for x0 in (-4.0, -3.0, -2.0, -1.0, 0.0, 1.0):
            worst = -1e9
            for n in range(int(round(30 / h)), int(round(30.5 / h)) + 1, 2):
                ev, vec, x, d, o = form_at(n, kappa, x0, weight=weight)
                worst = max(worst, ev)
            print(f"weight={weight} kappa={kappa:.2f} x0={x0:5.1f}  max_t maxeig = {worst: .4f}")
            if best is None or worst < best[0]:
                best = (worst, kappa, x0)
    print("best", best)
    worst, kappa, x0 = best
    for n in range(int(round(30 / h)), int(round(30.5 / h)) + 1, 10):
        ev, vec, x, d, o = form_at(n, kappa, x0, weight=weight)
        i = np.abs(vec).argmax()
        print(f"t={n*h:.2f} maxeig={ev: .4f} eigvec peak at x={x[i]: .2f}; diag max={d.max(): .3f} at x={x[d.argmax()]: .2f}")
