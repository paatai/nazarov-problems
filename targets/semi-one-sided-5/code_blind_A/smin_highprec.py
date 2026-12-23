# Curated by Paata Ivanisvili
# Even the weaker statement "for every mu, K some atom zeta of mu has |v(zeta)|^2 <= Psi_n(||v||^2)" fails: K={2,3}, mu = (M/2)(delta_1+delta_a),
# a = exp(1.031 pi i), M = 403.4.  60-digit arithmetic (mpmath).  Conjecture X is not violated there.
from mpmath import mp, mpf, mpc, matrix, lu_solve, expjpi
mp.dps = 60
def series(th, w, M, m):
    h = [2*M*sum(wj*expjpi(-q*t) for t, wj in zip(th, w)) for q in range(m+1)]; d = [mpf(1)]
    for j in range(1, m+1): d.append(-sum(q*h[q]*d[j-q] for q in range(1, j+1))/j)
    return d
def solve(d, K):
    m = max(K); A = matrix(len(K), m)
    for i, k in enumerate(K):
        for j in range(1, k+1): A[i, j-1] = d[k-j]
    y = lu_solve(A*A.H, matrix([-d[k] for k in K])); v = A.H*y; v = [mpc(1)]+[v[i] for i in range(m)]
    return v, sum(abs(x)**2 for x in v)
def Esum(t, n):
    e = [mpf(1)]
    for j in range(1, n+1): e.append(sum(2*t*q*e[j-q] for q in range(1, j+1))/j)
    return e
def Psi(n, c):
    lo, hi = mpf(0), mpf(1)
    while sum(x*x for x in Esum(hi, n)) < c: hi *= 2
    for _ in range(220):
        mid = (lo+hi)/2
        if sum(x*x for x in Esum(mid, n)) < c: lo = mid
        else: hi = mid
    return sum(Esum(lo, n))**2
for M in (mpf('100'), mpf('403.4'), mpf('1000')):
    th = [mpf(0), mpf('1.031')]; K = [2, 3]; d = series(th, [mpf(1)/2]*2, M, 3); v, c = solve(d, K); P = Psi(2, c)
    vals = [abs(sum(v[j]*expjpi(j*x) for j in range(4)))**2 for x in th]
    print('M=%s cost^2=%s D^2=%s |v|^2/Psi_2 at the two atoms: %s' % (mp.nstr(M, 6), mp.nstr(c, 12), mp.nstr(sum(x*x for x in Esum(M, 2)), 12), [mp.nstr(x/P, 10) for x in vals]))
