"""Nonlinear pair for the K_1 of the paper (d=3, H_1 = 1+eps a, deg a = 9, profile delta_* = w(w-1)^2(w-4/5)), at parameters where (A1)-(A4) hold
(t7_explicit.py).  Same collocation as t4_pair.py.  arguments: y0 eps J ng nq c1,c2,..."""
import numpy as np, sys, time, pickle
from pair import *
from t7_explicit import contact
t0 = time.time(); A = sys.argv; d = 3; y0, eps, J, ng, nq = float(A[1]), float(A[2]), int(A[3]), int(A[4]), int(A[5]); amps = [float(v) for v in A[6].split(',')]
L, x0, v, f = contact(d, [0, -.8, 2.6, -2.8, 1], y0, eps); H = C.poly2cheb(L.b.c); kap0 = .5*(184/25575)/.2*y0/(2*(1-y0))
yy = np.linspace(-1, 1, 4001); p, q, X = pqX(ChebH(H), yy)
print('y0=%.2f eps=%.2f (mu,lam)=(%.2e,%.2e) contact defects %.0e %.0e; K_1: p in [%.3f,%.3f], q in [%.3f,%.3f]; flatness constant %.4f' % (y0, eps, v[0], v[1], f[0], f[1], p.min(), p.max(), q.min(), q.max(), kap0))
pr = Pair(H, d, y0, .5*kap0, kap0/4, J=J, ng=ng, nq=nq)
nx = int(1.8*J); u = -np.cos(np.pi*(np.arange(nx)+.5)/nx); zz = pr.y_of(-1+2*(.12+.88*(u+1)/2)); xs = np.array([pr.L.x_of(z) for z in zz])
yp = np.array([pr.L.at_x(x)[1] for x in xs]); print('T(z)-z > 0 at all collocation points: %s, max %.5f;  nu(y0)-1 = %.3e' % (bool(np.all(yp > zz)), (yp-zz).max(), pr.L.T_nu(y0)[1]-1))
W = 1/((np.exp(-pr.kap*((1-y0)/(zz-y0)-1))+.1)*(1-xs)); t1 = np.array([pr.tau(x) for x in xs]); M1 = np.array([pr.M(x, t) for x, t in zip(xs, t1)])
R0 = np.array([pr.row(x, t) for x, t in zip(xs, t1)])
for J1 in range(12, J+1, 7):
    e = np.ones(J1); c0 = e/J1; Q = np.linalg.svd(e[None, :])[2][1:].T; c = c0+Q@np.linalg.lstsq(W[:, None]*(R0[:, :J1]@Q), -W*(R0[:, :J1]@c0), rcond=1e-13)[0]
    print('   linear: %2d functions, E(1)=1: max |D M(0) eta| = %.1e  (size of the rows %.2f)' % (J1, np.abs(R0[:, :J1]@c).max(), np.abs(R0).max()), flush=True)
Q = np.linalg.svd(np.ones((1, J)))[2][1:].T; c = np.zeros(J); lam = 1e-4*np.abs(W[:, None]*R0).max()/50
for amp in amps:
    for it in range(7):
        pr.set(c); t = np.array([pr.tau(x, s) for x, s in zip(xs, t1)]); r = np.array([pr.M(x, s) for x, s in zip(xs, t)])-M1; R = np.array([pr.row(x, s) for x, s in zip(xs, t)])
        dp = np.ones(J)*(amp-c.sum())/J; dc = dp+Q@np.linalg.lstsq(np.vstack([W[:, None]*(R@Q), lam*Q]), np.concatenate([-W*(r+R@dp), -lam*dp]), rcond=None)[0]; c = c+dc
        st = np.max(np.abs(pr.Phi@dc)); print('  c=%.1e iteration %d: max|M_zeta-M_1| = %.2e, last change of zeta %.1e, max|zeta| = %.2e  (%.0f s)' % (amp, it, np.abs(r).max(), st, np.max(np.abs(pr.Phi@c)), time.time()-t0), flush=True)
        if it and st < 1e-3*np.max(np.abs(pr.Phi@c)) and np.abs(r).max() < 2e-14: break
pr.set(c); pr2 = Pair(H, d, y0, pr.kap, pr.s0, J=J, ng=ng+50, nq=nq+40); rng = np.random.default_rng(5); xr = rng.uniform(x0, 1, 25)
def Ms(c): pr2.set(c); return np.array([pr2.M(x, pr2.tau(x)) for x in xr])
m1, m2, m3 = Ms(0*c), Ms(c), Ms(c*(1+.3*np.cos(np.arange(J)))); print('25 random directions, finer quadrature: max|M_{K_2}-M_{K_1}| = %.1e; with zeta changed by 30%%: %.1e; max|H_2-H_1| = %.2e' % (np.abs(m2-m1).max(), np.abs(m3-m1).max(), max(np.abs(pr.tab[s][3]).max() for s in (1, -1))))
dq = {s: pr.tab[s][1] for s in (1, -1)}; k = {s: int(np.argmax(np.abs(dq[s]))) for s in (1, -1)}
print('change of q: max|q_2-q_1| = %.2e at y=%.4f (upper side), %.2e at y=%.4f (lower side); nu(y0)-1 = %.2e' % (np.abs(dq[1]).max(), pr.g[k[1]], np.abs(dq[-1]).max(), -pr.g[k[-1]], pr.L.T_nu(y0)[1]-1))
