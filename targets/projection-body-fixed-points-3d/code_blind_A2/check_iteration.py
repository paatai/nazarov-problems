"""Theorem 7: iterates of Pi for polytopes near the ball.  Steps 0, 1, 2 are exact (polytope, zonotope, zonotope of a zonotope);
after that h is expanded in spherical harmonics of even degree <= L.  After every step the body is put in normal form
(mean of h = 1, no part of degree 2) by a linear map.  P(K) = |Pi K|/|K|^2 is printed relative to its value 3 pi^2/4 for ellipsoids.
Evidence only."""
import numpy as np
from itertools import combinations
from scipy.spatial import ConvexHull
from scipy.special import sph_harm_y, eval_legendre
rng = np.random.default_rng(3); L = 24; P0 = 3*np.pi**2/4

nt, nf = 48, 96
z, wz = np.polynomial.legendre.leggauss(nt); TH = np.repeat(np.arccos(z), nf); PH = np.tile(2*np.pi*np.arange(nf)/nf, nt); W = np.repeat(wz/2/nf, nf)
U = np.stack([np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)], 1)
lm = [(l, m) for l in range(0, L+1, 2) for m in range(0, l+1)]; idx = []
def basis(th, ph, d=0):
    out = [[], [], [], [], [], []]
    for l, m in lm:
        r = sph_harm_y(l, m, th, ph, diff_n=d); q = [r] if d == 0 else [r[0], r[1][..., 0], r[1][..., 1], r[2][..., 0, 0], r[2][..., 0, 1], r[2][..., 1, 1]]
        for k, y in enumerate(q):
            y = y*np.sqrt(4*np.pi)*(1 if m == 0 else np.sqrt(2)); out[k].append(y.real)
            if m: out[k].append(y.imag)
    return [np.array(o) for o in out if o]
deg = np.array([l for l, m in lm for _ in range(1 if m == 0 else 2)])
B, Bt, Bp, Btt, Btp, Bpp = basis(TH, PH, 2); st, ct = np.sin(TH), np.cos(TH)
assert np.allclose((B*W)@B.T, np.eye(len(B)), atol=1e-10)              # orthonormal for the probability measure
lam = np.array([np.pi if l == 0 else -2*np.pi*eval_legendre(l, 0)/((l-1)*(l+2)) for l in deg])     # (1/2) int |x.u| Y(u) dsigma(u) = lam Y(x)
co = lambda f: (B*W)@f
def dens(c):
    h = c@B; Hff = c@Bpp/st**2+ct/st*(c@Bt); return h, (c@Btt+h)*(Hff+h)-((c@Btp-ct/st*(c@Bp))/st)**2
def Pi(c): h, s = dens(c); return lam*co(s)
def vol(c): h, s = dens(c); return 4*np.pi*np.sum(W*h*s)/3
def grad(c): return np.sqrt(np.sum(deg*(deg+1)*c**2))
def normal(hfun):
    """hfun(x): support function on R^3 (1-homogeneous).  Returns the coefficients of the normal form."""
    A = np.eye(3); q = [np.outer(a, b)+np.outer(b, a) for a, b in combinations(np.eye(3), 2)]+[np.diag([1, -1, 0.]), np.diag([0, 1, -1.]), np.eye(3)]
    for _ in range(60):
        c = co(hfun(U@A)); c2 = c[deg == 2]@B[deg == 2]; m = c[0]
        # degree-2 part of h(Au) is c2(u) = <S u,u>, S traceless; <Mu,u> is the change of |(I+M)u|: use M = -S/m
        S = np.zeros((3, 3)); Q = np.array([np.sum((U@s)*U, 1) for s in q]); a = np.linalg.lstsq(Q.T, c2, rcond=None)[0]
        S = sum(x*s for x, s in zip(a, q)); A = A@(np.eye(3)-S/m)/m
        if np.max(np.abs(c2)) < 1e-13: break
    c = co(hfun(U@A)); return c/c[0], np.max(np.abs(c[deg == 2]))
def ev(c):
    def h(x):
        r = np.linalg.norm(x, axis=1); y = x/r[:, None]; return r*(c@basis(np.arccos(np.clip(y[:, 2], -1, 1)), np.arctan2(y[:, 1], y[:, 0]))[0])
    return h
def tri(g):                                                              # |sum [-g_i,g_i]| = 8 sum |det|
    s = 0.0; n = len(g)
    for i in range(n-2):
        cr = np.cross(g[i], g[i+1:]); s += np.sum(np.abs(np.triu(cr@g[i+1:].T, 1)))
    return 8*s
def start(P):
    P = np.concatenate([P, -P]); H = ConvexHull(P); T = P[H.simplices]; v = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0])/2
    v *= np.sign(np.sum(v*T[:, 0], 1))[:, None]; g = v[(v@np.array([.123, .456, .789])) > 0]; return P[H.vertices], H.volume, g

def run(name, P, steps=9):
    V, v0, g = start(P); v1 = tri(g); i, j = np.triu_indices(len(g), 1); G = 4*np.cross(g[i], g[j])      # Pi^2 N = sum of the segments [-G,G]
    h0 = lambda x: np.max(np.abs(x@V.T), 1); h1 = lambda x: np.sum(np.abs(x@g.T), 1)
    def h2(x): return np.concatenate([np.sum(np.abs(y@G.T), 1) for y in np.array_split(x, 40)])
    print(name, ' facets', 2*len(g)); out = []; ex = []
    for h in (h0, h1, h2): c, e = normal(h); out.append(c); ex.append(e)
    pr = [v1/v0**2, None]
    c2 = co(h2(U)); pr[1] = (tri(G) if len(G) <= 2000 else vol(c2))/v1**2; c = out[2]                 # exact for few generators
    if len(G) <= 2000: print('   volume of Pi^2 N: relative error of the expansion', vol(c2)/tri(G)-1)
    for k in range(steps):
        pr.append(vol(Pi(c))/vol(c)**2); c, e = normal(ev(Pi(c))); out.append(c); ex.append(e)
    d = [grad(c) for c in out]; mx = [np.max(np.abs(c@B-1)) for c in out]
    print('   m      |grad f_m|   factor      max|f_m|    P(Pi^m K)/(3pi^2/4)-1   largest coefficient of degree 2')
    for m in range(len(out)): print('  %2d   %12.4e   %6.4f   %10.3e   %s   %8.1e' % (m, d[m], d[m]/d[m-1] if m else np.nan, mx[m], '%18.6e' % (pr[m]/P0-1) if m < len(pr) else ' '*18, ex[m]))
    q = [x for x in pr]; print('   P non-increasing:', all(q[k+1] <= q[k]*(1+1e-12) for k in range(len(q)-1)), '  all >= 3pi^2/4:', min(q) >= P0*(1-1e-12))

X = lambda n: (lambda x: x/np.linalg.norm(x, axis=1)[:, None])(rng.normal(size=(n, 3)))
print('degree <= %d; the multipliers 2P_l(0) for l=2,4,6:' % L, [2*eval_legendre(l, 0) for l in (2, 4, 6)])
run('random polytope, 2*30 points', X(30))
run('random polytope, 2*60 points', X(60))
run('ellipsoidal position: random polytope, 2*60 points, image under diag(1.3,1,.8)', X(60)@np.diag([1.3, 1, .8]))
run('cube (a fixed point that is not an ellipsoid)', np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1.]]), 0)
ico = np.array([[0, 1, (1+5**.5)/2], [0, 1, -(1+5**.5)/2]]); ico = np.concatenate([np.roll(ico, k, 1) for k in range(3)]); run('icosahedron (no part of degree 4)', ico)

lo = []
for t in range(4000):
    k = rng.integers(3, 14); P = X(k)@np.diag(np.exp(rng.uniform(-1, 1, 3)))*np.exp(rng.uniform(-.6, .6, (k, 1))); V, v0, g = start(P); lo.append(tri(g)/v0**2)
print('4000 random symmetric polytopes: min of |Pi K|/|K|^2 relative to 3pi^2/4 = %.4f; max = %.4f' % (min(lo)/P0, max(lo)/P0))
