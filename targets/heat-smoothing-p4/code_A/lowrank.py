# Curated by Paata Ivanisvili
# Look for simple certificates: at lambda = c d with channels j <= jmax, minimize the total trace of the normalized matrices
# B~(I,J) (P(k) = sum_j B~_j(I,J) kappa_j(i) is the weight of pattern k relative to N(k)), then print them.
# usage: python3 lowrank.py d D c jmax
import sys
import numpy as np
import cvxpy as cp
from math import factorial, sqrt
from sos_core import build, kernel
d, D, c, jm = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
P = build(d, D, jmax=jm)
lam = c * d
B = {key: cp.Variable((len(v), len(v)), PSD=True) for key, v in P.blocks.items()}
# normalized variables: B = scale^2 * Bs ;  B~(I,J) = B(I,J) * l! k! k'! / prod n!  (coefficient of kappa_j(i) in P(k))
def norm_fac(key, I):
    l, j = key; a, b, k = P.blocks[key][I]
    return sqrt(factorial(l)) * factorial(k) / (factorial(a) * factorial(b))
obj = 0
for key, v in P.blocks.items():
    for I in range(len(v)):
        obj += B[key][I, I] * (P.scale[key][I] * norm_fac(key, I)) ** 2 * float(kernel(key[0], key[1], v[I][0]-v[I][2], v[I][0]-v[I][2], v[I][0]-v[I][2]))
cons = [cp.sum(cp.hstack([cc * B[key][I, J] for cc, key, I, J in row])) == P.K[o] / 2 - lam for o, row in enumerate(P.lhs)]
prob = cp.Problem(cp.Minimize(obj), cons)
prob.solve(solver=cp.CLARABEL)
print("d=%d D=%d lambda/d=%.2f jmax=%d: status %s, total trace %.4f" % (d, D, c, jm, prob.status, prob.value))
np.set_printoptions(linewidth=200, precision=3, suppress=True)
for key in sorted(P.blocks):
    v = P.blocks[key]
    M = np.array([[B[key].value[I, J] * P.scale[key][I] * P.scale[key][J] * norm_fac(key, I) * norm_fac(key, J) for J in range(len(v))] for I in range(len(v))])
    ev = np.linalg.eigvalsh(M)[::-1]
    if ev[0] > 1e-4 * lam:
        print("l=%d j=%d  indices %s  eigenvalues %s" % (key[0], key[1], v, ev[:4]))
        print(M if len(v) <= 6 else M[:6, :6])
