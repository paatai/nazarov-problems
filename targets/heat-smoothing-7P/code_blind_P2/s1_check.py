# Curated by Paata Ivanisvili
# N213, P2: S1 for n = 1 at small sigma. The first run (61 nodes in the angle) gave right-left = -5e-3 at sigma = 0.02;
# here the same search is repeated and every minimiser is evaluated with 61, 1001, 8001 and 32001 nodes.
import numpy as np
from math import factorial, log, pi as PI
from scipy.optimize import minimize
rng = np.random.default_rng(3)
x = np.linspace(-16, 16, 1601); dx = x[1]-x[0]
H = [np.ones_like(x), x.copy()]
for k in range(1, 5): H.append(x*H[k]-k*H[k-1])
PS = np.array([H[k]*np.exp(-x*x/4)/np.sqrt(factorial(k)*np.sqrt(2*PI)) for k in range(6)])
def ents(C):
    out = []
    for i in range(0, len(C), 2000):
        r = np.abs(C[i:i+2000] @ PS)**2; out.append(-np.sum(r*np.log(np.maximum(r, 1e-300)), axis=1)*dx)
    return np.concatenate(out)
def gap(c, sig, q):
    c = c/np.linalg.norm(c); k = np.arange(6); ph = (np.arange(q)+.5)/q*PI-PI/2; th = np.arctan(sig*np.tan(ph))
    lhs = log(1+sig)+np.mean(ents(c[None, :]*np.exp(-1j*np.outer(th, k))))
    d = np.zeros(7, complex)
    for j in range(6):
        if j: d[j-1] += .5*np.sqrt(j)*c[j]
        d[j+1] -= .5*np.sqrt(j+1)*c[j]
    return ents(c[None, :])[0]+log(1+4*sig*np.sum(np.abs(d)**2))-lhs
for sig in (0.02, 0.05):
    for t in range(3):
        z = minimize(lambda z: gap(z[:6]+1j*z[6:], sig, 61), rng.normal(size=12), method='BFGS', options=dict(maxiter=60)).x
        c = z[:6]+1j*z[6:]
        print('sigma=%.2f minimiser of the coarse functional: ' % sig, ['q=%d: %.3e' % (q, gap(c, sig, q)) for q in (61, 1001, 8001, 32001)], flush=True)
print('minimisation with a resolved quadrature (q=1001):')
for sig in (0.02, 0.05, 0.2):
    b = [minimize(lambda z: gap(z[:6]+1j*z[6:], sig, 1001), rng.normal(size=12), method='BFGS', options=dict(maxiter=40)) for t in range(2)]
    v = min(b, key=lambda r: r.fun); c = v.x[:6]+1j*v.x[6:]; c = c/np.linalg.norm(c)
    print('sigma=%.2f: smallest right-left %.3e, with q=16001: %.3e; |coefficients| %s' % (sig, v.fun, gap(c, sig, 16001), np.round(np.abs(c), 3)), flush=True)
