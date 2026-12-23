# Curated by Paata Ivanisvili
# Infinitesimal sum-of-squares test, p = 4: lambda_sos = max { lambda : E f^3 Lf - lambda E f^4 is a sum of squares }
# on P_[d,D](R^m), m = 1, 2; compared with the true one-variable infimum of E f^3 Lf / E f^4 (local search).
# usage: python3 sos_pairing.py d D m
import sys, itertools, numpy as np, cvxpy as cp
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize
d, D, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
Q = 2 * D + 1
x, w = roots_hermitenorm(Q); w = w / w.sum()
H = np.zeros((Q, D + 1)); H[:, 0] = 1; H[:, 1] = x
for a in range(1, D): H[:, a + 1] = (x * H[:, a] - np.sqrt(a) * H[:, a - 1]) / np.sqrt(a + 1)
if m == 1: basis = [(a,) for a in range(d, D + 1)]; vals = [H[:, a] for (a,) in basis]; W = w
else:
    basis = [(a, b) for a in range(D + 1) for b in range(D + 1) if d <= a + b <= D]
    vals = [np.outer(H[:, a], H[:, b]).ravel() for a, b in basis]; W = np.outer(w, w).ravel()
deg = np.array([sum(al) for al in basis]); N = len(basis); E = np.array(vals)
M = np.einsum('q,iq,jq,kq,lq->ijkl', W, E, E, E, E, optimize=True)
def R(c):
    f = c @ E; return (W * f**3 * ((c * deg) @ E)).sum() / (W * f**4).sum()
best = np.inf; rng = np.random.default_rng(0)
for _ in range(80):
    c0 = rng.standard_normal(N) * 3.0 ** (-(deg - d) / 2)
    r = minimize(R, c0 / np.linalg.norm(c0), method="BFGS", options={"gtol": 1e-12, "maxiter": 3000})
    best = min(best, r.fun)
pairs = [(i, j) for i in range(N) for j in range(i, N)]; P = len(pairs)
sc = 3.0 ** (-(deg - d) / 4)
G = cp.Variable((P, P), PSD=True); lam = cp.Variable()
rows = {}
for p_, (i, j) in enumerate(pairs):
    for q_, (k, l) in enumerate(pairs): rows.setdefault(tuple(sorted((i, j, k, l))), []).append((p_, q_))
cons = []
for key, pl in rows.items():
    mult = len(set(itertools.permutations(key))); Mv = M[key]
    sv = deg[list(key)].sum() / 4
    scal = np.prod(sc[list(key)])
    cons.append(cp.sum(cp.hstack([G[a, b] for a, b in pl])) == mult * scal * Mv * (sv - lam))
prob = cp.Problem(cp.Maximize(lam), cons); prob.solve(solver=cp.CLARABEL)
print("m=%d d=%d D=%d: dim %d Gram %d; true inf (local search) %.9f, lambda_sos %.9f, %s" % (m, d, D, N, P, best, lam.value, prob.status))
np.save("/tmp/gram_%d_%d_%d.npy" % (m, d, D), G.value)
