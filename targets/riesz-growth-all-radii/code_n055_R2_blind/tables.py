# Curated by Paata Ivanisvili
# (1) h_c(d): largest h with sup_{l,eta} Theta_l(h, d/2-h) <= pi  (exact range of S1 for signed measures)
# (2) s_0(d): root in (3,d/2) of psi(s/2)+psi((d-s)/2) = psi(3/2)+psi((d+1)/2)   (range (P') of S2)
import numpy as np
from scipy.special import loggamma, digamma
from scipy.optimize import brentq, minimize_scalar

def A(x, eta): return loggamma(x+1+1j*eta).imag-np.arctan2(eta, x)
def theta(l, eta, h, D):
    a = l/2
    return A(a+h, eta)-A(a, eta)-A(a+D+h, eta)+A(a+D, eta)
grid = np.concatenate([np.logspace(-3, 0, 60), np.linspace(1.02, 60, 900)])
def supth(h, D, lmax=12):
    best = (-1, None)
    for l in range(lmax):
        t = theta(l, grid, h, D); i = int(t.argmax())
        lo, hi = grid[max(i-1, 0)], grid[min(i+1, len(grid)-1)]
        r = minimize_scalar(lambda e: -theta(l, e, h, D), bounds=(lo, hi), method='bounded', options={'xatol': 1e-10})
        if -r.fun > best[0]: best = (-r.fun, (l, round(float(r.x), 4)))
    return best
print('S1, signed measures: allowed iff min(s-1,d-s+1) < 2 h_c(d)')
for d in range(16, 20): print('d', d, 'sup Theta/pi (s=d/2+1): %.6f' % (supth(d/4, d/4)[0]/np.pi))
for d in list(range(20, 41))+[60, 100, 200, 400]:
    f = lambda h: supth(h, d/2-h)[0]-np.pi
    if f(d/4) < 0: print('d', d, 'all s'); continue
    hc = brentq(f, 2.0, d/4, xtol=1e-9)
    print('d', d, '2h_c = %.5f' % (2*hc), 'excluded s: [%.4f, %.4f]' % (1+2*hc, d+1-2*hc), 'at (l,eta)', supth(hc, d/2-hc)[1], '(2h_c-4)*sqrt(d)*pi/16 = %.4f' % ((2*hc-4)*np.sqrt(d)*np.pi/16), flush=True)
print("S2, (P'):")
for d in range(12, 41):
    F = lambda s: digamma(s/2)+digamma((d-s)/2)-digamma(1.5)-digamma((d+1)/2)
    if F(d/2) < 0: print('d', d, 'all s'); continue
    s0 = brentq(F, 3-1e-9, d/2)
    print('d', d, 's_0 = %.5f' % s0, 'excluded s: [%.4f, %.4f]' % (s0, d-s0), '(s_0-3)*d = %.3f' % ((s0-3)*d))
