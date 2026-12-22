"""Proposition 3.1 on small models: N signs, frequencies m_1..m_N, theta on a grid.
For a set E we compute (a) sum_j E_nu y_j^2 against 2H for the given and for random orders of the signs,
(b) the number of eigenvalues of g -> int_E |g|^2 below mu(E)/2 (= the smallest possible dim V) against 64 H,
(c) the space V of the proof: its dimension and the lower bound for g orthogonal to V.  Evidence only."""
import itertools, math
import numpy as np
rng = np.random.default_rng(2)
e = lambda x: np.exp(2j*np.pi*x)

def model(N, M, freq):
    S = np.array(list(itertools.product((1, -1), repeat=N)))            # 2^N x N
    th = (np.arange(M)+.5)/M
    P = e(np.outer(th, freq))                                            # M x N
    return S, th, P
def analyse(S, P, E, order):
    """E: boolean array (2^N, M)"""
    N = S.shape[1]; mu = E.mean(); H = -math.log(mu)
    nu = E/E.sum()
    ptheta = nu.sum(0)                                                   # nu-law of theta
    Ey2 = np.zeros(N); Y = np.zeros((E.shape[0], E.shape[1], N))
    # y_j(theta, xi_{before j}) by grouping on the previous signs
    key = np.zeros(S.shape[0], dtype=np.int64)
    for r, j in enumerate(order):
        G = key.max()+1
        num = np.zeros((G, E.shape[1])); den = np.zeros((G, E.shape[1]))
        np.add.at(num, key, nu*S[:, j][:, None]); np.add.at(den, key, nu)
        y = np.where(den > 0, num/np.where(den > 0, den, 1), 0)
        Y[:, :, j] = y[key]; Ey2[j] = (nu*y[key]**2).sum()
        key = key*2+(S[:, j] > 0)
    A = np.einsum('wt,wj,wk,tj,tk->jk', nu, S, S, P.conj(), P, optimize=True)      # <phi_k,phi_j>_nu
    ev = np.linalg.eigvalsh(A)
    small = int((ev < .5-1e-12).sum())
    YY = np.einsum('wt,wtj,wtk,tj,tk->jk', nu, Y, Y, P.conj(), P, optimize=True)
    lam, U = np.linalg.eigh(YY)
    V = [np.eye(N)[:, j] for j in range(N) if Ey2[j] > 1/16]+[U[:, i] for i in range(N) if lam[i] > 1/16]
    if V:
        Q, R = np.linalg.qr(np.array(V).T.astype(complex)); rk = np.linalg.matrix_rank(np.array(V).T, tol=1e-9)
        u, s, vh = np.linalg.svd(np.array(V)); W = u[:, :0]
        full = np.linalg.svd(np.array(V).conj(), full_matrices=True)[2][rk:].conj().T
    else: rk, full = 0, np.eye(N)
    low = np.linalg.eigvalsh(full.conj().T@A@full)[0] if full.shape[1] else np.inf
    return mu, H, Ey2.sum(), small, rk, low
bad = 0; rat = 0; dimr = 0; cnt = 0; nontriv = 0
for trial in range(160):
    N = int(rng.integers(3, 10)); M = 48
    freq = rng.choice(np.arange(-20, 21), N, replace=False)
    S, th, P = model(N, M, freq)
    kind = trial % 5
    if kind == 0: E = rng.random((2**N, M)) < 10**rng.uniform(-2, -.1)
    elif kind == 1:                                                     # small values of one random g
        a = rng.normal(size=N)+1j*rng.normal(size=N); v = np.abs((S*a)@P.T); E = v < np.quantile(v, 10**rng.uniform(-2, -.3))
    elif kind == 2:                                                     # d signs fixed, twisted in theta
        d = int(rng.integers(1, N+1)); E = np.ones((2**N, M), bool)
        for j in range(d): E &= (S[:, j][:, None]*np.sign(np.cos(2*np.pi*(j+1)*th)+1e-9)[None, :] > 0)
    elif kind == 3:                                                     # threshold of a sum of characters
        v = ((S*np.ones(N))@P.T).real; E = v > np.quantile(v, 1-10**rng.uniform(-2.2, -.3))
    else:                                                               # several vectors at once
        v = 0
        for _ in range(3): a = rng.normal(size=N); v = v+np.abs((S*a)@P.T)**2
        E = v < np.quantile(v, 10**rng.uniform(-2.2, -.5))
    if not E.any(): continue
    for order in (np.arange(N), rng.permutation(N)):
        mu, H, sy, small, rk, low = analyse(S, P, E, order); cnt += 1
        if sy > 2*H+1e-9: bad += 1
        if small > 64*H+1e-9 or rk > 64*H+1e-9: bad += 1
        if low < .5-1e-9: bad += 1
        if H > 1e-9: rat = max(rat, sy/(2*H)); dimr = max(dimr, small/H); nontriv += small > 0
print("models %d (with bad directions: %d), violations %d; max of sum E y^2/(2H) = %.3f; max (number of bad eigenvalues)/H = %.3f (allowed 64)" % (cnt, nontriv, bad, rat, dimr))
print("extremal example {xi_1=...=xi_d=1}: d bad directions? sum y^2 = d, 2H = 2 d log 2 =", 2*math.log(2), "d")

# Remark 3.2: unimodular mean-zero variables. |E_nu xi|^2/2 <= relative entropy, random discrete laws on the circle
worst = 0
for _ in range(20000):
    k = int(rng.integers(2, 7)); z = e(rng.random(k)); p = rng.dirichlet(np.ones(k))
    # recentre: find weights with mean zero by symmetrisation z, -z
    z = np.concatenate([z, -z]); p = np.concatenate([p, p])/2
    q = rng.dirichlet(np.ones(2*k)*10**rng.uniform(-1, 1)); q = np.maximum(q, 1e-300); q /= q.sum()
    KL = float((q*np.log(q/p)).sum()); worst = max(worst, abs((q*z).sum())**2/2/max(KL, 1e-300))
print("Remark 3.2: max |E_nu xi|^2/(2 KL) = %.4f (must be <= 1)" % worst)
