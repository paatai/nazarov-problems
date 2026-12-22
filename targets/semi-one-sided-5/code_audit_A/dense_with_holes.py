# Curated by Paata Ivanisvili
"""Conjecture X for nearly dense heads K = {1,...,N} minus H, |H| = 1, 2, 3, and one atom of mass M.  Own formula: (delta v)_{<=N} = Q := 1 + sum_{j in H} q_j z^j means v_{<=N} = (phi Q)_{<=N}, phi = 1/delta, so
cost(K)^2 = min_q |(phi Q)_{<=N}|^2 = Schur complement in the Gram matrix of the vectors (z^j phi)_{<=N}, j in {0} u H.  For one atom phi has the coefficients E_q(M) > 0.
Reported: max of log cost(K) - log D(M,|K|) over all H and M (must be <= 0; H = {N} is excluded, it is the dense head)."""
import numpy as np, itertools
def E(n, M):
    e = np.zeros(n+1, dtype=np.longdouble); e[0] = 1; s = t = np.longdouble(0)
    for q in range(1, n+1): s += e[q-1]; t += s; e[q] = 2*M*t/q
    return e
worst = {}
for N in list(range(2, 26))+[30, 40, 60]:
    for M in np.geomspace(.01, 200, 30):
        e = E(N, np.longdouble(M)); S = np.array([np.concatenate([np.zeros(j, dtype=np.longdouble), e[:N+1-j]]) for j in range(N+1)]); G = S@S.T; D2 = np.cumsum(e**2); g = G[0]; dg = np.diag(G)
        c1 = G[0, 0]-g[1:N]**2/dg[1:N]
        if N >= 2: i = c1.argmax(); v = .5*np.log(c1[i]/D2[N-1]); worst.setdefault(1, []).append((float(v), N, float(M), (int(i)+1,)))
        if N >= 4:
            a, b = np.triu_indices(N-1, 1); a = a+1; b = b+1; det = dg[a]*dg[b]-G[a, b]**2; q = (g[a]**2*dg[b]-2*g[a]*g[b]*G[a, b]+g[b]**2*dg[a])/det; c2 = G[0, 0]-q; i = c2.argmax(); v = .5*np.log(c2[i]/D2[N-2]); worst.setdefault(2, []).append((float(v), N, float(M), (int(a[i]), int(b[i]))))
        if 6 <= N <= 16:
            for H in itertools.combinations(range(1, N), 3): A = G[np.ix_(H, H)].astype(float); w = g[list(H)].astype(float); v = .5*np.log((float(G[0, 0])-w@np.linalg.solve(A, w))/float(D2[N-3])); worst.setdefault(3, []).append((v, N, float(M), H)) if v > -.2 else None
for h in worst: print('holes %d: largest log cost - log D: %s' % (h, sorted(worst[h], reverse=True)[:3])); w5 = [x for x in worst[h] if x[2] > .9]; print('          with M >= 1: %s' % (sorted(w5, reverse=True)[:3],))
