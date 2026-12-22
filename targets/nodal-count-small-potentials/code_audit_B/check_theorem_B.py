# Curated by Paata Ivanisvili
"""Independent checks for the audit of Theorem B (no code shared with code_audit_A).
(1) exact rational arithmetic: the mean of (x1^2-x3^2) x2^(2k) over a great circle, and V_p -> b_p;
(2) the four crossings of a great circle with {b_p = mu}, parametrised by the longitude phi, on the boundary of K_r (the worst points),
    with the derivative along the circle and the difference of the two derivatives against 4(1-mu^2) x1 x3/|x2|;
(3) what happens when p is too small (the checker must then report violations);
(4) the proportion of the sphere with 2 eta <= |b_p| <= 1-2 eta, and the area outside K_r."""
import random
from fractions import Fraction as F
from math import comb
import numpy as np


# ---------- (1) exact ----------
def rational_frame(rnd):
    a, b, c, d = [F(rnd.randint(-9, 9)) for _ in range(4)]
    n = a * a + b * b + c * c + d * d
    if n == 0:
        return rational_frame(rnd)
    return [[(a*a+b*b-c*c-d*d)/n, 2*(b*c-a*d)/n, 2*(b*d+a*c)/n],
            [2*(b*c+a*d)/n, (a*a-b*b+c*c-d*d)/n, 2*(c*d-a*b)/n],
            [2*(b*d-a*c)/n, 2*(c*d+a*b)/n, (a*a-b*b-c*c+d*d)/n]]


def pmul(p, q):
    r = {}
    for (i, j), x in p.items():
        for (k, l), y in q.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + x*y
    return r


def ppow(p, m):
    r = {(0, 0): F(1)}
    for _ in range(m):
        r = pmul(r, p)
    return r


def moment(i, j):  # mean of cos^i sin^j over the circle
    if i % 2 or j % 2:
        return F(0)
    a, b = i//2, j//2
    return F(comb(2*a, a)*comb(2*b, b), 4**(a+b)*comb(a+b, a))


def mean(p):
    return sum(x*moment(i, j) for (i, j), x in p.items())


def coefficients(p):
    """solve sum_k c_k g_k(c) = 1+c+...+c^(p-1), g_k from the formula in the audit"""
    g = []
    for k in range(p):
        if k == 0:
            g.append([F(-1, 2)])
            continue
        I = F(comb(2*k, k), 4**k)/(2*k+2)
        q = [F(0)]*(k+1)
        for m in range(k):
            t = F((-1)**m*comb(k-1, m))
            q[m] += -t*I
            q[m+1] += (2*k+1)*t*I
        g.append(q)
    rest = [F(1)]*p
    out = [F(0)]*p
    for k in range(p-1, -1, -1):
        out[k] = rest[k]/g[k][k]
        for m in range(k+1):
            rest[m] -= out[k]*g[k][m]
    assert all(v == 0 for v in rest)
    return out


rnd = random.Random(5)
for p in (1, 2, 3, 4, 7, 10):
    co = coefficients(p)
    for _ in range(4):
        R = rational_frame(rnd)
        u, v, w = [[R[i][j] for i in range(3)] for j in range(3)]
        X = [{(1, 0): u[i], (0, 1): v[i]} for i in range(3)]
        d = ppow(X[0], 2)
        for key, val in ppow(X[2], 2).items():
            d[key] = d.get(key, 0) - val
        tot = sum(co[k]*mean(pmul(d, ppow(X[1], 2*k))) for k in range(p))
        assert tot == (w[0]**2-w[2]**2)*sum(w[1]**(2*k) for k in range(p))
print("(1) exact: mean of V_p over great circles = b_p for p = 1,2,3,4,7,10; coefficients p=2:", [str(c) for c in coefficients(2)],
      " p=3:", [str(c) for c in coefficients(3)])


# ---------- (2),(3) ----------
def crossings(x, mu, p, N=4001):
    """zeros of b_p - mu on C_x (x2 != 0), circle parametrised by the longitude"""
    al, be = -x[0]/x[1], -x[2]/x[1]

    def h(ph):
        cot = al*np.cos(ph)+be*np.sin(ph)
        c2 = cot**2/(1+cot**2)
        return (1-c2**p)*np.cos(2*ph)-mu
    ph = np.linspace(0, 2*np.pi, N)+1e-4
    y = h(ph)
    out = []
    for i in np.nonzero(y[:-1]*y[1:] < 0)[0]:
        a, b, s = ph[i], ph[i+1], y[i]
        for _ in range(45):
            m = .5*(a+b)
            if h(m)*s > 0:
                a = m
            else:
                b = m
        m = .5*(a+b)
        cot = al*np.cos(m)+be*np.sin(m)
        dphids = abs(x[1])*(1+cot**2)
        out.append((m % (2*np.pi), abs(h(m+1e-6)-h(m-1e-6))/2e-6*dphids))
    return sorted(out)


def boundary_points(r, m, rng):
    pts = []
    while len(pts) < m:
        # |x2| = r
        a = rng.uniform(0, 2*np.pi)
        s = np.sqrt(1-r*r)
        x = np.array([s*np.cos(a), r, s*np.sin(a)])
        if abs(x[0]*x[2]) >= r:
            pts.append(x)
        # |x1 x3| = r, |x2| >= r
        x2 = rng.uniform(r, np.sqrt(max(1-2*r, 0)))
        q = 1-x2**2
        if q*q >= 4*r*r:
            A = .5*(q+np.sqrt(q*q-4*r*r))
            pts.append(np.array([np.sqrt(A), x2, r/np.sqrt(A)]))
    return pts[:m]


rng = np.random.default_rng(11)
for r, eta, p in ((.2, .1, 200), (.1, .05, 800), (.05, .03, 3500), (.2, .1, 4), (.1, .05, 20)):
    bad = tot = 0
    gap = dmin = np.inf
    dev = 0
    for x in boundary_points(r, 120, rng):
        for mu in (eta, 1-eta, -eta, eta-1, .5, -.3):
            z = crossings(x, mu, p)
            tot += 1
            if len(z) != 4:
                bad += 1
                continue
            d = [t[1] for t in z]
            # antipodal pairs: longitudes differ by pi
            assert abs((z[2][0]-z[0][0])-np.pi) < 1e-5 and abs((z[3][0]-z[1][0])-np.pi) < 1e-5
            assert abs(d[0]-d[2]) < 1e-3*(1+d[0]) and abs(d[1]-d[3]) < 1e-3*(1+d[1])
            g = abs(d[0]-d[1])
            gap = min(gap, g)
            dmin = min(dmin, min(d))
            f = 4*(1-mu*mu)*abs(x[0]*x[2]/x[1])
            dev = max(dev, abs(g-f)/f)
    print(f"(2) r={r} eta={eta} p={p}: not four crossings {bad}/{tot}; min |derivative| {dmin:.3f} (limit bound {2*r*np.sqrt(1-(1-eta)**2):.3f});"
          f" min gap {gap:.4f} (limit bound {4*r*(1-(1-eta)**2):.4f}); max rel. deviation from 4(1-mu^2)x1x3/|x2| {dev:.1e}", flush=True)

# ---------- (4) ----------
Y = rng.normal(size=(1000000, 3))
Y /= np.linalg.norm(Y, axis=1)[:, None]
c2, cos2 = Y[:, 1]**2, (Y[:, 0]**2-Y[:, 2]**2)/(Y[:, 0]**2+Y[:, 2]**2)
for r, eta, p in ((.2, .1, 200), (.1, .05, 800), (.05, .03, 3500), (.01, .005, 100000), (.001, .001, 10**7)):
    B = np.abs((1-c2**p)*cos2)
    print(f"(4) r={r} eta={eta} p={p}: area outside K_r / 4pi = {1-np.mean((np.abs(Y[:,1])>=r)&(np.abs(Y[:,0]*Y[:,2])>=r)):.3f},"
          f" shifts outside 2eta<=|b|<=1-2eta: {1-np.mean((B>=2*eta)&(B<=1-2*eta)):.3f}"
          f" (limit {1-2/np.pi*(np.arcsin(1-2*eta)-np.arcsin(2*eta)):.3f})")
