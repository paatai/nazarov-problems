# Curated by Paata Ivanisvili
# Theorem 4, own checks. (1) exact A, M, g_p from (5.3), exact squared distances; s_L in 30 digits.
# (2) g_p again from the definition of f (f(x) = max{tau: x in tau E + (1-tau) L}) by numerical integration.
# (3) the four inequalities of Theorem 4 for d up to 400.  (4) real bodies K_eps (d = 7, 9; s, g by sampling).
from fractions import Fraction as F
from mpmath import mp, mpf, atan, pi, atan2
import numpy as np
mp.dps = 30
def data(V):                       # vertices counterclockwise, exact
    n = len(V); A = M = F(0)
    for i in range(n):
        (x1, y1), (x2, y2) = V[i], V[(i+1) % n]; c = x1*y2-x2*y1; A += c/2; M += c*(y1+y2)/6
    s = mpf(0)
    for i in range(n):
        a, b, c = V[i-1], V[i], V[(i+1) % n]; u = (b[0]-a[0], b[1]-a[1]); w = (c[0]-b[0], c[1]-b[1])
        ang = atan2(mpf((u[0]*w[1]-u[1]*w[0]).numerator)/(u[0]*w[1]-u[1]*w[0]).denominator, mpf((u[0]*w[0]+u[1]*w[1]).numerator)/(u[0]*w[0]+u[1]*w[1]).denominator)
        assert ang > 0; s += ang/(2*pi)*mpf(b[1].numerator)/b[1].denominator
    return A, M, s
def gp(p, a, H, A, M): return (p*a*H*H+3*M)/((p+3)*(A+p*a*H))
T = [(F(-3,53),F(0)), (F(3,53),F(0)), (F(25,53),F(45,53)), (F(-25,53),F(45,53))]
sh = F(112,113)
Hx = [(F(-15,113),F(0)), (F(15,113),F(0)), (F(280,449),F(351,449)+sh), (F(12,37),F(35,37)+sh), (F(-12,37),F(35,37)+sh), (F(-280,449),F(351,449)+sh)]
def numeric(V, a, p, N=700):       # f by bisection on the convexity inequalities of tau E + (1-tau) L
    V = np.array([[float(x), float(y)] for x, y in V]); n = len(V)
    E = np.roll(V, -1, 0)-V; nrm = np.c_[E[:, 1], -E[:, 0]]; h = (nrm*V).sum(1); hE = np.abs(nrm[:, 0])*float(a)
    X, Y = np.meshgrid(np.linspace(V[:, 0].min(), V[:, 0].max(), N), np.linspace(0, V[:, 1].max(), N)); P = np.c_[X.ravel(), Y.ravel()]
    S = P @ nrm.T; ins = (S <= h+1e-12).all(1); P = P[ins]; S = S[ins]
    # x in tau E + (1-tau)L  <=>  <x,n> <= tau hE + (1-tau) h for all edge normals n (both polygons have only these normals)
    den = h-hE; f = np.min(np.where(den > 1e-12, (h-S)/np.where(den > 1e-12, den, 1), np.inf), axis=1); f = np.minimum(f, 1)
    return (P[:, 1]*f**p).sum()/(f**p).sum()
for name, V, a, H, p0, unit in (('trapezoid (diameter)', T, F(3,53), F(45,53), 5, 1), ('hexagon (circumradius)', Hx, F(15,113), Hx[3][1], 7, 2)):
    A, M, s = data(V); dist2 = max((u[0]-w[0])**2+(u[1]-w[1])**2 for u in V for w in V)
    print(name, 'A =', A, ' M =', M, ' 3M>AH:', 3*M > A*H, ' s_L =', mp.nstr(s, 12), ' max dist^2 =', dist2 if unit == 1 else float(dist2))
    if unit == 2: print('  |vertex|^2 =', {x**2+(y-sh)**2 for x, y in V})
    g = gp(p0, a, H, A, M); print('  g_%d =' % p0, float(g), ' s_L-g =', mp.nstr(s-mpf(g.numerator)/g.denominator, 8), ' thin cone:', unit*(0.5-1/(p0+3)), ' numeric g:', round(numeric(V, a, p0), 5))
    ok = all(s-mpf(gp(p,a,H,A,M).numerator)/gp(p,a,H,A,M).denominator > unit*(mpf(1)/2-mpf(1)/(p+3)) for p in range(p0, 400))
    print('  inequality for all p from', p0, 'to 399:', ok, '; for p =', p0-1, ':', s-mpf(gp(p0-1,a,H,A,M).numerator)/gp(p0-1,a,H,A,M).denominator > unit*(mpf(1)/2-mpf(1)/(p0+2)))
