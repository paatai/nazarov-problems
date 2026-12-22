# Curated by Paata Ivanisvili
# Audit of constructor_A.md: floating point tests on bodies (own code; tests, not proofs).
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
rng = np.random.default_rng(1)
gl, gw = np.polynomial.legendre.leggauss(48); ph = (np.arange(96) + .5)*2*np.pi/96
S = np.array([[np.sqrt(1 - z*z)*np.cos(p), np.sqrt(1 - z*z)*np.sin(p), z] for z in gl for p in ph]); SW = np.repeat(gw/2, 96)/96     # quadrature, total mass 1
def hull(V):
    H = ConvexHull(V); n, d = H.equations[:, :3], -H.equations[:, 3]; P = V[H.simplices]
    return n, d, .5*np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1), H.volume
def rpoly(m):
    V = rng.normal(size=(m, 3)); V /= np.linalg.norm(V, axis=1)[:, None]; V *= rng.uniform(.75, 1, (m, 1)); return np.r_[V, -V]
def area(rho, u, M=720):
    a = np.eye(3)[np.argmin(np.abs(u))]; e = np.cross(u, a); e /= np.linalg.norm(e); f = np.cross(u, e); t = (np.arange(M) + .5)*np.pi/M
    return np.pi*np.mean(rho(np.outer(np.cos(t), e) + np.outer(np.sin(t), f))**2)
# (1) Lemma 1, pointwise inequality <grad h, grad rho> >= rho(h-rho), polytopes and their polars
worst = 9
for m in (4, 6, 10, 25, 60):
    V = rpoly(m)@np.diag([1, rng.uniform(.4, 1), rng.uniform(.4, 1)]); n, d, a, v = hull(V)
    w = rng.normal(size=(4000, 3)); w /= np.linalg.norm(w, axis=1)[:, None]
    j = np.argmax(w@V.T, 1); h = (w*V[j]).sum(1); gh = V[j] - h[:, None]*w
    k = np.argmax(w@(n/d[:, None]).T, 1); xi = (n/d[:, None])[k]; rho = 1/(w*xi).sum(1); gr = -rho[:, None]**2*(xi - (w*xi).sum(1)[:, None]*w)
    worst = min(worst, ((gh*gr).sum(1) - rho*(h - rho)).min())
print('(1) min of <grad h,grad rho> - rho(h-rho) over 20000 points: %.2e' % worst)
# (2) p0: isotropic measures; equality for equiangular systems
def p0(n): return (2 + (n - 1)*np.sqrt(n + 2))/(n*(n + 1))
def Phi(X, c): c = c/c.sum(); return c@np.abs(X@X.T)@c
hexa = np.array([[np.cos(k*np.pi/3), np.sin(k*np.pi/3)] for k in range(3)]); f = (1 + 5**.5)/2; ico = np.array([[0, 1, f], [0, -1, f], [1, f, 0], [-1, f, 0], [f, 0, 1], [-f, 0, 1]])/np.sqrt(1 + f*f)
E = []
for i in range(8):
    for j in range(i): x = -np.ones(8); x[[i, j]] = 3; E.append(x/np.sqrt(24))
print('(2) sup over isotropic measures attained: n=2 %.1e, n=3 %.1e, n=7 %.1e' % (Phi(hexa, np.ones(3)) - p0(2), Phi(ico, np.ones(6)) - p0(3), Phi(np.array(E), np.ones(28)) - p0(7)))
mx = -9
for n in range(2, 9):
    for _ in range(300):
        X = rng.normal(size=(rng.integers(n, 5*n), n)); c = rng.uniform(.1, 1, len(X))
        for _ in range(60):                                   # make the measure |x|.. isotropic: x -> Q^(-1/2)x, weights from an L1-type measure
            U = X/np.linalg.norm(X, axis=1)[:, None]; m_ = c*np.linalg.norm(X, axis=1); Q = (U*m_[:, None]).T@U*n/m_.sum(); w_, R = np.linalg.eigh(Q); X = X@(R@np.diag(w_**-.5)@R.T)
        if abs(w_ - 1).max() < 1e-6: mx = max(mx, Phi(U, m_) - p0(n))
print('    random isotropic measures, n = 2..8: max of int int |<u,v>| - p0 = %.3f' % mx)
# (3) (B1) in R^2 and R^4 for random polytopes: min over facet normals of h A / |K|  against g_n
for n in (2, 4):
    g = n/2*p0(n); best = 0
    if n == 4: T = rng.normal(size=(4000, 3)); T /= np.linalg.norm(T, axis=1)[:, None]
    for _ in range(60 if n == 4 else 400):
        V = rng.normal(size=(rng.integers(n + 1, 12 + 20*(n == 4)), n)); V /= np.linalg.norm(V, axis=1)[:, None]; V = np.r_[V, -V]; H = ConvexHull(V); N, d = H.equations[:, :n], -H.equations[:, n]; q = []
        for u, du in list(zip(N, d))[:40]:
            B = np.linalg.svd(u[None])[2][1:]
            r = (2/np.max(np.abs(B@(N/d[:, None]).T), axis=1))[0] if n == 2 else 4*np.pi/3*np.mean(np.max(T@B@(N/d[:, None]).T, axis=1)**-3.)
            q.append(du*r/H.volume)
        best = max(best, min(q))
    print('(3) n=%d: largest min h A/|K| over facet normals %.4f, g_n = %.4f' % (n, best, g))
# (4) D1: IK in Pi K (radial functions), and the wrong equality condition of the report for ellipsoids
md = 9
for m in (4, 7, 12):
    V = rpoly(m); n, d, a, v = hull(V); rho = lambda w: 1/np.max(w@(n/d[:, None]).T, axis=1); br = .5*np.abs(S@n.T)@a
    for u in S[::97]: c = S@u; ok = c > .02; md = min(md, (br[ok]/c[ok]).min()/area(rho, u))
print('(4) min over u of rho_{Pi K}(u)/rho_{I K}(u) = %.4f (>= 1)' % md)
A = np.diag([1., 2., 3.]); u = np.ones(3)/3**.5; Ai = np.linalg.inv(A)      # ellipsoid A B
sec = np.pi*np.linalg.det(A)/np.linalg.norm(A@u); prj = np.pi*np.linalg.det(A)*np.linalg.norm(Ai@u)
print('    ellipsoid with half-axes 1,2,3, u=(1,1,1)/sqrt3: |K cap u^perp| = %.4f, |K|u^perp| = %.4f' % (sec, prj))
# (5) input: Fei's inequality |K|^2 |(IK)^o| <= 64/27
top = 0
for m in (3, 4, 5, 8, 14, 40):
    V = np.r_[np.eye(3), -np.eye(3)] if m == 3 else rpoly(m); n, d, a, v = hull(V); rho = lambda w: 1/np.max(w@(n/d[:, None]).T, axis=1)
    I = np.array([area(rho, u, 360) for u in S]); hI = np.array([np.max(I*(S@z)) for z in S]); top = max(top, v*v*(4*np.pi/3)*np.sum(SW*hI**-3.)*27/64)
print('(5) max of (27/64)|K|^2|(IK)^o| for the octahedron and random polytopes: %.4f (<= 1)' % top)
