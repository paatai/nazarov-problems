"""Float exploration (NOT rigorous): landscape of D in (y,tau) by tau-decade; effect of p."""
import numpy as np, sys
from explore_float import Phi, W, D_ab, tH, vH

ys = np.linspace(1.0, np.sqrt(3), 3001)[1:-1]
taus = np.concatenate([np.geomspace(1.2e-3, 0.05, 1200), np.linspace(0.05, 0.999, 3000)])
Y, TT = np.meshgrid(ys, taus, indexing='ij')
a = (Y - TT) / np.sqrt(1 - TT ** 2)
b = (Y + TT) / np.sqrt(1 - TT ** 2)
ok = a > 0
A_ = np.where(ok, a, 1.0); B_ = np.where(ok, b, 2.0)
Wa, Wb = W(A_), W(B_)
for p in [19, 20, 21, 22, 23, 24, 26, 30, 40, 60]:
    lam = 1 - 2.0 ** -p
    eps = lam ** -2 - 1
    m = Y / np.sqrt(1 + eps * TT ** 2)
    Dv = np.where(ok, W(m) - 0.5 * (Wa + Wb), np.inf)
    F = Phi(m) - 0.5 * (Phi(A_) + Phi(B_))
    Dm = np.where(F < 0, Dv, np.inf)
    i, j = np.unravel_index(np.argmin(Dm), Dm.shape)
    print('p=%d min D (F<0) = %.3e at y=%.6f tau=%.6f a=%.6f b=%.6f ; #neg=%d' % (
        p, Dm[i, j], ys[i], taus[j], a[i, j], b[i, j], np.sum(Dm < 0)))
lam = 1 - 2.0 ** -21; eps = lam ** -2 - 1
m = Y / np.sqrt(1 + eps * TT ** 2)
Dv = np.where(ok, W(m) - 0.5 * (Wa + Wb), np.inf)
F = Phi(m) - 0.5 * (Phi(A_) + Phi(B_))
edges = [0, 2e-3, 3e-3, 5e-3, 1e-2, 2e-2, 5e-2, 0.1, 0.2, 0.4, 0.7, 1.0]
for lo, hi in zip(edges[:-1], edges[1:]):
    sel = (TT >= lo) & (TT < hi) & ok & (F < 0)
    if sel.sum() == 0:
        continue
    v = Dv[sel]
    print('tau in [%.3g,%.3g): n=%d min=%.3e  q01=%.3e  med=%.3e  frac<1e-9=%.3f frac<1e-8=%.3f' % (
        lo, hi, sel.sum(), v.min(), np.quantile(v, 0.01), np.median(v), np.mean(v < 1e-9), np.mean(v < 1e-8)))
# kinks of hull
s = np.diff(vH) / np.diff(tH)
kink = -np.diff(s)
print('hull slopes range', s.min(), s.max(), 'kinks: min %.3e max %.3e median %.3e' % (kink.min(), kink.max(), np.median(kink)))
xs = np.interp(tH[1:-1], tH, tH)
from scipy.special import erfcinv
X_k = np.sqrt(2) * erfcinv(tH[1:-1] / np.sqrt(np.pi / 2))
big = np.argsort(kink)[-15:]
for q in sorted(big):
    print('  big kink at x=%.6f size %.3e' % (X_k[q], kink[q]))
