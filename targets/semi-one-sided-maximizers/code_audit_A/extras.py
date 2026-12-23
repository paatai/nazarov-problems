# Curated by Paata Ivanisvili
# Checks of the additions in audit_hostile_A.md: (1) large sieve bound U <= (N+1/delta)/J at maximizers (equality for K = {k}, M = 1/2); (2) identity int z v' dmu = -(1/2) sum_{k in K} k q_k conj(d_k), v = sum_j q_j C_j,
# and sum_{k in K} q_k conj(d_k) = 1 - cost^2, for random measures; for K = {k}: int Re(z v') dmu = (k/2)(cost^2-1);  (3) dense heads: U/(1+(n/M)^{1/2}) for growing n/M (limit sqrt 2), log D^2/(4 (2nM)^{1/2}).
import mpmath as mp, random
mp.mp.dps = 40; random.seed(5)
def delta(c, N):
    d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-mp.mpf(2)/k*mp.fsum(q*c[q]*d[k-q] for q in range(1, k+1)))
    return d
e = f = 0
for _ in range(60):
    J = random.randint(1, 5); w = [mp.mpf(random.expovariate(1)) for _ in range(J)]; x = [mp.mpf(random.random()) for _ in range(J)]; n = random.randint(1, 4); K = sorted(random.sample(range(1, 12), n)); N = K[-1]; c = [mp.fsum(a*mp.expjpi(-2*q*b) for a, b in zip(w, x)) for q in range(N+1)]; d = delta(c, N); I = [0]+K
    G = mp.matrix(n+1); b = mp.matrix(n+1, 1); b[0] = 1
    for r, i in enumerate(I):
        for s, j in enumerate(I): G[r, s] = mp.fsum(mp.conj(d[j-q])*d[i-q] for q in range(min(i, j)+1))           # <C_j, C_i>
    q = mp.lu_solve(G, b); v = [mp.fsum(q[s]*mp.conj(d[j-i]) for s, j in enumerate(I) if j >= i) for i in range(N+1)]; c2 = mp.fsum(abs(t)**2 for t in v)
    L = mp.fsum(a*mp.fsum(i*t*mp.expjpi(2*i*y) for i, t in enumerate(v)) for a, y in zip(w, x)); R = -mp.fsum(j*q[s]*mp.conj(d[j]) for s, j in enumerate(I))/2; e = max(e, abs(L-R)/(1+abs(R))); f = max(f, abs(mp.fsum(q[s]*mp.conj(d[j]) for s, j in enumerate(I) if j)-1+c2)/c2)
    if n == 1: e = max(e, abs(L-N*(c2-1)/2)/c2)
print('(2) identities: rel. errors', mp.nstr(e, 3), mp.nstr(f, 3))
print('(1) K = {k}, k-periodic measure: J = k atoms, delta = 1/k, bound (N+1/delta)/J = 2;  U = (1+2M)^2/(1+4M^2) at M = 1/2:', mp.mpf(4)/2)
for M, n in ((1, 10), (1, 100), (1, 1000), (.1, 1000), (5, 4000)):
    M = mp.mpf(M); E = [mp.mpf(1)]; s = t = mp.mpf(0)
    for q in range(1, n+1): s += E[-1]; t += s; E.append(2*M*t/q)
    L = mp.fsum(E); D2 = mp.fsum(z*z for z in E); U = L*L/D2; print('(3) K = {1..%d}, M = %s: U = %s, U/(2n/M)^(1/2) = %s, U/(1+(n/M)^(1/2)) = %s, log D^2/(4(2nM)^(1/2)) = %s' % (n, mp.nstr(M, 3), mp.nstr(U, 6), mp.nstr(U/mp.sqrt(2*n/M), 5), mp.nstr(U/(1+mp.sqrt(n/M)), 5), mp.nstr(mp.log(D2)/(4*mp.sqrt(2*n*M)), 4)))
