"""D04: optimize the weight for the Z-energy (integrated self-shift difference).
log rho_j = phi(x_j) - p (log u_j + log w_j),  x_j = j - 2t,
phi piecewise linear on knots X (values free), slope -k1 left of X[0], +k2 right of X[-1].
Objective: max over phases t in [t0, t0+1/2] of lambda_max(N(t)), N = normalized tridiagonal form.
Usage: python3 d04_zopt.py [t0] [fixed_p]   (importable: the optimization runs only under __main__)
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


def prep_state(u, w, g, t, umin=1e-150):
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


def prep(n, umin=1e-150):
    return prep_state(U[n, :-1].copy(), U[n + k, 1:].copy(), U[n + k, 0] ** 2, n * h, umin)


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


def matrix(P, vals, k1, k2, p):
    phi, dphi = phi_eval(P["x"], vals, k1, k2)
    u, w = P["u"], P["w"]
    logrho = phi - p * (np.log(u) + np.log(w))
    rdot = -2 * dphi - p * (P["ud"] / u + P["wd"] / w)
    diag = 0.5 * rdot - (P["a"] - P["b"])
    Dl = logrho[1:] - logrho[:-1]
    off = 0.5 * (np.exp(Dl / 2) * P["a"][1:] - np.exp(-Dl / 2) * P["b"][:-1])
    return diag, off, logrho


def maxeig(P, vals, k1, k2, p):
    diag, off, _ = matrix(P, vals, k1, k2, p)
    m = len(diag)
    ev, vec = eigh_tridiagonal(diag, off, select="i", select_range=(m - 1, m - 1))
    return ev[0], vec[:, 0]


def run_opt(t0=30.0, fixed_p=None, ntrials=4, seed=0):
    phases = [prep(n) for n in range(int(round(t0 / h)), int(round((t0 + 0.5) / h)), 2)]

    def unpack(z):
        vals = z[:len(X)]
        k1, k2 = z[len(X)], z[len(X) + 1]
        p = fixed_p if fixed_p is not None else z[len(X) + 2]
        return vals, k1, k2, p

    def objective(z, soft=30.0):
        vals, k1, k2, p = unpack(z)
        evs = np.array([maxeig(P, vals, k1, k2, p)[0] for P in phases])
        if not np.all(np.isfinite(evs)):
            return 1e6
        m = evs.max()
        return m + np.log(np.sum(np.exp(soft * (evs - m)))) / soft

    rng = np.random.default_rng(seed)
    best = None
    for trial in range(ntrials):
        p0 = 1.35 if fixed_p is None else fixed_p
        z0 = np.concatenate([0.3 * np.abs(X + 3.0) * (1 + 0.1 * rng.standard_normal(len(X))), [0.3, 0.3]])
        if fixed_p is None:
            z0 = np.concatenate([z0, [p0]])
        res = minimize(objective, z0, method="Nelder-Mead", options=dict(maxiter=6000, maxfev=6000, xatol=1e-6, fatol=1e-8))
        res = minimize(objective, res.x, method="Powell", options=dict(maxiter=20000, xtol=1e-6, ftol=1e-9))
        vals, k1, k2, p = unpack(res.x)
        hard = max(maxeig(P, vals, k1, k2, p)[0] for P in phases)
        print(f"trial {trial}: soft {res.fun: .5f} hard max eig {hard: .5f}  k1={k1:.3f} k2={k2:.3f} p={p:.3f}", flush=True)
        if best is None or hard < best[0]:
            best = (hard, np.concatenate([vals, [k1, k2, p]]))
    return best


if __name__ == "__main__":
    t0 = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    fixed_p = float(sys.argv[2]) if len(sys.argv) > 2 else None
    hard, z = run_opt(t0, fixed_p)
    print("BEST hard max eig over phases:", f"{hard:.5f}")
    print("phi knots:", np.round(z[:len(X)] - z[:len(X)].min(), 3).tolist())
    print("k1,k2,p:", np.round(z[len(X):], 4).tolist())
    tag = "" if fixed_p is None else f"_p{fixed_p:g}"
    np.save(f"d04_best_weight{tag}.npy", z)
