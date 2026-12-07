"""Independent upper bound for Phi^+ at the kappa = 1/2 model (density 1 - x/2 on (0,2)), b = 1, delta = 1/2.

Evidence only. Weak duality (Prop. 2.2): any f >= 0 with
  (D1) int f drho >= rho([b,2])^delta for every log-concave probability rho on [0,2],
  (D2) int_y^b f >= (1 - delta)(b - y) for y in (0, b),
  (D3) f >= 1 on [b, 2),
gives Phi^+ <= int f dmu.  f is piecewise constant on a graded mesh.  By [FG04, Thm 2] (Prop. 2.4)
(D1) reduces to log-affine segment pieces (s, t, a) and Dirac masses.  Only pieces with s < b < t matter.
If the true minimum slack of (D1) over all pieces is -v < 0, then f + v is feasible, so U = int f dmu + v.
v is estimated by a fine grid in (s, t, a) plus Nelder-Mead refinement; this is not a rigorous certificate.

Usage: python3 kappa_half_dual.py [n_left n_right]
"""
import sys
import numpy as np
from scipy.optimize import linprog, minimize

B, C, DELTA = 1.0, 2.0, 0.5
TARGET = 1.0 - (1.0 - 0.25) * 0.75  # phi_{1/2}(G) = nu([delta b, 2)) = (1 - delta b/2)^2 = 0.5625


def mesh(n_left, n_right):
    g = np.linspace(0.0, 1.0, n_left + 1)
    left = B * (1.0 - (1.0 - g) ** 2)  # refined near b
    h = np.linspace(0.0, 1.0, n_right + 1)
    right = B + (C - B) * (0.5 - 0.5 * np.cos(np.pi * h))  # refined near b and near 2
    return np.concatenate([left, right[1:]])


def cdf(S, T, A, X):
    """CDF of the density proportional to e^{a x} on [s, t], evaluated at X clipped to [s, t].  Broadcasting."""
    X = np.clip(X, S, T)
    L = T - S
    out = np.empty(np.broadcast(S, T, A, X).shape)
    S, T, A, X, L = np.broadcast_arrays(S, T, A, X, L)
    small = np.abs(A) * L < 1e-9
    pos = (A > 0) & ~small
    neg = (A < 0) & ~small
    out[small] = (X[small] - S[small]) / L[small]
    ap, sp, tp, xp = A[pos], S[pos], T[pos], X[pos]
    out[pos] = (np.exp(ap * (xp - tp)) - np.exp(ap * (sp - tp))) / (-np.expm1(ap * (sp - tp)))
    an, sn, tn, xn = A[neg], S[neg], T[neg], X[neg]
    out[neg] = np.expm1(an * (xn - sn)) / np.expm1(an * (tn - sn))
    return out


def pieces_rows(S, T, A, edges):
    S = S[:, None]; T = T[:, None]; A = A[:, None]
    F = cdf(S, T, A, edges[None, :])
    M = np.diff(F, axis=1)
    R = 1.0 - cdf(S, T, A, np.full_like(S, B))[:, 0]
    return M, R ** DELTA


def setup(n_left, n_right):
    edges = mesh(n_left, n_right)
    N = len(edges) - 1
    u, v = edges[:-1], edges[1:]
    mu = (v - u) - (v ** 2 - u ** 2) / 4.0
    w = v - u
    nJ = n_left
    # (D2) at every edge y_k < b: sum_{i >= k, i < nJ} f_i w_i >= (1 - delta)(b - y_k)
    D2 = np.zeros((nJ, N)); r2 = np.zeros(nJ)
    for k in range(nJ):
        D2[k, k:nJ] = w[k:nJ]
        r2[k] = (1.0 - DELTA) * (B - edges[k])
    bounds = [(0.0, None)] * nJ + [(1.0, None)] * (N - nJ)
    return edges, mu, D2, r2, bounds


def price_grid(ns, nt, na, amax):
    s = np.unique(np.concatenate([np.linspace(0.0, B, ns, endpoint=False), B - np.geomspace(1e-6, B, ns // 3)]))
    s = s[(s >= 0) & (s < B)]
    t = np.unique(np.concatenate([np.linspace(B, C, nt)[1:], B + np.geomspace(1e-6, C - B, nt // 3), C - np.geomspace(1e-6, 0.5, nt // 3)]))
    t = t[(t > B) & (t <= C)]
    ag = np.geomspace(1e-2, amax, na)
    a = np.concatenate([-ag[::-1], [0.0], ag])
    return s, t, a


def slacks_over_grid(f, edges, s, t, a, chunk=4000):
    SS, TT = np.meshgrid(s, t, indexing="ij")
    SS = SS.ravel(); TT = TT.ravel()
    best = []
    for aa in a:
        for k in range(0, len(SS), chunk):
            Sc, Tc = SS[k:k + chunk], TT[k:k + chunk]
            Ac = np.full_like(Sc, aa)
            M, r = pieces_rows(Sc, Tc, Ac, edges)
            sl = M @ f - r
            best.append(np.stack([sl, Sc, Tc, Ac], axis=1))
    allv = np.concatenate(best)
    return allv


def slack_one(f, edges, x):
    s, t, a = x
    if not (0.0 <= s < B < t <= C):
        return 1e9
    M, r = pieces_rows(np.array([s]), np.array([t]), np.array([a]), edges)
    return float(M[0] @ f - r[0])


def main():
    n_left = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    n_right = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    edges, mu, D2, r2, bounds = setup(n_left, n_right)
    N = len(mu)
    s0, t0, a0 = price_grid(24, 24, 12, 300.0)
    SS, TT, AA = np.meshgrid(s0, t0, a0, indexing="ij")
    rows, rhs = pieces_rows(SS.ravel(), TT.ravel(), AA.ravel(), edges)
    s1, t1, a1 = price_grid(90, 90, 45, 3000.0)
    for it in range(30):
        A_ub = -np.vstack([rows, D2]); b_ub = -np.concatenate([rhs, r2])
        res = linprog(mu, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
        f = res.x
        allv = slacks_over_grid(f, edges, s1, t1, a1)
        order = np.argsort(allv[:, 0])
        vmin = allv[order[0], 0]
        print(f"round {it}: LP value {res.fun:.7f}  rows {len(rows)}  min slack on pricing grid {vmin:.3e}", flush=True)
        if vmin > -1e-7:
            break
        new = allv[order[:3000]]
        new = new[new[:, 0] < 0]
        M, r = pieces_rows(new[:, 1], new[:, 2], new[:, 3], edges)
        rows = np.vstack([rows, M]); rhs = np.concatenate([rhs, r])
    # final verification: a finer independent grid plus local refinement of the worst points
    s2, t2, a2 = price_grid(160, 160, 70, 3000.0)
    allv = slacks_over_grid(f, edges, s2, t2, a2)
    order = np.argsort(allv[:, 0])
    vmin = allv[order[0], 0]
    for j in order[:40]:
        x0 = allv[j, 1:]
        r = minimize(lambda x: slack_one(f, edges, x), x0, method="Nelder-Mead",
                     options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
        vmin = min(vmin, r.fun)
    # Dirac pieces: f >= 0 on J and f >= 1 on [b, 2] hold by the bounds; check D2 at edges
    d2 = D2 @ f - r2
    obj = float(mu @ f)
    U = obj + max(0.0, -vmin)
    print(f"cells {N}: int f dmu = {obj:.7f}; min (D1) slack after refinement = {vmin:.3e}; min (D2) slack = {d2.min():.3e}")
    print(f"U = {U:.7f}   target = {TARGET:.7f}   U - target = {U - TARGET:.4e}   G^delta = 0.5")
    i_spike = n_left - 1
    print(f"f on last J cell [{edges[i_spike]:.4f},{edges[i_spike+1]:.4f}] = {f[i_spike]:.4f}; f on (0, b) first cells:",
          np.round(f[:5], 4), " f on [b,2) last cells:", np.round(f[-4:], 4))


if __name__ == "__main__":
    main()
