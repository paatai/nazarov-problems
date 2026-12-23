# Curated by Paata Ivanisvili
# Bodies of revolution from the printed formulas of main.tex (Sections 2-4), and a
# geometric computation that does not use them.
import numpy as np
from scipy.special import roots_jacobi, gamma, beta as Beta
from scipy.optimize import brentq
from numpy.polynomial import polynomial as P

class Profile:
    """H given by a polynomial (coefficients c), plus r*G with G a callable triple (G,G',G'')."""
    def __init__(s, c, extra=None):
        s.c = np.array(c, float); s.c1 = P.polyder(s.c); s.c2 = P.polyder(s.c1); s.extra = extra
    def jets(s, y):
        y = np.asarray(y, float)
        h, h1, h2 = P.polyval(y, s.c), P.polyval(y, s.c1), P.polyval(y, s.c2)
        if s.extra is not None:
            r, f = s.extra; g, g1, g2 = (np.reshape(o, y.shape) for o in f(y)); h = h+r*g; h1 = h1+r*g1; h2 = h2+r*g2
        return h, h1, h2
    def pqX(s, y):
        h, h1, h2 = s.jets(y); y = np.asarray(y, float)
        p = h-y*h1
        return p, p+(1-y*y)*h2, y*h+(1-y*y)*h1

def N(H, x, t, y):
    p, q, X = H.pqX(y)
    return x*(1-y*y)*p*p-(1-x)*(t-X)**2

def ends(H, x, t):
    f = lambda y: N(H, x, t, y)
    if x == 1.0: return 1.0, 1.0
    return -brentq(f, -1, -0.2, xtol=1e-15, rtol=1e-15), brentq(f, 0.2, 1, xtol=1e-15, rtol=1e-15)

_gj = {}
def gj(n, a):
    if (n, a) not in _gj:
        xx, ww = roots_jacobi(n, a, 0.0)      # weight (1-s)^a on [-1,1]
        _gj[(n, a)] = ((xx+1)/2, ww/2**(a+1)) # weight (1-th)^a on [0,1]
    return _gj[(n, a)]

def integ(H, x, t, power, F, n=80, breaks=()):
    """int_{-y_-}^{y_+} N^power F(y) dy, with the end singularities treated exactly."""
    ym, yp = ends(H, x, t)
    tot = 0.0
    for sg, ye in ((1, yp), (-1, ym)):
        bs = [0.0]+sorted(b for b in breaks if 0 < b < ye-1e-9)+[ye]
        for lo, hi in zip(bs[:-1], bs[1:]):
            if hi == ye:
                th, w = gj(n, power)
                y = lo+(hi-lo)*th
                Nv = np.maximum(N(H, x, t, sg*y), 0.0)
                Q = Nv/((hi-lo)*(1-th))
                tot += np.sum(w*((hi-lo)*np.ones_like(th))**power*Q**power*F(sg*y))*(hi-lo)
            else:
                th, w = np.polynomial.legendre.leggauss(n); th = (th+1)/2; w = w/2
                y = lo+(hi-lo)*th
                tot += np.sum(w*np.maximum(N(H, x, t, sg*y), 0.0)**power*F(sg*y))*(hi-lo)
    return tot

def kap(d):  # volume of the unit ball of R^{d-2}
    k = d-2
    return np.pi**(k/2)/gamma(k/2+1)

def S(H, d, x, t, **kw):
    m = (d-2)/2
    return kap(d)*x**((1-d)/2)*integ(H, x, t, m, lambda y: H.pqX(y)[1], **kw)

def D(H, d, x, t, **kw):
    m = (d-2)/2
    return integ(H, x, t, m-1, lambda y: (t-H.pqX(y)[2])*H.pqX(y)[1], **kw)

def tauH(H, d, x, **kw):
    return brentq(lambda t: D(H, d, x, t, **kw), -0.12, 0.12, xtol=1e-15, rtol=1e-15)

# ---- geometry without the formulas: gauge of K from the support function
def in_gauge(H, X, R, ys):
    """max over normals of <xi,v>-h(v) for xi with axial coordinate X and radial coordinate R (grid + Newton)."""
    f = ys*X+np.sqrt(np.maximum(1-ys*ys, 0))*R-H.jets(ys)[0]
    i = int(np.argmax(f)); i = min(max(i, 1), len(ys)-2)
    # maximize in the angle variable y=cos(phi)
    ph = np.arccos(ys[i])
    for _ in range(30):
        y = np.cos(ph); s = np.sin(ph); h, h1, h2 = H.jets(y)
        g = -s*X+np.cos(ph)*R+s*h1
        gg = -y*X-s*R+y*h1-s*s*h2
        st = g/gg; ph -= st
        if abs(st) < 1e-15: break
    y = np.cos(ph)
    return y*X+np.sin(ph)*R-H.jets(y)[0]

def section_geom(H, d, x, t, n=60):
    """vol_{d-1} of K cap (u^perp + s t u), s=sqrt(1-x), by radial integration in the hyperplane."""
    s = np.sqrt(1-x); ys = np.cos(np.linspace(0, np.pi, 400))
    # centre s t u ; u = s e + sqrt(x) om ; w = sqrt(x) e - s om ; third direction orthogonal to both
    Xc, Oc = s*t*s, s*t*np.sqrt(x)
    th, wt = np.polynomial.legendre.leggauss(n); ph = (th+1)/2*np.pi; wt = wt*np.pi/2
    tot = 0
    for f, w in zip(ph, wt):
        c, sn = np.cos(f), np.sin(f)
        g = lambda rr: in_gauge(H, Xc+rr*c*np.sqrt(x), np.hypot(Oc-rr*c*s, rr*sn), ys)
        rr = brentq(g, 0.3, 1.9, xtol=1e-14, rtol=1e-14)
        tot += w*rr**(d-1)/(d-1)*sn**(d-3)
    k = d-2
    sph = 2*np.pi**(k/2)/gamma(k/2)          # measure of the unit sphere of R^{d-2}
    return sph*tot

def proj_geom3(H, x, n=400):
    """area of the projection of K (d=3) to u^perp from the restriction of the support function to the circle."""
    # on C_u: <v,e> = sqrt(x) cos(f)
    f = np.arange(n)*2*np.pi/n
    y = np.sqrt(x)*np.cos(f); h, h1, h2 = H.jets(y)
    dh = h1*(-np.sqrt(x)*np.sin(f))
    return 0.5*np.mean(h*h-dh*dh)*2*np.pi
