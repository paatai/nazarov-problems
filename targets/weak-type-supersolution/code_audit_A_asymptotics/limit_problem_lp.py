# Curated by Paata Ivanisvili
"""Audit check of the limit problem (Lemma 4 and Section 4.1 of constructor_A_asymptotics.md), independent of code_A.

Unknown: N_-(s/S) > 0, s = 1,...,S, N_-(0) = 0 (sigma = 0 has the value -k|x|, k -> infinity).  Conditions, linear in N_-:
  (a) N_- concave on the lattice {0,1/S,...,1};  (b) N_+ = exp(2 sigma/theta) N_- concave;  (c) 2 N_-(sigma) >= N_-(sigma'), sigma' <= sigma.
The smallest theta for which they can be satisfied is found by bisection (linear programming).  theta_S is the growth rate of the lattice problem
with sigma in Z/S; it increases to the theta of the continuous problem.  Without (c) the answer should be 1/2, with (c) 4/(8-e).
usage: python3 limit_problem_lp.py
"""
import math
import numpy as np
from scipy.optimize import linprog


def feasible(theta, S, jumps=True):
    e = np.exp(2 * np.arange(S + 1) / (S * theta))
    A = []
    for s in range(1, S):
        r = np.zeros(S + 1); r[s - 1] += 0.5; r[s + 1] += 0.5; r[s] -= 1; A.append(r[1:])
        r = np.zeros(S + 1); r[s - 1] += 0.5 * e[s - 1] / e[s]; r[s + 1] += 0.5 * e[s + 1] / e[s]; r[s] -= 1; A.append(r[1:])
    if jumps:
        for s in range(2, S + 1):
            for t in range(1, s):
                r = np.zeros(S + 1); r[t] += 1; r[s] -= 2; A.append(r[1:])
    A = np.array(A)
    # maximize t with N >= t, sum N = 1, A N <= 0
    c = np.zeros(S + 1); c[-1] = -1
    G = np.hstack([A, np.zeros((len(A), 1))])
    G = np.vstack([G, np.hstack([-np.eye(S), np.ones((S, 1))])])
    res = linprog(c, A_ub=G, b_ub=np.zeros(len(G)), A_eq=np.array([[1.0] * S + [0.0]]), b_eq=[1.0], bounds=[(0, None)] * S + [(None, None)],
                  method="highs")
    return res.status == 0 and -res.fun > 1e-12


def theta(S, jumps):
    a, b = 0.2, 1.5
    for _ in range(40):
        m = (a + b) / 2
        if feasible(m, S, jumps):
            b = m
        else:
            a = m
    return b


print("4/(8-e) = %.6f" % (4 / (8 - math.e)))
for S in (4, 8, 16, 32, 64, 128):
    print("S = %3d: theta_S without jumps %.5f, with jumps %.5f" % (S, theta(S, False), theta(S, True)), flush=True)
