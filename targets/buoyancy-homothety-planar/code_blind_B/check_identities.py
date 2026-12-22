# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the identities of L1.

For EVERY convex body K (no homothety needed) with the centroid g(phi) of the cap of area delta,
  2 delta Q(g, e')        = int_A w dQ,
  2 delta (Q(g, e'))'     = int_A v dQ,
and, if the centroid of K is 0,  int_{dK} L dQ = 0 for affine L.
If g = lambda X these are the identities of L1.
Test body: support function h = 1 + sum of random harmonics (not symmetric), centroid moved to 0.
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(1)

def body(seed, N=40001):
    rng = np.random.default_rng(seed)
    ks = np.arange(2, 7)
    a = rng.normal(size=ks.size) / ks**3 * 0.8
    b = rng.normal(size=ks.size) / ks**3 * 0.8
    def h(p):   return 1 + sum(a[i]*np.cos(k*p)+b[i]*np.sin(k*p) for i, k in enumerate(ks))
    def h1(p):  return sum(-k*a[i]*np.sin(k*p)+k*b[i]*np.cos(k*p) for i, k in enumerate(ks))
    def h2(p):  return sum(-k*k*(a[i]*np.cos(k*p)+b[i]*np.sin(k*p)) for i, k in enumerate(ks))
    p = np.linspace(0, 2*np.pi, N)
    R = h(p)+h2(p)
    if R.min() <= 0.02:
        return None
    def X(q):
        return np.array([h(q)*np.cos(q)-h1(q)*np.sin(q), h(q)*np.sin(q)+h1(q)*np.cos(q)])
    P = X(p)
    dA = 0.5*(P[0][:-1]*P[1][1:]-P[0][1:]*P[1][:-1])
    A = dA.sum()
    c = np.array([((P[i][:-1]+P[i][1:])/3*dA).sum()/A for i in (0, 1)])
    return (lambda q: X(q)-c.reshape((2,)+(1,)*np.ndim(q))), A

def cap(X, phi, t, n=4001):
    e = np.array([np.cos(phi), np.sin(phi)]); 
    f = lambda q: e@X(q)-t
    qm = brentq(f, phi-np.pi, phi); qp = brentq(f, phi, phi+np.pi)
    q = np.linspace(qm, qp, n)
    P = X(q)
    # area and first moment of the cap by the shoelace formula with the chord closing the polygon
    Pc = np.concatenate([P, P[:, :1]], axis=1)
    d = 0.5*(Pc[0][:-1]*Pc[1][1:]-Pc[0][1:]*Pc[1][:-1])
    A = d.sum()
    m = np.array([((Pc[i][:-1]+Pc[i][1:])/3*d).sum() for i in (0, 1)])
    return A, m, P

def solve_t(X, phi, delta):
    e = np.array([np.cos(phi), np.sin(phi)])
    hi = (e@X(np.array(phi)))-1e-9; lo = (e@X(np.array(phi+np.pi)))+1e-9
    return brentq(lambda t: cap(X, phi, t)[0]-delta, lo, hi, xtol=1e-13)

def bil(q, x, y):  # q=(a,b,c): a x1y1 + b(x1y2+x2y1) + c x2y2
    return q[0]*x[0]*y[0]+q[1]*(x[0]*y[1]+x[1]*y[0])+q[2]*x[1]*y[1]

worst = np.zeros(3); cnt = 0
for seed in range(40):
    r = body(seed)
    if r is None: continue
    X, area = r; cnt += 1
    for _ in range(3):
        phi = rng.uniform(0, 2*np.pi); delta = area*rng.uniform(0.03, 0.97); q = rng.normal(size=3)
        def lhs(ph):
            t = solve_t(X, ph, delta); A, m, P = cap(X, ph, t)
            ep = np.array([-np.sin(ph), np.cos(ph)])
            return 2*bil(q, m, ep), t, P
        L, t, P = lhs(phi)
        e = np.array([np.cos(phi), np.sin(phi)]); ep = np.array([-np.sin(phi), np.cos(phi)])
        w = e@P-t; s = ep@P; v = s-(s[0]+s[-1])/2
        QP = bil(q, P, P); dQ = np.diff(QP)
        I1 = ((w[1:]+w[:-1])/2*dQ).sum(); I2 = ((v[1:]+v[:-1])/2*dQ).sum()
        hh = 1e-4
        D = (lhs(phi+hh)[0]-lhs(phi-hh)[0])/(2*hh)
        pp = np.linspace(0, 2*np.pi, 20001); PP = X(pp); al = rng.normal(size=3)
        LL = al[0]+al[1]*PP[0]+al[2]*PP[1]; qq = bil(q, PP, PP)
        I3 = ((LL[1:]+LL[:-1])/2*np.diff(qq)).sum()
        worst = np.maximum(worst, [abs(L-I1), abs(D-I2), abs(I3)])
print("bodies tested:", cnt, " max errors (first identity, second identity, closed identity):", worst)
