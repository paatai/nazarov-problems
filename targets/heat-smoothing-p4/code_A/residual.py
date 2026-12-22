# Curated by Paata Ivanisvili
# Structure of a simple certificate: minimize the trace at lambda = c d with channels j <= jmax, subtract the explicit
# first-order part (3/4)L + lambda (g_I + g_J), g = -(3/16)[L(1/n1+1/n2) - (n1-n2)^2/(n1 n2)], print the remainder / lambda^2.
# usage: python3 residual.py d D c jmax l1,l2,...
import sys
import numpy as np
import cvxpy as cp
from math import factorial, sqrt
from sos_core import build, kernel
d, D, c, jm = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
show = [int(t) for t in sys.argv[5].split(",")]
P = build(d, D, jmax=jm)
lam = c * d
B = {key: cp.Variable((len(v), len(v)), PSD=True) for key, v in P.blocks.items()}
def nf(key, I):
    l, j = key; a, b, k = P.blocks[key][I]
    return sqrt(factorial(l)) * factorial(k) / (factorial(a) * factorial(b)) * P.scale[key][I]
def mult(key, I):
    a, b, k = P.blocks[key][I]
    return 2.0 if a != b else 1.0          # unordered index covers (a,b) and (b,a)
obj = 0
for key, v in P.blocks.items():
    l, j = key
    for I in range(len(v)):
        p = v[I][0] - v[I][2]
        obj += B[key][I, I] * (nf(key, I) / mult(key, I)) ** 2 * float(kernel(l, j, p, p, p)) / max(l, 1)
cons = [cp.sum(cp.hstack([cc * B[key][I, J] for cc, key, I, J in row])) == P.K[o] / 2 - lam for o, row in enumerate(P.lhs)]
prob = cp.Problem(cp.Minimize(obj), cons)
prob.solve(solver=cp.CLARABEL)
print("d=%d D=%d lambda/d=%.2f jmax=%d: %s" % (d, D, c, jm, prob.status))
np.set_printoptions(linewidth=190, precision=3, suppress=True)
g = lambda n1, n2, L: -(3 / 16) * (L * (1 / n1 + 1 / n2) - (n1 - n2) ** 2 / (n1 * n2))
for key in sorted(P.blocks):
    l, j = key
    if l not in show:
        continue
    v = P.blocks[key]
    M = np.array([[B[key].value[I, J] * nf(key, I) * nf(key, J) / (mult(key, I) * mult(key, J)) for J in range(len(v))] for I in range(len(v))])
    if j == 0:
        F = np.array([[0.75 * l + lam * (g(v[I][0], v[I][1], l) + g(v[J][0], v[J][1], l)) for J in range(len(v))] for I in range(len(v))])
        R = (M - F) / lam ** 2
        print("l=%d j=0: pairs %s\n   remainder/lambda^2:\n%s" % (l, [(a, b) for a, b, k in v], R))
    else:
        print("l=%d j=%d: pairs %s\n   weights/lambda^2 (multiply kernel with k(p,p,p)):\n%s" % (l, j, [(a, b) for a, b, k in v], M / lam ** 2))
