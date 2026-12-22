"""Structure of the idea: b_l^{(d)}[I_1 B_0](tau) = sum_k |c_{l,k}(tau)|^2 b_{l+2k}^{(d+1)}[B_0](tau), because the form of I_1 B_0 on
R^d is the form of B_0 on R^{d+1} for functions f(y) that do not depend on the last coordinate.  c_{l,k} = coefficient of f in the
spherical harmonics of degree l+2k on S^d.  Left side: (2.1)-(2.2).  Right side: (2.8) of [A] in dimension d+1."""
from aud3_quadrature import mp, series
mp.mp.dps = 30
def c2(d, l, k, tau):
    lam = l+mp.mpf(d-1)/2; C = lambda x: mp.gegenbauer(2*k, lam, x)
    nrm = mp.quad(lambda t: mp.sin(t)**(2*l+d-1)*C(mp.cos(t))**2, mp.linspace(0, mp.pi, 9))
    f = lambda p: mp.cos(p)**(15+l-2)*mp.expj(tau*mp.log(mp.cos(p)))*C(mp.sin(p))
    return abs(2*mp.quad(f, mp.linspace(0, mp.pi/2, 7)))**2/nrm
print('  d  l  tau    left side             right side            rel.diff   signs of b_{l+2k}^{(d+1)}[B_0], k=0,1,...')
for d, l, tau, KK in ((40, 0, 1., 14), (40, 1, 1., 14), (40, 3, 2., 14), (600, 1, .2, 7), (600, 2, .2, 7), (600, 3, .2, 7)):
    b = [series(d+1, l+2*k, tau, True, KK=60) for k in range(KK)]
    r = sum(c2(d, l, k, tau)*b[k] for k in range(KK)); s = series(d, l, tau, KK=60)
    print('%3d %2d %4.1f   %s  %s  %.1e   %s' % (d, l, tau, mp.nstr(s, 14), mp.nstr(r, 14), abs(r/s-1), ''.join('+' if x > 0 else '-' for x in b)))
