"""Search for POSITIVE nonconstant solutions of (E).

Unknowns g_j = log psi(t_j) at the Chebyshev-Lobatto nodes (so psi > 0 at the nodes); residual in scale-free form
    r_i(g) = g(1 - t_i) - log W[e^g](t_i) - log U[e^g](t_i),
minimised by Levenberg-Marquardt with the exact Jacobian.  With deflate=1 the residual is multiplied by
m(g) = 1/||g||^2 + 1 (discrete L2 norm), which removes the constant solution g = 0 (psi = 1) from the zero set.
A run counts as a solution if the undeflated max|r| < 1e-10; every solution is then polished by Newton on (E) itself
and checked for positivity on a fine grid.

Usage: python3 r8_positive_lm.py N nstarts seed deflate
"""
import sys
import time
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import least_squares
from r8_solver import Ops, newton, diagnostics

N, nstarts, seed, deflate = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
ops = Ops(N)
rng = np.random.default_rng(seed)
x = 2 * ops.t - 1
Rev = np.eye(N + 1)[::-1]


def r_and_J(g):
    p = np.exp(g)
    Wp, Up = ops.Wm @ p, ops.Um @ p
    aW, aU = np.maximum(np.abs(Wp), 1e-300), np.maximum(np.abs(Up), 1e-300)
    r = g[::-1] - np.log(aW) - np.log(aU)
    J = Rev - (ops.Wm * p[None, :]) / Wp[:, None] - (ops.Um * p[None, :]) / Up[:, None]
    return r, J


def fun(g):
    r, _ = r_and_J(g)
    if not deflate:
        return r
    d = np.sum(ops.l2w * g * g)
    return (1.0 / d + 1.0) * r


def jac(g):
    r, J = r_and_J(g)
    if not deflate:
        return J
    d = np.sum(ops.l2w * g * g)
    m = 1.0 / d + 1.0
    gm = -(2.0 / d ** 2) * ops.l2w * g
    return m * J + np.outer(r, gm)


def start():
    kind = rng.integers(4)
    if kind == 0:  # random Chebyshev series for log psi
        K = rng.integers(2, 13)
        A = rng.choice([0.3, 1.0, 2.0, 4.0])
        a = rng.normal(0, 1, K + 1) * A / (1 + np.arange(K + 1)) ** rng.choice([0.5, 1.0, 2.0])
        return C.chebval(x, a)
    if kind == 1:  # log of a positive bump profile
        c, w, h = rng.random(), 0.05 + 0.5 * rng.random(), 10 ** rng.uniform(-1, 1.5)
        return np.log(0.05 + rng.random() + h * np.exp(-((ops.t - c) / w) ** 2))
    if kind == 2:  # log of a positive polynomial in t with random roots off [0,1]
        deg = rng.integers(1, 6)
        p = np.ones_like(ops.t)
        for _ in range(deg):
            z = rng.normal(0.5, 1.0) + 1j * rng.uniform(0.05, 1.0)
            p = p * np.abs(ops.t - z) ** 2
        return np.log(p) + rng.normal(0, 1)
    # random near-solution shapes: endpoint condition psi(1) = psi(0)^2 built in
    a0 = rng.normal(0, 1.5)
    return a0 + (a0) * ops.t + rng.normal(0, 0.5) * np.sin(np.pi * ops.t * rng.integers(1, 6))


t0 = time.time()
found, finals = [], []
for k in range(nstarts):
    g0 = start()
    try:
        sol = least_squares(fun, g0, jac=jac, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
    except Exception:
        continue
    g = sol.x
    r, _ = r_and_J(g)
    res = np.max(np.abs(r))
    nrm = np.sqrt(np.sum(ops.l2w * g * g))
    finals.append((res, nrm))
    if res < 1e-10 and nrm > 1e-6 and np.all(np.isfinite(g)):
        p, ok, _ = newton(ops, np.exp(g), maxit=50, tol=1e-14)
        dg = diagnostics(ops, p)
        new = all(np.max(np.abs(p - q)) > 1e-6 * max(1, np.max(np.abs(q))) for q in found)
        if new:
            found.append(p)
            print(f"[start {k}] NEW positive-node solution: psi(0)={dg['psi0']:.12f} min(fine grid)={dg['min']:.6f} "
                  f"max={dg['max']:.4f} resE={dg['resE']:.1e} roots={np.round(dg['roots'], 6)}", flush=True)
finals = np.array(finals)
conv_const = int(np.sum((finals[:, 0] < 1e-10) & (finals[:, 1] <= 1e-6)))
fail = finals[finals[:, 0] >= 1e-10]
print(f"N={N} seed={seed} deflate={deflate}: {nstarts} starts, {len(finals)} completed, "
      f"converged to psi=1: {conv_const}, nonconstant solutions: {len(found)}, failures: {len(fail)}")
if len(fail):
    q = np.quantile(fail[:, 0], [0, 0.1, 0.5, 0.9])
    print(f"   failures: undeflated max|r| quantiles (min, 10%, 50%, 90%) = {np.array2string(q, precision=3)}; "
          f"||log psi|| median = {np.median(fail[:, 1]):.3g}")
    small = fail[fail[:, 0] < 1e-3]
    print(f"   failures with max|r| < 1e-3: {len(small)}")
print(f"time {time.time() - t0:.1f}s")
np.savez(f"r8_positive_lm_N{N}_seed{seed}_d{deflate}.npz", found=np.array(found), finals=finals)
