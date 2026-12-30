# Curated by Paata Ivanisvili
# Direct minimization over ALL piecewise linear phi on [-L,L] (no symmetry imposed) of the Gaussian ratios
#   R41(phi) = int|phi'|^p dg / (int|phi|^p dg - |int phi dg|^p),   R42(phi) = int|phi'|^p dg / int|phi - mean|^p dg,
# to test whether the minimizers are odd (then G_p = G'_p = odd eigenvalue of gauss_shoot.py). Floating point; evidence only.
import sys, numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

def setup(L=6.0, N=240, K=5):
    x = np.linspace(-L, L, N+1); h = np.diff(x)
    t, wt = np.polynomial.legendre.leggauss(K); t = (t+1)/2; wt = wt/2
    y = x[:-1, None] + h[:, None]*t[None, :]                       # quadrature nodes per cell
    om = wt[None, :]*h[:, None]*norm.pdf(y)                       # weights for int . dgamma
    wc = norm.cdf(x[1:]) - norm.cdf(x[:-1])                       # gamma(cell)
    tail = (norm.cdf(-L), norm.sf(L))                             # constant extension outside [-L,L]
    return dict(x=x, h=h, t=t, om=om, wc=wc, tail=tail)

def parts(v, S, p, mode):
    x, h, t, om, wc, (tl, tr) = S['x'], S['h'], S['t'], S['om'], S['wc'], S['tail']
    s = np.diff(v)/h
    A = np.sum(wc*np.abs(s)**p)
    dA = np.zeros_like(v); g = wc*p*np.abs(s)**(p-1)*np.sign(s)/h; dA[1:] += g; dA[:-1] -= g
    phi = v[:-1, None]*(1-t[None, :]) + v[1:, None]*t[None, :]
    m = np.sum(om*phi) + tl*v[0] + tr*v[-1]
    dm = np.zeros_like(v); dm[:-1] += np.sum(om*(1-t[None, :]), 1); dm[1:] += np.sum(om*t[None, :], 1); dm[0] += tl; dm[-1] += tr
    c = m if mode == 42 else 0.0
    z = phi - c
    B = np.sum(om*np.abs(z)**p) + tl*abs(v[0]-c)**p + tr*abs(v[-1]-c)**p
    G = om*p*np.abs(z)**(p-1)*np.sign(z)
    dB = np.zeros_like(v); dB[:-1] += np.sum(G*(1-t[None, :]), 1); dB[1:] += np.sum(G*t[None, :], 1)
    dB[0] += tl*p*abs(v[0]-c)**(p-1)*np.sign(v[0]-c); dB[-1] += tr*p*abs(v[-1]-c)**(p-1)*np.sign(v[-1]-c)
    if mode == 42:
        dB -= dm*(np.sum(G) + tl*p*abs(v[0]-c)**(p-1)*np.sign(v[0]-c) + tr*p*abs(v[-1]-c)**(p-1)*np.sign(v[-1]-c))
    else:
        B -= abs(m)**p; dB -= p*abs(m)**(p-1)*np.sign(m)*dm
    return A, dA, B, dB

def solve(p, mode, v0, S):
    def f(v):
        A, dA, B, dB = parts(v, S, p, mode)
        return A/B, (dA*B - A*dB)/B**2
    r = minimize(f, v0, jac=True, method='L-BFGS-B', options=dict(maxiter=4000, maxcor=30, gtol=1e-12, ftol=1e-15))
    return r.fun, r.x

if __name__ == '__main__':
    S = setup(); x = S['x']
    rng = np.random.default_rng(0)
    for p in [float(a) for a in sys.argv[1:]] or [1.1, 1.115, 1.12]:
        for mode in (41, 42):
            best = 9
            for k in range(4):
                if k == 0: v0 = np.tanh(3*x)
                elif k == 1: v0 = np.tanh(3*(x-0.7)) + 0.3
                elif k == 2: v0 = (x > 0.4).astype(float) + 0.01*x
                else: v0 = np.cumsum(np.abs(rng.normal(size=x.size)))*0.01 + np.tanh(2*(x-rng.normal()))
                val, v = solve(p, mode, v0, S)
                asym = np.max(np.abs(v + v[::-1] - 2*np.median(v)))/np.ptp(v)
                if val < best: best, bv, ba = val, v, asym
            print(flush=True); print('p=%.4f mode (%d): min ratio %.7f, asymmetry of the best minimizer %.2e' % (p, mode, best, ba))
