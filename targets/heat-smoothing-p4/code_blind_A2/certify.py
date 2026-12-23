# Curated by Paata Ivanisvili
"""Turns a floating point solution into an exact rational certificate and saves it.
usage: certify.py            (all windows, claimed constants and better ones)
For every block (K,q) a rational symmetric matrix X with X >= 0 (exact LDL^T) such that
   E f^3 L f - lam E f^4 = sum_(K,q) sum_(a,b) X_ab G_q(a,b)      coefficient by coefficient on the graph classes."""
import sys, json, time
import numpy as np, scipy.linalg as sl
from flint import fmpq, fmpq_mat
from sdp import *

F2 = lambda x: fmpq(x.numerator, x.denominator)
def back(x): return Fr(int(x.p), int(x.q))
def ldl_positive(M):                       # exact test: all pivots > 0
    n = len(M); M = [list(r) for r in M]
    for k in range(n):
        if M[k][k] <= 0: return False
        for i in range(k + 1, n):
            f = M[i][k] / M[k][k]
            for j in range(k, n): M[i][j] -= f * M[k][j]
    return True

def certify(d, D, lam, digits=5, solver='CLARABEL'):
    W, cls, bl, ent = system(d, D); G = sorted(W); n = len(G)
    st, marg, Y, S = solve_sdp(d, D, float(lam), solver=solver)
    if marg is None or marg <= 0: return None, marg
    rs = lambda x: Fr(int(float('%.3g' % x))) if x >= 100 else Fr('%.3g' % x)
    st_ = [[rs(s) for s in Sb] for Sb in S]                      # rational scales
    Yr = [[[Y[b][x][y] * S[b][x] * S[b][y] / float(st_[b][x] * st_[b][y]) for y in range(len(S[b]))] for x in range(len(S[b]))] for b in range(len(bl))]
    col = []                                                     # exact columns for scaled variables
    for b, x, y, co in ent: col.append({g: c * st_[b][x] * st_[b][y] for g, c in co.items()})
    row = [max(W[g][1], Fr(1, 10 ** 9)) for g in G]
    A = np.zeros((n, len(col)))
    for j, co in enumerate(col):
        for g, c in co.items(): A[g, j] = float(c / row[g])
    wt = np.array([1.0 if x != y else 1.0 for b, x, y, co in ent])
    _, R, P = sl.qr(A * wt, mode='economic', pivoting=True)
    if abs(R[n - 1, n - 1]) < 1e-9 * abs(R[0, 0]): return None, 'rank'
    piv = sorted(P[:n]); inp = set(piv)
    val = [None] * len(col)
    for j, (b, x, y, co) in enumerate(ent):
        if j not in inp: val[j] = Fr(round((Yr[b][x][y] + Yr[b][y][x]) / 2 * 10 ** digits), 10 ** digits)
    rhs = [W[g][0] - lam * W[g][1] for g in G]
    for j in range(len(col)):
        if j not in inp and val[j] != 0:
            for g, c in col[j].items(): rhs[g] -= c * val[j]
    M = fmpq_mat(n, n)
    for jj, j in enumerate(piv):
        for g, c in col[j].items(): M[g, jj] = F2(c)
    r = fmpq_mat(n, 1)
    for g in range(n): r[g, 0] = F2(rhs[g])
    sol = M.solve(r); dev = 0
    for jj, j in enumerate(piv):
        val[j] = back(sol[jj, 0]); b, x, y, _ = ent[j]; dev = max(dev, abs(float(val[j]) - (Yr[b][x][y] + Yr[b][y][x]) / 2))
    X = [[[Fr(0)] * len(al) for _ in al] for _, _, al in bl]
    for j, (b, x, y, co) in enumerate(ent): X[b][x][y] = X[b][y][x] = val[j]
    ok = all(ldl_positive(M_) for M_ in X)
    out = {'window': [d, D], 'lambda': str(lam), 'blocks': []}
    for b, (K, q, al) in enumerate(bl):                          # unscaled matrices X_ab (exact)
        out['blocks'].append({'K': K, 'q': q, 'index': [list(a) for a in al], 'X': [[str(X[b][x][y] * st_[b][x] * st_[b][y]) for y in range(x + 1)] for x in range(len(al))]})
    return (out if ok else None), (marg, dev, ok)

if __name__ == '__main__':
    todo = [((1, 3), '23/25'), ((1, 5), '89/100'), ((2, 4), '44/25'), ((2, 6), '42/25'), ((3, 5), '257/100'), ((3, 7), '243/100'), ((4, 6), '84/25'), ((5, 7), '41/10'),
            ((1, 3), '1841/2000'), ((1, 5), '1784/2000'), ((2, 4), '3527/2000'), ((2, 6), '3374/2000'), ((3, 5), '5146/2000'), ((3, 7), '4886/2000'), ((4, 6), '6736/2000'), ((5, 7), '8314/2000')]
    for w, l in todo:
        t0 = time.time(); c = None
        for dg in (4, 5, 6, 8, 10):
            c, info = certify(*w, Fr(l), dg)
            if c: break
        print(w, 'lambda =', l, '=', float(Fr(l)), ' certificate:', bool(c), ' (margin, change, positive) =', info, ' digits', dg, ' %.1fs' % (time.time() - t0), flush=True)
        if c:
            fn = 'cert_%d_%d_%s.json' % (*w, l.replace('/', '-')); json.dump(c, open(fn, 'w'), indent=0); 
