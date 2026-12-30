# Curated by Paata Ivanisvili
# Is the one-centre form negative on POSITIVE measures in high dimension?  Field |x|^{-gam}x, gam = s-1-2 del, del = 0.01, in R^d (not in R^{k+1}).
# Test measures: rings r(cos(al) f + sin(al) sigma), sigma uniform on S^{d-2}, at the radii r = exp(jL), j in Z, with masses r^{(s-1+gam)/2} (critical scaling).
# Pair kernels of two rings with ratio e^t and geometric mean radius 1; D = 4 sinh(t/2)^2 + 2(1-c), 1-c = sin^2(al)(1-c'), c' = cos(th), density sin(th)^{d-3}:
#   k(t) = E D^{-(s+1)/2}[2 cosh((gam-2)t/2) - 2c cosh(gam t/2)],   e(t) = E cosh(gam t/2) D^{(1-s)/2}  (tail e(t) ~ exp(-del t)/2, summed exactly for t > 14).
# form/energy = [k(0)+2 sum k(nL)]/(2[e(0)+2 sum e(nL)]).
import numpy as np
from scipy.special import roots_legendre
X, W = roots_legendre(500); th = np.pi*((X+1)/2)**2; dth = np.pi*(X+1)/2*W; T0 = 14.
def ratio(d, s, dl, al, L):
    g = s-1-2*dl; lw = (d-3)*np.log(np.sin(th))+np.log(dth); lw -= np.log(np.exp(lw-lw.max()).sum())+lw.max()
    one = np.sin(al)**2*2*np.sin(th/2)**2; c = 1-one; n = np.arange(0, int(T0/L)+1); t = n[:, None]*L; D = 4*np.sinh(t/2)**2+2*one; q = (1-s)/2*np.log(D)+lw
    ch = lambda a: 0.5*(np.exp(a*t/2+q)+np.exp(-a*t/2+q)); e = ch(g).sum(1); k = ((2*ch(g-2)-2*c*ch(g))/D).sum(1)
    tail = 0.5*np.exp(-dl*(n[-1]+1)*L)/(1-np.exp(-dl*L)); return (k[0]+2*k[1:].sum())/(2*(e[0]+2*e[1:].sum()+2*tail))
if __name__ == '__main__':
    dl = 0.01
    for d in (12, 16, 20, 24, 28, 32, 34, 36, 38, 40, 50, 60, 100, 200):
        for s in (d/2, d/2+1, 0.65*d):
            best = min((ratio(d, s, dl, al, L), al, L) for al in np.linspace(0.1, np.pi/2, 31) for L in np.concatenate([np.linspace(0.05, 1.0, 39), np.linspace(1.1, 3, 20)]))
            print('d = %3d, s = %5.1f: min form/energy over angles and spacings = %+.6f at angle %.2f, L = %.3f' % (d, s, *best), flush=True)
