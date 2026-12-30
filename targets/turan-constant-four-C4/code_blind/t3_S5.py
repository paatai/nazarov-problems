# Curated by Paata Ivanisvili
# S5: constants of the proof (quadrature) and size of Y|grad u|/m for random exponential sums (X=0, Y=1).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
k2 = lambda x: (x*x-1)/(1+x*x)**2
k1 = lambda x: 2*x/(1+x*x)**2
Ex = quad(lambda x: 2*k2(x)*np.log(x), 1, np.inf)[0]
dk = lambda R: -(2*R*(3-R*R))/(1+R*R)**3
Er = quad(lambda R: 2*R*(-dk(R))*(-np.log(R)), 0, 1)[0]
print('mass mu, nu', quad(lambda x: 2*k2(x), 1, np.inf)[0], quad(lambda R: -2*R*dk(R), 0, 1)[0])
print('E log x', Ex, 'pi/2', np.pi/2, ' E -log R', Er, 'pi/2-1', np.pi/2-1)
print('upper u_Y <=', (np.log(9)+Ex+Er)/np.pi, ' closed form', 1+(np.log(9)-1)/np.pi)
def lev(k, xm, lo):
    def f(t):
        a = brentq(lambda x: k(x)-t, lo, xm); b = brentq(lambda x: k(x)-t, xm, 1e6); return a, b
    return f
f2 = lev(k2, np.sqrt(3), 1.0); f1 = lev(k1, 1/np.sqrt(3), 0.0)
def J(f, top):
    def g(t):
        a, b = f(t); return (b-a)*np.log(b/(b-a))
    return quad(g, 1e-9, top*(1-1e-9), limit=400)[0]
print('lower -u_Y <= exact', (np.log(9)+2*J(f2, 1/8))/np.pi, ' crude', (np.log(9)+3*np.sqrt(3)/4/np.e)/np.pi)
top = 3*np.sqrt(3)/8
print('|u_X| <= exact', (np.log(18)+J(f1, top))/np.pi, ' crude', (np.log(18)+9/8/np.e)/np.pi)
A = 1+(np.log(9)-1)/np.pi; B = (np.log(18)+9/8/np.e)/np.pi
print('total constant', np.hypot(A, B))
rng = np.random.default_rng(5)
s = (np.arange(4000000)+0.5)/4000000*np.pi - np.pi/2     # x = tan s
x = np.tan(s); best = 0
for trial in range(120):
    m = rng.integers(1, 6); scale = 10**rng.uniform(-2, 1.0)
    lam = np.sort(rng.uniform(-1, 1, m+1))*scale
    if trial % 2 == 0:
        z = rng.normal(size=m)*rng.choice([0.1, 1, 3]) + 1j*rng.normal(size=m)*rng.choice([0, 0.3])
        M = np.exp(1j*np.outer(z, lam)); c = np.linalg.svd(M)[2][-1].conj()
    else: c = rng.normal(size=m+1)+1j*rng.normal(size=m+1)
    val = np.zeros(len(x), complex)
    for j in range(m+1): val += c[j]*np.exp(1j*lam[j]*x)
    L = np.log(np.abs(val)+1e-300)
    g = abs(np.mean(L*np.exp(-2j*s)))/m
    best = max(best, g)
print('largest Y|grad u|/m found:', best)
