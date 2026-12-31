# Curated by Paata Ivanisvili
# Section 2: spectrum of the cycle walk, (2.1), (2.2), and the numbers of Remark 2.2(b) (p = 4, beta = 9, d = 7.83). Evidence only.
import numpy as np, mpmath as mp
from scipy.optimize import minimize
rng = np.random.default_rng(3)
def cycle(b, M):
    X = [x for x in range(-M, M+1) if x]; ix = {x: i for i, x in enumerate(X)}; pi = np.array([b**abs(x) for x in X]); W = np.zeros((2*M, 2*M))
    def e(x, y, w): W[ix[x], ix[y]] = W[ix[y], ix[x]] = w
    for x in range(1, M): e(x, x+1, b**(x+1)); e(-x, -x-1, b**(x+1))
    e(1, -1, b/2); e(M, -M, b**(M+1)/2); return np.array(X), pi, (np.diag(W.sum(1))-W)/pi[:, None]
err = 0
for b, M in ((1.3, 7), (2., 5), (1.05, 12)):
    X, pi, N = cycle(b, M); lam = lambda t: 1+b-2*np.sqrt(b)*np.cos(t); a = np.abs(X)
    for j in range(1, M+1): t = j*np.pi/(M+1); f = np.sign(X)*b**(-a/2)*np.sin(a*t); err = max(err, np.abs(N @ f-lam(t)*f).max())
    for j in range(1, M): t = j*np.pi/M; f = b**(-a/2)*(np.sqrt(b)*np.sin(a*t)-np.sin((a-1)*t)); err = max(err, np.abs(N @ f-lam(t)*f).max())
print('eigenfunctions (2.2) and the even ones: largest residual %.1e' % err)
def minimum(M, b=9, p=4, d=7.83, starts=60):
    mp.mp.dps = int(M*1.1)+40; low = [j for j in range(1, M+1) if 1+b-2*np.sqrt(b)*np.cos(j*np.pi/(M+1)) < d]; bb = mp.mpf(b)
    V = []                                     # g(x) = b^{x/p} f(x) is orthogonal to b^{x/2-x/p} sin(x theta_j) for the low j; Gram-Schmidt in high precision
    for j in low+[None]*(M-len(low)):
        v = np.array([bb**(mp.mpf(x)/2-mp.mpf(x)/p)*mp.sin(x*mp.pi*j/(M+1)) for x in range(1, M+1)] if j else [mp.mpf(z) for z in rng.normal(size=M)], dtype=object); v = v/mp.sqrt(v @ v)
        for _ in range(2):
            for u in V: v = v-(u @ v)*u
            v = v/mp.sqrt(v @ v)
        V.append(v)
    B = np.array([[float(z) for z in v] for v in V[len(low):]]); A = (1+b)*np.eye(M)-b**(1-1/p)*np.eye(M, k=1)-b**(1/p)*np.eye(M, k=-1); x = np.arange(1, M+1); best = 9
    def F(z):
        g = B.T @ z; Ag = A @ g; n = (g**4).sum(); e = (g**3*Ag).sum(); return e/n, B @ (3*g*g*Ag+A.T @ g**3-4*e/n*g**3)/n
    for s in range(starts):
        z = B @ (np.exp(-((x-rng.uniform(1, min(M, 40)))/rng.uniform(1, 12))**2)*(rng.normal(size=M) if s % 3 == 0 else 1)); r = minimize(F, z, jac=True, method='L-BFGS-B', options={'maxiter': 4000, 'maxfun': 6000, 'ftol': 1e-14, 'gtol': 1e-10}); best = min(best, r.fun)
    return best/d
print('Remark 2.2(b), smallest I_4(f)/d found:', ['M = %d: %.4f' % (M, minimum(M)) for M in (24, 48, 96, 160)])
print('limit value of the test functions b^{-x/p}: (1+b-b^{1-1/p}-b^{1/p})/d = %.4f; lower bound of (a): %.4f' % ((10-9**.75-9**.25)/7.83, .6*4/16))
