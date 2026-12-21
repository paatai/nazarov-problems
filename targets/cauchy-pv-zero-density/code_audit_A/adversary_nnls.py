# Curated by Paata Ivanisvili
# Attempted counterexample to Theorem 1 by optimization (evidence only).  mu_K = level-n corner Cantor measure, ratio lam in (1/4,1/2)
# (dim K = s > 1, zero linear density in the limit).  Outer POSITIVE bumps are chosen by non-negative least squares so that the total field
# is as small as possible on K (samples in every disc of level n), with a penalty eps on the outer mass.
# Lemma 1 for the whole configuration: int log|C nu| dnu >= m log m - m - min U.  Printed: median |field| on K, outer mass,
# int over K of log|C nu| dmu_K, total integral, lower bound.  A counterexample would need int_K -> -infinity with bounded mass and field.
import sys
import numpy as np
from scipy.optimize import nnls
from check_lemma1 import Conf
from near_counterexample_tools import quad, cantor
lam, n = float(sys.argv[1]), int(sys.argv[2])
p, r = cantor(lam, n); N = len(p); m = np.ones(N)/N
g = np.linspace(-1, 1, 45); X, Y = np.meshgrid(g, g); c = (X+1j*Y).ravel(); rc = .5*(g[1]-g[0])
d = np.abs(c[:, None]-p[None, :]).min(1); c = c[(d > 1.3*(r[0]+rc)) & (np.abs(c) < 1)]
fine = np.concatenate([p+t*np.exp(1j*a) for t in (1.6*r[0], 2.5*r[0]) for a in np.arange(8)*np.pi/4+.2]); rf = .25*r[0]      # fine bumps close to K
dd = np.abs(fine[:, None]-p[None, :]).min(1); fine = fine[dd > 1.3*(r[0]+rf)]
cc = np.concatenate([c, fine]); rr = np.concatenate([np.full(len(c), rc), np.full(len(fine), rf)])
samp = np.concatenate([p]+[p+.6*r[0]*np.exp(1j*a) for a in np.arange(4)*np.pi/2+.3])
base = Conf(p, r, m); F = base.f(samp)
A = 1/(samp[:, None]-cc[None, :])
print('s = %.3f, %d discs of radius %.4f, %d candidate outer bumps' % (np.log(4)/-np.log(lam), N, r[0], len(cc)))
for eps in (1e9, 1., .3, .1, .03, .01, .001):
    M = np.vstack([A.real, A.imag, eps*np.ones((1, len(cc)))]); b = np.concatenate([-F.real, -F.imag, [0]])
    w, _ = nnls(M, b, maxiter=20000); k = w > 1e-12
    cf = Conf(np.append(p, cc[k]), np.append(r, rr[k]), np.append(m, w[k])) if k.any() else base
    fld = np.abs(cf.f(samp)); a = quad(cf, range(N)); t = a+quad(cf, range(N, len(cf.p)))
    low = cf.M*np.log(cf.M)-cf.M-min(cf.U(cf.p).min(), cf.U(samp).min())
    print('  penalty %7.0e: outer bumps %3d mass %6.3f | median |f| on K %.3f, sup|f| on supp %.2f | int_K %+.3f total %+.3f >= %+.3f  slack %.3f' %
          (eps, k.sum(), w.sum(), np.median(fld), np.abs(cf.f(cf.p+.9*cf.r)).max(), a, t, low, t-low))
