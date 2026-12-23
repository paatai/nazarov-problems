"""Independent numerical test (B) of Steps 1-4 of Theorem U (audit_hostile_A.md, Section 7) for the graph
"loop at v0 with a pendant edge v0-v1 inside the loop".

Geometry (rho = 0.3): v0 = 0, v1 = (-2.5,0).  Loop: straight from v0 in direction 120 deg up to distance 1.2, then the
arc of 300 deg of the circle with centre (-2.4,0) and radius 1.2 sin(120)/sin(30), then straight back to v0.
G as in Step 1 (radial near the vertices, -eps*phi_e(t) along the edges); kappa = 1 + Lap_h G / 2 (discrete Laplacian);
O_eta = discs D(v,rho) + strips |y| < eta;  Lap_h q = -2 kappa in O_eta, q = 0 outside;  W = G + q.
Then: critical points of W in O_eta, and the ascending separatrices of its saddles."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
from scipy.interpolate import RectBivariateSpline
from scipy.integrate import cumulative_trapezoid
import sys
rho, eps, eta, h = .3, .1, float(sys.argv[1]) if len(sys.argv) > 1 else .1, float(sys.argv[2]) if len(sys.argv) > 2 else .01
v = [0j, -2.5+0j]
Ra = 1.2*np.sin(np.pi*2/3)/.5; cc = -2.4
L = [2.4+Ra*np.pi*5/3, 2.5]                      # lengths of the loop and of the pendant edge
S = lambda s: np.clip(s, 0, 1)**2*(3-2*np.clip(s, 0, 1))
r = np.linspace(0, 6, 60001)
g = np.where(r <= rho, -r**2, np.where(r <= 2*rho, -rho**2+(rho**2-2*rho*eps)*S((r-rho)/rho), -eps*r))
gam = np.concatenate([[0], cumulative_trapezoid(np.where(r > 0, g/np.maximum(r, 1e-9), 0), r)])
gamma = lambda x: np.interp(x, r, gam)
def phi(e, t):
    s = np.linspace(2*rho, L[e]-2*rho, 40001)
    d = 1-2*S((s-3*rho)/(L[e]-6*rho))
    return np.interp(t, s, np.concatenate([[0], cumulative_trapezoid(d, s)]))
x = np.arange(-4.8, .6, h)+.0037; y = np.arange(-2.4, 2.4, h)+.0021
X, Y = np.meshgrid(x, y, indexing='ij'); Z = X+1j*Y
def coords(e):
    """(t, signed normal coordinate) of the points, nan if not near the edge"""
    if e == 1:
        return np.where((X > -2.5) & (X < 0), -X, np.nan), -Y
    T = np.full(X.shape, np.nan); N = T.copy()
    for sgn in (1, -1):
        u = Z*np.exp(-1j*sgn*np.pi*2/3); k = (u.real > 0) & (u.real < 1.2) & (abs(u.imag) < .3)
        T[k] = u.real[k] if sgn == 1 else L[0]-u.real[k]; N[k] = u.imag[k]
    w = Z-cc; a = np.mod(np.angle(w), 2*np.pi); k = (abs(abs(w)-Ra) < .3) & (a >= np.pi/6) & (a <= 11*np.pi/6)
    T[k] = 1.2+Ra*(a[k]-np.pi/6); N[k] = (Ra-abs(w))[k]
    return T, N
G = np.full(X.shape, np.nan); O = np.zeros(X.shape, bool); edge = -np.ones(X.shape, int); TT = np.full(X.shape, np.nan)
for e in (0, 1):
    T, N = coords(e); k = np.isfinite(T) & (abs(N) < eta+3*h) & (T > rho/2) & (T < L[e]-rho/2)
    t = T[k]; d0 = np.minimum(t, L[e]-t); rr = np.hypot(d0, N[k]); c = 1-S((d0-2.5*rho)/(.5*rho))
    near = gamma(rr); F = np.where(d0 >= 2*rho, c*(rr-2*rho)+(1-c)*(phi(e, t) if True else 0), 0)
    far = gamma(2*rho)-eps*np.where(d0 < 3*rho, c*(rr-2*rho)+(1-c)*(d0-2*rho), phi(e, t))
    G[k] = np.where(d0 < 2.5*rho, near, far); edge[k] = e; TT[k] = t
    O |= np.isfinite(T) & (abs(N) < eta) & (T > rho/2) & (T < L[e]-rho/2)
for p in v:
    k = abs(Z-p) < 2*rho; G[k] = gamma(abs(Z-p)[k]); O |= abs(Z-p) < rho
I, J = np.nonzero(O); n = len(I); idx = -np.ones(O.shape, int); idx[O] = np.arange(n)
lapG = (G[I+1, J]+G[I-1, J]+G[I, J+1]+G[I, J-1]-4*G[I, J])/h**2
assert np.isfinite(lapG).all()
kap = 1+lapG/2
print("eta = %g, h = %g: %d unknowns; kappa in O_eta: min %.3f max %.3f; min over the strips outside the discs %.3f" %
      (eta, h, n, kap.min(), kap.max(), kap[np.minimum(abs(Z[I, J]-v[0]), abs(Z[I, J]-v[1])) > rho+2*h].min()))
rows, cols, vals = [np.arange(n)], [np.arange(n)], [np.full(n, 4.)]
for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    m = idx[I+a, J+b]; k = m >= 0; rows.append(np.nonzero(k)[0]); cols.append(m[k]); vals.append(-np.ones(k.sum()))
A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
q = spla.spsolve(A, 2*kap*h**2); Q = np.zeros(O.shape); Q[O] = q
print("0 <= q <= %.4f = %.2f eta^2" % (q.max(), q.max()/eta**2), " min q = %.1e" % q.min())
W = np.where(np.isfinite(G), G+Q, np.nan)
# piecewise linear index of interior points of O_eta
ring = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
ok = O.copy()
for a, b in ring: ok &= np.roll(np.roll(O, -a, 0), -b, 1)
II, JJ = np.nonzero(ok); s = np.stack([W[II+a, JJ+b] > W[II, JJ] for a, b in ring]); ch = (s != np.roll(s, 1, 0)).sum(0)
mx = [(i, j) for i, j in zip(II[ch == 0], JJ[ch == 0]) if s is not None and not any(W[i+a, j+b] > W[i, j] for a, b in ring)]
sd = [(i, j) for i, j in zip(II[ch >= 4], JJ[ch >= 4])]
print("maxima in O_eta:", [complex(round(X[p], 4), round(Y[p], 4)) for p in mx]); print("saddles in O_eta:", [complex(round(X[p], 4), round(Y[p], 4)) for p in sd])
print("(edge midpoints:", complex(round(cc-Ra, 4)), "and", -1.25, ")")
Wf = np.where(np.isfinite(W), W, np.nanmin(W)-1)
def grad(p):
    i = int((p.real-x[0])/h); j = int((p.imag-y[0])/h); a = (p.real-x[i])/h; b = (p.imag-y[j])/h
    gx = lambda i, j: (Wf[i+1, j]-Wf[i-1, j])/(2*h); gy = lambda i, j: (Wf[i, j+1]-Wf[i, j-1])/(2*h)
    f = lambda g: (1-a)*(1-b)*g(i, j)+a*(1-b)*g(i+1, j)+(1-a)*b*g(i, j+1)+a*b*g(i+1, j+1)
    return complex(f(gx), f(gy))
for p in sd:
    s0 = Z[p]; e = edge[p]
    tan = 1j if e == 0 else 1.                   # the loop is vertical at its midpoint, the pendant edge horizontal
    for sg in (1, -1):
        z = s0+sg*2.5*h*tan; far = 0
        for it in range(200000):
            gr = grad(z); z += .2*h*gr/max(abs(gr), 1e-12)
            dist = abs(z.imag) if e == 1 else (abs(abs(z-cc)-Ra) if z.real < -.6 else min(abs((z*np.exp(-2j*np.pi/3)).imag), abs((z*np.exp(2j*np.pi/3)).imag)))
            if min(abs(z-v[0]), abs(z-v[1])) > rho: far = max(far, dist)
            hit = [k for k, m in enumerate(mx) if abs(z-Z[m]) < 1.5*h]
            if hit: break
        print("  ascending branch from the saddle on the %s: ends at maximum %s, largest distance to the edge %.4f (eta = %g)" % ("loop" if e == 0 else "pendant edge", complex(np.round(Z[mx[hit[0]]], 3)) if hit else None, far, eta))
