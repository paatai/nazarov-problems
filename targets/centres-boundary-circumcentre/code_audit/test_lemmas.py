# Curated by Paata Ivanisvili
# (1) Lemma 2.1 and Theorem 2 on random polytopes in R^3 (no smoothness): E<grad f,p-x> <= 2 E f - E[<grad f,nu><x-p,nu>] for f = (<a,x>+c)^2 >= 0
#     and f = 1-<x,v>, p a vertex or a random point of K; 3 beta <= 2 + E<x,nu>, E<x,nu> <= (1-beta^2)^{1/2}.
# (2) Lemma 1.1: boundary centroids of thin bodies: k = 1 (thin plate: centroid of the plate), k = 2 (thin needle: density f^1).
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(1)
# quadrature on a triangle, degree 5 (7 points)
s = np.sqrt(15)
B = np.array([[1/3]*3] + [[(9+2*s)/21, (6-s)/21, (6-s)/21], [(6-s)/21, (9+2*s)/21, (6-s)/21], [(6-s)/21, (6-s)/21, (9+2*s)/21],
             [(9-2*s)/21, (6+s)/21, (6+s)/21], [(6+s)/21, (9-2*s)/21, (6+s)/21], [(6+s)/21, (6+s)/21, (9-2*s)/21]])
W = np.array([9/40] + [(155-s)/1200]*3 + [(155+s)/1200]*3)


def surf(P):
    H = ConvexHull(P); T = P[H.simplices]
    ar = 0.5 * np.linalg.norm(np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]), axis=1)
    X = np.einsum('qi,tij->tqj', B, T)
    return X, (ar[:, None] * W[None, :]) / ar.sum(), H.equations[:, None, :3] * np.ones((1, 7, 1)), H


worst1, worst2, worst3 = np.inf, np.inf, np.inf
for _ in range(4000):
    m = rng.integers(4, 25)
    P = rng.normal(size=(m, 3)) * rng.uniform(0.05, 1, size=3); P /= np.linalg.norm(P, axis=1).max()
    X, w, nu, H = surf(P)
    lam = rng.dirichlet(np.ones(m)); p = lam @ P if rng.random() < 0.5 else P[rng.integers(m)]
    a, c = rng.normal(size=3), rng.normal()
    l = X @ a + c; f = l**2; g = 2 * l[..., None] * a
    E = lambda q: np.sum(w * q)
    d1 = 2*E(f) - E(np.sum(g*nu, -1) * np.sum((X-p)*nu, -1)) - E(np.sum(g*(p-X), -1))
    worst1 = min(worst1, d1 / (E(np.abs(f)) + 1e-12))
    # Theorem 2: contact sets with 0 in the hull: P with P and -P(some) on the sphere
    Q = np.vstack([P, [[1, 0, 0], [-1, 0, 0]]]); X, w, nu, _ = surf(Q)
    b = np.einsum('tq,tqj->j', w, X); be = np.linalg.norm(b); Ex = np.sum(w * np.sum(X*nu, -1))
    worst2 = min(worst2, 2 + Ex - 3*be); worst3 = min(worst3, np.sqrt(1-be**2) - Ex)
print(f'(1) 4000 random polytopes: min of (right-left)/E f in (2.1): {worst1:.4f}; min of 2+E<x,nu>-3 beta: {worst2:.4f}; min of (1-beta^2)^(1/2)-E<x,nu>: {worst3:.4f}  (all have to be >= 0)')
for eps in (1e-1, 1e-2, 1e-3):
    tri = np.array([[0, 0], [1, 0], [0.2, 0.9]]); G = tri.mean(axis=0)
    P = np.vstack([np.c_[tri, 0*tri[:, :1]], np.c_[0.5*tri + 0.1, eps*np.ones(3)]])      # k = 1, not a cylinder
    X, w, *_ = surf(P); b = np.einsum('tq,tqj->j', w, X)
    # k = 2: needle with the profile f(x) = min(x/0.3,1) times a triangle: density f, mean = int x f/int f
    q = eps*np.array([[1, 0], [-.5, .8], [-.5, -.8]]); N = np.vstack([[[0, 0, 0]], np.c_[0.3*np.ones(3), q], np.c_[np.ones(3), q]])
    X, w, *_ = surf(N); bn = np.einsum('tq,tqj->j', w, X)
    xf = np.linspace(0, 1, 200001); f = np.minimum(xf/0.3, 1); mean = np.trapezoid(xf*f, xf)/np.trapezoid(f, xf)
    print(f'(2) eps = {eps}: |b - centroid of the plate| = {np.linalg.norm(b[:2]-G):.5f}; needle: b_x = {bn[0]:.5f}, int x f/int f = {mean:.5f}')
