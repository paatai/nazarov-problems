"""Numerical search for non-ball constant-perimeter bodies in finite harmonic spaces (evidence only).

rho = 1 + f,  f in V_L = sum_{k even, 2<=k<=L} H_k,  ||f||_{L^2(normalized sigma)} = delta.
Objective (scale invariant): J(f) = ||per - mean per||_{L^2(normalized sigma)} / mean per.
Linear prediction: for f in H_k, J ~ |P_k(0)| delta, smallest at k = L, so ratio(f) = J(f) / (|P_L(0)| delta).
A non-ball solution in V_L at scale delta would show up as ratio -> 0. Convexity of K_rho is tested by
min over sampled (point, direction) of the section curvature numerator rho^2 + 2 rho_t^2 - rho rho_tt (>= 0 iff convex).
"""
import sys
import time
import numpy as np
from scipy.optimize import minimize
from sphere_tools import real_sh_basis, s2_quadrature, circle_points, fft_deriv, legendre_at0

L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
deltas = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [0.02, 0.05, 0.1, 0.2]
nstarts = int(sys.argv[3]) if len(sys.argv) > 3 else 4
maxiter = int(sys.argv[4]) if len(sys.argv) > 4 else 600
rng = np.random.default_rng(2026 + L)

degs = list(range(2, L + 1, 2))
nt, nphi = 2 * L + 4, 4 * L + 8
upts, uw = s2_quadrature(nt, nphi)
uw = uw / uw.sum()
M = 4 * L + 16
P, T = circle_points(upts, M)
Nu = upts.shape[0]
Y, labels = real_sh_basis(L, P.reshape(-1, 3), degrees=degs)
Y = Y * np.sqrt(4 * np.pi)          # orthonormal for the normalized measure
Yt = fft_deriv(Y.T.reshape(len(labels), Nu, M), 1).reshape(len(labels), -1).T
Ytt = fft_deriv(Y.T.reshape(len(labels), Nu, M), 2).reshape(len(labels), -1).T
dt = 2 * np.pi / M
nb = len(labels)
PL0 = abs(legendre_at0(L))
print(f"L={L}: dim V_L={nb}, circles={Nu}, M={M}", flush=True)


def per_and_grad(c):
    rho = 1 + (Y @ c).reshape(Nu, M)
    rt = (Yt @ c).reshape(Nu, M)
    Ls = np.sqrt(rho ** 2 + rt ** 2)
    per = Ls.sum(1) * dt
    wr = (rho / Ls).reshape(-1) * dt
    wt = (rt / Ls).reshape(-1) * dt
    return per, wr, wt


def J_and_grad(c):
    per, wr, wt = per_and_grad(c)
    m = uw @ per
    d = per - m
    V = uw @ d ** 2
    J = np.sqrt(V) / m
    # dper_i/dc = sum_t (wr Y + wt Yt) over circle i
    A = (wr[:, None] * Y + wt[:, None] * Yt).reshape(Nu, M, nb).sum(1)
    dm = uw @ A
    dV = 2 * (uw * d) @ (A - dm[None, :])
    dJ = 0.5 / np.sqrt(V) / m * dV - np.sqrt(V) / m ** 2 * dm
    return J, dJ


MU = 1e4
CONVEX = True


def penalty_and_grad(c):
    """Smooth penalty for non-convexity: mean of relu(-(rho^2 + 2 rho_t^2 - rho rho_tt))^2 over all samples."""
    rho = 1 + Y @ c
    rt = Yt @ c
    rtt = Ytt @ c
    q = rho ** 2 + 2 * rt ** 2 - rho * rtt
    neg = np.maximum(0.0, -q)
    pen = np.mean(neg ** 2)
    w = -2 * neg / q.size
    g = (w * (2 * rho - rtt)) @ Y + (w * 4 * rt) @ Yt - (w * rho) @ Ytt
    return pen, g


def objective(v, delta):
    nv = np.linalg.norm(v)
    c = delta * v / nv
    J, dJ = J_and_grad(c)
    if CONVEX:
        p, dp = penalty_and_grad(c)
        J, dJ = J + MU * p, dJ + MU * dp
    g = delta / nv * (dJ - (dJ @ v) * v / nv ** 2)
    return J, g


def convexity_margin(c):
    rho = 1 + (Y @ c).reshape(Nu, M)
    rt = (Yt @ c).reshape(Nu, M)
    rtt = (Ytt @ c).reshape(Nu, M)
    return np.min(rho ** 2 + 2 * rt ** 2 - rho * rtt)


def c2_size(c):
    return np.max(np.abs(Yt @ c)) + np.max(np.abs(Ytt @ c))


results = []
for delta in deltas:
    best = None
    for s in range(nstarts):
        v0 = rng.standard_normal(nb)
        if s == 0:  # start in the top degree, where the linear map is weakest
            v0 = np.where(np.array([lab[0] for lab in labels]) == L, v0, 0.0)
        t0 = time.time()
        res = minimize(objective, v0, args=(delta,), jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'gtol': 1e-12, 'ftol': 1e-15})
        c = delta * res.x / np.linalg.norm(res.x)
        J = J_and_grad(c)[0]
        ratio = J / (PL0 * delta)
        conv = convexity_margin(c)
        deg_mass = {k: float(np.linalg.norm(c[[i for i, lab in enumerate(labels) if lab[0] == k]]) / delta) for k in degs}
        top = max(deg_mass, key=deg_mass.get)
        print(f"  delta={delta:.3f} start={s}: J={J:.3e} ratio={ratio:.4f} convex_margin={conv:+.3f} "
              f"|f|_C2-seminorm={c2_size(c):.3f} top degree={top} ({deg_mass[top]:.2f}) it={res.nit} "
              f"{time.time()-t0:.1f}s", flush=True)
        feasible = conv >= -1e-2 or not CONVEX
        if feasible and (best is None or J < best[0]):
            best = (J, ratio, conv, c2_size(c), top, deg_mass[top])
    if best is not None:
        results.append((delta,) + best)
print("SUMMARY L=%d (%s)" % (L, "convex bodies" if CONVEX else "star bodies"))
print("  delta    min J      ratio=J/(|P_L(0)| delta)   convexity margin   C2-seminorm   dominant degree (mass)")
for r in results:
    print(f"  {r[0]:.3f}  {r[1]:.3e}   {r[2]:.4f}                     {r[3]:+.3f}            {r[4]:.3f}        "
          f"{r[5]} ({r[6]:.2f})")
