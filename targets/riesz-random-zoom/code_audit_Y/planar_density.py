# Curated by Paata Ivanisvili
# Test of the mechanism of Theorem Y: d = 3, s = 2-eps, planar density c_0 |y|^(-eps), c_0 = 1/(2 pi) (growth s, |F| ~ 1 off the plane, NOT reflectionless).
# First order: r/eps + log|h| -> H(x) = log(|h|+|x|) - 1, the harmonic extension of log|y| - 1. H is harmonic off the plane, and d_h H(y,0+) = 1/|y|:
# Laplace(H) = (2/|y|) dy on {h=0} > 0. This source is the tangential field c(eps) y/|y| on the plane; for reflectionless mu it is absent (Lemma 5), and H is superharmonic.
import numpy as np
from scipy.integrate import quad
c0 = 1/(2*np.pi); th = (np.arange(400) + .5)*2*np.pi/400
def field(y, h, eps):
    def ring(rho, comp):
        q = np.sqrt((y + rho*np.cos(th))**2 + (rho*np.sin(th))**2)**(-eps); D = (rho*rho + h*h)**(-(3 - eps)/2)
        return rho*D*(h*q.mean() if comp == 'h' else (-rho*np.cos(th)*q).mean())*2*np.pi*c0
    f = lambda comp: sum(quad(ring, a, b, args=(comp,), limit=200, epsabs=1e-12, epsrel=1e-12)[0] for a, b in ((0, .5*abs(y)), (.5*abs(y), 2*abs(y) + 1e-9), (2*abs(y) + 1e-9, 50*(abs(y) + h)), (50*(abs(y) + h), np.inf)))
    return f('h'), f('y')
print('y, h: (1-|F|^2)/(2 eps) + log h at eps = 1e-3, 1e-4;  log(h+|x|) - 1;  F_y/eps')
for y, h in ((.001, 1.), (.001, 5.), (1., .05), (1., 1.), (3., .5), (3., 4.)):
    v = []
    for eps in (1e-3, 1e-4): Fh, Fy = field(y, h, eps); v.append((1 - Fh**2 - Fy**2)/(2*eps) + np.log(h))
    print('  %.3f %.2f   %.4f %.4f   %.4f   %.4f' % (y, h, v[0], v[1], np.log(h + np.hypot(y, h)) - 1, Fy/1e-4))
