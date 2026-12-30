# Curated by Paata Ivanisvili
# S1: kappa = s-1.  Theta_l(eta) = [A(a+k/2)-A(a)]-[A(b+k/2)-A(b)], a=l/2, b=(l+d-s+1)/2.
# The form is >= 0 for signed measures iff 0 < Theta_l < pi for all l >= 0, eta > 0.
import numpy as np
from scipy.special import loggamma, digamma
from mpmath import mp, psi, mpf

mp.dps = 30
for d in (11, 12, 13, 14, 15, 16):
    print('d', d, 'psi(2)+psi(d/2)-2psi(d/4) =', psi(0, 2)+psi(0, mpf(d)/2)-2*psi(0, mpf(d)/4))

def A(x, eta):            # Im log Gamma(x+i eta), x >= 0
    return loggamma(x+1+1j*eta).imag-np.arctan2(eta, x)

def theta(l, eta, d, s):
    a = l/2; b = (l+d-s+1)/2; h = (s-1)/2
    return A(a+h, eta)-A(a, eta)-A(b+h, eta)+A(b, eta)

eta = np.concatenate([np.logspace(-4, 0, 120), np.linspace(1.02, 80, 1600)])
def sup(d, s, lmax=60):
    m = -1; arg = None
    for l in range(0, lmax):
        t = theta(l, eta, d, s); i = t.argmax()
        if t[i] > m: m = t[i]; arg = (l, round(float(eta[i]), 3))
    return m, arg

if __name__ == '__main__':
    for d in list(range(14, 31))+[35, 40, 50, 60]:
        best = (-1,)
        bad = []
        for s in np.arange(1.05, d-1, 0.05 if d < 31 else 0.25):
            m, arg = sup(d, s, 30)
            if m > best[0]: best = (m, round(float(s), 3), arg)
            if m >= np.pi: bad.append(round(float(s), 3))
        print('d', d, 'max Theta/pi = %.5f' % (best[0]/np.pi), 'at s, (l,eta) =', best[1:], 'bad s:', (bad[0], bad[-1]) if bad else None, flush=True)
