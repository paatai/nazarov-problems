# Curated by Paata Ivanisvili
# Some cases of code_A/survey.txt: a measure of the same mass with larger cost (40 digits, v from the constraints).  Data: witness.txt (n, K, M, number of atoms, then angle/2pi and mass of each atom).
import mpmath as mp, sys, os
mp.mp.dps = 40; here = os.path.dirname(os.path.abspath(__file__)); survey = {((2, 3, 4, 5), '4'): (-1.88440, 1.5419), ((5, 6, 7, 8), '1'): (-1.80264, 2.2953), ((5, 16, 20, 21), '4'): (-3.67015, 1.2853), ((1, 12), '2'): (-1.03225, 1.7483)}
for l in open(os.path.join(here, 'witness.txt')):
    t = l.split(); n = int(t[0]); K = [int(s) for s in t[1:n+1]]; M = mp.mpf(t[n+1]); J = int(t[n+2]); x = [mp.mpf(s) for s in t[n+3::2]]; w = [mp.mpf(s) for s in t[n+4::2]]; s = mp.fsum(w); w = [a*M/s for a in w]; N = K[-1]; assert len(x) == len(w) == J
    c = [mp.fsum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(N+1)]; d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-mp.mpf(2)/k*mp.fsum(q*c[q]*d[k-q] for q in range(1, k+1)))
    A = mp.matrix(n, N); b = mp.matrix(n, 1)
    for r, k in enumerate(K):
        b[r] = -d[k]
        for i in range(1, k+1): A[r, i-1] = d[k-i]
    v = [mp.mpc(1)]+list(A.H*mp.lu_solve(A*A.H, b)); c2 = mp.fsum(abs(t)**2 for t in v); E = [mp.mpf(1)]
    for q in range(1, n+1): E.append(2*M/q*mp.fsum(j*E[q-j] for j in range(1, q+1)))
    V = max(abs(mp.fsum(a*mp.expjpi(2*i*mp.mpf(g)/4000) for i, a in enumerate(v))) for g in range(4000)); D2 = mp.fsum(e*e for e in E); gap, U = survey[(tuple(K), mp.nstr(M, 3).rstrip('0').rstrip('.'))]; at = [abs(mp.fsum(a*mp.expjpi(2*i*y) for i, a in enumerate(v)))/V for y in x]
    print('K = %s, M = %s, %d atoms: cost^2 = %s, survey: %s; U = %s (survey %.4f), max|v|/Lambda = %s, min over atoms of |v|/max|v| = %s' % (K, mp.nstr(M, 3), J, mp.nstr(c2, 9), mp.nstr(D2*mp.e**(2*mp.mpf(gap)), 7), mp.nstr(V*V/c2, 6), U, mp.nstr(V/mp.fsum(E), 5), mp.nstr(min(at), 7)))
