# Curated by Paata Ivanisvili
# Dimension-free sum-of-squares certificates for p = 4 in Gauss space.
# f = sum_n f_n, f_n <-> symmetric tensor A_n (HS norm = L2 norm). For levels n_1..n_4 (all f):
#   E f_{n1} f_{n2} f_{n3} f_{n4} = sum over patterns k = (k_ij), sum_j k_ij = n_i, of N(k) C_k(A),
#   N(k) = prod sqrt(n_i!) / prod k_ij!, C_k = contraction of the four tensors along the pattern (C_k = prod A_n in 1D).
# Squares: P_l(f) = sum beta_{abk} Sym( A_a x_k A_b ) in Sym^l (a >= b, k contractions, a + b - 2k = l). With
#   <Sym(A_a x_k A_b), Sym(A_c x_k' A_e)> = sum_j P(j) C_{k12=k, k34=k', k13=j, k14=p-j, k23=p'-j, k24=q-p'+j},
#   p = a-k, q = b-k, p' = c-k', P(j) = C(p,j) C(q,p'-j) / C(l,p'),
# the identity E f^3 Lf - lambda E f^4 = sum_l ||P_l(f)||^2 (sum of PSD Gram forms B_l) holds in EVERY dimension iff the
# coefficients of every orbit of patterns under S_4 agree. lambda_dim_free = max lambda.
# usage: python3 sos_all_dim.py d D [d D ...]
import sys
import itertools
from math import comb, factorial, lgamma, exp
import numpy as np
import cvxpy as cp

perms = list(itertools.permutations(range(4)))
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
PI = [[EDGES.index(tuple(sorted((p[i], p[j])))) for (i, j) in EDGES] for p in perms]


def canon(k):
    forms = {tuple(k[t] for t in pi) for pi in PI}
    return min(forms), len(forms)


def solve(d, D, verbose=True):
    lf = [lgamma(i + 1) for i in range(2 * D + 2)]
    orbits = {}
    for k12 in range(D + 1):
        for k13 in range(D + 1 - k12):
            for k14 in range(max(0, d - k12 - k13), D + 1 - k12 - k13):
                n1 = k12 + k13 + k14
                for k23 in range(max(0, k13 + 0) * 0, D + 1 - max(k12, k13)):
                    for k24 in range(max(0, d - k12 - k23), D + 1 - k12 - k23):
                        for k34 in range(max(0, d - k13 - k23, d - k14 - k24), D + 1 - max(k13 + k23, k14 + k24)):
                            k = (k12, k13, k14, k23, k24, k34)
                            c, size = canon(k)
                            if c not in orbits:
                                n = (n1, k12 + k23 + k24, k13 + k23 + k34, k14 + k24 + k34)
                                Nk = exp(sum(lf[v] for v in n) / 2 - sum(lf[v] for v in k))
                                orbits[c] = (size * Nk, sum(k) / 2.0)
    blocks = {}
    for a in range(d, D + 1):
        for b in range(d, a + 1):
            for k in range(b + 1):
                blocks.setdefault(a + b - 2 * k, []).append((a, b, k))
    # normalize the maps so that in one variable each Sym(A_a x_k A_b) has norm |A_a||A_b|: already the case (C_k = 1 in 1D)
    B = {l: cp.Variable((len(v), len(v)), PSD=True) for l, v in blocks.items()}
    expr = {o: [] for o in orbits}
    for l, idx in blocks.items():
        for I, (a, b, k) in enumerate(idx):
            p, q = a - k, b - k
            for J, (c, e, k2) in enumerate(idx):
                p2 = c - k2
                tot = comb(l, p2)
                for j in range(max(0, p2 - q), min(p, p2) + 1):
                    pat = (k, j, p - j, p2 - j, q - p2 + j, k2)
                    expr[canon(pat)[0]].append(comb(p, j) * comb(q, p2 - j) / tot * B[l][I, J])
    lam = cp.Variable()
    # scale each equation by its size to improve conditioning
    cons = [cp.sum(cp.hstack(expr[o])) / orbits[o][0] == orbits[o][1] - lam for o in orbits]
    prob = cp.Problem(cp.Maximize(lam), cons)
    prob.solve(solver=cp.CLARABEL)
    if verbose:
        print("d=%2d D=%2d: orbits %5d, Gram sizes up to %3d: lambda_dimfree = %.6f, lambda/d = %.6f (%s)"
              % (d, D, len(orbits), max(len(v) for v in blocks.values()), lam.value, lam.value / d, prob.status), flush=True)
    return lam.value, orbits, blocks, B


if __name__ == "__main__":
    args = [int(t) for t in sys.argv[1:]]
    for d, D in zip(args[::2], args[1::2]):
        solve(d, D)
