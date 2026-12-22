"""Independent numerical checks for Section 6 (referee 1), for a non-symmetric body with centroid 0 that is not a solution.
1. Lemma 6.1, delta g' = (2/3) l^3 e', and both identities of Lemma 6.2, with g in place of lambda X.
2. The integral of L dQ over bd K is 0 for affine L if the centroid is 0, and not 0 after a shift.
"""
import numpy as np
rng = np.random.default_rng(1)

# --- body given by support function h(phi)=1+sum a_k cos k phi + b_k sin k phi, h+h''>0
N = 200000
ph = np.linspace(0, 2*np.pi, N, endpoint=False)
dph = ph[1]-ph[0]
a = {2: .06, 3: .03, 5: -.008}
b = {2: -.03, 3: .02, 4: .01}
def hfun(p, d=0):
    s = np.ones_like(p) if d == 0 else np.zeros_like(p)
    for k, c in a.items():
        s = s + c*k**d*np.cos(k*p + d*np.pi/2)
    for k, c in b.items():
        s = s + c*k**d*np.sin(k*p + d*np.pi/2)
    return s
h, h1, h2 = hfun(ph), hfun(ph, 1), hfun(ph, 2)
assert (h+h2).min() > 0
e = np.stack([np.cos(ph), np.sin(ph)], 1)
ep = np.stack([-np.sin(ph), np.cos(ph)], 1)
X = h[:, None]*e + h1[:, None]*ep
def area_centroid(P):
    x, y = P[:, 0], P[:, 1]
    x2, y2 = np.roll(x, -1), np.roll(y, -1)
    cr = x*y2-x2*y
    A = cr.sum()/2
    return A, np.array([((x+x2)*cr).sum(), ((y+y2)*cr).sum()])/(6*A)
A0, c0 = area_centroid(X)
X = X - c0
A0, c0 = area_centroid(X)
print('area', A0, 'centroid', c0)

def cap(phi, t):
    """polygon of the cap {<y,e(phi)> >= t}; returns area, centroid, end points"""
    ee = np.array([np.cos(phi), np.sin(phi)])
    s = X@ee - t
    pos = s >= 0
    # cyclic start
    i0 = np.where(pos & ~np.roll(pos, 1))[0][0]
    n = pos.sum()
    idx = (i0+np.arange(n)) % N
    P = X[idx]
    im = (i0-1) % N
    pm = X[im] + (X[i0]-X[im])*(-s[im])/(s[i0]-s[im])
    j = idx[-1]; jn = (j+1) % N
    pp = X[j] + (X[jn]-X[j])*(s[j])/(s[j]-s[jn])
    P = np.vstack([pm, P, pp])
    ar, ce = area_centroid(P)
    return ar, ce, pm, pp, P
def level(phi, delta):
    lo, hi = -2., 2.
    ee = np.array([np.cos(phi), np.sin(phi)])
    lo, hi = -(X@(-ee)).max()+1e-9, (X@ee).max()-1e-9
    for _ in range(60):
        m = (lo+hi)/2
        if cap(phi, m)[0] > delta: lo = m
        else: hi = m
    return (lo+hi)/2
def Q_of(q, x, y):
    return q[0]*x[..., 0]*y[..., 0] + q[1]*(x[..., 0]*y[..., 1]+x[..., 1]*y[..., 0])/2 + q[2]*x[..., 1]*y[..., 1]
def intA(P, L, q):
    f = Q_of(q, P, P)
    lv = L(P)
    return np.sum((lv[1:]+lv[:-1])/2*(f[1:]-f[:-1]))
for delta in (0.4*A0, 0.15*A0, 0.7*A0):
    for phi in (0.3, 1.9, 4.4):
        q = rng.normal(size=3)
        def data(phi):
            t = level(phi, delta)
            ar, g, pm, pp, P = cap(phi, t)
            return t, g, pm, pp, P
        t, g, pm, pp, P = data(phi)
        ee = np.array([np.cos(phi), np.sin(phi)]); e1 = np.array([-np.sin(phi), np.cos(phi)])
        c = (pm+pp)/2; l = np.linalg.norm(pp-pm)/2
        lhs1 = 2*delta*Q_of(q, g, e1)
        rhs1 = intA(P, lambda y: y@ee-t, q)
        d = 1e-3
        def G(p):
            _, gg, *_ = data(p)
            return Q_of(q, gg, np.array([-np.sin(p), np.cos(p)]))
        lhs2 = 2*delta*(G(phi+d)-G(phi-d))/(2*d)
        rhs2 = intA(P, lambda y: (y-c)@e1, q)
        tp = (level(phi+d, delta)-level(phi-d, delta))/(2*d)
        gp = (data(phi+d)[1]-data(phi-d)[1])/(2*d)
        print('delta/A=%.2f phi=%.1f | id1 %.2e | id2 %.2e | t\'-<c,e\'> %.1e | delta g\'-2/3 l^3 e\' %.1e'
              % (delta/A0, phi, lhs1-rhs1, lhs2-rhs2, tp-c@e1, np.abs(delta*gp-2/3*l**3*e1).max()))
P = np.vstack([X, X[:1]])
q = rng.normal(size=3)
print('closed curve: int x dQ, int y dQ =', intA(P, lambda y: y[:, 0], q), intA(P, lambda y: y[:, 1], q))
P2 = P + np.array([.1, 0.])
print('shifted     :', intA(P2, lambda y: y[:, 0], q), intA(P2, lambda y: y[:, 1], q), '(not 0 expected)')
