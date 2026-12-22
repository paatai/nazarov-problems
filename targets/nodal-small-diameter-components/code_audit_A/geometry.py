# Hostile audit A, test 2. Lemma 4.3: exact diameter and length of the zero curve of J_0+P against 2j+2 max(delta_e+E_o+E_e) and 2 pi j+Q; the error must be cubic.
import numpy as np
from diam_law import *
rng = np.random.default_rng(4); ks = np.arange(2, 9); C = Curves(ks, 720); th = np.pi*np.arange(4096)/4096
def second_order(d):
    ex = np.exp(1j*np.outer(ks, th)); ev = ks % 2 == 0; lm = np.array([Lam(k) for k in ks]); f = lambda c, m: 2*np.real(c[m]@ex[m]) if m.any() else 0*th
    def E(m): y = f(d, m); yp = f(1j*ks*d, m); yl = f(lm*d, m); return y*yl+(y*y+yp*yp)/(2*j)
    full = 2*(f(d, ev)+E(~ev)+E(ev)).max(); W = 2*(f(d, ev)+E(~ev)).max(); return full, W, sum(mu(k)*abs(x/kap(k))**2 for k, x in zip(ks, d))
print(' eps      max|diam-2j-2max(d_e+E_o+E_e)|/eps^3   max|length-2pi j-Q|/eps^3    max|2max(..)|/eps   (60 random directions; d_k of size eps/k)')
D0 = (rng.normal(size=(60, 7))+1j*rng.normal(size=(60, 7)))/ks/2
for e in (.08, .04, .02, .01):
    d = e*D0; u = d/np.array([kap(k) for k in ks]); w, L = C(u, 4096); s = np.array([second_order(x) for x in d]); print(f'{e:5.2f}   {np.abs(w-2*j-s[:,0]).max()/e**3:12.3f}   {np.abs(L-2*np.pi*j-s[:,2]).max()/e**3:30.3f}   {np.abs(s[:,0]).max()/e:24.3f}')
print('only odd modes (the linear term must vanish, the diameter grows quadratically):')
for e in (.08, .04, .02):
    d = e*D0.copy(); d[:, ks % 2 == 0] = 0; w, L = C(d/np.array([kap(k) for k in ks]), 4096); s = np.array([second_order(x) for x in d]); print(f'{e:5.2f}   mean (diam-2j)/eps^2 = {((w-2*j)/e**2).mean():.4f}, second order: {(s[:,0]/e**2).mean():.4f}, min (diam-2j)/eps^2 = {((w-2*j)/e**2).min():.4f}')
