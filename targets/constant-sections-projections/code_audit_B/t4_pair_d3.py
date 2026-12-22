"""An explicit pair: K_1 with exact double contact at y0 (found by a linear program), K_2 by Gauss-Newton iteration.
arguments: d y0 eps nice J amplitudes K kap/kap0"""
import numpy as np, sys, time, pickle
from pair import *
t0 = time.time()
d = int(sys.argv[1]); y0 = float(sys.argv[2]); eps = float(sys.argv[3]); nice = float(sys.argv[4]); J = int(sys.argv[5]); amps = [float(a) for a in sys.argv[6].split(',')]; K = int(sys.argv[7]); fk = float(sys.argv[8])
ac, g = choose(d, y0, K, .05, nice=nice); m = (d-2)/2
t_, w_ = roots_jacobi(60, m-1, m-1); w_ = w_/w_.sum(); A2 = lambda y: C.chebval(y, C.chebder(ac, 3))
c2 = .5*(np.sum(w_*t_**2*A2(y0*t_))-A2(y0)); kap0 = m*g/c2/(1-y0)     # c2 = (Abar-A)''(y0)/2; E ~ exp(-kap0/s)
H, x0, v, f = exact_contact(d, ac, y0, eps)
print('d=%d, H_1 = 1+eps a, deg a=%d, eps=%.2f, y0=%.2f, contact defects %.1e %.1e, x0=%.8f, g=%.4f, flatness constant kappa0=%.3f' % (d, 2*K+1, eps, y0, f[0], f[1], x0, g, kap0), flush=True)
yy = np.linspace(-1, 1, 4001); p, q, X = pqX(ChebH(H), yy); print('K_1: p in [%.3f,%.3f], q in [%.3f,%.3f]' % (p.min(), p.max(), q.min(), q.max()))
pr = Pair(H, d, y0, fk*kap0, J=J)
nx = int(1.7*J); s = (1-np.cos(np.pi*(np.arange(nx)+.5)/nx))/2; zz = y0+(1-y0)*(.02+.98*s)
xs = np.array([pr.L.x_of(z) for z in zz]); sc = (pr.rowscale(zz)+1e-4)*(1-xs)
yp = np.array([pr.L.at_x(x)[1] for x in xs]); print('T(z)-z on (y0,1): min %.1e (z=%.3f), max %.2e;  nu(y0)=%.5f' % ((yp-zz).min(), zz[np.argmin(yp-zz)], (yp-zz).max(), pr.L.T_nu(y0)[1]))
tau0 = np.array([pr.tau(x) for x in xs]); M0 = np.array([pr.M(x, t) for x, t in zip(xs, tau0)])
print('setup %.0f s; %d collocation points, %d unknowns' % (time.time()-t0, nx, J), flush=True)
c = np.zeros(J)
for amp in amps:
    for it in range(6):
        pr.set(c); ta = np.array([pr.tau(x, t) for x, t in zip(xs, tau0)]); r = np.array([pr.M(x, t) for x, t in zip(xs, ta)])-M0
        Jm = np.array([pr.row(x, t) for x, t in zip(xs, ta)])/sc[:, None]
        if it == 0:
            sv = np.linalg.svd(Jm); print('singular values of the scaled linearization:', ' '.join('%.1e' % a for a in sv[1][:2]), '...', ' '.join('%.1e' % a for a in sv[1][-5:]))
        A = np.vstack([Jm, pr.end]); rhs = np.append(-r/sc, amp-pr.end@c)
        dc = np.linalg.lstsq(A, rhs, rcond=1e-13)[0]; c = c+dc
        print('  iteration %d: max |M_zeta-M_1| = %.2e, step %.1e, E(1) = %.2e, max|zeta| = %.4f   (%.0f s)' % (it, np.max(np.abs(r)), np.max(np.abs(pr.Phi@dc)), pr.end@c, np.max(np.abs(pr.Phi@c)), time.time()-t0), flush=True)
        if it and np.max(np.abs(pr.Phi@dc)) < 1e-12: break
pr.set(c); pickle.dump((H, d, y0, pr.kap, J, c, x0), open('/tmp/n109B/pair_d%d_J%d.pkl' % (d, J), 'wb'))
idx = [int(i) for i in np.linspace(0, len(pr.g)-1, 15)]
print('y        ', ' '.join('%8.3f' % pr.g[i] for i in idx)); print('zeta     ', ' '.join('%8.1e' % pr.z[i] for i in idx))
for sg in (1, -1): print('H_2-H_1 at %s y' % ('+' if sg > 0 else '-'), ' '.join('%8.1e' % pr.tab[sg][3][i] for i in idx))
for sg in (1, -1): print('K_2, sign %+d: p in [%.3f,%.3f], q in [%.3f,%.3f]' % (sg, pr.tab[sg][4].min(), pr.tab[sg][4].max(), pr.tab[sg][5].min(), pr.tab[sg][5].max()))
