# Curated by Paata Ivanisvili
# Lemma 3.1 of R4: q := (del cos phi + xi sin phi)/del >= 1/2, phi = arg G_l(m + i xi), m = s-1-del, computed in dimension D:
# phi = A(a+N') - A(a) + A(a+M-del) - A(a+M-del+N'), A(x) = Im log Gamma(x+i eta), a = (l+del)/2, M = (s-1)/2, N' = (D-s+1)/2, eta = xi/2.
# (1) D = k' = floor(s)+2 (used in the text): always >= 1/2.  (2) D = d (the space of mu): fails for large d, so the projection to R^k is essential.
import numpy as np
from scipy.special import loggamma
eta = np.concatenate([np.logspace(-6, 0, 500), np.linspace(1, 60, 1500), np.logspace(np.log10(60), 4, 150)])
A = lambda x: loggamma(x+1j*eta).imag
def test(D, s, dl, L=14):
    best = (9, 0, 0); top = 0
    for l in range(L):
        a, M, N = (l+dl)/2, (s-1)/2, (D-s+1)/2
        phi = A(a+N)-A(a)+A(a+M-dl)-A(a+M-dl+N); q = np.cos(phi)+2*eta/dl*np.sin(phi); i = q.argmin()
        top = max(top, phi.max())
        if q[i] < best[0]: best = (q[i], l, eta[i])
    return best, top
if __name__ == '__main__':
    print('(1) dimension k+1, k = floor(s)+1:  min over l, eta of (del cos phi + xi sin phi)/del  [needed >= 0.5];  max phi  [claimed <= 3 pi/4 = 2.356]')
    w = 9; wp = 0
    for s in (1.01, 1.3, 1.9, 2.0, 2.01, 2.5, 2.99, 3.0, 3.5, 5.0, 5.5, 8.0, 8.9, 10.0, 10.5, 11.0, 15.0, 15.5, 20.0, 20.7, 40.0, 40.5):
        for dl in (1e-4, 1e-2, min(1/3, (s-1)/8)):
            if dl > min(1/3, (s-1)/8): continue
            b, top = test(int(np.floor(s))+2, s, dl)
            if b[0] < w: w, arg = b[0], (s, dl, b[1], b[2])
            wp = max(wp, top)
    print('   minimum %.4f at (s, del, l, eta) = (%.2f, %.4g, %d, %.4g);  max phi = %.4f' % (w, *arg, wp))
    print('(2) dimension d itself, s about d/2, del = 0.01:')
    for d in (12, 16, 19, 20, 22, 24, 30, 40, 60, 100):
        r = [(test(d, s, 0.01, 6), s) for s in (d/2-.5, d/2, d/2+.5, d/2+1, d/2+1.5)]
        (b, top), s = min(r, key=lambda z: z[0][0][0])
        print('   d = %3d, s = %5.1f: min = %9.3f (l = %d, eta = %.3g), max phi - pi = %+.3f' % (d, s, b[0], b[1], b[2], top-np.pi))
