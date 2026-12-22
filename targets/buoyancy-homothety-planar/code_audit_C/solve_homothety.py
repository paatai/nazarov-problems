"""Evidence only.  Search for non-elliptic solutions of B_delta(K) = lambda K + a (any centre, both signs of
lambda) by a Gauss-Newton method, starting from random smooth non-symmetric bodies.
Unknown: the Fourier coefficients of h = h_K up to order J.  Residual: h_B(phi) - |lambda| h(phi + s pi) - <a,e>
(s = 0 for lambda > 0, s = 1 for lambda < 0), with the best lambda and a, divided by |lambda|.
At the end: distance of K to the ellipses (affine normalisation by the second Fourier coefficients of h after a
linear map).  Usage: python3 solve_homothety.py SEED NSTART"""
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1])); NS = int(sys.argv[2])
J = 6; N = 32; ph = 2*np.pi*np.arange(N)/N; j = np.arange(1, J+1)


def ev(c, t, d=0):
    """h, h' or R = h + h'' at the angles t; c = (c0, a_1..a_J, b_1..b_J)"""
    a, b = c[1:J+1], c[J+1:]; C = np.cos(np.multiply.outer(t, j)); S = np.sin(np.multiply.outer(t, j))
    if d == 0: return c[0]+C@a+S@b
    if d == 1: return -S@(j*a)+C@(j*b)
    return c[0]+C@((1-j*j)*a)+S@((1-j*j)*b)


GX, GW = np.polynomial.legendre.leggauss(24)


def hB(c, D):
    """support function of the body of buoyancy; Gauss quadrature in the normal angle over the arc of the cap"""
    tt = 2*np.pi*np.arange(256)/256; K = .5*np.mean(ev(c, tt)*ev(c, tt, 2))*2*np.pi; dl = D*K
    pt = lambda t: (ev(c, t)*np.cos(t)-ev(c, t, 1)*np.sin(t), ev(c, t)*np.sin(t)+ev(c, t, 1)*np.cos(t))
    e = np.cos(ph), np.sin(ph)
    lv = lambda t: (lambda p: p[0]*e[0]+p[1]*e[1])(pt(t))
    lo, hi = -ev(c, ph+np.pi), ev(c, ph)
    def cap(r):
        a, b = ph.copy(), ph+np.pi; cc, d = ph-np.pi, ph.copy()
        u = (a+b)/2; w = (cc+d)/2
        for _ in range(14):
            f = lv(u)-r; a = np.where(f > 0, u, a); b = np.where(f > 0, b, u); v = u+f/(ev(c, u, 2)*np.sin(u-ph)); u = np.where((v > a-1e-9) & (v < b+1e-9), v, (a+b)/2)
            f = lv(w)-r; d = np.where(f > 0, w, d); cc = np.where(f > 0, cc, w); v = w+f/(ev(c, w, 2)*np.sin(w-ph)); w = np.where((v > cc-1e-9) & (v < d+1e-9), v, (cc+d)/2)
        T = (u+w)[:, None]/2+(u-w)[:, None]/2*GX; W = (u-w)[:, None]/2*GW
        P = pt(T); q = ev(c, T)*ev(c, T, 2)*W; x, y = pt(u), pt(w); tr = x[0]*y[1]-x[1]*y[0]
        A = .5*q.sum(1)+.5*tr
        m = (P[0]*e[0][:, None]+P[1]*e[1][:, None])
        return A, (m*q).sum(1)/3+tr*(lv(u)+lv(w))/6, np.hypot(x[0]-y[0], x[1]-y[1])
    r = (lo+hi)/2
    for _ in range(12):
        A, M, w = cap(r); g = A > dl; lo = np.where(g, r, lo); hi = np.where(g, hi, r); v = r+(A-dl)/w; r = np.where((v > lo-1e-9) & (v < hi+1e-9), v, (lo+hi)/2)
    return cap(r)[1]/dl


def resid(c, D, s):
    b = hB(c, D); B = np.c_[ev(c, ph+s*np.pi), np.cos(ph), np.sin(ph)]; q = np.linalg.lstsq(B, b, rcond=None)[0]
    return (b-B@q)/abs(q[0]), q


def nonell(c):
    """L2 distance of h to an ellipse after the centre and the best ellipse are removed: h^2 of an ellipse is a quadratic form"""
    t = 2*np.pi*np.arange(128)/128; best = 1e9; z = np.array([c[1], c[1+J]])
    for _ in range(60):
        h = ev(c, t)-z[0]*np.cos(t)-z[1]*np.sin(t); Q = np.c_[np.ones(128), np.cos(2*t), np.sin(2*t), h*np.cos(t), h*np.sin(t)]
        q, *_ = np.linalg.lstsq(Q, h*h, rcond=None); best = np.sqrt(np.mean((h*h-Q@q)**2)); z = z+q[3:]/2
        if np.abs(q[3:]).max() < 1e-14: break
    return best


for n in range(NS):
    s = n % 2; D = rng.uniform(.03, .97) if s == 0 else rng.uniform(.03, .97)
    c = np.r_[1, rng.normal(size=2*J)/np.r_[j, j]**2.]; c[1] = c[1+J] = 0
    t = np.linspace(0, 2*np.pi, 400); q = c.copy(); q[0] = 0; f = rng.uniform(.4, .9)/(-ev(q, t, 2).min()); c[1:] *= f
    n0 = nonell(c); mu = 1e-3
    r, q = resid(c, D, s); st = np.linalg.norm(r)/np.sqrt(N)
    for it in range(16):
        Jm = np.array([(resid(c+1e-6*np.eye(2*J+1)[i], D, s)[0]-r)/1e-6 for i in range(1, 2*J+1)]).T
        while True:
            dc = -np.linalg.solve(Jm.T@Jm+mu*np.eye(2*J), Jm.T@r); c1 = c.copy(); c1[1:] += dc
            if ev(c1, t, 2).min() > 1e-3:
                r1, q1 = resid(c1, D, s)
                if r1@r1 < r@r: c, r, q, mu = c1, r1, q1, max(mu/8, 1e-8); break
            mu *= 4
            if mu > 1e6: break
        if np.linalg.norm(r) < 1e-8 or mu > 1e6: break
    print("D %.3f sign %+d  start: residual %.1e non-ellipticity %.1e | end: it %d residual %.1e non-ellipticity %.1e lambda %+.4f minR %.2f" %
          (D, 1-2*s, st, n0, it, np.linalg.norm(r)/np.sqrt(N), nonell(c), q[0]*(1-2*s), ev(c, t, 2).min()), flush=True)
