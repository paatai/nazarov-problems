# Curated by Paata Ivanisvili
# Audit of constructor_A3.md, 1.1: E_{nu°} w - E_nu w does not change under linear maps (polytopes in R^3; nu is a finite sum over the facets). Areas of sections are exact (polygons).
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(2)
def grid(m):
    z, g = np.polynomial.legendre.leggauss(m); ph = (np.arange(2*m) + .5)*np.pi/m; Z, F = np.meshgrid(z, ph, indexing='ij'); s = np.sqrt(1 - Z*Z)
    S = np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3); W = np.repeat(g/2, 2*m)/(2*m); k = S[:, 2] > 0; return S[k], 2*W[k]
def I(V, m):
    P = np.vstack([V, -V]); H = ConvexHull(P); vol = H.volume; E = {tuple(sorted((a, b))) for t in H.simplices for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}; E = np.array(sorted(E)); A, B = P[E[:, 0]], P[E[:, 1]]
    def sec(Q):                                        # exact area of K cap q^perp: intersection points of the edges with the plane, sorted by angle
        o = np.empty(len(Q))
        for a in range(0, len(Q), 4000):
            q = Q[a:a + 4000]; da, db = q@A.T, q@B.T; hit = da*db < 0; s = np.where(hit, da/np.where(hit, da - db, 1), 0); X = A[None]*(1 - s[..., None]) + B[None]*s[..., None]
            b = np.where(np.abs(q[:, 2:3]) < .9, np.cross(q, [0, 0, 1.]), np.cross(q, [1., 0, 0])); b /= np.linalg.norm(b, axis=1)[:, None]; c = np.cross(q, b); x = np.einsum('ijk,ik->ij', X, b); y = np.einsum('ijk,ik->ij', X, c)
            an = np.where(hit, np.arctan2(y, x), 9.); idx = np.argsort(an, axis=1); x, y, h = (np.take_along_axis(v, idx, 1) for v in (x, y, hit)); cnt = h.sum(1); n = x.shape[1]; nx = np.where(np.arange(n)[None] + 1 < cnt[:, None], np.arange(n)[None] + 1, 0)
            o[a:a + 4000] = .5*np.sum(np.where(h, x*np.take_along_axis(y, nx, 1) - y*np.take_along_axis(x, nx, 1), 0), axis=1)
        return o
    w = 0
    for eq, simp in zip(H.equations, H.simplices):
        n, h = eq[:3], -eq[3]; n = n + 1e-9*np.array([.3, -.7, .5]); a = .5*np.linalg.norm(np.cross(P[simp[1]] - P[simp[0]], P[simp[2]] - P[simp[0]])); w += h*a/(3*vol)*np.log(h*sec(n[None])[0])
    S, W = grid(m); h = np.abs(S@V.T).max(1); v = W*h**-3.; return np.sum(v*np.log(h*sec(S)))/v.sum() - w
for m in (4, 8, 20):
    V = rng.normal(size=(m, 3)); V /= np.linalg.norm(V, axis=1)[:, None]; print('polytope with %2d vertices: K %.6f (grid 100), %.6f (grid 300)' % (2*m, I(V, 100), I(V, 300)))
    for _ in range(3): T = np.eye(3) + .45*rng.normal(size=(3, 3)); print('    TK, condition number of T %6.1f: grids 100, 200, 400: %.6f %.6f %.6f' % (np.linalg.cond(T), I(V@T, 100), I(V@T, 200), I(V@T, 400)))
