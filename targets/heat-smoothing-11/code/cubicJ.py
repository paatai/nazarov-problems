# Curated by Paata Ivanisvili
# p = 4, diffusions, all levels -> 1 (Jordan block of order L): phi_k = (N-1)^k f, N phi_k = phi_k+phi_{k+1}, phi_L = 0, trajectories e^{-t} * polynomial of degree < L.
# cubic field B_k(phi):  (1a) <e, DB(phi) e> <= 3 s^2 sig^2 (s = phi_0, sig = e_0),  (2') Sum B_k (phi_k+phi_{k+1}) - c s^4 = sum of squares.   best c
import numpy as np, cvxpy as cp, scipy.sparse as sp, itertools as it, sys, time, warnings
from collections import defaultdict
warnings.filterwarnings('ignore')
def solve(L, solver='CLARABEL', scale=1.0, **kw):
    M3 = list(it.combinations_with_replacement(range(L), 3)); n3 = len(M3); ng = L*n3; g = cp.Variable(ng); c = cp.Variable(); w = [scale**k for k in range(L)]
    lin1 = defaultdict(lambda: defaultdict(float)); lin2 = defaultdict(lambda: defaultdict(float))
    for i in range(L):
        for a, m in enumerate(M3):
            k = i*n3+a; lin2[tuple(sorted(m+(i,)))][k] += 1.0
            if i+1 < L: lin2[tuple(sorted(m+(i+1,)))][k] += w[i+1]/w[i]
            for q in range(3): lin1[(tuple(sorted(m[:q]+m[q+1:])), tuple(sorted((m[q], i))))][k] += 1.0
    op = [(i, j) for i in range(L) for j in range(L)]; Io = {p: i for i, p in enumerate(op)}; up = [(i, j) for i in range(L) for j in range(i, L)]; nu = len(up); n = L*L
    X1 = cp.Variable((n, n), PSD=True); X2 = cp.Variable((nu, nu), PSD=True); cons = []
    # (1a): 3 s^2 sig^2 - sum = Gram in phi_i e_j
    keys = [(p, q) for p in up for q in up]; K = {k: r for r, k in enumerate(keys)}; R, C, V = [], [], []
    for x, (i, j) in enumerate(op):
        for y, (k, l) in enumerate(op): R.append(K[(tuple(sorted((i, k))), tuple(sorted((j, l))))]); C.append(x+n*y); V.append(1.0)
    A1 = sp.csr_matrix((V, (R, C)), shape=(len(keys), n*n)); R, C, V = [], [], []
    for k, d in lin1.items():
        for a, v in d.items(): R.append(K[k]); C.append(a); V.append(v)
    L1 = sp.csr_matrix((V, (R, C)), shape=(len(keys), ng)); rhs = np.zeros(len(keys)); rhs[K[((0, 0), (0, 0))]] = 3.0; cons.append(A1 @ cp.vec(X1, order='F')+L1 @ g == rhs)
    M4 = list(it.combinations_with_replacement(range(L), 4)); K4 = {k: r for r, k in enumerate(M4)}; R, C, V = [], [], []
    for x, p in enumerate(up):
        for y, q in enumerate(up): R.append(K4[tuple(sorted(p+q))]); C.append(x+nu*y); V.append(1.0)
    A2 = sp.csr_matrix((V, (R, C)), shape=(len(M4), nu*nu)); R, C, V = [], [], []
    for k, d in lin2.items():
        for a, v in d.items(): R.append(K4[k]); C.append(a); V.append(v)
    L2 = sp.csr_matrix((V, (R, C)), shape=(len(M4), ng)); e = np.zeros(len(M4)); e[K4[(0, 0, 0, 0)]] = 1.0; cons.append(L2 @ g-c*e == A2 @ cp.vec(X2, order='F'))
    pr = cp.Problem(cp.Maximize(c), cons); t = time.time()
    try: pr.solve(solver=solver, **kw)
    except Exception as ex: return None, 'fail', time.time()-t
    return c.value, pr.status, time.time()-t
if __name__ == '__main__':
    for L in range(1, 9):
        r = [solve(L, scale=s) for s in (1.0, 2.0)]; print('L = %d' % L, ' '.join('c = %s %s %.0fs |' % (None if x[0] is None else '%.4f' % x[0], x[1], x[2]) for x in r), flush=True)
