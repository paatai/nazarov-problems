# Curated by Paata Ivanisvili
# Check of the estimate (*) in Section 4 of the audit: zeta(t,th) = (2cosh t - 2cos th)^(-(dl-ka)/2) (sin th)^(-ka) on R x S^(d-1).
# Claim: |multiplier(l,tau)| <= C (1+l+|tau|)^(-s), s = d-dl, if 0 < ka < dl-1.  Control: ka > dl-1, where it must fail.
import numpy as np
from scipy.special import eval_gegenbauer, eval_legendre
g, w = np.polynomial.legendre.leggauss(500)
def Pl(l, d, c): return eval_legendre(l, c) if d == 3 else eval_gegenbauer(l, d/2-1, c)/eval_gegenbauer(l, d/2-1, 1.0)
def table(d, dl, ka, ls, taus):
    y = (g+1)/2; p = 3.0; th = np.pi*y**p/(y**p+(1-y)**p); jac = np.pi*p*(y*(1-y))**(p-1)/(y**p+(1-y)**p)**2*w/2      # clustered at 0 and pi
    v = np.linspace(-13, 13, 20801); out = np.zeros((len(ls), len(taus)))
    a = 2*np.sin(th/2); t = a[:, None]*np.sinh(v)[None]; dt = a[:, None]*np.cosh(v)[None]*(v[1]-v[0]); ok = np.abs(t) < 45
    f = np.where(ok, (4*np.sinh(np.where(ok, t, 0)/2)**2+a[:, None]**2)**(-(dl-ka)/2), 0)*dt
    for j, tau in enumerate(taus):
        inner = np.sum(f*np.cos(tau*t), axis=1)*np.sin(th)**(d-2-ka)*jac
        for i, l in enumerate(ls): out[i, j] = np.sum(inner*Pl(l, d, np.cos(th)))
    return out
ls, taus = np.array([0, 1, 2, 4, 8, 16, 32, 64]), np.array([0, 1, 2, 4, 8, 16, 32, 64.])
for d, dl, ka in ((3, 1.5, .3), (3, 1.7, .5), (4, 1.4, .2), (4, 2.6, 1.0), (3, 1.5, 1.0), (4, 1.4, 1.1)):
    T = np.abs(table(d, dl, ka, ls, taus))*(1+ls[:, None]+taus[None])**(d-dl); r = [T[(ls[:, None]+taus[None] >= a) & (ls[:, None]+taus[None] < b)].max() for a, b in ((0, 4), (4, 16), (16, 64), (64, 200))]
    print('d=%d d-s=%.1f ka=%.1f (%s): sup of |mult|(1+l+|tau|)^s over l+tau in [0,4),[4,16),[16,64),[64,128]: ' % (d, dl, ka, 'ka<dl-1' if ka < dl-1 else 'control'), '  '.join('%.3f' % x for x in r), flush=True)
