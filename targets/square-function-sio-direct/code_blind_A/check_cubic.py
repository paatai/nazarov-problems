# Curated by Paata Ivanisvili
# Blind reconstruction A.  Checks for the case s = 1 (Section 5 of the report).
# V(x,y,z;t) = t^(-d-2) int G_t(w-z) G_(t/A)(w-x) G_(t/A)(w-y) dw,  G_t(X) = exp(-2|X|^2/t^2).
# (1) flat identity:  -t dV/dt = T1 + T2 + T3 for x, y, z on a line parallel to e;
# (2) for a general triple and a general unit vector e the difference is <= C(A) t^-2 (sin^2 + sin^2) (second order, no first order term);
# (3) the same for the difference of T1 at two directions; (4) the bound |S_E| <= C m^2 kappa^2 of the reduction to radial factors.
# usage: python3 check_cubic.py
import numpy as np
from numpy.polynomial import legendre as Leg
rng = np.random.default_rng(1)

def I(x, y, z, lz, lx, ly, d):                           # int exp(-lz|w-z|^2 - lx|w-x|^2 - ly|w-y|^2) dw
    S = lz+lx+ly; n = lambda a: np.sum(a*a, axis=-1)
    return (np.pi/S)**(d/2)*np.exp(-(lx*ly*n(x-y)+lx*lz*n(x-z)+ly*lz*n(y-z))/S)

def dd(p, q, e, x, y, z, l, d):
    """second derivative of I along e in the variables p, q in {'x','y','z'} (exact formula for a Gaussian)"""
    lz, lx, ly = l; S = lz+lx+ly; w = {'x': lx, 'y': ly, 'z': lz}; P = {'x': x, 'y': y, 'z': z}
    c = lambda u: np.asarray(u)[:, None]; m = (c(lx)*x+c(ly)*y+c(lz)*z)/c(S)                               # gradient of log I in the variable p: -2 l_p (p - m)
    g = lambda p: -2*w[p]*np.sum((P[p]-m)*e, axis=-1)
    return I(x, y, z, lz, lx, ly, d)*(g(p)*g(q)+2*w[p]*w[q]/S)       # p != q

def parts(x, y, z, e, t, A, d):
    lam = lambda t: (2/t**2, 2*A**2/t**2, 2*A**2/t**2)
    V = lambda t: t**(-d-2)*I(x, y, z, *lam(t), d); h = 1e-4
    D = -(V(t*np.exp(h))-V(t*np.exp(-h)))/(2*h)
    T1 = .5*A**-2*t**-d*dd('x', 'y', e, x, y, z, lam(t), d)
    T2 = .25*(1+A**-2)*t**-d*dd('z', 'x', e, x, y, z, lam(t), d); T3 = .25*(1+A**-2)*t**-d*dd('z', 'y', e, x, y, z, lam(t), d)
    return D, T1, T2, T3

unit = lambda v: v/np.linalg.norm(v, axis=-1, keepdims=True)
s2 = lambda a, e: 1-np.sum(unit(a)*e, axis=-1)**2
for d in (2, 3, 5):
    for A in (1.0, 2.0, 8.0):
        n = 200000; e = unit(rng.normal(size=(n, d))); t = np.exp(rng.normal(size=n))[:, None]
        a, b = rng.normal(size=(n, 1)), rng.normal(size=(n, 1)); z = rng.normal(size=(n, d)); tt = t[:, 0]
        D, T1, T2, T3 = parts(z+a*t*e, z+b*t*e, z, e, tt, A, d)
        flat = np.max(np.abs(D-T1-T2-T3)*tt**2)
        eps = 10**rng.uniform(-3, 0, size=(n, 1)); x = z+t*(a*e+eps*rng.normal(size=(n, d))); y = z+t*(b*e+eps*rng.normal(size=(n, d)))
        D, T1, T2, T3 = parts(x, y, z, e, tt, A, d); q = s2(x-z, e)+s2(y-z, e); ok = q > 1e-9
        r = np.abs(D-T1-T2-T3)[ok]*tt[ok]**2/q[ok]*np.exp(.5*(np.sum((x-z)**2, -1)+np.sum((y-z)**2, -1))[ok]/tt[ok]**2)
        f = unit(e+eps*rng.normal(size=(n, d))); q2 = q+s2(x-z, f)+s2(y-z, f); ok2 = q2 > 1e-9
        r2 = np.abs(parts(x, y, z, f, tt, A, d)[1]-T1)[ok2]*tt[ok2]**2/q2[ok2]
        print("d=%d A=%.0f : flat error %.1e ; max |D-T1-T2-T3| t^2 e^{(..)/2t^2}/(sin^2+sin^2) = %8.3f ; max |T1(e)-T1(f)| t^2/(sin^2's) = %.3f" % (d, A, flat, r.max(), r2.max()))

print("reduction to radial factors: max |S_E|/(m^2 kappa^2) for c = 1, cos(xi log r), Legendre P_m (d = 3)")
def tri(n):
    x = np.zeros((n, 2)); a = np.stack([np.ones(n), np.zeros(n)], 1); h = 10**rng.uniform(-4, 1, n); ell = 10**rng.uniform(-4, .3, n)
    y = a*ell[:, None]; z = np.stack([rng.normal(size=n)*2, h*rng.choice([-1, 1], n)*rng.random(n)], 1); return x, y, z
for m in (3, 5, 9, 15):
    row = []
    for xi in (0, 1, 5):
        x, y, z = tri(400000); c = lambda r: np.cos(xi*np.log(r)); E = lambda u: Leg.legval(u, [0]*m+[1])-u
        S = 0; L = lambda p: np.linalg.norm(p, axis=1)
        for p, q, r in ((x, y, z), (y, z, x), (z, x, y)):
            u, v = p-q, p-r; S = S+c(L(u))*c(L(v))/(L(u)*L(v))*E(np.clip(np.sum(u*v, 1)/(L(u)*L(v)), -1, 1))
        area = .5*np.abs((y-x)[:, 0]*(z-x)[:, 1]-(y-x)[:, 1]*(z-x)[:, 0]); kap = 4*area/(L(x-y)*L(y-z)*L(x-z)); ok = kap*np.maximum(L(x-z), L(y-z)) > 1e-4
        row.append("xi=%d: %.3f" % (xi, np.max(np.abs(S[ok])/(m*m*kap[ok]**2)/(1+xi))))
    print("  m = %2d  " % m, "  ".join(row))
