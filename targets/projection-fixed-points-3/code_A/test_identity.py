# Curated by Paata Ivanisvili
# Theorem C(i) for f = 1 in dimensions 3,4,5: h(a_1) = h(X_1), so the sum of the informations is -E log r.
# The m-th summand is computed from w_s = E log|X_1 ^ ... ^ X_s| (Monte Carlo, weight |det|); the last one is the
# information of the uniform triangle in R^3 and must equal 3/2 - 2 log 2 in every dimension.
# usage: python3 test_identity.py [samples per dimension, default 400000]
import sys
import numpy as np
n = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
rng = np.random.default_rng(1)
def vol(A):
    G = np.einsum('nsi,nti->nst', A, A)
    return np.sqrt(np.maximum(np.linalg.det(G), 0))
for d in (3, 4, 5):
    X = rng.normal(size=(n, d, d)); X /= np.linalg.norm(X, axis=2, keepdims=True)
    D = np.abs(np.linalg.det(X)); w = np.zeros(d + 1)
    for k in range(2, d + 1):
        v = vol(X[:, :k]) if k < d else D
        w[k] = (D * np.log(np.maximum(v, 1e-300))).sum() / D.sum()
    terms = [-((w[d]-w[d-1]) - (w[m+1]-w[m]) - (d-m-1)*(w[m+2]+w[m]-2*w[m+1])) for m in range(d-2)]
    print('d = %d: -E log r = %.4f, summands %s, value of the ball in R^3 %.4f'
          % (d, -(d-2)*w[d] + d*w[d-1], np.round(terms, 4), 1.5 - 2*np.log(2)))
