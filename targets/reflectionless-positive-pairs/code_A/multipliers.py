# Check of Theorem 1(b) of constructor_A.md: multipliers of the kernels K_{al,be} (order s, base point 0).
#  K_{al,be}(y,z) = al (K(y)-K(z)).K(y-z) + be [|y|^{-s-1}(F(y-z)-F(z)) + |z|^{-s-1}(F(y-z)-F(y))] + (al+be) K(y).K(z),
#  F(u) = -|u|^{1-s}/(s-1), K = grad F.  al = s-1, be = -(s-1): the kernel B of the paper; al = 1, be = 0: the kernel E.
# Columns: formula -(2 C1/(s-1)) Re{[al(1+i tau)+be] k_l(tau)} (2 pi times the multiplier) / direct quadrature, for tau = 0, 0.7, 2.5.
# For l = 1 the formula at tau = 0 is a limit and is not printed.  No proof uses this program.
import numpy as np
from mpmath import mp, gamma, mpf, mpc, pi
from numpy.polynomial.legendre import leggauss
mp.dps = 20
def kl(l, tau, s, d):
    z = mpc(0, tau)
    return gamma((l+s+z)/2)*gamma((l-1-z)/2)/(gamma((l+d-s-z)/2)*gamma((l+d+1+z)/2))
def formula(l, tau, s, d, al, be):
    C1 = pi**(mpf(d)/2)*gamma(mpf(d+1-s)/2)/gamma(mpf(s-1)/2)
    return float((-2*C1/(s-1)*(mpc(al, al*tau)+be)*kl(l, tau, s, d)).real)
def geg(l, d, c):
    lam = (d-2)/2; p0 = np.ones_like(c); p1 = c.copy()   # normalized C_l^lam(c)/C_l^lam(1)
    if l == 0: return p0
    for k in range(1, l): p0, p1 = p1, ((2*k+2*lam)*c*p1-k*p0)/(k+2*lam)
    return p1
def kernel(t, w2, s, al, be):
    # |y| = e^{t/2}, |z| = e^{-t/2}, y.z = c = 1-w2; all differences written without cancellation
    y, z = np.exp(t/2), np.exp(-t/2); r2 = 4*np.sinh(t/2)**2+2*w2; F = lambda u2: -u2**((1-s)/2)/(s-1)
    yd = np.expm1(t)+w2; zd = -np.expm1(-t)-w2             # y.(y-z), z.(y-z)
    tr = (y**(-s-1)*yd-z**(-s-1)*zd)*r2**(-(s+1)/2)        # (K(y)-K(z)).K(y-z)
    pot = y**(-s-1)*(F(r2)-F(z*z)) + z**(-s-1)*(F(r2)-F(y*y))
    return al*tr+be*pot+(al+be)*(1-w2)
def numeric(l, tau, s, d, al, be, n=260, T=22.0):
    x, w = leggauss(n); x = (x+1)/2; w = w/2; p = 5
    tt = T*x**p; wt = T*p*x**(p-1)*w                      # graded towards t = 0
    ww = np.sqrt(2)*x**3; cw = np.sqrt(2)*3*x**2*w         # c = 1-w^2, graded towards c = 1
    c = 1-ww**2; J = (ww**2*(2-ww**2))**((d-3)/2)*2*ww*cw   # (1-c^2)^{(d-3)/2} dc
    S = float(2*pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)); P = geg(l, d, c)*J*S
    M = kernel(tt[:, None], (ww**2)[None, :], s, al, be)
    return 2*float((M@P*np.cos(tau*tt)*wt).sum())
if __name__ == '__main__':
    for s, d in ((2, 4), (3, 7), (6, 12)):
        for al, be, name in ((s-1, 1-s, 'B'), (1, 0, 'E'), (2.0, -0.5, 'mix')):
            for l in (0, 1, 2, 3):
                r = [(formula(l, tau, s, d, al, be) if (l, tau) != (1, 0.0) else float('nan'), numeric(l, tau, s, d, al, be)) for tau in (0.0, 0.7, 2.5)]
                print((s, d), name, 'l=%d' % l, ' '.join('%11.4e/%11.4e' % x for x in r), flush=True)
