# Curated by Paata Ivanisvili
"""Second attempt to refute R8: start the minimisation of refute_R8.py from coefficients that are nearly extremal in L^2 on the length 1
(least eigenvectors of the Gram matrix of e(l_j t) on (-1/2,1/2), weighted by j), for sets as in R8 whose frequencies are pushed to the right
on one side and to the left on the other side of a point (the pattern l_j = j + sgn(j)/4 at which the L^2 lower bound is lost).
Printed: least eigenvalue of the Gram matrix, smallest quotient found, and the quotient for as many consecutive integers. Evidence only."""
import numpy as np
from refute_R8 import quotient, runs
def sets(kind, r, d):
    """r groups on each side of 0; every group: one integer (two for kind 2), then one exception"""
    left, right = [], []; x = 0
    for _ in range(r):                                          # to the right of 0: integer(s) n, exception n+1+d or n+2-d
        g = [x] if kind < 2 else [x, x + 1]; right += g; x = g[-1]; right.append(x + 1 + d); x += 3
    x = -3
    for _ in range(r):
        g = [x] if kind < 2 else [x, x - 1]; left += g; x = g[-1]; left.append(x - 1 - d); x -= 3
    return np.array(sorted(left + right), float)
def attack(lam, **kw):
    lam = lam - np.round(lam.mean()); N = len(lam); G = np.sinc(lam[:, None] - lam[None, :]); w, V = np.linalg.eigh(G); j = np.arange(1, N + 1)
    W = G / np.outer(1 / j, 1 / j) ; w2, V2 = np.linalg.eigh(W)     # ||f||_2^2 / sum |a_j|^2/j^2
    st = [np.sign(V[:, 0]) + (V[:, 0] == 0), np.sign(V[:, 1]) + (V[:, 1] == 0), np.sign(V2[:, 0]) + (V2[:, 0] == 0)]
    return w[0], quotient(lam, starts=st, **kw)[0]
if __name__ == '__main__':
    kw = dict(its=25, outer=3, over=5); ref = {}
    for kind in (1, 2):
        for d in (.02, .25, .5, .75, .98):
            out = []
            for r in (4, 8, 16):
                lam = sets(kind, r, d); N = len(lam)
                if N not in ref: ref[N] = quotient(np.arange(N), **kw)[0]
                w, q = attack(lam, **kw); out.append('N=%d: eig %.3f, q %.4f (integers %.4f)' % (N, w, q, ref[N]))
            print('groups of %d integers and one exception, d=%.2f: ' % (kind, d), ';  '.join(out), flush=True)
    # one long run on each side, exceptions only near the middle
    for e in (1, 3, 6):
        out = []
        for L in (12, 40):
            lam = np.concatenate([sets(1, e, .25)]); lam = np.concatenate([np.arange(-L, 0) + np.floor(lam[0]) - 1, lam, np.ceil(lam[-1]) + 1 + np.arange(L)]); N = len(lam)
            if N not in ref: ref[N] = quotient(np.arange(N), **kw)[0]
            w, q = attack(lam, **kw); out.append('N=%d: eig %.3f, q %.4f (integers %.4f)' % (N, w, q, ref[N]))
        print('%d exceptions between two long runs: ' % (2 * e), ';  '.join(out), flush=True)
