# Curated by Paata Ivanisvili
# Independent sanity test (evidence only): Lemma 3 for arbitrary non-symmetric d, Theorem B with one-sided kernels, Corollaries E1 and E2 for Markov chains.
import numpy as np
rng = np.random.default_rng(20261221)

def qconst(d):                      # best K in d(u,w) <= K max(d(u,v), d(v,w)), but at least 2
    n = len(d); return max(2., max((d/np.maximum(d[:, [v]], d[[v], :])).max() for v in range(n)))
def metrize(d, beta):
    D = d**(1/beta)
    for v in range(len(d)): D = np.minimum(D, D[:, [v]] + D[[v], :])
    return D
def bound(U, Ux, dx, d, mu, K, S_norm, gam):   # log of the right side of Theorem B at x
    L = np.log2(K); return K**2*(1 - gam**(-1/L))**(-2*L)*S_norm*(mu/dx).sum()

# Lemma 3: completely random positive matrices
bad = 0.
for _ in range(4000):
    n = int(rng.integers(2, 12)); d = 10**rng.uniform(-rng.uniform(.1, 3), 0, size=(n, n)); K = qconst(d); beta = 2*np.log2(K); D = metrize(d, beta)
    bad = max(bad, (D**beta/d).max() - 1, (d/(K**2*D**beta)).max() - 1)
print("Lemma 3, random non-symmetric d: max violation %.1e" % bad)

# Theorem B: random d, kernel k <= 1/d arbitrary (sparse, non-symmetric), S_gamma bounded although ||U|| may exceed 1 (spectral radius < 1)
w = -np.inf; big = 0; N = 0
for _ in range(4000):
    n = int(rng.integers(2, 14)); d = 10**rng.uniform(-rng.uniform(.1, 2), 0, size=(n, n)); K = qconst(d)
    k = 1/d*rng.uniform(size=(n, n))**rng.integers(0, 3)*(rng.uniform(size=(n, n)) < rng.uniform(.3, 1)); x = 0; kx = 1/d[x]*rng.uniform(.2, 1, size=n)
    mu = 10**rng.uniform(-2, 1, size=n); r = max(abs(np.linalg.eigvals(k*mu[None])))
    if r < 1e-12: continue
    rho = rng.uniform(.05, .97); mu *= rho/r; U = k*mu[None]; gam = 1 + (1/rho - 1)*rng.uniform(.05, .95); s = np.sqrt(mu)
    B = s[:, None]*k*s[None]; big += np.linalg.norm(B, 2) > 1
    Sn = np.linalg.norm(np.linalg.inv(np.eye(n) - gam*B), 2)
    gauge = 1 + (kx*mu)@np.linalg.solve(np.eye(n) - U, np.ones(n)); N += 1
    w = max(w, np.log(gauge)/bound(U, kx, d[x], d, mu, K, Sn, gam))
print("Theorem B: %d cases (%d with ||U||>1); max of log E e^A / bound = %.3f (must be <= 1)" % (N, big, w))

# E1 (exit from V, only ||T_V|| < 1) and E2 (non-symmetric chains, G comparable with a symmetric kernel)
w1 = w2 = -np.inf; big = 0; N1 = N2 = 0
for _ in range(3000):
    n = int(rng.integers(4, 14)); P = rng.normal(size=(n, 2))*10**rng.uniform(-1, 1, size=(n, 1)); s = rng.uniform(.3, 1.8)
    c = (np.linalg.norm(P[:, None] - P[None], axis=2) + np.eye(n))**(-2 - s)*(1 - np.eye(n)); kill = 10**rng.uniform(-3, 0, size=n)
    Q = c - np.diag(c.sum(1) + kill); G = np.linalg.inv(-Q); x, y = 0, 1; h = G[:, y]; d = h[:, None]*h[None]/G; K = qconst(d); L = np.log2(K)
    V = np.unique(np.r_[x, np.flatnonzero(rng.uniform(size=n) < .6)]); q = np.zeros(n); q[V] = 10**rng.uniform(-2, 1, size=len(V))
    GV = np.linalg.inv(-Q[np.ix_(V, V)]); sq = np.sqrt(q[V]); nv = np.linalg.norm(sq[:, None]*GV*sq[None], 2); rho = rng.uniform(.1, .95); q *= rho/nv
    big += np.linalg.norm(np.sqrt(q)[:, None]*G*np.sqrt(q)[None], 2) > 1
    UV = GV*h[V][None]/h[V][:, None]*q[V][None]; gauge = np.linalg.solve(np.eye(len(V)) - UV, np.ones(len(V)))[list(V).index(x)]
    gam = rho**-.5; C = K**2*(1 - gam**(-1/L))**(-2*L)/(1 - gam*rho); mean = (G[x]*h*q).sum()/h[x]
    w1 = max(w1, np.log(gauge)/(C*mean)); N1 += 1
    # E2: perturb the rates non-symmetrically
    a = c*rng.uniform(1, 1.5, size=(n, n)); Qn = a - np.diag(a.sum(1) + kill); Gn = np.linalg.inv(-Qn); hn = Gn[:, y]; dn = hn[:, None]*hn[None]/Gn; Kn = qconst(dn); Ln = np.log2(Kn)
    q2 = 10**rng.uniform(-2, 1, size=n); r = max(abs(np.linalg.eigvals(Gn*q2[None]))); q2 *= rho/r; s2 = np.sqrt(q2)
    Sn = np.linalg.norm(np.linalg.inv(np.eye(n) - gam*s2[:, None]*Gn*s2[None]), 2)
    U2 = Gn*hn[None]/hn[:, None]*q2[None]; g2 = np.linalg.solve(np.eye(n) - U2, np.ones(n))[x]
    w2 = max(w2, np.log(g2)/(Kn**2*(1 - gam**(-1/Ln))**(-2*Ln)*Sn*U2[x].sum())); N2 += 1
print("E1: %d cases (%d with ||T||>1); max ratio %.3f.   E2: %d cases; max ratio %.3f" % (N1, big, w1, N2, w2))

# Ultrametric case (Remark 4.2, conditioned form): 1/G ultrametric, constant (1-||T||)^{-1}
w = -np.inf
for _ in range(4000):
    depth = int(rng.integers(1, 5)); n = 2**depth; coef = 10**rng.uniform(-1, 1, size=(depth + 1, n)); G = np.zeros((n, n))
    for l in range(depth + 1):
        blk = np.arange(n) >> (depth - l); G += (blk[:, None] == blk[None])*coef[l][blk][:, None]
    d = 1/G; assert all((d <= np.maximum(d[:, [v]], d[[v], :])*(1 + 1e-12)).all() for v in range(n))
    q = 10**rng.uniform(-2, 1, size=n)*(rng.uniform(size=n) < .7)
    if q.max() == 0: continue
    nr = np.linalg.norm(np.sqrt(q)[:, None]*G*np.sqrt(q)[None], 2); rho = rng.uniform(.05, .97); q *= rho/nr
    x, y = rng.integers(n, size=2); H = np.linalg.solve(np.eye(n) - G*q[None], G); m = (G[x]*q*G[:, y]).sum()/G[x, y]
    if m > 0: w = max(w, np.log(H[x, y]/G[x, y])*(1 - rho)/m)
print("Ultrametric kernels: max of log(calG/G) (1-||T||) / (G_2/G) = %.6f (must be <= 1)" % w)
