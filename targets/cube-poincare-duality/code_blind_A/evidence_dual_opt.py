"""EVIDENCE ONLY (floating point): maximise E(|Eg|^2+|Tg|^2)^{q/2} / E|g|^q over g: {-1,1}^n -> R^k. The maximum found is 1 (constants, and orthogonal affine functions).
Also the second-variation test showing that the vector-valued strong inequality fails for q > 4 + 2/(n-1)."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(0)
def setup(n):
    N = 2**n; X = np.array([[1 - 2 * ((i >> j) & 1) for j in range(n)] for i in range(N)], float)
    W = np.ones((N, N))
    for S in range(N):
        for j in range(n):
            if (S >> j) & 1: W[:, S] *= X[:, j]
    T = np.array([W @ np.diag([((S >> j) & 1) / max(1, bin(S).count('1')) for S in range(N)]) @ W.T / N for j in range(n)])
    return N, X, W, T
def ratio(g, T, q, k):
    G = g.reshape(-1, k); N = len(G); m = G.mean(0); Y = np.einsum('jab,bk->jak', T, G)
    y2 = (Y**2).sum((0, 2)) + m @ m + 1e-300; a2 = (G**2).sum(1) + 1e-300
    num = np.mean(y2**(q / 2)); den = np.mean(a2**(q / 2)); dy = q / 2 * y2**(q / 2 - 1) / N
    dn = 2 * np.einsum('jab,jak->bk', T, Y * dy[None, :, None]) + np.outer(np.ones(N) / N, 2 * m * dy.sum()); dd = q / N * a2[:, None]**(q / 2 - 1) * G
    return -num / den, (-(dn * den - num * dd) / den**2).ravel()
if __name__ == '__main__':
    for n in (2, 3, 4):
        N, X, W, T = setup(n)
        for k in (1, 2, 3):
            for q in (2.16, 3.0, 4.0):
                best = max(-minimize(ratio, rng.normal(size=N * k), args=(T, q, k), jac=True, method='L-BFGS-B', options=dict(maxiter=2000)).fun for _ in range(20))
                print('n', n, 'k', k, 'q', q, 'max ratio', round(best, 12))
    for n in (3, 4, 5, 6):
        N, X, W, T = setup(n); a = np.eye(n) / np.sqrt(n); qc = 4 + 2 / (n - 1); r = np.zeros((N, n))
        for j in range(n):
            for k in range(j + 1, n): r += np.outer(X[:, j] * X[:, k], a[j] + a[k])
        for q in (qc - 0.1, qc + 0.1):
            e = 1e-3; g = X @ a + e * (r - (n - 1) * a.sum(0)); m = g.mean(0); Y = np.einsum('jab,bk->jak', T, g)
            print('n', n, 'q', round(q, 3), 'critical', round(qc, 3), 'second variation of E|Ug|^q - E|g|^q:', round((np.mean((m @ m + (Y**2).sum((0, 2)))**(q / 2)) - np.mean((g**2).sum(1)**(q / 2))) / e**2, 4))
