# Curated by Paata Ivanisvili
"""Lower bounds (floating point) for h_{m,d} from the larger family F = conv(P u cap{tau >= eta}) cut by w_j >= c tau/D_m.  In barycentric coordinates: T = sqrt(q_m) where |w|^2 <= beta = 1-2 eta^2/D_m^2; elsewhere
T = (eta/D_m) max{lam : z <= w, sum z = lam, |z|^2 <= beta lam^2}, solved by z_j = min(w_j, kappa); then the minimum with min_j w_j/c.  Uniform Sobol points of the simplex, the same points for all parameters."""
import sys, numpy as np
from scipy.stats import qmc
from scipy.optimize import minimize
def pts(m, k, seed): U = np.sort(qmc.Sobol(m, seed=seed).random(1<<k), axis=1); return np.diff(np.c_[np.zeros(len(U)), U, np.ones(len(U))], axis=1)
def val(m, d, eta, c, w, s2, mn):
    D = np.sqrt(2+2/m); N = d-m; beta = 1-2*(eta/D)**2; T = np.sqrt(np.maximum(0, (1-s2)/2)); out = np.where(s2 > beta)[0]
    if beta <= 1/(m+1): return 0.
    x = w[out]; lo = x.min(1); hi = x.max(1)
    for _ in range(26): k = (lo+hi)/2; z = np.minimum(x, k[:, None]); ok = (z*z).sum(1) <= beta*z.sum(1)**2; lo = np.where(ok, k, lo); hi = np.where(ok, hi, k)
    T[out] = np.minimum(T[out], eta/D*np.minimum(x, lo[:, None]).sum(1)); T = np.minimum(T, mn/c) if c > 0 else T
    return N/(N+1)*(T**(N+1)).sum()/(T**N).sum()
def best(m, d, seed=1):
    w = pts(m, 14, seed); s2 = (w*w).sum(1); mn = w.min(1); D = np.sqrt(2+2/m); f = lambda p: -val(m, d, p[0], abs(p[1]), w, s2, mn); r = None
    for c0 in (.02, .15):
        t = minimize(f, [(d+1)/d*D*GUESS.get((m, d), .5), c0], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-8, maxfev=160)); r = t if r is None or t.fun < r.fun else r
    W = pts(m, 18, seed+1); S = (W*W).sum(1); M = W.min(1); e, c = r.x[0], abs(r.x[1]); return val(m, d, e, c, W, S, M), e, c, (d+1)/d*D*(-r.fun), val(m, d, 0.02, c, W, S, M)
GUESS = {}
for d, ms in ((4, (2, 3)), (5, (2, 3)), (6, (2, 3)), (7, (2, 3, 4)), (8, (3, 4)), (9, (3, 4)), (10, (4, 5)), (11, (4, 5)), (12, (5, 6)), (13, (5, 6)), (15, (6, 7))):
    out = []
    for m in ms: GUESS[(m, d)] = {4: .34, 5: .39, 6: .42, 7: .449, 8: .472, 9: .49, 10: .506, 11: .52, 12: .532, 13: .542, 15: .56}[d]; v = best(m, d); out.append("m=%d: %.5f (eta=%.4f, (d+1)gamma/d=%.4f, c=%.3f)"%(m, v[0], v[1], v[3], v[2]))
    print("d=%d: "%d+"; ".join(out), flush=True)
