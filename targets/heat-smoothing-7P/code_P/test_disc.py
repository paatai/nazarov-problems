# Curated by Paata Ivanisvili
# Discrete (POS): 2 M(1) <= M(0)+M(2), M(k) = log sup_{u>=0} ||P^k f P^k u||/||u||, P symmetric doubly stochastic: (a) arbitrary, (b) positive definite, (c) exp(-N).
import numpy as np, itertools, time
from scipy.linalg import expm
rng = np.random.default_rng(0); np.set_printoptions(precision=4, suppress=True, linewidth=170)
def cone(A):
    K = len(A); best = -1
    for r in range(1, K+1):
        for S in itertools.combinations(range(K), r):
            e, U = np.linalg.eigh(A[np.ix_(S, S)])
            for j in range(r-1, -1, -1):
                x = U[:, j]
                if (x >= -1e-13).all() or (x <= 1e-13).all(): best = max(best, e[j]); break
    return .5*np.log(best)
def M(Pk, f): T = Pk @ np.diag(f) @ Pk; return cone(T @ T), np.log(np.abs(np.linalg.eigvalsh(T)).max())
for kind in 'abc':
    t0 = time.time(); c = neg = act = 0; w = (9,)
    while time.time()-t0 < 45:
        K = int(rng.integers(3, 6)); A = np.exp(rng.normal(size=(K, K))*1.5)*(rng.random((K, K)) < .7); A = np.triu(A, 1); A = A+A.T; L = np.diag(A.sum(1))-A; m = L.diagonal().max()
        if m < 1e-9: continue
        if kind == 'a': P = np.eye(K)-L/m*rng.uniform(.5, 1)
        elif kind == 'b': P = np.eye(K)-L/np.linalg.eigvalsh(L)[-1]*rng.uniform(.3, .99)
        else: P = expm(-L/np.linalg.eigvalsh(L)[-1]*np.exp(rng.uniform(-1.5, 1.2)))
        f = rng.normal(size=K); M1, n1 = M(P, f); 
        if M1 > n1-1e-9: continue
        M0 = np.log(np.abs(f).max()); M2 = M(P @ P, f)[0]; D = M0+M2-2*M1; c += 1; neg += D < -1e-9
        if D < w[0]: w = (D, f, P)
    print(kind, 'active cases', c, 'violations', neg, 'min', w[0], 'f', w[1], 'P', w[2].tolist(), flush=True)
