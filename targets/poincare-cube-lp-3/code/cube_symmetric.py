# Curated by Paata Ivanisvili
# Minimum of R_p(f) = E|grad f|^p / (E|f|^p - |Ef|^p) over functions of the Hamming weight on {-1,1}^n (odd start,
# no symmetry imposed), to compare with the Gaussian value lam(p). Floating point; evidence only.
import sys, numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln
def setup(n):
    k = np.arange(n+1); w = np.exp(gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)-n*np.log(2)); return k, w
def R(F, n, k, w, p):
    dm = np.zeros(n+1); dm[1:] = F[1:]-F[:-1]            # F(k)-F(k-1)
    dp = np.zeros(n+1); dp[:-1] = F[1:]-F[:-1]           # F(k+1)-F(k)
    G2 = (k*dm**2 + (n-k)*dp**2)/4 + 1e-300
    A = np.sum(w*G2**(p/2))
    gA_G2 = w*(p/2)*G2**(p/2-1)
    gA = np.zeros(n+1)
    gA += gA_G2*(k*2*dm)/4; gA[:-1] -= (gA_G2*(k*2*dm)/4)[1:]          # d/dF of dm terms
    gA += -gA_G2*((n-k)*2*dp)/4; gA[1:] += (gA_G2*((n-k)*2*dp)/4)[:-1]
    # careful bookkeeping of dm: dm_k = F_k - F_{k-1}: d/dF_k = +1, d/dF_{k-1} = -1
    m = np.sum(w*F); B = np.sum(w*np.abs(F)**p) - abs(m)**p
    gB = w*p*np.abs(F)**(p-1)*np.sign(F) - p*abs(m)**(p-1)*np.sign(m)*w
    return A/B, (gA*B - A*gB)/B**2
def run(n, p, it=20000):
    k, w = setup(n); s = (2*k-n)/np.sqrt(n)
    F0 = np.tanh(4*s)
    r = minimize(lambda F: R(F, n, k, w, p), F0, jac=True, method='L-BFGS-B', options=dict(maxiter=it, maxcor=30, gtol=1e-13, ftol=1e-16))
    return r.fun, r.nit
if __name__ == '__main__':
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 1.05
    for n in [int(a) for a in sys.argv[2:]] or [50, 100, 200, 400, 800, 1600]:
        val, nit = run(n, p)
        print('p=%.3f n=%5d  min R_p over symmetric f = %.7f  (iterations %d)' % (p, n, val, nit), flush=True)
