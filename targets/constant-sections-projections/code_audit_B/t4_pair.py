"""An explicit nonlinear pair.  K_1: H_1 = 1+eps a with exact double contact at y0 (a from the linear program of profile_lp.py);
K_2 = K_zeta: Gauss-Newton for M_{K_zeta}(x_i) = M_{K_1}(x_i) with the side condition E(1) = c.
arguments: d y0 eps b K J ng nq c1,c2,... [lam]"""
import numpy as np, os, sys, time, pickle
from pair import *
t0 = time.time(); A = sys.argv
d, y0, eps, b, K, J, ng, nq = int(A[1]), float(A[2]), float(A[3]), float(A[4]), int(A[5]), int(A[6]), int(A[7]), int(A[8]); amps = [float(v) for v in A[9].split(',')]
m = (d-2)/2; ac, g, c2 = choose(d, y0, K, b, 1.); kap0 = m*g/c2/(1-y0); H, x0, v, f = exact_contact(d, ac, y0, eps)
print('d=%d  H_1 = 1+eps a, deg a = %d, eps = %.2f, y0 = %.2f, x0 = %.10f, contact defects %.0e %.0e' % (d, 2*K+1, eps, y0, x0, f[0], f[1]))
yy = np.linspace(-1, 1, 4001); p, q, X = pqX(ChebH(H), yy); print('K_1: p in [%.3f,%.3f], q in [%.3f,%.3f]' % (p.min(), p.max(), q.min(), q.max()))
pr = Pair(H, d, y0, .5*kap0, kap0/4, J=J, ng=ng, nq=nq)
nx = int(1.8*J); u = -np.cos(np.pi*(np.arange(nx)+.5)/nx); zz = pr.y_of(-1+2*(.12+.88*(u+1)/2)); xs = np.array([pr.L.x_of(z) for z in zz])
yp = np.array([pr.L.at_x(x)[1] for x in xs]); print('T(z)-z > 0 at all collocation points: %s, max %.4f;  nu(y0) = %.6f' % (bool(np.all(yp > zz)), (yp-zz).max(), pr.L.T_nu(y0)[1]))
W = 1/((np.exp(-pr.kap*((1-y0)/(zz-y0)-1))+1e-2)*(1-xs))
t1 = np.array([pr.tau(x) for x in xs]); M1 = np.array([pr.M(x, t) for x, t in zip(xs, t1)])
Q = np.linalg.svd(np.ones((1, J)))[2][1:].T; c = np.zeros(J); print('setup %.0f s' % (time.time()-t0), flush=True)
for amp in amps:
    for it in range(8):
        pr.set(c); t = np.array([pr.tau(x, s) for x, s in zip(xs, t1)]); r = np.array([pr.M(x, s) for x, s in zip(xs, t)])-M1
        R = np.array([pr.row(x, s) for x, s in zip(xs, t)])
        dp = np.ones(J)*(amp-c.sum())/J
        # Levenberg-Marquardt term on the change of the coefficients (fixed points are not changed)
        lam = float(A[10]) if len(A) > 10 else 1e-4; dc = dp+Q@np.linalg.lstsq(np.vstack([W[:, None]*(R@Q), lam*Q]), np.concatenate([-W*(r+R@dp), -lam*dp]), rcond=None)[0]; c = c+dc
        st = np.max(np.abs(pr.Phi@dc)); print('  c=%.1e iteration %d: max|M_zeta-M_1| = %.2e (weighted %.1e), last change of zeta %.1e, max|zeta| = %.5f  (%.0f s)' % (amp, it, np.abs(r).max(), np.abs(W*r).max(), st, np.max(np.abs(pr.Phi@c)), time.time()-t0), flush=True)
        if st < 1e-5*np.max(np.abs(pr.Phi@c)) and it: break
pr.set(c); os.makedirs('/tmp/n109B', exist_ok=True); pickle.dump((H, d, y0, pr.kap, pr.s0, J, ng, nq, c, x0), open('/tmp/n109B/pair_d%d.pkl' % d, 'wb'))
idx = [int(i) for i in np.linspace(0, ng-1, 13)]
print('y      ', ' '.join('%8.4f' % pr.g[i] for i in idx)); print('zeta   ', ' '.join('%8.1e' % pr.z[i] for i in idx))
for sg in (1, -1): print('H_2-H_1 at %s y' % '-+'[sg > 0], ' '.join('%8.1e' % pr.tab[sg][3][i] for i in idx), '  K_2: p in [%.3f,%.3f], q in [%.3f,%.3f]' % (pr.tab[sg][4].min(), pr.tab[sg][4].max(), pr.tab[sg][5].min(), pr.tab[sg][5].max()))
