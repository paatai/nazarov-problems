# Curated by Paata Ivanisvili
"""Independent numerical test of (1.3), Lemma 1, Lemma 3 and the monotonicity 'in -> out' for O(p)xO(q)-invariant bodies.

K = {(y,z) in R^p x R^q : (|y|,|z|) in M}; M is given by its support function h(phi) = 1+sum c_j cos(2j phi) (phi = angle of the normal from R^q).
For a level s and a normal phi: I0 = |S|, I1 = int_S <x,theta'>dx, S = K n {<x,theta> = s}.
For given delta the level t(phi) is found by root finding; then t'(phi) (finite differences) is compared with I1/I0 (Dupin), and the sign with h'.
"""
import numpy as np
from scipy.optimize import brentq
gx, gw = np.polynomial.legendre.leggauss(40)
P = np.pi / 2
class M:
    def __init__(s, c):
        s.c = np.array(c, float); s.m = 2 * np.arange(len(c))
        ps = np.linspace(0, P, 4001); x, z = s.X(ps); s.zt, s.xt = z[::-1], x[::-1]
        assert (s.h(ps) + s.h2(ps)).min() > 0
    def h(s, p): return np.cos(np.multiply.outer(p, s.m)) @ s.c
    def h1(s, p): return -np.sin(np.multiply.outer(p, s.m)) @ (s.m * s.c)
    def h2(s, p): return -np.cos(np.multiply.outer(p, s.m)) @ (s.m ** 2 * s.c)
    def X(s, p):
        h, k = s.h(p), s.h1(p); return h * np.sin(p) + k * np.cos(p), h * np.cos(p) - k * np.sin(p)
    def a2(s, z):  # square of the half-width at height |z| (0 outside)
        z = np.abs(z); return np.where(z < s.zt[-1], np.interp(z, s.zt, s.xt) ** 2, 0.0)
def b2(b, y):  # square of the half-height at distance |y| from the axis R^q (0 outside)
    y = np.abs(y); return np.where(y < b.xt[0], np.interp(-y, -b.xt, b.zt) ** 2, 0.0)
def width(b, p, q, y1, z1):
    """((p-1)+(q-1))-dimensional measure of {(w_p,w_q)} over the point (y1,z1) of the chord direction."""
    if q == 1:
        r2 = np.clip(b.a2(z1) - y1 ** 2, 0, None)
        return {1: np.ones_like(r2), 2: 2 * np.sqrt(r2), 3: np.pi * r2}[p]
    W = np.sqrt(np.clip(b2(b, y1) - z1 ** 2, 0, None))  # range of |w_q|
    if p == 1: return 2 * W
    out = 0  # p = q = 2: integrate over w_q = W sin(u)
    for ui, wi in zip(P * gx, P * gw):
        r2 = np.clip(b.a2(np.sqrt(z1 ** 2 + (W * np.sin(ui)) ** 2)) - y1 ** 2, 0, None); out = out + wi * W * np.cos(ui) * 2 * np.sqrt(r2)
    return out
def ends(b, phi, s):
    """ends of the chord of M at the level s, as coordinates along theta', from the normal angles of its end points"""
    g = lambda f: (lambda x: x[0] * np.sin(phi) + x[1] * np.cos(phi) - s)(b.X(np.array(f)))
    k = lambda f: (lambda x: x[0] * np.cos(phi) - x[1] * np.sin(phi))(b.X(np.array(f)))
    e1, e2 = float(k(brentq(g, phi - np.pi, phi, xtol=1e-13))), float(k(brentq(g, phi, phi + np.pi, xtol=1e-13)))
    return min(e1, e2), max(e1, e2)
def I(b, p, q, phi, s):
    lo, hi = ends(b, phi, s); u = P * gx; sig = (lo + hi) / 2 + (hi - lo) / 2 * np.sin(u); w = P * gw * (hi - lo) / 2 * np.cos(u)
    y1, z1 = s * np.sin(phi) + sig * np.cos(phi), s * np.cos(phi) - sig * np.sin(phi)
    W = width(b, p, q, y1, z1); return (W * w).sum(), (W * sig * w).sum()
def vol(b, p, q, phi, t):
    H = b.h(np.array(phi)); s = (t + H) / 2 + (H - t) / 2 * np.sin(P * gx); w = P * gw * (H - t) / 2 * np.cos(P * gx)
    return sum(wi * I(b, p, q, phi, si)[0] for si, wi in zip(s, w))
def level(b, p, q, phi, d): return brentq(lambda t: vol(b, p, q, phi, t) - d, 1e-6, float(b.h(np.array(phi))) - 1e-4, xtol=1e-9)
if __name__ == '__main__':
    rng = np.random.default_rng(5); worst = 0; viol = 0; cnt = 0
    for (p, q) in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 1)):
        for trial in range(2):
            while True:
                c = np.zeros(5); c[0] = 1; c[1] = rng.uniform(.03, .15); c[2:] = rng.normal(size=3) * .25 / (2 * np.arange(2, 5)) ** 2
                ps = np.linspace(0, P, 2001); e = lambda k: np.cos(np.multiply.outer(ps, 2 * np.arange(5))) @ k
                if (-np.sin(np.multiply.outer(ps, 2 * np.arange(5))) @ (2 * np.arange(5) * c)).max() <= 1e-12 and \
                   (np.cos(np.multiply.outer(ps, 2 * np.arange(5))) @ ((1 - (2 * np.arange(5)) ** 2) * c)).min() > .05: break
            b = M(c); half = vol(b, p, q, 0.7, 0.0)
            for D in ((.1, .35) if q == 1 else (.2,)):
                d = 2 * half * D
                for phi in (0.35, 0.8, 1.25):
                    t = level(b, p, q, phi, d); e = 2e-3
                    dt = (level(b, p, q, phi + e, d) - level(b, p, q, phi - e, d)) / (2 * e); I0, I1 = I(b, p, q, phi, t)
                    worst = max(worst, abs(dt - I1 / I0)); viol += (I1 > 1e-9); cnt += 1
    print('(1.3): max |t_delta\' - <c,theta\'>| over %d cases = %.1e;  cases with <c,theta\'> > 0 although h\' <= 0: %d' % (cnt, worst, viol))
    # ellipsoid: h = sqrt(A^2 sin^2+B^2 cos^2), exact centroid lambda*(A^2-B^2) sin cos/h
    for A, B in ((1.0, 1.3), (1.3, 1.0)):
        for (p, q) in ((1, 1), (2, 1), (2, 2)):
            class E(M):
                def __init__(s): ps = np.linspace(0, P, 4001); x, z = s.X(ps); s.zt, s.xt = z[::-1], x[::-1]
                def h(s, f): return np.sqrt(A ** 2 * np.sin(f) ** 2 + B ** 2 * np.cos(f) ** 2)
                def h1(s, f): return (A ** 2 - B ** 2) * np.sin(f) * np.cos(f) / s.h(f)
            b = E(); phi = np.array(.6); lam = .45; I0, I1 = I(b, p, q, float(phi), lam * float(b.h(phi)))
            print('ellipsoid A=%.1f B=%.1f (p,q)=(%d,%d): <c,theta\'> = %+.6f, lambda h\' = %+.6f' % (A, B, p, q, I1 / I0, lam * float(b.h1(phi))))
