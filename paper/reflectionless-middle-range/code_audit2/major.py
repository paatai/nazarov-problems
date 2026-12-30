# Curated by Paata Ivanisvili
# Condition (M): largest quotient (|G'|+|G''|)/majorant over random triples, for growing ranges of scales (it must stay bounded).
import numpy as np
from kern import Hf
SP, L = 2.59, .11; rng = np.random.default_rng(4); nm = lambda v: np.sqrt((v*v).sum(-1))
def G(s, x, y, z):
    n0 = 1-(SP-s)/2; K = lambda v: v*nm(v)[:, None]**(-s-1); ph = lambda v: nm(v)**(1-SP)/(SP-1); ax, ay, az = nm(x), nm(y), nm(z)
    h1 = lambda a, b: n0*a**(-s-1)+Hf(s, a, b); al = lambda x, y, ax, ay: ax**(-s-1)*ay**-L*h1(nm(x-y)/ax, ay/ax)
    Y = .5*(ay*az)[:, None]**-L*(y-z)*nm(y-z)[:, None]**(-SP-1); return abs((Y*(K(y-x)-K(z-x))).sum(1))+abs(az**-L*(al(x, y, ax, ay)*ph(y-z)-al(y, x, ay, ax)*ph(x-z)))
def maj(s, x, y, z):
    j0, jd, ka = s-.86, s-.65, SP-s; n0 = 1-ka/2; A = s+SP+2*L; sg = (s+SP)/2; eta = min(ka/2, n0); e0 = max(s, SP-1); ta = L+max(j0, jd); th = min(s+1-j0, s+SP-jd, L+SP-1)
    X = np.stack([x, y, z], 1); a = nm(X); o = np.argsort(a, 1); X = np.take_along_axis(X, o[:, :, None], 1); a = np.take_along_axis(a, o, 1); R = a[:, 2]
    d12, d13, d23 = nm(X[:, 0]-X[:, 1]), nm(X[:, 0]-X[:, 2]), nm(X[:, 1]-X[:, 2]); r = np.sort(np.stack([d12, d13, d23], 1), 1)
    I = R**(-(A-2*sg))*(r[:, 0]*r[:, 1])**-sg*(r[:, 0]/r[:, 1])**eta; II = R**-A*(R/a[:, 0])**ta*(R/d23)**e0; q = np.where(a[:, 0] >= a[:, 1]/8, (a[:, 1]/d12)**e0, (a[:, 1]/a[:, 0])**ta); III = R**-th*a[:, 1]**(th-A)*q
    c = np.where(a[:, 1] < R/8, 3, np.where(a[:, 0] < R/16, 2, 1)); return np.choose(c-1, [I, II, III]), c
u = lambda n: (lambda v: v/nm(v)[:, None])(rng.normal(size=(n, 3)))
for s in (1.333, 1.4):
    for ex in (2, 4, 6):
        n = 400000; sc = lambda: 10.**-rng.uniform(0, ex, n)[:, None]; kind = rng.integers(4, size=n)[:, None]
        p1 = u(n); p2 = np.where(kind == 0, p1+u(n)*sc(), np.where(kind == 1, u(n)*sc(), np.where(kind == 2, u(n)*sc(), p1+u(n)*sc()))); p3 = np.where(kind == 0, p1+u(n)*sc(), np.where(kind == 1, p1+u(n)*sc(), np.where(kind == 2, p2+nm(p2)[:, None]*u(n)*sc(), u(n)*sc())))
        P = np.stack([p1, p2, p3], 1); o = np.argsort(rng.random((n, 3)), 1); P = np.take_along_axis(P, o[:, :, None], 1); g = G(s, P[:, 0], P[:, 1], P[:, 2]); m, c = maj(s, P[:, 0], P[:, 1], P[:, 2]); t = g/m
        print('s=%.3f scales down to 1e-%d: sup of the quotient in the cases (I), (II), (III):' % (s, ex), [round(float(np.nanmax(t[c == i])), 2) for i in (1, 2, 3)], 'triples', [int((c == i).sum()) for i in (1, 2, 3)], flush=True)
