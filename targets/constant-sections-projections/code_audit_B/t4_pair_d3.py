"""An explicit pair for d=3: K_1 with exact double contact at y0, K_2 by Newton iteration."""
import numpy as np, sys, time, pickle
from pair import *
t0 = time.time()
d, y0, th, eps = 3, .7, .97, .05
delta = [0, -th, 1+2*th, -(2+th), 1]
H, x0, v = double_zero(d, delta, y0, eps)
print('H_1 = 1+eps a, eps=%.3f, y0=%.2f, (mu,lam)=(%.3e,%.3e), x0=%.8f' % (eps, y0, v[0], v[1], x0)); print('coefficients of H_1:', np.array2string(H, precision=10))
yy = np.linspace(-1, 1, 4001); p, q, X = pqX(PolyH(H), yy); print('K_1: min p,q = %.3f %.3f, max %.3f %.3f' % (p.min(), q.min(), p.max(), q.max()))
kap = .5*.0135/(1-th)*.9
pr = Pair(H, d, y0, kap, J=int(sys.argv[1]) if len(sys.argv) > 1 else 36)
nx = int(1.8*pr.J); s = (1-np.cos(np.pi*(np.arange(nx)+.5)/nx))/2; zz = y0+(1-y0)*(.02+.98*s); xs = zz**2
xs = np.array([pr.L.x_of(z) for z in zz])
tau0 = np.array([pr.tau(x) for x in xs]); M0 = np.array([pr.M(x, t) for x, t in zip(xs, tau0)])
print('setup %.0f s; %d collocation points, %d unknowns' % (time.time()-t0, nx, pr.J), flush=True)
amp = float(sys.argv[2]) if len(sys.argv) > 2 else .02
c = np.zeros(pr.J)
for it in range(7):
    pr.set(c); ta = np.array([pr.tau(x, t) for x, t in zip(xs, tau0)]); r = np.array([pr.M(x, t) for x, t in zip(xs, ta)])-M0
    Jm = np.array([pr.row(x, t) for x, t in zip(xs, ta)])
    if it == 0:
        sv = np.linalg.svd(Jm, compute_uv=False); print('singular values of the linearization at zeta=0:', ' '.join('%.1e' % a for a in sv[:4]), '...', ' '.join('%.1e' % a for a in sv[-4:]))
    A = np.vstack([Jm, pr.end]); rhs = np.append(-r, amp-pr.end@c)
    dc = np.linalg.lstsq(A, rhs, rcond=1e-13)[0]; c = c+dc
    print('  iteration %d: max |M_zeta-M_1| = %.2e, step %.1e, zeta(1) = %.4f, max|zeta| = %.4f   (%.0f s)' % (it, np.max(np.abs(r)), np.max(np.abs(pr.Phi@dc)), pr.end@c, np.max(np.abs(pr.Phi@c)), time.time()-t0), flush=True)
    if it and np.max(np.abs(pr.Phi@dc)) < 1e-11: break
pr.set(c); pickle.dump((H, d, y0, kap, pr.J, c, x0), open('/tmp/n109B/pair_d3_J%d.pkl' % pr.J, 'wb'))
print('singular values at the solution (last 3):', np.linalg.svd(Jm, compute_uv=False)[-3:])
for sg in (1, -1): print('K_2: sign %+d: p in [%.3f,%.3f], q in [%.3f,%.3f], max |H_2-H_1| = %.3e' % (sg, pr.tab[sg][4].min(), pr.tab[sg][4].max(), (pr.tab[sg][1]+pqX(pr.b, sg*pr.g)[1]).min(), (pr.tab[sg][1]+pqX(pr.b, sg*pr.g)[1]).max(), np.max(np.abs(pr.tab[sg][3]))))
