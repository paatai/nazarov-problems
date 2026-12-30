# Curated by Paata Ivanisvili
# Random scan of Lemma 14.4 with real parameters (sigma, b, x0) and of Lemma 14.7.
import numpy as np
from scipy.special import loggamma
rng = np.random.default_rng(5)
eta = np.concatenate([np.linspace(0.01, 8, 250), np.geomspace(8, 3000, 250)])
def th(y): return np.imag(loggamma(y + 1j*eta))
def Th(x, s, b): return th(x+s)+th(x+b)-th(x)-th(x+s+b)
def marg(x0, s, b):
    m = 9
    for l in (0, 1, 2, 3, 5, 9, 20):
        T = Th(x0+l/2, s, b); m = min(m, np.min((np.pi/2+np.arctan(eta/x0)-T)))
        assert np.min(T) > 0
    return m
res = {k: (9, None) for k in 'abcd'}
def upd(k, x0, s, b):
    m = marg(x0, s, b)
    if m < res[k][0]: res[k] = (m, (round(x0, 4), round(s, 3), round(b, 3)))
for i in range(6000):
    x0 = 10**rng.uniform(-4, 1.3)
    upd('a', x0, 1+10**rng.uniform(-2, 2), 2*rng.uniform(0, 1)**.3)
    upd('b', x0, 1+rng.uniform(0, 1)**.3, 10**rng.uniform(-2, 2))
    S = 9.5; s = rng.uniform(1, S); upd('c', x0, s, S-s)
    upd('d', x0, 1+3*rng.uniform(0, 1)**.3, (1+2*x0)*rng.uniform(0, 1)**.2)
for k in 'abcd': print('case (%s): smallest margin of the upper bound over the scan %.4g at (x0,sigma,b)=%s' % (k, res[k][0], res[k][1]))
# largest sum sigma+b at x0 -> 0 (limiting case), sigma=b
for S in (9.5, 9.6, 9.65, 9.7, 9.75, 9.8, 10):
    print('sigma+b=%.2f, x0=1e-6: max Theta/pi = %.5f' % (S, Th(1e-6, S/2, S/2).max()/np.pi))
x = np.concatenate([[0], np.geomspace(1e-3, 1e3, 200)])[:, None]; e = np.geomspace(1e-3, 1e4, 2000)[None, :]
Psi = sum(np.arctan(e/(x+k)) for k in range(1, 5))-sum(np.arctan(e/(x+4.75+k)) for k in range(5))
print('Lemma 14.7: range of Psi/(pi/2):', Psi.min()/(np.pi/2), Psi.max()/(np.pi/2))
