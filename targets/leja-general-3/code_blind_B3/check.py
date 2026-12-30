# Curated by Paata Ivanisvili
# Numerical evidence for the blind reconstruction N162 (no proof depends on it).
# K = planar four-corner Cantor set with ratio lam. (1) kernel J_s of -A^{1+s} on 4^L cells: smallest and largest value of
# J_s d^{2+s}, off-diagonal, for several s. (2) nodes X with positive cost c_F(X;y): smallest ratio d(X,F)/d(X,y).
# (3) Leja sequence on 4^L2 points: max over y of log(|w_N|/|w_N(y)|)/(1+log(1/dist(y,nodes))).
import numpy as np
rng = np.random.default_rng(1)
def cantor(lam, L):
    z = np.array([0j]); size = 1.0
    for l in range(L):
        z = np.concatenate([z+(1-lam)*size*c for c in (0, 1, 1j, 1+1j)]); size *= lam
    return z, size
def addresses(L):
    n = 4**L; a = np.arange(n); dig = []  # the last subdivision is the most significant digit
    for l in range(L): dig.append(a % 4); a = a//4
    return np.array(dig)  # dig[l] = digit of generation l+1
def setup(lam, L):
    z, size = cantor(lam, L); n = len(z)
    with np.errstate(divide='ignore'): M = np.log(np.abs(z[:, None]-z[None, :]))
    np.fill_diagonal(M, np.log(0.45*size))
    big = np.block([[M, np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]])
    inv = np.linalg.inv(big); mu = inv[:n, n]; Bq = inv[:n, :n]
    A = -Bq/np.sqrt(mu[:, None]*mu[None, :]); A = (A+A.T)/2
    dig = addresses(L); d = np.ones((n, n)); same = np.ones((n, n), bool)
    for l in range(L):
        same &= dig[l][:, None] == dig[l][None, :]
        key = np.zeros(n, int)
        for t in range(l+1): key = key*4+dig[t]
        mass = np.bincount(key, weights=mu)[key]
        d = np.where(same, mass[:, None], d)
    return z, mu, A, M, d
for lam in (0.3, 0.2, 0.1):
    z, mu, A, M, d = setup(lam, 5); n = len(z)
    w, V = np.linalg.eigh(A); w = np.maximum(w, 0); off = ~np.eye(n, dtype=bool)
    print('lam=%.2f n=%d min mu=%.2e max mu=%.2e' % (lam, n, mu.min(), mu.max()))
    for s in (0.05, 0.1, 0.2, 0.4, 0.7):
        P = (V*w**(1+s)) @ V.T; J = -P/np.sqrt(mu[:, None]*mu[None, :]); R = (J*d**(2+s))[off]
        print('   s=%.2f  J_s d^(2+s) in [%.3f, %.3f]' % (s, R.min(), R.max()))
        if s == 0.1: Js = J.copy()
    # (2) hitting distributions for the chain with rates J_s(z,w) mu(w), s = 0.1
    Q = Js*mu[None, :]; np.fill_diagonal(Q, 0); np.fill_diagonal(Q, -Q.sum(1)); worst = 9.; maxpos = 0.
    for trial in range(60):
        F = rng.choice(n, size=int(rng.integers(1, 40)), replace=False); I = np.setdiff1d(np.arange(n), F)
        H = np.linalg.solve(-Q[np.ix_(I, I)], Q[np.ix_(I, F)])   # H[y,b] = P_y(Z hits F at b)
        cost = H @ M[np.ix_(F, I)]-M[np.ix_(I, I)]                 # cost[y,X]
        dF = d[np.ix_(I, F)].min(1); pos = (cost > 1e-9) & ~np.eye(len(I), dtype=bool)
        ratio = dF[None, :]/d[np.ix_(I, I)]
        worst = min(worst, ratio[pos].min()); maxpos = max(maxpos, (cost/(1+np.log(np.maximum(dF[:, None]/d[np.ix_(I, I)], 1))))[pos].max())
    print('   positive costs: min d(X,F)/d(X,y) = %.4f, max cost/(1+log+) = %.3f' % (worst, maxpos))
for lam in (0.45, 0.3, 0.1):
    z, size = cantor(lam, 7); n = len(z); logw = np.zeros(n); dist = np.full(n, 9.); k = int(rng.integers(n)); out = []
    for N in range(1, 1501):
        r = np.abs(z-z[k]); dist = np.minimum(dist, r)
        with np.errstate(divide='ignore'): logw += np.log(r)
        ok = dist > 0
        if N in (10, 50, 200, 500, 1000, 1500):
            out.append('N=%d: %.2f' % (N, ((logw[ok].max()-logw[ok])/(1+np.log(1/dist[ok]))).max()))
        k = int(np.argmax(np.where(ok, logw, -np.inf)))
    print('Leja, lam=%.2f: max h_N/(1+log 1/dist): ' % lam+', '.join(out))
