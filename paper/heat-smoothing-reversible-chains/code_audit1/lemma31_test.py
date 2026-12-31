# Curated by Paata Ivanisvili
# Lemma 3.1: dist_{p'}(g, Y)/||g||_{p'} on [0,R^2] with the weight e^v; g smooth on [1,2]; Y = span{e_j' : nu_j < D}. Control: p' = 2 (p = 2), where the quotient must stay small when D is large. Evidence only.
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
def quotient(R, D, q, n=6000):
    X = R*R; h = X/n; s = np.arange(1, n)*h; v = s-s*s/(2*X); W = .25*(1-s/X)**2+1/(2*X)
    nu, K = eigh_tridiagonal(2/h**2+W, -np.ones(n-2)/h**2, select='v', select_range=(0, D)); g = np.where((s > 1) & (s < 2), np.exp(-1/np.maximum((s-1)*(2-s), 1e-9)), 0)
    a = np.exp(v/q)*g; B = np.exp(v*(1/q-.5))[:, None]*K; Q, _ = np.linalg.qr(B)       # |g-y|^q e^v = |a - B c|^q
    def F(c):
        r = a-Q @ c; e = np.abs(r); return (e**q).sum(), -q*Q.T @ (np.sign(r)*e**(q-1))
    r = minimize(F, Q.T @ a, jac=True, method='BFGS', options={'maxiter': 3000, 'gtol': 1e-10}); r2 = minimize(F, np.zeros(Q.shape[1]), jac=True, method='BFGS', options={'maxiter': 3000, 'gtol': 1e-10})
    return (min(r.fun, r2.fun)/(a**q).sum())**(1/q), len(nu)
for p, D in ((4, 1), (4, 3), (4, 10), (3, 3), (2.0001, 10)):
    print('p = %.4g, D = %2d:' % (p, D), ', '.join('R=%d: %.3f (dim Y = %d)' % (R, *quotient(R, D, p/(p-1))) for R in (3, 4, 6, 8, 11)))
