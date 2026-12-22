# Curated by Paata Ivanisvili
"""Semidefinite program (floating point): largest lam for which  E f^3 L f - lam E f^4 = sum over blocks of <X_(K,q), G_(K,q)>  with X >= 0.
This is only used to find candidates; the exact verification is in certify.py / verify.py."""
import sys, time
import numpy as np, scipy.sparse as sp, cvxpy as cp
from math import sqrt
from graphs import *

def system(d, D):
    """rows = graph classes; for each block and a <= b the exact coefficients of X_ab in the row equations; scales"""
    W = quartic(d, D); cls = {G: i for i, G in enumerate(sorted(W))}; bl = blocks(d, D); ent = []; memo = {}
    for bi, (K, q, al) in enumerate(bl):
        for x, a in enumerate(al):
            for y in range(x, len(al)):
                b = al[y]
                if (a, b) not in memo: memo[(a, b)] = expand(a, b)
                co = {}
                for N, c in memo[(a, b)][q].items():
                    g = cls[canon(N)]; co[g] = co.get(g, Fr(0)) + c * (1 if x == y else 2)
                ent.append((bi, x, y, {g: c for g, c in co.items() if c != 0}))
    return W, cls, bl, ent

def scale(K, q, a):                       # natural size of sqrt(X_aa)
    i, j, r = a; A, B = i - r, j - r
    return sqrt(fac(K)) * fac(i) * fac(j) / (fac(r) * fac(A) * fac(B)) * sqrt(fac(A - q) * fac(B - q) / (fac(A) * fac(B)))

def solve_sdp(d, D, lam=None, verbose=False, solver='CLARABEL'):
    """lam = None: maximize lam.  lam given: maximize the smallest eigenvalue of the scaled blocks."""
    W, cls, bl, ent = system(d, D); n = len(cls)
    S = [np.array([scale(K, q, a) for a in al]) for K, q, al in bl]
    row = np.array([sqrt(np.prod([float(fac(g)) for g in degs(G)])) for G in sorted(W)])
    row = np.array([max(float(W[G][1]), 1e-300) for G in sorted(W)])
    Y = [cp.Variable((len(al), len(al)), PSD=True) for _, _, al in bl]
    ex = [[] for _ in range(n)]
    blk = {}
    for bi, x, y, co in ent: blk.setdefault(bi, []).append((x, y, co))
    tot = 0
    for bi, L in blk.items():
        m = len(bl[bi][2]); I = []; J = []; V = []
        for x, y, co in L:
            for g, c in co.items(): I.append(g); J.append(x * m + y); V.append(float(c) * S[bi][x] * S[bi][y] / row[g])
        tot = tot + sp.csr_matrix((V, (I, J)), shape=(n, m * m)) @ cp.vec(Y[bi], order='C')
    w3 = np.array([float(W[G][0]) for G in sorted(W)]) / row; w4 = np.array([float(W[G][1]) for G in sorted(W)]) / row
    if lam is None:
        l = cp.Variable(); pr = cp.Problem(cp.Maximize(l), [tot == w3 - l * w4])
    else:
        l = cp.Variable(); pr = cp.Problem(cp.Maximize(l), [tot == w3 - lam * w4] + [Yb >> l * np.eye(Yb.shape[0]) for Yb in Y] + [l <= 1])
    pr.solve(solver=solver, verbose=verbose)
    return pr.status, (None if l.value is None else float(l.value)), [Yb.value for Yb in Y], S

if __name__ == '__main__':
    claim = {(1, 3): 0.92, (1, 5): 0.89, (2, 4): 1.76, (2, 6): 1.68, (3, 5): 2.57, (3, 7): 2.43, (4, 6): 3.36, (5, 7): 4.10}
    for w in claim:
        t0 = time.time(); st, l, Y, S = solve_sdp(*w); print(w, 'status', st, ' SDP optimum', l, ' claimed', claim[w], ' time %.1f' % (time.time() - t0), flush=True)
