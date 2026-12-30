# Curated by Paata Ivanisvili
# Linear programme for the crossing example (Proposition 13.17), square G_1 scaled to (0,1)^2, delta given.
# Variables: cell averages of beta in [0,1]. Constraints: averages of beta over all initial pieces
# (a) from the left side at the heights y < c and (b) from the bottom at the abscissas x < c are at most delta.
# "full"   : both families with all lengths      -> expected maximum k_1
# "no V"   : vertical pieces only up to height c -> expected maximum at least k_2 > k_1
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def solve(delta, N, vfull=True, hfull=True):
    c = (1-delta)/2
    m = int(round(c*N)); assert abs(m-c*N) < 1e-9
    rows = []; idx = lambda i, j: i*N+j     # i = column (x), j = row (y)
    A = lil_matrix((2*m*N, N*N)); b = np.zeros(2*m*N); r = 0
    for j in range(m):
        for k in range(1, (N if hfull else m)+1):
            for i in range(k): A[r, idx(i, j)] = 1.0
            b[r] = delta*k; r += 1
    for i in range(m):
        for k in range(1, (N if vfull else m)+1):
            for j in range(k): A[r, idx(i, j)] = 1.0
            b[r] = delta*k; r += 1
    res = linprog(-np.ones(N*N), A_ub=A[:r].tocsr(), b_ub=b[:r], bounds=(0, 1), method='highs')
    return -res.fun/N**2
for delta, N in ((0.5, 40), (0.2, 40), (0.8, 40)):
    c = (1-delta)/2; k1 = (1-c)**2+2*delta*c; k2 = 1-c+delta*c
    print('delta=%.2f  k1=%.6f  LP full=%.6f | k2=%.6f  LP with vertical pieces up to c only=%.6f' %
          (delta, k1, solve(delta, N), k2, solve(delta, N, vfull=False)))
# tuning of the masses: solve (k1-delta) v1 = delta(1-delta)(1-sqrt u)^2 for ell, check k1 v1 + delta v2 = 1-phi(u)
from mpmath import mp, mpf, findroot, sqrt
mp.dps = 40
for delta in (mpf('0.05'), mpf('0.5'), mpf('0.95')):
    c = (1-delta)/2; k1 = (1-c)**2+2*delta*c; R = 3/delta; L = max(2*R+4, sqrt(2*delta*(1-delta)/(k1-delta))*2)
    v2 = 1/(4*L**2)
    F = lambda l: (k1-delta)*l**2*v2-delta*(1-delta)*(1-sqrt(1-v2-l**2*v2))**2
    lo, hi = mpf('1e-15'), mpf(1)/2
    print('delta', delta, 'signs at ends', F(lo) < 0, F(hi) > 0, end=' ')
    l = findroot(F, (lo, hi), solver='anderson', tol=1e-60); v1 = l**2*v2; u = 1-v1-v2
    print('ell = %s, k1 v1+delta v2-(1-phi) = %s' % (mp.nstr(l, 8), mp.nstr(k1*v1+delta*v2-(1-(delta*sqrt(u)+1-delta)**2), 5)))
