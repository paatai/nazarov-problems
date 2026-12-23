# Curated by Paata Ivanisvili
# Dimension-free sum-of-squares certificates for p = 4 in Gauss space, all two-row Young channels.
# As in sos_all_dim.py, but the squares are || sum_I beta_I Pi_{l,j}(A_a x_k A_b) ||^2, where Pi_{l,j} is the projection of
# Sym^p (x) Sym^q (p = a-k, q = b-k, p+q = l) onto the Young shape (l-j, j), 0 <= j <= min(p,q). j = 0 gives the symmetric class.
# The block kernel K^{(j)}_{p,p'}(i), i = number of legs from vertex 1 to vertex 3, is computed exactly:
#   h(t) = (-1)^t C(l-2j+t, t)/C(j, t) (harmonic function on j-subsets of [l], t = intersection with a fixed j-set),
#   K(i) = sum over R in S, R' in S', |R| = |R'| = j, |R cap R'| = t of h(t)/h(j), |S| = p, |S'| = p', |S cap S'| = i,
# and its weight is l!/(i!(p-i)!(p'-i)!(q-p'+i)!). Scalings of rows and columns are absorbed in the PSD matrices.
# usage: python3 sos_young.py [--sym] d D [d D ...]     (--sym: only j = 0)
import sys
from math import comb, factorial, lgamma, exp, sqrt
from functools import lru_cache
from fractions import Fraction
import numpy as np
import cvxpy as cp
from sos_all_dim import canon

jmax_global = None


@lru_cache(None)
def h_ratio(l, j):
    h = [Fraction((-1) ** t * comb(l - 2 * j + t, t), comb(j, t)) for t in range(j + 1)]
    return [x / h[j] for x in h]


@lru_cache(None)
def kernel(l, j, p, p2, i):
    # K(i) for |S| = p, |S'| = p2, |S cap S'| = i
    hr = h_ratio(l, j)
    s = Fraction(0)
    for t in range(min(i, j) + 1):
        for u in range(min(i - t, j - t) + 1):
            if j - t - u > p - i:
                continue
            for v in range(min(i - t - u, j - t) + 1):
                if j - t - v > p2 - i:
                    continue
                s += hr[t] * comb(i, t) * comb(i - t, u) * comb(p - i, j - t - u) * comb(i - t - u, v) * comb(p2 - i, j - t - v)
    return float(s)


def orbit_table(d, D):
    lf = [lgamma(i + 1) for i in range(2 * D + 2)]
    orbits = {}
    for k12 in range(D + 1):
        for k13 in range(D + 1 - k12):
            for k14 in range(max(0, d - k12 - k13), D + 1 - k12 - k13):
                for k23 in range(D + 1 - max(k12, k13)):
                    for k24 in range(max(0, d - k12 - k23), D + 1 - k12 - k23):
                        for k34 in range(max(0, d - k13 - k23, d - k14 - k24), D + 1 - max(k13 + k23, k14 + k24)):
                            k = (k12, k13, k14, k23, k24, k34)
                            c, size = canon(k)
                            if c not in orbits:
                                n = (k12 + k13 + k14, k12 + k23 + k24, k13 + k23 + k34, k14 + k24 + k34)
                                orbits[c] = (size * exp(sum(lf[v] for v in n) / 2 - sum(lf[v] for v in k)), sum(k) / 2.0)
    return orbits


def solve(d, D, jmax=99, weight=None, verbose=True):
    orbits = orbit_table(d, D)
    blocks = {}
    for a in range(d, D + 1):
        for b in range(d, a + 1):
            for k in range(b + 1):
                p, q = a - k, b - k
                for j in range(min(p, q, jmax) + 1):
                    if a == b and j % 2:
                        continue
                    blocks.setdefault((p + q, j), []).append((a, b, k))
    B = {key: cp.Variable((len(v), len(v)), PSD=True) for key, v in blocks.items()}
    expr = {o: [] for o in orbits}
    fl = [lgamma(i + 1) for i in range(4 * D + 2)]
    for (l, j), idx in blocks.items():
        diag = []
        for (a, b, k) in idx:
            p, q = a - k, b - k
            diag.append(sum(abs(kernel(l, j, p, p, i)) * exp(fl[l] - fl[i] - fl[p - i] - fl[p - i] - fl[q - p + i])
                            for i in range(max(0, p - q), p + 1)))
        diag = [1 / sqrt(max(x, 1e-300)) for x in diag]
        for I, (a, b, k) in enumerate(idx):
            p, q = a - k, b - k
            for J, (c, e, k2) in enumerate(idx):
                p2 = c - k2
                for i in range(max(0, p2 - q), min(p, p2) + 1):
                    w = kernel(l, j, p, p2, i) * exp(fl[l] - fl[i] - fl[p - i] - fl[p2 - i] - fl[q - p2 + i]) * diag[I] * diag[J]
                    if abs(w) > 1e-15:
                        pat = (k, i, p - i, p2 - i, q - p2 + i, k2)
                        expr[canon(pat)[0]].append(w * B[(l, j)][I, J])
    # drop blocks without any effect (all coefficients cancel after collecting orbits)
    lam = cp.Variable()
    wfun = weight if weight else (lambda K: K)
    cons = []
    for o in orbits:
        lhs = cp.sum(cp.hstack(expr[o])) / orbits[o][0] if expr[o] else 0
        cons.append(lhs == wfun(orbits[o][1]) - lam)
    prob = cp.Problem(cp.Maximize(lam), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-9, max_iter=200)
    if verbose:
        print("d=%2d D=%2d: orbits %5d, blocks %3d, largest %3d: lambda = %.7f, lambda/d = %.6f (%s)"
              % (d, D, len(orbits), len(blocks), max(len(v) for v in blocks.values()), lam.value, lam.value / d, prob.status), flush=True)
    return lam.value, orbits, blocks, B


if __name__ == "__main__":
    args = sys.argv[1:]
    jm = 99
    if args and args[0] == "--sym":
        jm = 0
        args = args[1:]
    args = [int(t) for t in args]
    for d, D in zip(args[::2], args[1::2]):
        solve(d, D, jm)
