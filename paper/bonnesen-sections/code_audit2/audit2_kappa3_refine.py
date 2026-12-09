"""Paper audit 2 (N110): refined estimate of kappa_3 = min{osc V_g : g in H_3, ||g||_{L^2(S^2)} = 1}.

For every g, the oscillation of V_g over a finite grid of directions is <= the true oscillation, so a minimum
over a coarse grid is biased low. Here: Nelder-Mead on a fine grid (4000 directions on a hemisphere; V_g is
even), many starts, then the TRUE oscillation of each candidate g is computed by continuous maximization and
minimization of V_g over u (multistart). The smallest true oscillation is an upper bound for kappa_3.
"""
import numpy as np
from numpy.polynomial import legendre as npleg
from scipy.optimize import minimize

rng = np.random.default_rng(11)
t, wt = npleg.leggauss(6)
ph = 2 * np.pi * np.arange(12) / 12
T, PH = np.meshgrid(t, ph, indexing='ij'); s = np.sqrt(1 - T**2)
Xq = np.stack([s * np.cos(PH), s * np.sin(PH), T], -1).reshape(-1, 3)
wq = np.outer(wt, np.full(12, 2 * np.pi / 12)).reshape(-1)
A = rng.normal(size=(7, 3)); A /= np.linalg.norm(A, axis=1, keepdims=True)
P3 = np.eye(4)[3]; dP3 = npleg.legder(P3)
Vals = npleg.legval(Xq @ A.T, P3)
G = (Vals * wq[:, None]).T @ Vals
Tm = np.linalg.inv(np.linalg.cholesky(G)).T
Nc = 16
th = 2 * np.pi * np.arange(Nc) / Nc


def grid(M):
    i = np.arange(M) + 0.5
    zc = i / M; r = np.sqrt(1 - zc**2); ang = np.pi * (1 + 5**0.5) * i
    return np.stack([r * np.cos(ang), r * np.sin(ang), zc], -1)


def dmat(U):
    aux = np.where(np.abs(U[:, :1]) < 0.9, [[1.0, 0, 0]], [[0, 1.0, 0]])
    E1 = aux - U * np.sum(aux * U, 1, keepdims=True); E1 /= np.linalg.norm(E1, axis=1, keepdims=True)
    E2 = np.cross(U, E1)
    C = np.cos(th)[None, :, None] * E1[:, None, :] + np.sin(th)[None, :, None] * E2[:, None, :]
    return (npleg.legval(np.einsum('mcj,kj->mck', C, A), dP3) * (U @ A.T)[:, None, :]) @ Tm


def V(c, D):
    d = D @ (c / np.linalg.norm(c))
    return 2 * np.pi * np.mean((d - d.mean(-1, keepdims=True))**2, -1)


U_f = grid(4000); D_f = dmat(U_f)
U_c = grid(300); D_c = dmat(U_c)


def true_osc(c):
    Vg = V(c, D_f)
    f = lambda x: V(c, dmat((x / np.linalg.norm(x))[None, :]))[0]
    hi = max(-minimize(lambda x: -f(x), U_f[j], method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-14}).fun
             for j in np.argsort(Vg)[-6:])
    lo = min(minimize(f, U_f[j], method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-14}).fun
             for j in np.argsort(Vg)[:6])
    return hi - lo, hi, lo


cands = []
for start in range(40):
    x0 = rng.normal(size=7)
    r1 = minimize(lambda c: np.ptp(V(c, D_c)), x0, method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-8, 'fatol': 1e-10})
    r2 = minimize(lambda c: np.ptp(V(c, D_f)), r1.x, method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-9, 'fatol': 1e-11})
    cands.append((r2.fun, r2.x / np.linalg.norm(r2.x), np.ptp(V(r1.x, D_c))))
cands.sort(key=lambda z: z[0])
print("kappa_3 refinement (40 starts)")
print(f"  min over starts of coarse-grid (300 dirs) osc  = {min(z[2] for z in cands):.4f}")
print(f"  min over starts of fine-grid (4000 dirs) osc    = {cands[0][0]:.4f}")
best = None
for gval, c, _ in cands[:8]:
    o, hi, lo = true_osc(c)
    print(f"    candidate: fine-grid osc = {gval:.5f}, true osc = {o:.5f} (max V = {hi:.5f}, min V = {lo:.2e})")
    best = o if best is None else min(best, o)
print(f"  smallest TRUE oscillation found (upper bound for kappa_3) = {best:.4f}")
