"""D06: Z-energy over sites j >= 1 with weight rho_j = exp(phi(x_j)) * (u_j + w_j)^(-q), x_j = j - 2t.
Matrix (normalized by sqrt(rho_i rho_j)), j >= 1:
  N_jj      = -phi'(x_j) - (q/2) (u_j' + w_j')/a_j - a_j + b_j
  N_{j,j+1} = (exp(D/2) a_{j+1} - exp(-D/2) b_j)/2,   D = log rho_{j+1} - log rho_j.
Z_0 enters only as the forcing rho_1 a_1 Z_0 Z_1.
phi piecewise linear on knots X, slope -k1 (k1 = K1MAX*sigmoid) left of X[0], +k2 right of X[-1].
Usage: python3 d06_zq.py t0 [fixed_q]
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
K1MAX = 0.45


def prep_state(u, w, g, t, umin=1e-250):
    J = np.where((u > umin) & (w > umin))[0].max()
    u = u[:J + 2].copy(); w = w[:J + 2].copy()
    a = u + w
    b = np.empty_like(a)
    b[0] = (1.0 + g) / a[0]
    b[1:] = (u[:-1] ** 2 + w[:-1] ** 2) / a[1:]
    ud = np.empty_like(u); wd = np.empty_like(w)
    ud[0] = 1.0 - u[0] * u[1]; wd[0] = g - w[0] * w[1]
    ud[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
    wd[1:-1] = w[:-2] ** 2 - w[1:-1] * w[2:]
    sl = slice(1, J + 1)
    return dict(t=t, u=u[sl], w=w[sl], a=a[sl], b=b[sl], ud=ud[sl], wd=wd[sl],
                x=np.arange(1, J + 1) - 2 * t)


def prep(n, umin=1e-250):
    return prep_state(U[n, :-1], U[n + k, 1:], U[n + k, 0] ** 2, n * h, umin)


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


def matrix(P, vals, k1, k2, q):
    phi, dphi = phi_eval(P["x"], vals, k1, k2)
    a, b = P["a"], P["b"]
    logrho = phi - q * np.log(a)
    diag = -dphi - 0.5 * q * (P["ud"] + P["wd"]) / a - a + b
    Dl = logrho[1:] - logrho[:-1]
    off = 0.5 * (np.exp(Dl / 2) * a[1:] - np.exp(-Dl / 2) * b[:-1])
    return diag, off, logrho


def maxeig(P, vals, k1, k2, q):
    diag, off, _ = matrix(P, vals, k1, k2, q)
    m = len(diag)
    ev, vec = eigh_tridiagonal(diag, off, select="i", select_range=(m - 1, m - 1))
    return ev[0], vec[:, 0]


def unpack(z, fixed_q):
    vals = z[:len(X)]
    k1 = K1MAX / (1.0 + np.exp(-z[len(X)]))
    k2 = z[len(X) + 1]
    q = fixed_q if fixed_q is not None else z[len(X) + 2]
    return vals, k1, k2, q


def run_opt(t0=30.0, fixed_q=None, ntrials=3, seed=0, stride=2):
    phases = [prep(n) for n in range(int(round(t0 / h)), int(round((t0 + 0.5) / h)), stride)]

    def objective(z, soft=30.0):
        vals, k1, k2, q = unpack(z, fixed_q)
        evs = np.array([maxeig(P, vals, k1, k2, q)[0] for P in phases])
        if not np.all(np.isfinite(evs)):
            return 1e6
        m = evs.max()
        return m + np.log(np.sum(np.exp(soft * (evs - m)))) / soft

    rng = np.random.default_rng(seed)
    best = None
    for trial in range(ntrials):
        z0 = np.concatenate([0.3 * np.abs(X + 3.0) * (1 + 0.1 * rng.standard_normal(len(X))), [2.0, 0.3]])
        if fixed_q is None:
            z0 = np.concatenate([z0, [2.7]])
        res = minimize(objective, z0, method="Nelder-Mead",
                       options=dict(maxiter=6000, maxfev=6000, xatol=1e-6, fatol=1e-8))
        res = minimize(objective, res.x, method="Powell", options=dict(maxiter=20000, xtol=1e-6, ftol=1e-9))
        vals, k1, k2, q = unpack(res.x, fixed_q)
        hard = max(maxeig(P, vals, k1, k2, q)[0] for P in phases)
        print(f"trial {trial}: soft {res.fun: .5f} hard {hard: .5f} k1={k1:.3f} k2={k2:.3f} q={q:.3f}", flush=True)
        if best is None or hard < best[0]:
            best = (hard, res.x.copy())
    return best


if __name__ == "__main__":
    t0 = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    fixed_q = float(sys.argv[2]) if len(sys.argv) > 2 else None
    hard, z = run_opt(t0, fixed_q)
    vals, k1, k2, q = unpack(z, fixed_q)
    print("BEST hard max eig over phases:", f"{hard:.5f}")
    print("phi knots (shifted):", np.round(vals - vals.min(), 3).tolist())
    print("k1,k2,q:", [round(k1, 4), round(k2, 4), round(q, 4)])
    tag = "" if fixed_q is None else f"_q{fixed_q:g}"
    np.save(f"d06_best{tag}.npy", np.concatenate([vals, [k1, k2, q]]))
