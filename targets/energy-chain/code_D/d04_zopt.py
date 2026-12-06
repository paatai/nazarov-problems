"""D04: optimize the weight for the Z-energy (integrated self-shift difference).
log rho_j = phi(x_j) - p (log u_j + log w_j),  x_j = j - 2t,
phi piecewise linear on knots X (values free), slope -k1 left of X[0], +k2 right of X[-1].
Objective: max over phases t in [t0, t0+1/2] of lambda_max(N(t)), N = normalized tridiagonal form.
"""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
from coreD import run_snaps_const

T = 40.0
dt = 0.0025
every = 4
N = int(3.2 * T) + 140
nsteps = int(round((T + 0.5) / dt))
U = run_snaps_const(np.zeros(N), 1.0, dt, nsteps, every)
h = every * dt
k = int(round(0.5 / h))
X = np.arange(-10.0, 6.0, 1.0)


def prep(n, umin=1e-150):
    t = n * h
    u = U[n, :-1].copy()
    w = U[n + k, 1:].copy()
    g = U[n + k, 0] ** 2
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
    return dict(t=t, u=u[sl], w=w[sl], a=a[sl], b=b[sl], ud=ud[sl], wd=wd[sl], x=np.arange(J + 1) - 2 * t)


def phi_eval(x, vals, k1, k2):
    phi = np.interp(x, X, vals)
    dphi = np.zeros_like(x)
    idx = np.clip(np.searchsorted(X, x) - 1, 0, len(X) - 2)
    slopes = np.diff(vals) / np.diff(X)
    inside = (x >= X[0]) & (x <= X[-1])
    dphi[inside] = slopes[idx[inside]]
    left = x < X[0]; right = x > X[-1]
    phi[left] = vals[0] - k1 * (x[left] - X[0])
    dphi[left] = -k1
    phi[right] = vals[-1] + k2 * (x[right] - X[-1])
    dphi[right] = k2
    return phi, dphi


def maxeig(P, vals, k1, k2, p):
    phi, dphi = phi_eval(P["x"], vals, k1, k2)
    u, w = P["u"], P["w"]
    logrho = phi - p * (np.log(u) + np.log(w))
    rdot = -2 * dphi - p * (P["ud"] / u + P["wd"] / w)
    diag = 0.5 * rdot - (P["a"] - P["b"])
    Dl = logrho[1:] - logrho[:-1]
    off = 0.5 * (np.exp(Dl / 2) * P["a"][1:] - np.exp(-Dl / 2) * P["b"][:-1])
    m = len(diag)
    ev, vec = eigh_tridiagonal(diag, off, select="i", select_range=(m - 1, m - 1))
    return ev[0], vec[:, 0]


t0 = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
phases = [prep(n) for n in range(int(round(t0 / h)), int(round((t0 + 0.5) / h)), 2)]


def objective(z, soft=30.0):
    vals = z[:len(X)]
    k1, k2, p = z[len(X)], z[len(X) + 1], z[len(X) + 2]
    evs = np.array([maxeig(P, vals, k1, k2, p)[0] for P in phases])
    return np.log(np.sum(np.exp(soft * evs))) / soft


rng = np.random.default_rng(0)
best = None
for trial in range(6):
    p0 = [0.0, 0.5, 1.0, 1.5, 2.0, 1.0][trial]
    z0 = np.concatenate([0.3 * np.abs(X - (-3.0)) * (1 + 0.1 * rng.standard_normal(len(X))), [0.3, 0.3, p0]])
    res = minimize(objective, z0, method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000, xatol=1e-6, fatol=1e-8))
    res = minimize(objective, res.x, method="Powell", options=dict(maxiter=20000, xtol=1e-6, ftol=1e-9))
    vals = res.x[:len(X)]; k1, k2, p = res.x[len(X):]
    hard = max(maxeig(P, vals, k1, k2, p)[0] for P in phases)
    print(f"trial {trial}: p0={p0} -> soft {res.fun: .5f} hard max eig {hard: .5f}  k1={k1:.3f} k2={k2:.3f} p={p:.3f}")
    if best is None or hard < best[0]:
        best = (hard, res.x.copy())
hard, z = best
print("BEST hard max eig over phases:", f"{hard:.5f}")
print("phi knots:", np.round(z[:len(X)] - z[:len(X)].min(), 3).tolist())
print("k1,k2,p:", np.round(z[len(X):], 4).tolist())
np.save("d04_best_weight.npy", z)
