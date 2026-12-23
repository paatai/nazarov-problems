# Curated by Paata Ivanisvili
# Lemma 1, inequality (III), in degenerate cases (evidence only).
#  (a) Radial densities: equality for every radial rho (all of N(t)=1); includes rings, where f = 0 on a whole disc.
#  (b) Regular N-gon of bumps plus a bump at the centre tuned so that a critical point is degenerate (J = 0).
#  (c) Ring + many bumps placed inside the field-free hole.
#  (d) Transversality: rho + sum t_i psi_i, value of the integral as t -> 0 (limsup step of Section 3.2).
import numpy as np
from check_lemma1 import Conf, integral
rng = np.random.default_rng(7)
x, w = np.polynomial.legendre.leggauss(400)

def radial(g, a, b, n=60):
    # density g(r) on a<r<b;  f = m(r)/z
    e = np.linspace(a, b, n+1); R = np.concatenate([(e[i+1]-e[i])/2*x+(e[i+1]+e[i])/2 for i in range(n)])
    W = np.concatenate([(e[i+1]-e[i])/2*w for i in range(n)])
    dm = 2*np.pi*R*g(R)*W; c = np.cumsum(dm)-dm/2; m = dm.sum()
    lhs = (dm*np.log(c/R)).sum(); U0 = (dm*np.log(R)).sum()
    return m, lhs, m*np.log(m)-m-U0
for name, g, a, b in [('disc', lambda r: 1+0*r, 0, 1), ('ring', lambda r: (r-1)**2*(2-r)**2, 1, 2), ('thin ring', lambda r: 1e3+0*r, 1, 1.001),
                      ('two rings', lambda r: np.where((r > 1) & (r < 1.2), 5., 0)+np.where(r > 2, 1., 0), 1, 2.4)]:
    m, l, r = radial(g, a, b)
    print('radial %-10s m %.4f  LHS %+.6f  m log m - m - U(0) %+.6f  diff %+.1e' % (name, m, l, r, l-r))

def low(c, L=None, N=900):
    L = (np.abs(c.p)+c.r).max(); g = np.linspace(-L, L, N); X, Y = np.meshgrid(g, g)
    return c.M*np.log(c.M)-c.M-c.U(X+1j*Y).min()        # min over a grid: value slightly below the true bound
def test(name, c, zs):
    l = integral(c, zs, nb=120); b = low(c); print('%-34s LHS %+.6f  lower bound %+.6f  slack %+.5f' % (name, l, b, l-b)); return l
for n in (3, 4, 6):
    for mc in (0.0, 0.1, 1.0):
        P = np.exp(2j*np.pi*np.arange(n)/n); p = np.append(P, 0)
        c = Conf(p, [.3]*n+[.4], [1.]*n+[mc+1e-12]); test('N-gon n=%d centre mass %.1f' % (n, mc), c, list(p)+list(.5*P))
# ring of 60 small bumps approximating a uniform ring, with random bumps in the hole
n = 60; ring = 2*np.exp(2j*np.pi*np.arange(n)/n)
for k in range(3):
    j = 5; z = .9*np.sqrt(rng.random(j))*np.exp(2j*np.pi*rng.random(j))
    c = Conf(np.append(ring, z), [.2]*n+[.12]*j, [10./n]*n+list(rng.uniform(.01, .3, j))); test('ring + 5 bumps in the hole', c, list(z))
# degenerate configuration: two equal bumps at the distance where the middle saddle becomes degenerate (beta=|alpha|);
# f is then cubic along a curve, so the cells are refined by comparing two quadrature orders.
from scipy.optimize import brentq
from check_lemma1 import GX, GW
def adaptive(c, tol=1e-11, nb=40, maxlev=24):
    lo, hi = (c.p.real-c.r).min(), (c.p.real+c.r).max(); bo, to = (c.p.imag-c.r).min(), (c.p.imag+c.r).max()
    h = max(hi-lo, to-bo)/nb; g5, w5 = np.polynomial.legendre.leggauss(5)
    cells = np.array([lo+(i+.5)*h+1j*(bo+(j+.5)*h) for i in range(nb+1) for j in range(nb+1)]); tot = 0.
    def val(z): r = c.rho(z); return np.where(r > 0, r*np.log(np.maximum(np.abs(c.f(z)), 1e-300)), 0)
    A = (GX[:, None]+1j*GX[None, :])/2; WA = np.outer(GW, GW)/4; B = (g5[:, None]+1j*g5[None, :])/2; WB = np.outer(w5, w5)/4
    for lev in range(maxlev):
        nxt = []
        for k in range(0, len(cells), 2000):
            z = cells[k:k+2000][:, None, None]; a = (val(z+h*A)*WA).sum((1, 2))*h*h; b = (val(z+h*B)*WB).sum((1, 2))*h*h
            bad = (np.abs(a-b) > tol) & (lev < maxlev-1); tot += a[~bad].sum(); nxt.append(cells[k:k+2000][bad])
        cells = np.concatenate(nxt); h /= 2
        if not len(cells): break
        cells = np.concatenate([cells+h/2*(sx+1j*sy) for sx in (-1, 1) for sy in (-1, 1)])
    return tot
def h(d, r=1.0):
    c = Conf([-d, d], [r, r], [1, 1]); a, b = c.ab(0j); return b-abs(a)
d0 = brentq(h, .2, .9, xtol=1e-15); c = Conf([-d0, d0], [1, 1], [1, 1]); a, b = c.ab(0j)
L0 = adaptive(c); ex = 2*np.log(2)-2-float(c.U(0j))
print('degenerate pair: half-distance %.6f, |alpha|-beta %.1e, LHS %+.7f, m log m - m - U(0) %+.7f, diff %+.1e' % (d0, abs(a)-b, L0, ex, L0-ex))
tri = [2+0j, -1+2j, -1-2j]
for t in (1e-1, 1e-2, 1e-3, 1e-4):
    tt = t*np.array([.31, .77, .53]); cc = Conf([-d0, d0]+tri, [1, 1, 1, 1, 1], [1, 1]+list(tt)); l = adaptive(cc)
    zs = cc.crit(extra=[.05*np.exp(1j*k) for k in range(6)]); ab = [cc.ab(z) for z in zs]; S = sum(float(cc.U(z)) for z, (a, b) in zip(zs, ab) if b < abs(a)); M = sum(float(cc.U(z)) for z, (a, b) in zip(zs, ab) if b > abs(a))
    print('   perturbed t=%.0e: %d critical points, LHS %+.7f, identity %+.7f (limit t=0: %+.7f)' % (t, len(zs), l, S-M+cc.M*np.log(cc.M)-cc.M, L0))
