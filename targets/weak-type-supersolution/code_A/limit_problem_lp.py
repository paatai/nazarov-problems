# Curated by Paata Ivanisvili
# Independent check of Lemma 4 in constructor_A_asymptotics.md: the limit problem on the grid sigma = k/K, k=0..K, is a linear program in P = exp(G/theta) >= 0:
#   P exp(+sigma/theta) and P exp(-sigma/theta) concave on the grid;  with jumps also 2 N(sigma) >= N(sigma') for sigma' < sigma, N = P exp(-sigma/theta).
# Prints the smallest feasible theta (bisection).  Theory for K -> infinity: 1/2 without jumps, 4/(8-e) with jumps.
# For K=16 the first value is the growth rate that reduced_lattice.c finds without jumps (0.497-0.498).
import numpy as np
from scipy.optimize import linprog

def feasible(theta, K, jump):
    s = np.arange(K+1)/K; ep, em = np.exp(s/theta), np.exp(-s/theta); A = []
    for k in range(1, K):
        for e in (ep, em):
            r = np.zeros(K+1); r[k-1], r[k], r[k+1] = e[k-1], -2*e[k], e[k+1]; A.append(r)
    if jump:
        for k in range(1, K+1):
            for j in range(k):
                r = np.zeros(K+1); r[j], r[k] = em[j], -2*em[k]; A.append(r)
    norm = np.zeros((1, K+1)); norm[0, K//2] = 1
    return linprog(np.zeros(K+1), A_ub=np.array(A), b_ub=np.zeros(len(A)), A_eq=norm, b_eq=[1.0], bounds=[(0, None)]*(K+1), method="highs").status == 0

for jump in (False, True):
    for K in (8, 16, 32, 64, 128):
        lo, hi = 0.3, 1.2
        for _ in range(22):
            mid = (lo+hi)/2
            if feasible(mid, K, jump): hi = mid
            else: lo = mid
        print(f"jumps={jump} K={K}: smallest feasible theta = {hi:.6f}")
print(f"4/(8-e) = {4/(8-np.e):.6f}")
