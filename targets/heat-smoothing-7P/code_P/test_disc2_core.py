# Curated by Paata Ivanisvili
import numpy as np, itertools
def conemax(A):
    K = len(A); best = (-1, None)
    for r in range(1, K+1):
        for S in itertools.combinations(range(K), r):
            e, U = np.linalg.eigh(A[np.ix_(S, S)])
            for j in range(r-1, -1, -1):
                x = U[:, j]
                if (x >= -1e-13).all() or (x <= 1e-13).all():
                    if e[j] > best[0]: u = np.zeros(K); u[list(S)] = np.abs(x); best = (e[j], u)
                    break
    return best
def chain(rng, Kmax=6):
    K = int(rng.integers(3, Kmax)); A = np.exp(rng.normal(size=(K, K))*1.5)*(rng.random((K, K)) < .7); A = np.triu(A, 1); A = A+A.T; L = np.diag(A.sum(1))-A; m = L.diagonal().max()
    return (None, K) if m < 1e-9 else (np.eye(K)-L/m*rng.uniform(.3, 1), K)
