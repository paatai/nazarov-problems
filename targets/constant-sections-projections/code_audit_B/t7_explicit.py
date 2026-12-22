"""The paper's K_1 for d=3 at finite eps: exact double contact at y0 (parameters mu, lambda), then (A1)-(A4) evaluated on [y0,1)."""
import numpy as np, sys
from lin import *
from t3_A4 import profile, a_poly


def contact(d, delta, y0, eps):
    be = profile(d, delta)[0]

    def F(v):
        L = Lin(P.polyadd([1.0], eps*a_poly(be, y0, v[0], v[1])), d, n=48); x0 = L.x_of(y0); h = 2e-3
        g = lambda x: (lambda r: r[1]-r[2])(L.at_x(x))
        return np.array([g(x0), (8*(g(x0+h)-g(x0-h))-(g(x0+2*h)-g(x0-2*h)))/(12*h)])/eps, L, x0
    v = np.zeros(2)
    for _ in range(6):
        f, L, x0 = F(v)
        if np.max(np.abs(f)) < 1e-11: break
        J = np.empty((2, 2)); e = 1e-4
        for k in range(2):
            w = v.copy(); w[k] += e; w2 = v.copy(); w2[k] -= e; J[:, k] = (F(w)[0]-F(w2)[0])/(2*e)
        v = v-np.linalg.solve(J, f)
    return L, x0, v, f


gx, gw = np.polynomial.legendre.leggauss(16)
if __name__ == '__main__':
  for d, delta, y0, eps in ((3, [0, -.8, 2.6, -2.8, 1], .8, .4), (3, [0, -.8, 2.6, -2.8, 1], .9, .05), (3, [0, -.8, 2.6, -2.8, 1], .8, .05), (5, [0, 0, 1, -2, 1], .998, .02)):
      L, x0, v, f = contact(d, delta, y0, eps); h = 1-y0; low = y0-.01
      yy = np.linspace(-1, 1, 2001); p, q, X = pqX(L.b, yy)
      rho = np.array([1, .995, .97, .92, .85, .75, .65, .55, .45, .35, .25, .18, .12, .08, .05, .03, .015, .007, .003, .001]); rows = []
      for r in rho:
          z = 1-r*h; D = L.data(z, low); T = D['T']; s = 0
          for a, b, g in ((y0, z, lambda t: D['L1'](t)+D['L2'](t)), (z, T, D['L1'])):
              if b-a < 1e-15: continue
              t = a+(b-a)*(1+gx)/2; s += np.sum(gw*(b-a)/2*np.abs(g(t))*np.sqrt(1-t))
          rows.append((r, T-z, D['nu']-1, 1-(np.sqrt((1-T)/(1-z))+s/np.sqrt(1-z))/D['nu']))
      R = np.array(rows)
      print('d=%d y0=%.3f eps=%.2f: (mu,lam)=(%.2e,%.2e), contact defects %.0e %.0e, min p,q=%.3f %.3f' % (d, y0, eps, v[0], v[1], f[0], f[1], p.min(), q.min()))
      print('   rho=(1-z)/(1-y0):', ' '.join('%8.3f' % a for a in R[::2, 0])); print('   T(z)-z          :', ' '.join('%8.1e' % a for a in R[::2, 1]))
      print('   nu(z)-1         :', ' '.join('%8.1e' % a for a in R[::2, 2])); print('   1-Q(z)          :', ' '.join('%8.1e' % a for a in R[::2, 3]))
      print('   T>z inside: %s;  nu(y0)-1 = %.2e > 0;  Q<1 at all %d points: %s;  (1-T)/(1-z) at z->1: %.6f < 1' % (bool(np.all(R[1:, 1] > 0)), R[0, 2], len(R), bool(np.all(R[:, 3] > 0)), 1-R[-1, 1]/(R[-1, 0]*h)), flush=True)
