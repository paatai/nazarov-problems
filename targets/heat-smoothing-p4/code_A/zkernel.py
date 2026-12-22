# Curated by Paata Ivanisvili
# Correction kernels: for the window [d, D] find weights Z (j = 0 matrices Z_l, j = 1 matrices W_l >= 0, normalized weights)
# with (1/3) sum over channels Z = sum over vertex pairs h(n_i, n_j, k_ij) (h free), |Z_l| <= l (entrywise on the diagonal),
# and Z_l + M 1x1 >= t l (d a)(d a)^T on every l, a = 1/n1 + 1/n2 (M large: only directions orthogonal to 1 count).
# Maximize t; t bounded below for all windows would settle the second-order step of the uniform certificate.
# usage: python3 zkernel.py d D [show l1,l2,...]
import sys
import numpy as np
import cvxpy as cp
from math import factorial, sqrt
from sos_core import build, kernel
d, D = int(sys.argv[1]), int(sys.argv[2])
show = [int(t) for t in sys.argv[3].split(",")] if len(sys.argv) > 3 else []
P = build(d, D, jmax=1)
def nf(key, I):
    l, j = key; a, b, k = P.blocks[key][I]
    return sqrt(factorial(l)) * factorial(k) / (factorial(a) * factorial(b)) * P.scale[key][I] / (2.0 if a != b else 1.0)
Z = {key: cp.Variable((len(v), len(v)), symmetric=True) for key, v in P.blocks.items()}
t = cp.Variable()
pairs = {}
HB = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
ZB = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
def hvar(n1, n2, k):
    key = (min(n1, n2), max(n1, n2), k)
    if key not in pairs:
        pairs[key] = cp.Variable()
        cons.append(cp.abs(pairs[key]) <= HB * (n1 + n2 - 2 * k))
    return pairs[key]
cons = []
for o, row in enumerate(P.lhs):
    k = P.orb[o]
    n = (k[0] + k[1] + k[2], k[0] + k[3] + k[4], k[1] + k[3] + k[5], k[2] + k[4] + k[5])
    pr = [hvar(n[0], n[1], k[0]), hvar(n[0], n[2], k[1]), hvar(n[0], n[3], k[2]), hvar(n[1], n[2], k[3]), hvar(n[1], n[3], k[4]), hvar(n[2], n[3], k[5])]
    lhs = cp.sum(cp.hstack([c / (nf(key, I) * nf(key, J)) * Z[key][I, J] for c, key, I, J in row])) if row else 0
    cons.append(lhs == cp.sum(cp.hstack(pr)))
for key, v in P.blocks.items():
    l, j = key
    if j == 1:
        cons.append(Z[key] >> 0)
        for I in range(len(v)):
            p = v[I][0] - v[I][2]
            cons.append(Z[key][I, I] * float(kernel(l, 1, p, p, p)) <= l)
    elif l > 0:
        da = np.array([d * (1 / a + 1 / b) for a, b, k in v])
        n_ = len(v)
        if n_ > 1:
            Qm = np.linalg.svd(np.eye(n_) - np.ones((n_, n_)) / n_)[0][:, :n_ - 1]
            G = Qm.T @ (Z[key] - t * l * np.outer(da, da)) @ Qm
            cons.append((G + G.T) / 2 >> 0)
        cons.append(cp.abs(Z[key]) <= ZB * l)
    else:
        cons.append(Z[key] >> 0)
prob = cp.Problem(cp.Maximize(t), cons)
try:
    prob.solve(solver=cp.CLARABEL)
except cp.error.SolverError:
    prob.solve(solver=cp.SCS, max_iters=60000, eps=1e-6)
print("d=%d D=%d: max t = %.5f (%s), pair functions %d" % (d, D, t.value, prob.status, len(pairs)))
np.set_printoptions(linewidth=190, precision=3, suppress=True)
for key in sorted(P.blocks):
    if key[0] in show:
        v = P.blocks[key]
        print("l=%d j=%d pairs %s" % (key[0], key[1], [(a, b) for a, b, k in v]))
        print(Z[key].value)
