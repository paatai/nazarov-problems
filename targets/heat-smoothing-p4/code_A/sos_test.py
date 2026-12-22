# Curated by Paata Ivanisvili
# Sum-of-squares relaxation for p = 4 on P_[d,D](R^m), m = 1, 2:
#   K_sos = min { K : K E f^4 - E (S_t f)^4 is a sum of squares of quadratic forms in the coefficients of f }.
# Compare with K_1 = true one-variable supremum of E (S_t f)^4 / E f^4 (local search) and with K_sos for m = 1.
# If K_sos(m=2) = K_1, the reduction to one variable has an algebraic certificate for these degrees.
# usage: python3 sos_test.py d D t m
import sys
import itertools
import numpy as np
import cvxpy as cp
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize

d, D, t, m = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
Q = 2 * D + 1
x, w = roots_hermitenorm(Q)
w = w / w.sum()
H = np.zeros((Q, D + 1)); H[:, 0] = 1; H[:, 1] = x
for a in range(1, D):
    H[:, a + 1] = (x * H[:, a] - np.sqrt(a) * H[:, a - 1]) / np.sqrt(a + 1)
if m == 1:
    basis = [(a,) for a in range(d, D + 1)]
    vals = [H[:, a] for (a,) in basis]
    W = w
else:
    basis = [(a, b) for a in range(D + 1) for b in range(D + 1) if d <= a + b <= D]
    vals = [np.outer(H[:, a], H[:, b]).ravel() for a, b in basis]
    W = np.outer(w, w).ravel()
deg = np.array([sum(al) for al in basis])
N = len(basis)
E = np.array(vals)
s = np.exp(-t * deg)
M = np.einsum('q,iq,jq,kq,lq->ijkl', W, E, E, E, E, optimize=True)


def ratio(c):
    f = c @ E
    g = (c * s) @ E
    return (W * g ** 4).sum() / (W * f ** 4).sum()


best = 0
rng = np.random.default_rng(0)
for _ in range(60):
    c0 = rng.standard_normal(N) * 3.0 ** (-(deg - d) / 2)
    r = minimize(lambda c: -np.log(ratio(c)), c0 / np.linalg.norm(c0), method="BFGS", options={"gtol": 1e-11, "maxiter": 2000})
    best = max(best, np.exp(-r.fun))
pairs = [(i, j) for i in range(N) for j in range(i, N)]
P = len(pairs)
# scaling of variables to improve conditioning
sc = 3.0 ** (-(deg - d) / 4)
G = cp.Variable((P, P), PSD=True)
K = cp.Variable()
rows = {}
for p_, (i, j) in enumerate(pairs):
    for q_, (k, l) in enumerate(pairs):
        rows.setdefault(tuple(sorted((i, j, k, l))), []).append((p_, q_))
cons = []
for key, plist in rows.items():
    i, j, k, l = key
    mult = len(set(itertools.permutations(key)))
    Mv = M[i, j, k, l]
    sv = s[i] * s[j] * s[k] * s[l]
    scal = sc[i] * sc[j] * sc[k] * sc[l]
    cons.append(cp.sum(cp.hstack([G[p_, q_] for p_, q_ in plist])) == mult * scal * (K * Mv - sv * Mv))
prob = cp.Problem(cp.Minimize(K), cons)
prob.solve(solver=cp.CLARABEL)
print("m=%d d=%d D=%d t=%.2f: dim %d, Gram %dx%d; K_true (local search) = %.10f, K_sos = %.10f, status %s"
      % (m, d, D, t, N, P, P, best, K.value, prob.status))
if G.value is not None:
    ev = np.linalg.eigvalsh(G.value)
    print("   Gram eigenvalues: smallest %.2e, number below 1e-6*max: %d of %d" % (ev[0], (ev < 1e-6 * ev[-1]).sum(), P))
