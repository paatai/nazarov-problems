"""Independent verification of the computed pair (d=3): K_1, K_2=K_zeta from the stored coefficients.
(i) M on a finer set of directions with another quadrature; (ii) areas of plane sections by radial integration in R^3, maximized over t;
(iii) projections from the curvature density; (iv) size of the difference of the bodies, comparison with a perturbation outside the kernel."""
import numpy as np, pickle
from scipy.optimize import minimize_scalar
from pair import *
H, d, y0, kap, s0, J, ng, nq, c, x0 = pickle.load(open('/tmp/n109B/pair_d3.pkl', 'rb'))
pr = Pair(H, d, y0, kap, s0, J=J, ng=210, nq=120); print('max|zeta| = %.3e' % np.max(np.abs(pr.Phi@c)))


def tauM(c):
    pr.set(c); return [(lambda t: (t, pr.M(x, t)))(pr.tau(x)) for x in xs]


rng = np.random.default_rng(11); xs = np.sort(np.concatenate([rng.uniform(.13, x0, 6), rng.uniform(x0, 1, 34)]))
A1, A2, A3 = tauM(0*c), tauM(c), tauM(c*(1+.3*np.cos(np.arange(J))))
d2 = np.array([a[1]-b[1] for a, b in zip(A2, A1)]); d3 = np.array([a[1]-b[1] for a, b in zip(A3, A1)])
print('(i) 40 random directions x=1-<u,e>^2: max|M_{K_2}-M_{K_1}| = %.1e;  for a changed zeta (coefficients modulated by 30%%): %.1e' % (np.abs(d2).max(), np.abs(d3).max()))
print('    shift of the maximal plane tau_2-tau_1: max %.1e' % max(abs(a[0]-b[0]) for a, b in zip(A2, A1)))


def merid(c):
    """meridian curve of K: function R(X), via Newton inversion of X(y)"""
    pr.set(c); sv = {k: pr.tab[k] for k in pr.tab}

    def R(X):
        pr.tab = sv; y = np.clip(X, -1, 1)*.98
        for _ in range(12): p, q, Xy = pr.pqX(y); y = np.clip(y-(Xy-X)/q, -1, 1)
        return np.sqrt(np.maximum(1-y*y, 0))*pr.pqX(y)[0]
    e = pr.pqX(np.array([-1., 1.]))[2]
    return R, e


def area(Re, s, t, n=4800):
    R, e = Re; co = np.sqrt(1-s*s); u = np.array([co, 0, s]); e2 = np.array([-s, 0, co]); al = 2*np.pi*(np.arange(n)+.5)/n
    lo, hi = np.zeros(n), np.full(n, 1.6)
    for _ in range(52):
        mid = (lo+hi)/2; pt = t*u[:, None]+mid*(np.cos(al)*np.array([0, 1., 0])[:, None]+np.sin(al)*e2[:, None])
        inside = (pt[2] > e[0]) & (pt[2] < e[1]); g = np.zeros(n, bool); g[inside] = np.hypot(pt[0], pt[1])[inside] < R(pt[2][inside])
        lo = np.where(g, mid, lo); hi = np.where(g, hi, mid)
    return np.sum(lo**2)*np.pi/n


print('(ii) sections by radial integration in space (planes <v,u>=t), at the critical t of each body:')
R1, R2 = merid(0*c), merid(c)
for s in (.3, .6):
    x = 1-s*s; pr.set(0*c); t1 = s*pr.tau(x); pr.set(c); t2 = s*pr.tau(x)
    a1, a2 = area(R1, s, t1), area(R2, s, t2); off = area(R2, s, t2+.02)
    print('    s=%.2f: area K_1 %.13f  area K_2 %.13f  difference %+.1e;   K_2 at t+0.02: %.6f (smaller)' % (s, a1, a2, a2-a1, off), flush=True)
print('(iii) P: density difference f_2-f_1 must be odd: ', end='')
pr.set(c); y = pr.g; p, q, _ = pr.pqX(y); pm, qm, _ = pr.pqX(-y); b = pr.b; o = pqX(b, y); om = pqX(b, -y)
print('max |even part| = %.1e, max |odd part| = %.1e' % (np.max(np.abs(p*q+pm*qm-o[0]*o[1]-om[0]*om[1])), np.max(np.abs(p*q-pm*qm-o[0]*o[1]+om[0]*om[1]))))
print('(iv) H_2-H_1 at y=1, .8, .7, 0, -.8, -1:', ' '.join('%+.2e' % v for v in [np.interp(.0, [0], [0])] ) if False else ' '.join('%+.2e' % (sg*0+np.interp(yy, pr.g, pr.tab[sg][3])) for sg, yy in ((1, 1.), (1, .8), (1, .7), (-1, .7), (-1, .8), (-1, 1.))), '(H_2=H_1 for |y|<=y0)')
