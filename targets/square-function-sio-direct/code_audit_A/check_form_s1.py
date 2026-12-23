# Curated by Paata Ivanisvili
# s = 1, Section 5, independent test: (5.0), (5.1), (5.2) on random triples; (5.3) by quadrature; the expansion (5.5) on random point sets
# (with the factor lambda < 1, because of the diagonal); the weights w_0, w_1.
import numpy as np
from math import gamma, pi
from scipy.special import loggamma, eval_gegenbauer
rng = np.random.default_rng(3)
def K(u): return u/(u@u)
def B(x, y, z):
    p, q, r = np.linalg.norm(x-y), np.linalg.norm(x-z), np.linalg.norm(y-z)
    return np.log(q/r)/p**2+np.log(p/r)/q**2+K(y-x)@K(y-z)+K(z-x)@K(z-y)
def beta(t, c):
    C = np.cosh(t); return t*np.sinh(t)+C-C*np.log(2*(C-c))-np.sinh(t)**2/(C-c)
def bn(n, t):
    C = np.cosh(t)
    if n == 0: return t*np.sinh(t)-C*np.log(2*C)+1/C
    return C**(-n-1.)-(n-1)/n*C**(1.-n)
e = [0, 0, 0]
for _ in range(2000):
    d = rng.integers(2, 6); x, y, z = rng.normal(size=(3, d))*10**rng.uniform(-1, 1, (3, 1))
    a, b, c = np.linalg.norm(y-z), np.linalg.norm(x-z), np.linalg.norm(x-y); s = (a+b+c)/2
    ar2 = max(s*(s-a)*(s-b)*(s-c), 0); c2 = 16*ar2/(a*b*c)**2
    e[0] = max(e[0], abs(K(y-x)@K(z-x)+K(x-y)@K(z-y)+K(x-z)@K(y-z)-c2/2)/(1/min(a, b, c)**2))
    e[1] = max(e[1], abs(B(x, y, z)+B(y, z, x)+B(z, x, y)-c2)/(1/min(a, b, c)**2))
    t = np.log(c/b); co = (y-x)@(z-x)/(b*c); e[2] = max(e[2], abs(B(x, y, z)-beta(t, co)/(b*c))/(1/min(a, b, c)**2))
print('(5.0),(5.1),(5.2): relative errors', ['%.1e' % v for v in e])
g, w = np.polynomial.legendre.leggauss(3000); T, WT = 30*g, 30*w     # t in [-30,30]
def Fnu(nu, tau): return 2**(nu-1.)*np.exp(2*loggamma((nu+1j*tau)/2).real)/gamma(nu)
def hat(n, tau):
    if n == 0: return pi*tau**2/((1+tau**2)*np.cosh(pi*tau/2))
    if n == 1: return pi*tau/np.sinh(pi*tau/2) if tau else 2.
    return tau**2*Fnu(n-1, tau)/(n*(n-1))
b0 = np.where(np.abs(T) < 15, bn(0, np.clip(T, -15, 15)), 0.)
print('(5.3): max error', max(abs((WT*(b0 if n == 0 else bn(n, T))*np.cos(tau*T)).sum()-hat(n, tau)) for n in range(0, 9) for tau in (0., .3, 1., 2.5, 6.)))
# (5.5) for a random measure: 12 points, lambda = 0.8, plane and R^3
for d in (2, 3):
    Y = rng.normal(size=(12, d))*10**rng.uniform(-1, 1, (12, 1)); m = rng.uniform(0, 1, 12); lam = .8
    p = np.linalg.norm(Y, axis=1); om = Y/p[:, None]; co = np.clip(om@om.T, -1, 1); t = np.log(p[:, None]/p[None, :])
    lhs = ((m/p)[:, None]*(m/p)[None, :]*beta(t, lam*co)).sum()
    tg, tw = np.polynomial.legendre.leggauss(600); tg = 40*tg; tw = 40*tw
    rhs = 0; terms = []
    for n in range(0, 90):
        A2 = np.array([((m/p*np.exp(-1j*ta*np.log(p)))@(co**n)@(m/p*np.exp(1j*ta*np.log(p)))).real for ta in tg])
        v = lam**n/(2*pi)*(tw*np.array([hat(n, ta) for ta in np.abs(tg)])*A2).sum(); rhs += v; terms.append(v)
    print('(5.5) d=%d: left %.10f  right %.10f  smallest term %.2e' % (d, lhs, rhs, min(terms)))
# weights: W_0(tau) = sum_{n even} hat_n m_n and W_1 = sum_{n odd} hat_n d m_{n+1}, multiplied by (1+tau)^d
def m(n, d): return np.exp(loggamma(d/2)+loggamma((n+1)/2)-loggamma((n+d)/2)).real/np.sqrt(pi)
def F_big(nu, tau): return np.exp((nu-1)*np.log(2)+2*loggamma((nu+1j*tau)/2).real-loggamma(nu).real)
for d in (2, 3, 4):
    row = []
    for tau in (.01, .1, 1., 3., 10., 30., 100.):
        ns = np.arange(2, 60*int(tau**2+10)); hh = tau**2*F_big(ns-1., tau)/(ns*(ns-1.))
        w0 = (hh*m(ns, d))[::2].sum()+(hat(0, tau) if tau < 50 else 0); w1 = d*(hh*m(ns+1, d))[1::2].sum()+(hat(1, tau) if tau < 50 else 0)
        row.append('%.3f/%.3f' % (w0*(1+tau)**d/min(1, tau**2), w1*(1+tau)**d))
    print('d=%d  W_0/w_0 and W_1/w_1 for tau=.01,.1,1,3,10,30,100: ' % d, ' '.join(row))
