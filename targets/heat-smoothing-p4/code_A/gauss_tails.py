# Curated by Paata Ivanisvili
# p = 4, Gauss space of dimension m = 1, 2, 3 (exact Gauss-Hermite quadrature).
# Minimize R(f) = E f^3 Lf / (d E f^4) over f with Hermite degrees in [d, D] (L He_a = a He_a).
# usage: python3 gauss_tails.py m d D restarts seed
import sys
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize

m, d, D, restarts, seed = (int(t) for t in sys.argv[1:6])
rng = np.random.default_rng(seed)
Q = 2 * D + 2
x, w = hermegauss(Q)
w = w / w.sum()
lw = np.log(np.maximum(w, 1e-320)) / 4
V = np.zeros((Q, D + 1))          # scaled values w^{1/4} h_a(x), h_a normalized
V[:, 0] = np.exp(lw)
if D >= 1:
    V[:, 1] = x * V[:, 0]
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
deg = np.arange(D + 1)
if m == 1:
    total = deg
elif m == 2:
    total = deg[:, None] + deg[None, :]
else:
    total = deg[:, None, None] + deg[None, :, None] + deg[None, None, :]
mask = (total >= d) & (total <= D)
nvar = int(mask.sum())


def synth(C):
    if m == 1:
        return V @ C
    if m == 2:
        return V @ C @ V.T
    t = np.tensordot(V, C, axes=(1, 0))
    t = np.tensordot(t, V, axes=(1, 1)).transpose(0, 2, 1)
    return np.tensordot(t, V, axes=(2, 1))


def adj(F):
    if m == 1:
        return V.T @ F
    if m == 2:
        return V.T @ F @ V
    t = np.tensordot(V, F, axes=(0, 0))
    t = np.tensordot(t, V, axes=(1, 0)).transpose(0, 2, 1)
    return np.tensordot(t, V, axes=(2, 0))


def fun(c):
    C = np.zeros(total.shape)
    C[mask] = c
    f = synth(C)
    g = synth(C * total)
    f3 = f ** 3
    A = float((f3 * g).sum())
    B = float((f3 * f).sum())
    dA = 3 * adj(f * f * g) + total * adj(f3)
    dB = 4 * adj(f3)
    R = A / (d * B)
    G = (dA / A - dB / B) * R
    return R, G[mask]


def ridge_start(tau):
    # tail part of exp(tau x_1) (coefficients tau^a/sqrt(a!)), in dimension m along the first axis
    c = np.zeros(total.shape)
    la = np.cumsum(np.log(np.maximum(deg, 1))) / 2
    v = np.exp(deg * np.log(tau) - la)
    if m == 1:
        c[:] = v
    elif m == 2:
        c[:, 0] = v
    else:
        c[:, 0, 0] = v
    c = c * mask
    c = c / np.sqrt((c ** 2).sum())
    return c[mask] + 1e-3 * rng.standard_normal(nvar) / np.sqrt(nvar)


starts = []
for r in range(restarts):
    s = np.exp(-rng.uniform(0.05, 0.6) * (total - d))
    starts.append(("random", (rng.standard_normal(total.shape) * s)[mask]))
for tau in np.sqrt(d) * np.array([0.35, 0.5, 0.65, 0.8, 1.0, 1.2]):
    starts.append(("ridge tau=%.2f" % tau, ridge_start(tau)))
best = None
for name, c0 in starts:
    c0 = c0 / np.linalg.norm(c0)
    res = minimize(fun, c0, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 6000, "maxcor": 20, "ftol": 1e-13, "gtol": 1e-10})
    if best is None or res.fun < best[0]:
        best = (res.fun, name, res.x)
C = np.zeros(total.shape)
C[mask] = best[2]
E2 = (C ** 2)
lev = [float(E2[total == j].sum() / E2.sum()) for j in range(d, D + 1)]
mean = sum(j * v for j, v in zip(range(d, D + 1), lev))
print("m=%d d=%d D=%d nvar=%d  inf R = %.6f  (start: %s)  L2 mean degree %.2f, top-level mass %.1e"
      % (m, d, D, nvar, best[0], best[1], mean, lev[-1]))
