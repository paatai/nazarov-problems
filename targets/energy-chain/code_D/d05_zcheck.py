"""D05: robustness checks of the optimized Z-energy weight (from d04_best_weight.npy).
(a) all snapshot phases (spacing 0.01) on [t0, t0+1/2] for several t0;
(b) truncation threshold umin;
(c) random relative perturbations of (u, w) (the matrix is evaluated at perturbed states,
    with u', w' recomputed from the chain equations at the perturbed states).
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import d04_zopt as Z

z = np.load("d04_best_weight.npy")
nX = len(Z.X)
vals, k1, k2, p = z[:nX], z[nX], z[nX + 1], z[nX + 2]
h, k, U = Z.h, Z.k, Z.U


def maxeig_state(u, w, g, t, umin):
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
    sl = slice(0, J + 1)
    P = dict(u=u[sl], w=w[sl], a=a[sl], b=b[sl], ud=ud[sl], wd=wd[sl], x=np.arange(J + 1) - 2 * t)
    return Z.maxeig(P, vals, k1, k2, p)


for t0 in (15.0, 20.0, 25.0, 30.0, 35.0):
    for umin in (1e-100, 1e-150, 1e-250):
        worst = -1e9
        for n in range(int(round(t0 / h)), int(round((t0 + 0.5) / h)) + 1):
            u = U[n, :-1]; w = U[n + k, 1:]; g = U[n + k, 0] ** 2
            ev, _ = maxeig_state(u, w, g, n * h, umin)
            worst = max(worst, ev)
        print(f"t0={t0:5.1f} umin={umin:.0e}: max over 51 phases of max eig = {worst: .5f}")

rng = np.random.default_rng(1)
t0 = 30.0
for eta in (1e-4, 1e-3, 1e-2, 3e-2, 1e-1):
    worst = -1e9
    for trial in range(40):
        n = int(round(t0 / h)) + rng.integers(0, 51)
        u = U[n, :-1] * (1 + eta * rng.uniform(-1, 1, U.shape[1] - 1))
        w = U[n + k, 1:] * (1 + eta * rng.uniform(-1, 1, U.shape[1] - 1))
        g = U[n + k, 0] ** 2
        ev, _ = maxeig_state(u, w, g, n * h, 1e-150)
        worst = max(worst, ev)
    print(f"relative perturbation eta={eta:.0e}: worst max eig over 40 trials = {worst: .5f}")
