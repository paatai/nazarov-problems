# Curated by Paata Ivanisvili
"""Numerical test for reverse_audit_2.md, N112 and N113 (evidence only, nothing depends on it).

Q(K) = |IK| |(IK)^o| / (|K| |K^o|) for origin-symmetric convex polytopes K in R^3.
K_s is the shadow system of the Steiner symmetrization in direction theta: the midpoints of the chords parallel to theta
move linearly to the plane theta^perp, s = 0 is K, s = 1 is the symmetrized body.
Usage: python3 quotient_symmetrization.py single | mean S SEED
  single    octahedron and its symmetrization in the direction (1,2,3), fine grid
  mean S SEED   mean of Q(K_S)/Q(K) over random directions, bodies in isotropic position (SEED = 1: fixed bodies, else random)
"""
import sys
import numpy as np
from scipy.spatial import ConvexHull

FINE = len(sys.argv) > 1 and sys.argv[1] == 'single'
N, M, CREASE, TOTAL = (30000, 400, 600, 16000) if FINE else (5000, 120, 160, 4000)

def fibonacci(n):
    i = np.arange(n) + .5
    z = 1 - 2*i/n
    phi = np.pi*(1 + 5**.5)*i
    r = np.sqrt(1 - z*z)
    return np.c_[r*np.cos(phi), r*np.sin(phi), z]

V = fibonacci(N)
V = V[V[:, 2] > 0]
W = 4*np.pi/len(V)
ang = (np.arange(M) + .5)*np.pi/M

def facets(P):
    h = ConvexHull(P)
    return h, -h.equations[:, :3]/h.equations[:, 3:4]

def isotropic(P):
    h = ConvexHull(P)
    I = np.zeros((3, 3))
    for t in h.simplices:
        v = P[t]
        I += abs(np.linalg.det(v))/120*(v.T@v + np.outer(v.sum(0), v.sum(0)))
    w, U = np.linalg.eigh(I/h.volume)
    return P@(U@np.diag(w**-.5)@U.T)

def frame(D):
    c = np.where(np.abs(D[:, [0]]) < .6, 1., 0.)
    e1 = np.cross(D, c*np.array([[1., 0, 0]]) + (1 - c)*np.array([[0, 1., 0]]))
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    return e1, np.cross(D, e1)

def section_areas(D, A):
    e1, e2 = frame(D)
    X, Y = (e1@A.T).astype(np.float32), (e2@A.T).astype(np.float32)
    ar = np.zeros(len(D))
    for a in ang:
        ar += 1/np.abs(np.float32(np.cos(a))*X + np.float32(np.sin(a))*Y).max(1).astype(float)**2
    return ar*np.pi/M

def Q(P):
    P = isotropic(P)
    h, A = facets(P)
    A = np.unique(np.round(A, 9), axis=0)
    volK, volKo = h.volume, ConvexHull(np.r_[A, -A]).volume
    ar = section_areas(V, A)
    volI = (ar**3).sum()*W/3
    # IK has edges along the great circles x^perp and vertices at their intersections, x a vertex of K
    X = P[h.vertices]
    X = X[X@np.array([.3141, .2718, .1618]) > 0]
    i, j = np.triu_indices(len(X), 1)
    C = np.cross(X[i], X[j])
    n = np.linalg.norm(C, axis=1)
    C = C[n > 1e-7]/n[n > 1e-7][:, None]
    f1, f2 = frame(X/np.linalg.norm(X, axis=1)[:, None])
    L = max(40, min(CREASE, TOTAL//len(X)))
    t = (np.arange(L) + .5)*np.pi/L
    R = (f1[:, None]*np.cos(t)[None, :, None] + f2[:, None]*np.sin(t)[None, :, None]).reshape(-1, 3)
    D = np.r_[C, R]
    pts = np.r_[V*ar[:, None], D*section_areas(D, A)[:, None]]
    volIo = ConvexHull(facets(np.r_[pts, -pts])[1]).volume
    return volI*volIo/(volK*volKo)

def shadow(P, theta, s):
    h, A = facets(P)
    th = np.array(theta, float)/np.linalg.norm(theta)
    e1 = np.linalg.svd(th[None])[2][1:]
    ed = np.array(sorted({tuple(sorted((f[i], f[(i + 1) % 3]))) for f in h.simplices for i in range(3)}))
    a, b = P[ed[:, 0]]@e1.T, P[ed[:, 1]]@e1.T
    Y = [P[h.vertices]@e1.T]
    for i in range(len(ed)):                      # crossings of projected edges
        d1, d2, r = b[i] - a[i], b[i+1:] - a[i+1:], a[i+1:] - a[i]
        den = d1[0]*d2[:, 1] - d1[1]*d2[:, 0]
        ok = np.abs(den) > 1e-9
        t = (r[ok, 0]*d2[ok, 1] - r[ok, 1]*d2[ok, 0])/den[ok]
        u = (r[ok, 0]*d1[1] - r[ok, 1]*d1[0])/den[ok]
        k = (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9)
        Y.append(a[i] + t[k][:, None]*d1)
    base = np.unique(np.round(np.concatenate(Y), 9), axis=0)@e1
    at, num = A@th, 1 - base@A.T
    with np.errstate(divide='ignore', invalid='ignore'):
        up = np.where(at > 1e-12, num/at, np.inf).min(1)
        lo = np.where(at < -1e-12, num/at, -np.inf).max(1)
    up = np.maximum(up, lo)
    m, l = (up + lo)/2, (up - lo)/2
    return np.r_[base + np.outer((1 - s)*m + l, th), base + np.outer((1 - s)*m - l, th)]

octahedron = np.r_[np.eye(3), -np.eye(3)]

if FINE:
    G = np.random.default_rng(1).normal(size=(3, 3))
    print('octahedron                      %.5f' % Q(octahedron))
    print('linear image of the octahedron  %.5f' % Q(octahedron@G.T))
    for th in [(1, 2, 3), (1, 1, 2), (1, 2, 0), (1, 1, 1)]:
        print('symmetrization, direction', th, ' %.5f' % Q(shadow(octahedron, th, 1.)))
else:
    S, seed = float(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    box = [(a, b) for a in (-1, 1) for b in (-1, 1)]
    t = 2*np.pi*np.arange(24)/24
    circle, hexagon, e = np.c_[np.cos(t), np.sin(t), 0*t], np.c_[np.cos(t), np.sin(t), 0*t][::4], np.array([0, 0, 1.])
    bodies = {'cube': np.array([[a, b, c] for a, b in box for c in (-1, 1)], float), 'octahedron': octahedron,
              'cuboctahedron': np.array([[a, b, 0] for a, b in box] + [[a, 0, b] for a, b in box] + [[0, a, b] for a, b in box], float),
              'cylinder (24-gon)': np.r_[circle + e, circle - e], 'double cone (24-gon)': np.r_[circle, [e], [-e]],
              'hexagonal prism': np.r_[hexagon + e, hexagon - e], 'hexagonal double cone': np.r_[hexagon, [e], [-e]]}
    if seed != 1:
        bodies = {}
        for i in range(6):
            P = rng.normal(size=(int(rng.integers(3, 8)), 3))
            P /= np.linalg.norm(P, axis=1)[:, None]
            bodies['random polytope %d' % i] = np.r_[P, -P]
    for name, P in bodies.items():
        P = isotropic(P)
        q0 = Q(P)
        r = np.array([Q(shadow(P, rng.normal(size=3), S))/q0 for _ in range(24)])
        print(f'{name:24s} Q = {q0:.4f}   Q(K_s)/Q(K), s = {S}: min {r.min():.4f}  mean {r.mean():.4f}  max {r.max():.4f}', flush=True)
