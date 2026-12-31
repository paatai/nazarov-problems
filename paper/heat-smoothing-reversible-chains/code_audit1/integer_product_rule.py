# Curated by Paata Ivanisvili
# Proposition 7.8 with even integers as eigenvalues (proposed addition): walk with 1 < beta <= 2, N + eps (I - E), positive eigenvalues replaced by k/q, times 2q.
# Checks: rates stay positive, all eigenvalues are even integers, |a-b| < j < a+b for all j != 0 with (f_a f_b)^(j) != 0, j = 0 only for a = b, quotient I_4(f)/d changes little.
import numpy as np
from scipy.optimize import minimize
def cycle(b, M):
    X = [x for x in range(-M, M+1) if x]; ix = {x: i for i, x in enumerate(X)}; pi = np.array([b**abs(x) for x in X]); W = np.zeros((2*M, 2*M))
    def e(x, y, w): W[ix[x], ix[y]] = W[ix[y], ix[x]] = w
    for x in range(1, M): e(x, x+1, b**(x+1)); e(-x, -x-1, b**(x+1))
    e(1, -1, b/2); e(M, -M, b**(M+1)/2); return np.array(X), pi/pi.sum(), (np.diag(W.sum(1))-W)/pi[:, None]
for b, M, eps in ((2., 20, .01), (2., 24, .01), (1.6, 40, .01)):          # several eigenvalues of odd functions exceed d = 4 sqrt(beta)
    q = 20*b**M/eps                                                      # the smallest rates of eps (I - E) are eps*min(pi), about eps*b^{-M}: 1/q must be smaller
    X, pi, N = cycle(b, M); s = np.sqrt(pi); lam, U = np.linalg.eigh(s[:, None]*N/s[None, :]); lam[0] = 0; E = U/s[:, None]                 # simple eigenvalues, orthonormal eigenfunctions
    new = np.where(np.arange(2*M) == 0, 0, 2*np.round((lam+eps)*q)); assert new.max() < 2**53; N2 = (E*new) @ (E.T*pi); off = N2-np.diag(np.diag(N2)); d0 = 4*np.sqrt(b); d1 = 2*q*(d0+eps)
    idx = [i for i in range(2*M) if lam[i] > d0]; ok = True; par = True
    for i in idx:
        for k in idx:
            c = E.T @ (pi*E[:, i]*E[:, k])
            for j in np.nonzero(np.abs(c) > 1e-11)[0]:
                ok &= (abs(new[i]-new[k]) < new[j] < new[i]+new[k]) if j else i == k; par &= (new[j]-new[i]-new[k]) % 2 == 0
    def F(z, L):
        f = E[:, idx] @ z; g = E[:, idx] @ (L[idx]*z); n = pi @ f**4; e = pi @ (f**3*g); return e/n
    best = [min(minimize(F, np.random.default_rng(r).normal(size=len(idx)), args=(L,), method='BFGS').fun for r in range(12)) for L in (lam, new)]
    print('beta=%.1f M=%d (%d eigenvalues of f): different eigenvalues %d of %d; largest off-diagonal entry of the new generator %.2e (< 0); product rule %s, parity %s; I_4/d: walk %.4f, integers %.4f' % (b, M, len(idx), len(set(np.round(new))), 2*M, off[~np.eye(2*M, dtype=bool)].max(), ok, par, best[0]/d0, best[1]/d1))
