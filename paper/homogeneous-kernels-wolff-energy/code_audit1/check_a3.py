# Curated by Paata Ivanisvili
"""Paper audit 1, third set: the formulas of the optional section on 1 < s <= 3 (optional_s_le_3.diff). Evidence only; own code.
(a) B#_0(y,z) = (|y||z|)^(-s) beta(t,c), beta = 2 d/dt [sinh(k+ t) varpi^(1-s) - sinh t], and the vertex sum 2(s-1) Sigma_F, F(c) = c.
(b) b_l# = transform of beta / 2 pi against the formula with Im Lambda_l, for l = 0,1,2,3 and d = 2,3,4,7.
(c) 0 < S < pi for the sum of the D-terms, and S = arg Lambda_l."""
import mpmath as mp
import numpy as np
from scipy.special import eval_gegenbauer, eval_chebyt

rng = np.random.default_rng(3)


def K(u, s):
    return u*np.linalg.norm(u)**(-s-1)


def Bsharp(x, y, z, s):
    p, q, r = np.linalg.norm(x-y), np.linalg.norm(x-z), np.linalg.norm(y-z)
    return ((r**(1-s)-q**(1-s))/p**(s+1)+(r**(1-s)-p**(1-s))/q**(s+1)
            + (s-1)*(K(y-x, s)@K(y-z, s)+K(z-x, s)@K(z-y, s)))


def beta(t, th, s):
    """2 d/dt[sinh(k t) varpi^(1-s) - sinh t], written out; varpi^2 with half arguments"""
    k = (s+1)/2
    w2 = 4*np.sinh(t/2)**2+4*np.sin(th/2)**2
    return 2*k*np.cosh(k*t)*w2**((1-s)/2)+2*np.sinh(k*t)*(1-s)*np.sinh(t)*w2**(-(s+1)/2)-2*np.cosh(t)


e1 = e2 = 0.
for _ in range(400):
    s, d = rng.uniform(1.01, 3), int(rng.integers(2, 6))
    x, y, z = rng.normal(size=(3, d))
    ly, lz = np.linalg.norm(y), np.linalg.norm(z)
    c = np.clip(y@z/ly/lz, -1, 1)
    a, b = Bsharp(0*x, y, z, s), (ly*lz)**(-s)*beta(np.log(ly/lz), np.arccos(c), s)
    scale = np.linalg.norm(y-z)**(1-s)*(ly**(-s-1)+lz**(-s-1))
    e1 = max(e1, abs(a-b)/scale)
    v = Bsharp(x, y, z, s)+Bsharp(y, x, z, s)+Bsharp(z, x, y, s)
    w = 2*(s-1)*(K(x-y, s)@K(x-z, s)+K(y-x, s)@K(y-z, s)+K(z-x, s)@K(z-y, s))
    e2 = max(e2, abs(v-w)/(abs(w)+scale))
print("(a) kernel on the cylinder: %.1e   vertex sum: %.1e" % (e1, e2))

X, W = np.polynomial.legendre.leggauss(60)


def box(a1, b1, a2, b2, F):
    x = (b1-a1)/2*X+(a1+b1)/2
    y = (b2-a2)/2*X+(a2+b2)/2
    A, B = np.meshgrid(x, y, indexing="ij")
    return (b1-a1)*(b2-a2)/4*(W[:, None]*W[None, :]*F(A, B)).sum()


def P(l, d, c):
    return eval_chebyt(l, c) if d == 2 else eval_gegenbauer(l, (d-2)/2, c)/eval_gegenbauer(l, (d-2)/2, 1.)


def bquad(l, d, s, tau):
    sph = 2*np.pi**((d-1)/2)/float(mp.gamma(mp.mpf(d-1)/2))
    f = lambda t, th: beta(t, th, s)*P(l, d, np.cos(th))*np.sin(th)**(d-2)*np.cos(tau*t)
    I = 0.
    cut = [0]+[2.**(-j) for j in range(40, -1, -1)]
    for a, b in zip(cut[:-1], cut[1:]):
        I += box(a, b, 0, np.pi/2, lambda rho, ph: rho*f(rho*np.sin(ph), rho*np.cos(ph)))
    I += box(0, np.pi/2, 0, 1, lambda v, w: np.cos(v)*(np.pi-np.cos(v))*f(np.sin(v), np.cos(v)+w*(np.pi-np.cos(v))))
    for a, b in ((1, 2), (2, 4), (4, 7), (7, 11), (11, 15)):    # beyond t = 15: main term O(e^-t), cancellation in floating point
        I += box(a, b, 0, np.pi, f)
    return 2*sph*I/(2*np.pi)


def Lam(l, d, s, tau):
    g = lambda z: mp.gamma(z)
    return g((l+s+1j*tau)/2)*g((l-1-1j*tau)/2)/g((l+d+1+1j*tau)/2)/g((l+d-s-1j*tau)/2)


def bform(l, d, s, tau):
    return float(mp.pi**(mp.mpf(d)/2-1)*mp.gamma(mp.mpf(d+1-s)/2)/mp.gamma(mp.mpf(s-1)/2)*tau*mp.im(Lam(l, d, s, tau)))


print("(b) d  s    l  tau   quadrature     formula")
for d, s, l, tau in ((2, 1.6, 0, .8), (2, 1.6, 1, .5), (3, 2.4, 0, 1.7), (3, 2.4, 1, 1.1), (4, 2.7, 2, .6), (7, 2.2, 0, .4), (7, 2.9, 3, 1.5), (4, 3., 1, 1.3)):
    print("    %d  %.1f  %d  %.1f  %.8f  %.8f" % (d, s, l, tau, bquad(l, d, s, tau), bform(l, d, s, tau)))


def Ssum(l, d, s, tau):
    """sum over n of D(2n+l-1) - D(2n+l+d-s); tail by the Euler-Maclaurin main term"""
    th = lambda u: np.arctan(u/tau)
    n = np.arange(0, 200000)
    D = lambda u: th(u+s+1)-th(u)
    return (D(2.*n+l-1)-D(2.*n+l+d-s)).sum(), D(2.*n+l-1).sum()


lo, hi, er = 9., -9., 0.
for _ in range(300):
    d = int(rng.integers(2, 30)); s = rng.uniform(1.001, min(3, d-1e-3)); l = int(rng.integers(0, 8)); tau = 10**rng.uniform(-3, 2)
    v, _ = Ssum(l, d, s, tau)
    lo, hi = min(lo, v), max(hi, v)
    a = float(mp.arg(Lam(l, d, s, tau)))
    er = max(er, abs(np.angle(np.exp(1j*(a-v)))))
print("(c) S in (%.2e, pi - %.2e);  max |S - arg Lambda_l| mod 2 pi: %.1e" % (lo, np.pi-hi, er))
