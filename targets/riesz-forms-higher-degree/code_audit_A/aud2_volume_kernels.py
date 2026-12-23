# Curated by Paata Ivanisvili
# Audit of Lemma 2(c): kernel det(I - z C^T C)^(-delta/2) on random m-planes of R^n. Claim: positive semi-definite for delta >= m-1.
# Also tested: the exceptional values delta = 0, 1, ..., m-2 (discrete part of the Wallach set), which the text does not mention.
import numpy as np
rng = np.random.default_rng(4)
for m, n, N in ((1, 2, 150), (2, 4, 400), (3, 6, 900)):
    U = [np.linalg.qr(rng.standard_normal((n, m)))[0] for _ in range(N//3)]
    for _ in range(N-len(U)): U.append(np.linalg.qr(U[rng.integers(len(U))]+.25*rng.standard_normal((n, m)))[0])     # clusters: nearly equal planes
    U = np.array(U); C = np.einsum('aij,bik->abjk', U, U); X = np.einsum('abij,abik->abjk', C, C)
    for z in (.5, .9):
        dt = np.linalg.det(np.eye(m)-z*X); out = []
        for dl in (.3, .7, 1., 1.3, 1.7, 2., 2.4, 3.1):
            K = dt**(-dl/2); q = 1/np.sqrt(np.diag(K)); e = np.linalg.eigvalsh(K*np.outer(q, q)); out.append('%.1f: %+.1e' % (dl, e[0]/e[-1]))
        print('m=%d, %d-planes in R^%d, z=%.1f, smallest/largest eigenvalue for delta = ' % (m, m, n, z), '  '.join(out))
# connection coefficients C_n^(a) = sum c_{n,p} C_{n-2p}^(1/2), c >= 0 for a >= 1/2
from scipy.special import eval_gegenbauer, eval_legendre
x, w = np.polynomial.legendre.leggauss(60); mn = 1
for a in (.5, .55, .8, 1.3, 4.2):
    for k in range(26):
        for j in range(k, -1, -2): mn = min(mn, (2*j+1)/2*np.sum(w*eval_gegenbauer(k, a, x)*eval_legendre(j, x))/eval_gegenbauer(k, a, 1.0))
print('smallest connection coefficient (relative), alpha in {.5,.55,.8,1.3,4.2}, n <= 25: %.1e' % mn, '; alpha=.3:', min((2*j+1)/2*np.sum(w*eval_gegenbauer(6, .3, x)*eval_legendre(j, x)) for j in range(0, 7, 2)) < 0)
