# Curated by Paata Ivanisvili
# Test of the conjecture c_p = min(1, lam(p)) on mixed functions: one cube coordinate eps and a Gaussian variable z
# (the central limit of a large block), f(eps, z) = A(z) + eps B(z), |grad f|^2 = B(z)^2 + (A'(z) + eps B'(z))^2.
# Ratio (41): E|grad f|^p / (E|f|^p - |E f|^p), E over eps = +-1 and z ~ gamma. A, B piecewise linear on [-L, L].
# Floating point, local optimization from several starts; evidence only.
import sys, numpy as np
from scipy.optimize import minimize
from scipy.stats import norm
def setup(L=6.0, N=160, K=5):
    x = np.linspace(-L, L, N+1); h = np.diff(x)
    t, wt = np.polynomial.legendre.leggauss(K); t = (t+1)/2; wt = wt/2
    y = (x[:-1, None] + h[:, None]*t[None, :]).ravel()
    om = (wt[None, :]*h[:, None]*norm.pdf(x[:-1, None] + h[:, None]*t[None, :])).ravel()
    P = np.zeros((N*K, N+1)); Dm = np.zeros((N*K, N+1))
    for c in range(N):
        for j in range(K):
            P[c*K+j, c] = 1-t[j]; P[c*K+j, c+1] = t[j]; Dm[c*K+j, c] = -1/h[c]; Dm[c*K+j, c+1] = 1/h[c]
    return dict(om=om, P=P, D=Dm, N=N)
def ratio(z, S, p):
    N = S['N']; A, B = z[:N+1], z[N+1:]
    P, D, om = S['P'], S['D'], S['om']
    a, b, ad, bd = P @ A, P @ B, D @ A, D @ B
    num = 0.0; gA = np.zeros(N+1); gB = np.zeros(N+1); den = 0.0; dA = np.zeros(N+1); dB = np.zeros(N+1)
    for e in (1.0, -1.0):
        g2 = b*b + (ad + e*bd)**2 + 1e-300
        num += 0.5*np.sum(om*g2**(p/2)); c = 0.5*om*(p/2)*g2**(p/2-1)
        gB += P.T @ (c*2*b) + D.T @ (c*2*(ad+e*bd)*e); gA += D.T @ (c*2*(ad+e*bd))
        f = a + e*b; den += 0.5*np.sum(om*np.abs(f)**p); c2 = 0.5*om*p*np.abs(f)**(p-1)*np.sign(f)
        dA += P.T @ c2; dB += P.T @ (c2*e)
    m = np.sum(om*a); den -= abs(m)**p; dA -= p*abs(m)**(p-1)*np.sign(m)*(P.T @ om)
    val = num/den
    return val, np.concatenate([(gA*den - num*dA)/den**2, (gB*den - num*dB)/den**2])
if __name__ == '__main__':
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12
    S = setup(); N = S['N']; x = np.linspace(-6, 6, N+1); rng = np.random.default_rng(int(p*1e5))
    starts = {'dictator + small Gaussian part': np.concatenate([0.1*np.tanh(3*x), np.ones(N+1)]),
              'Gaussian odd + small dictator': np.concatenate([np.tanh(5*x), 0.1*np.ones(N+1)]),
              'half/half': np.concatenate([0.5*np.tanh(4*x), 0.5*np.exp(-x**2)]),
              'B localized': np.concatenate([0.2*np.tanh(4*x), 1/(1+x**2)]),
              'random 1': rng.normal(size=2*N+2)*0.3 + np.concatenate([np.tanh(x), np.ones(N+1)]),
              'random 2': rng.normal(size=2*N+2)*0.3}
    for name, z0 in starts.items():
        r = minimize(lambda z: ratio(z, S, p), z0, jac=True, method='L-BFGS-B', options=dict(maxiter=6000, maxcor=30, gtol=1e-12, ftol=1e-15))
        A, B = r.x[:N+1], r.x[N+1:]
        share = np.sum(S['om']*(S['P'] @ B)**2)/(np.sum(S['om']*(S['P'] @ B)**2) + np.sum(S['om']*(S['P'] @ A - np.sum(S['om']*(S['P'] @ A)))**2))
        print('p=%.4f start %-32s: ratio %.7f  (share of the eps-part in the variance %.3f, iterations %d)' % (p, name, r.fun, share, r.nit), flush=True)
