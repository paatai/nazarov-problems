# Curated by Paata Ivanisvili
# Attempted counterexample to Theorem 1 (evidence only).  K = corner Cantor set with ratio lam in (1/4,1/2), so dim K = s > 1, C(mu_K) is
# continuous and mu_K has zero linear density.  C\K is connected and K has no interior, so there are polynomials h_D -> C(mu_K) uniformly on K
# (Lavrentiev), and -h_D is produced on |z|<R by a positive measure sigma_D on |z|=R (Step 2 of the report).  So, as D -> infinity, the field
# of mu_K + sigma_D tends to 0 uniformly on K.  Theorem 1 says that it never vanishes on a part of K of positive measure; the price is the
# mass of sigma_D, which blows up.  Test: K at level 4 (256 bumps), sigma_D on 240 bumps, D <= 35.  Printed: sup and median of |field| at the
# disc centres, mass of the circle, int log|f| dnu over the K-part and the circle part, and the lower bound m log m - m - min U.
import numpy as np
import sys
from check_lemma1 import Conf
from near_counterexample_tools import quad, cantor
lam, n, R = float(sys.argv[1]), 4, .7
p, rad = cantor(lam, n)
N = len(p); r = rad; m = np.ones(N)/N
D0 = p[:, None]-p[None, :]; np.fill_diagonal(D0, 1); F0 = 1/D0; np.fill_diagonal(F0, 0); F = (F0*m).sum(1)          # field at the centres
M0 = 240; th = 2*np.pi*(np.arange(M0)+.5)/M0
print('s = %.3f, %d discs of radius %.4f, sup|C mu_K| at centres %.3f, own field at the edge of a disc ~ %.4f' % (np.log(4)/-np.log(lam), N, r[0], np.abs(F).max(), m[0]/r[0]))
for deg in (0, 3, 7, 11, 19, 27, 35):
    V = (p[:, None]/R)**np.arange(deg+1)[None, :]; h, *_ = np.linalg.lstsq(V, F, rcond=None)
    for it in range(30):                                                                     # Lawson-type reweighting towards sup norm
        res = np.abs(V@h-F); w = np.sqrt(1e-3*res.max()+res); h, *_ = np.linalg.lstsq(V*w[:, None], F*w, rcond=None)
    g = (np.exp(1j*np.outer(th, np.arange(1, deg+2)))@(h*R)).real/np.pi
    dens = g-g.min()+1e-3; mm = dens*2*np.pi/M0
    cf = Conf(np.append(p, R*np.exp(1j*th)), np.append(r, np.full(M0, .9*np.pi*R/M0)), np.append(m, mm))
    res = np.abs(cf.f(p)); a = quad(cf, range(N)); b = quad(cf, range(N, N+M0))
    zz = np.concatenate([cf.p, .97*np.sqrt(np.random.default_rng(1).random(4000))*np.exp(2j*np.pi*np.random.default_rng(2).random(4000))])
    low = cf.M*np.log(cf.M)-cf.M-cf.U(zz).min()
    print('deg %2d: field at centres sup %.4f median %.4f | circle mass %9.2f | int over K %+.3f, over circle %+.2f, total %+.2f >= %+.2f' % (deg, res.max(), np.median(res), mm.sum(), a, b, a+b, low))
