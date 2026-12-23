"""Theorem 6 on the known solutions of Pi^2 K = cK: ellipsoids and prisms (random linear images).
Checks Pi^2 K = cK with c = (3 pi^2/4)|K| or 8|K|, Lemma 3.1 (averaging of cone-volume measures), and the inequality.
Evidence only; no proof depends on it."""
import numpy as np
rng = np.random.default_rng(1)

def sphere_quad(n=60, m=120):
    x, w = np.polynomial.legendre.leggauss(n)
    ph = 2*np.pi*(np.arange(m)+0.5)/m
    X = np.stack([np.sqrt(1-x[:, None]**2)*np.cos(ph), np.sqrt(1-x[:, None]**2)*np.sin(ph), np.repeat(x[:, None], m, 1)], -1).reshape(-1, 3)
    return X, np.repeat(w/2/m, m)          # probability weights
Q, W = sphere_quad()

class Ell:
    def __init__(s, T): s.T = T; s.vol = 4*np.pi/3*abs(np.linalg.det(T)); s.c = 3*np.pi**2/4*s.vol
    def h(s, x): return np.linalg.norm(x@s.T, axis=-1)
    def cone(s):                            # points (not normalized) and weights of the cone-volume measure
        return Q@np.linalg.inv(s.T), W
class Prism:
    def __init__(s, T, k):                  # T applied to (symmetric 2k-gon) x [-1,1]
        a = np.sort(rng.uniform(0, np.pi, k)); r = rng.uniform(0.8, 1.2, k)
        P = np.stack([r*np.cos(a), r*np.sin(a)], 1); P = np.concatenate([P, -P])
        from scipy.spatial import ConvexHull
        H = ConvexHull(P); V = P[H.vertices]; s.C = V
        E = np.roll(V, -1, 0)-V; L = np.linalg.norm(E, axis=1); N = np.stack([E[:, 1], -E[:, 0]], 1)/L[:, None]
        area = H.volume; hs = np.sum(N*V, 1)
        s.n0 = np.concatenate([np.c_[N, 0*L], [[0, 0, 1], [0, 0, -1.]]]); s.a0 = np.concatenate([2*L, [area, area]]); s.h0 = np.concatenate([hs, [1, 1]])
        s.v0 = 2*area; s.T = T; s.vol = s.v0*abs(np.linalg.det(T)); s.c = 8*s.vol
        s.vert = np.concatenate([np.c_[V, np.ones(len(V))], np.c_[V, -np.ones(len(V))]])@T.T
    def h(s, x): return np.max(np.asarray(x)@s.vert.T, axis=-1)
    def cone(s): return s.n0@np.linalg.inv(s.T), s.a0*s.h0/(3*s.v0)
    def surf(s):                            # surface area measure: normals, masses
        n = s.n0@np.linalg.inv(s.T); l = np.linalg.norm(n, axis=1); return n/l[:, None], s.a0*l*abs(np.linalg.det(s.T))

def rnd():
    return np.linalg.qr(rng.normal(size=(3, 3)))[0]@np.diag(np.exp(rng.uniform(-.7, .7, 3)))@np.linalg.qr(rng.normal(size=(3, 3)))[0]
bodies = [Ell(np.eye(3))]+[Ell(rnd()) for _ in range(6)]+[Prism(rnd(), k) for k in (2, 2, 3, 3, 4, 5, 6, 8)]

# Pi^2 K = cK for prisms, from the surface area measure
err = 0
for P in bodies[7:]:
    n, a = P.surf(); X = rng.normal(size=(200, 3))
    g = n*a[:, None]                        # h_{Pi K}(x) = 1/2 sum |x.g|; Pi K is again a prism: build it through Pi(C x [-1,1]) = 4JC x |C|[-1,1]
    J = np.array([[0, -1.], [1, 0]]); area = P.v0/2
    V = 4*P.C@J.T; V3 = np.concatenate([np.c_[V, area*np.ones(len(V))], np.c_[V, -area*np.ones(len(V))]])@(np.linalg.inv(P.T)*abs(np.linalg.det(P.T)))
    err = max(err, np.max(np.abs(np.max(X@V3.T, 1)/(.5*np.abs(X@g.T).sum(1))-1)))
print('Pi(prism) = prism, largest relative error', err)

lo = []; ij = []
for i, K in enumerate(bodies):
    x, w = K.cone()
    for j, N in enumerate(bodies):
        lhs = np.sum(w*np.log(N.h(x)/K.h(x))); rhs = np.log(N.c/K.c)/3
        if i != j: lo.append(lhs-rhs); ij.append((i, j))
lo = np.array(lo)
print('pairs', len(lo), ' min of LHS-RHS', lo.min(), 'at', ij[int(lo.argmin())], ' max', lo.max())
N = Ell(1.7*bodies[1].T); x, w = bodies[1].cone(); print('dilate: LHS-RHS =', np.sum(w*np.log(N.h(x)/bodies[1].h(x)))-np.log(N.c/bodies[1].c)/3)
# two prisms over parallelograms with parallel sides that are not dilates: equality is possible for prisms
A = Prism(np.eye(3), 2); T = np.eye(3)
v = A.C[:2]; S = np.eye(3); S[:2, :2] = v.T@np.diag([1, 1])@np.linalg.inv(v.T)
e1, e2 = A.C[1]-A.C[0], A.C[2]-A.C[1]; M = np.c_[e1, e2]; S[:2, :2] = M@np.diag([2.0, 0.7])@np.linalg.inv(M); S[2, 2] = 1.3
B2 = Prism.__new__(Prism); B2.__dict__.update(A.__dict__); B2.T = S; B2.vol = A.v0*abs(np.linalg.det(S)); B2.c = 8*B2.vol; B2.vert = A.vert@S.T
x, w = A.cone(); print('parallelepipeds with parallel edges, not dilates: LHS-RHS =', np.sum(w*np.log(B2.h(x)/A.h(x)))-np.log(B2.c/A.c)/3)

# Lemma 3.1 for a prism K: cone-volume measure of K = average of those of its projections w.r.t. that of L = Pi K
K = bodies[-1]; n, m = K.cone(); f = lambda x: (x@np.array([.3, -.8, .5]))**2/np.sum(x**2, -1)
Linv = np.linalg.inv(np.linalg.inv(K.T).T*abs(np.linalg.det(K.T)))
# cone measure of Pi K: K0 = C x [-1,1], Pi K0 = 4JC x |C|[-1,1], normals J n and e3
J3 = np.array([[0, -1., 0], [1, 0, 0], [0, 0, 1]])
S = np.linalg.inv(K.T).T*abs(np.linalg.det(K.T)); nL = (K.n0@J3.T)@np.linalg.inv(S); wL = K.a0*K.h0/(3*K.v0)
tot = 0
from scipy.spatial import ConvexHull
for v, ww in zip(nL, wL):
    v = v/np.linalg.norm(v); a = np.linalg.svd(v[None])[2][1:]; P = K.vert@a.T; H = ConvexHull(P); V = P[H.vertices]
    E = np.roll(V, -1, 0)-V; L = np.linalg.norm(E, axis=1); nn = np.stack([E[:, 1], -E[:, 0]], 1)/L[:, None]; hh = np.sum(nn*V, 1)
    tot += ww*np.sum(L*hh/(2*H.volume)*f(nn@a))
print('Lemma 3.1: %.12f  %.12f' % (np.sum(m*f(n)), tot))
