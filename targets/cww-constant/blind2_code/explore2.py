"""Float exploration (NOT rigorous): margins of D for tau >= tau0(y)."""
import numpy as np, sys
from explore_float import Phi, W, D_ab

p = int(sys.argv[1]) if len(sys.argv) > 1 else 21
lam = 1 - 2.0 ** -p
eps = lam ** -2 - 1
ys = np.linspace(1.0, np.sqrt(3), 1501)[1:-1]
taus = np.concatenate([np.geomspace(1e-3, 0.05, 1500), np.linspace(0.05, 0.999, 3000)])
Y, TT = np.meshgrid(ys, taus, indexing='ij')
a = (Y - TT) / np.sqrt(1 - TT ** 2)
b = (Y + TT) / np.sqrt(1 - TT ** 2)
m = Y / np.sqrt(1 + eps * TT ** 2)
ok = a > 0
F = Phi(m) - 0.5 * (Phi(np.where(ok, a, 1)) + Phi(np.where(ok, b, 2)))
Dv = np.where(ok, D_ab(np.where(ok, a, 1), np.where(ok, b, 2), lam), np.inf)
# tau0 estimate from asymptotics: tau0^2 = 2 eps/(1-y^2/3)
t0 = np.sqrt(2 * eps / (1 - ys ** 2 / 3))
print('tau0 asympt range', t0.min(), t0.max())
mask = TT >= 0.9 * t0[:, None]
Dm = np.where(mask & ok, Dv, np.inf)
print('min D over tau>=0.9 tau0:', Dm.min())
i, j = np.unravel_index(np.argmin(Dm), Dm.shape)
print(' at y=%.6f tau=%.6f a=%.6f b=%.6f' % (ys[i], taus[j], a[i, j], b[i, j]))
# where is F<0 and D small
Dneg = np.where(ok & (F < 0), Dv, np.inf)
print('min D where F<0:', Dneg.min())
i, j = np.unravel_index(np.argmin(Dneg), Dneg.shape)
print(' at y=%.6f tau=%.6f a=%.6f b=%.6f' % (ys[i], taus[j], a[i, j], b[i, j]))
# histogram of per-y minima where F<0
mn = Dneg.min(axis=1); am = taus[np.argmin(Dneg, axis=1)]
for q in range(0, len(ys), 50):
    print('y=%.4f min D(F<0)=%.3e at tau=%.5f  (a=%.4f b=%.4f)' % (ys[q], mn[q], am[q],
          a[q, np.argmin(Dneg[q])], b[q, np.argmin(Dneg[q])]))
# distribution of small values
for thr in [1e-9, 3e-9, 1e-8, 3e-8, 1e-7]:
    print('count D(F<0) <', thr, np.sum(Dneg < thr))
