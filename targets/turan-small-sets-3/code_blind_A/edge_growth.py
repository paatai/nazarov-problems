# Numerical test of the edge estimate (Lemma E of the report): for n-term sums p with real frequencies,
# how large can |p(0)| / sup_{[a,1-a]} |p| be?  For fixed frequencies this is a linear Chebyshev problem
# (min sup-norm on a grid subject to p(0)=1), solved by Lawson's algorithm; then the frequencies are optimized.
# Reference: polynomials of degree n-1 (coalesced frequencies): T_{n-1}(1/(1-2a)).
import numpy as np, sys, time
from scipy.optimize import minimize
def growth(rho, a, G=400, iters=300):
    x = a+(1-2*a)*(1-np.cos(np.pi*(np.arange(G)+.5)/G))/2              # Chebyshev-type grid on [a,1-a]
    A = np.exp(1j*np.outer(x, rho)); Q, R = np.linalg.qr(A); v = np.linalg.solve(R.T, np.ones(len(rho)))   # p(0) = v^T d, p = Q d
    w = np.full(G, 1/G); best = np.inf
    for it in range(iters):
        M = (Q.conj().T*w)@Q; s = np.linalg.solve(M, v.conj()); d = s/(v@s); r = np.abs(Q@d); m = r.max()
        best = min(best, m); w = w*r; w /= w.sum()
        if it > 20 and m < best*1.0005 and (w@(r**2))**.5 > .999*m: break
    return 1/best
def cheb(n, a): return np.cosh((n-1)*np.arccosh(1/(1-2*a)))
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); T0 = time.time(); budget = float(sys.argv[2])
    res = {}
    while time.time()-T0 < budget:
        for n, a in ((4, .05), (6, .05), (8, .05), (6, .02), (8, .02), (10, .02)):
            L = 10**rng.uniform(-1, 3.5)                                     # spread scale: from polynomial-like to very large
            rho0 = np.sort(rng.uniform(0, L, n))
            f = lambda q: -np.log(growth(np.r_[0, np.cumsum(np.exp(q))], a))
            q0 = np.log(np.maximum(np.diff(rho0), 1e-3*L/n))
            try: o = minimize(f, q0, method='Nelder-Mead', options=dict(maxfev=150, xatol=1e-2, fatol=1e-3))
            except Exception as e: continue
            g = np.exp(-o.fun); rho = np.r_[0, np.cumsum(np.exp(o.x))]
            if g > res.get((n, a), (0,))[0]:
                res[(n, a)] = (g, rho)
                print('n=%d a=%.2f: max growth so far %.4f, polynomial value %.4f, ratio %.3f, bound 30n^2 e^{6 sqrt(2a) n}=%.3g, spread*len=%.3g, gaps %s'
                      % (n, a, g, cheb(n, a), g/cheb(n, a), 30*n*n*np.exp(6*np.sqrt(2*a)*n), rho[-1]*(1-2*a), np.array2string(np.diff(rho)*(1-2*a), precision=2)), flush=True)
    print('finished')
