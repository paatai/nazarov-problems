# Curated by Paata Ivanisvili
# Section 8 of main_v2.tex (evidence only).
# (a) formula (8.6) for functions f that are only Lipschitz (Lemma 8.5 is stated for these);
# (b) Proposition 8.13: the H^{1/2} norm of the difference of the perimeters is O(h^2), the L^2 distance is >= c h.
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre
rng = np.random.default_rng(5)
unit = lambda v: v/np.linalg.norm(v)
def frame(u):
    a = np.eye(3)[np.argmin(np.abs(u))]; e1 = unit(np.cross(u, a)); return e1, np.cross(u, e1)
# f = max_i |<x,a_i>|, a Lipschitz function with ridges; grad f = sgn * (a_i - <a_i,x>x) for the active index
A = np.array([unit(rng.normal(size=3))*c for c in (1., .9, 1.1, .8, .95)])
def fval(X):
    S = X@A.T; i = np.abs(S).argmax(1); s = np.sign(S[np.arange(len(X)), i]); f = np.abs(S).max(1)
    return f, s[:, None]*A[i]-f[:, None]*X
def RH(u, m=6000):
    # exact between the kinks: on an arc where a_i is active f = |a|cos(t-t0)-type, (d_t f)^2 is smooth; use a fine midpoint rule
    e1, e2 = frame(u); t = 2*np.pi*(np.arange(m)+.5)/m; c, s = np.cos(t), np.sin(t)
    P, Q = A@e1, A@e2; S = np.outer(P, c)+np.outer(Q, s); D = -np.outer(P, s)+np.outer(Q, c)
    i = np.abs(S).argmax(0); return .5*np.sum(D[i, np.arange(m)]**2)*2*np.pi/m
def left_sides(NT, es):
    T, W = leggauss(NT); nph = 2*NT; ph = 2*np.pi*(np.arange(nph)+.5)/nph
    U = np.array([[np.sqrt(1-t*t)*np.cos(p), np.sqrt(1-t*t)*np.sin(p), t] for t in T for p in ph]); wu = np.repeat(W, nph)*2*np.pi/nph
    half = U[:, 2] > 0; R = np.empty(len(U)); R[half] = [RH(u) for u in U[half]]
    # RH is even: copy to the antipodes
    idx = {tuple(np.round(u, 9)): k for k, u in enumerate(U)}
    for k in np.where(~half)[0]:
        j = idx.get(tuple(np.round(-U[k], 9))); R[k] = R[j] if j is not None else RH(U[k])
    return [(2-l*(l+1))/(2*np.pi*Legendre.basis(l)(0.))*np.sum(wu*R*Legendre.basis(l)(U@e)) for l, e in es]
es = [(l, unit(rng.normal(size=3))) for l in (2, 4, 6)]
lefts = {NT: left_sides(NT, es) for NT in (30, 60, 120)}
# right side: midpoint rule with 4e6 nodes (the integrand has jumps along the ridges)
nt, np_ = 1500, 3000; t = -1+2*(np.arange(nt)+.5)/nt; p = 2*np.pi*(np.arange(np_)+.5)/np_
for q, (l, e) in enumerate(es):
    P = Legendre.basis(l)
    right = 0.
    for tt in t:
        r = np.sqrt(1-tt*tt); X = np.stack([r*np.cos(p), r*np.sin(p), np.full(np_, tt)], 1); f, g = fval(X); s = X@e
        n2 = (g*g).sum(1); ge = g@e; phi = P(s)
        right += np.sum(.5*(n2*(-l*(l+1)*phi+phi)-(P.deriv(2)(s)*ge**2-P.deriv(1)(s)*s*n2)))
    right *= (2/nt)*(2*np.pi/np_)
    print('(8.6), Lipschitz f, degree %d: left %.5f, %.5f, %.5f (30, 60, 120 latitudes), right %.5f' % (l, lefts[30][q], lefts[60][q], lefts[120][q], right))
# (b)  K_1 = B cut at |x_3| <= 1-eps, K_2^h = K_1 with flat cones of height h. Section by u^perp: the plane has slope s = s(u);
# coordinates (a, b) in the plane, a horizontal, x_3 = s b.
def E(s, eps, h):
    d = 1-eps; rad = np.sqrt(1-d*d)            # radius of the facet
    if s <= d: return 0.
    b0 = d/s; a0 = np.sqrt(1-b0*b0)           # chord of K_1 at height x_3 = d: length 2 a0
    # upper surface of K_2^h over the facet: x_3 = d + h(1 - |x'|/rad), |x'|^2 = a^2 + (1-s^2) b^2
    q = np.sqrt(max(0., 1-s*s)); m = 40001; a = a0*np.sin(np.linspace(-np.pi/2, np.pi/2, m))
    b = np.full(m, b0)
    for _ in range(60):                       # s b = d + h (1 - sqrt(a^2+q^2 b^2)/rad)
        b = (d+h*(1-np.sqrt(a*a+q*q*b*b)/rad))/s
    L = np.sum(np.hypot(np.diff(a), np.diff(b)))
    return 2*(L-2*a0)
for eps in (.3, .01):
    ts, ws = leggauss(400); d = 1-eps; umax = np.sqrt(1-d*d)      # E is supported in |u_3| < umax
    print('Prop 8.13, eps =', eps)
    for h in (.02, .01, .005, .0025) if eps == .3 else (.002, .001, .0005):
        x = ts*umax; e = np.array([E(np.sqrt(1-y*y), eps, h) for y in x])
        H = 0.
        for l in range(0, 401, 2):            # E as a function of u_3; norm (2.2) with the normalized measure
            cl = .5*np.sum(ws*umax*e*Legendre.basis(l)(x)); H += np.sqrt(1+l*(l+1))*(2*l+1)*cl**2
        # L2 distance of the radial functions, both zonal
        z, wz = leggauss(400); zz = d+(1-d)*(z+1)/2; r1 = d/zz
        # radial function of K_2^h in the direction with third coordinate zz: r zz = d + h(1 - r sqrt(1-zz^2)/rad)
        r2 = (d+h)/(zz+h*np.sqrt(1-zz*zz)/umax); L2 = np.sqrt(np.sum(wz*(1-d)/2*(r2-r1)**2))
        print('  h = %.4f: sup E/h^2 = %.4f, H^(1/2) norm/h^2 = %.4f, L^2 distance/h = %.5f' % (h, e.max()/h**2, np.sqrt(H)/h**2, L2/h))
