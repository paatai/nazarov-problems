# Curated by Paata Ivanisvili
"""Problem 8 in R^3: the quantities of the chain in the minimal surface area position, V = S/(4 pi) normalized to 1.
q = 1 - E rho^2,  v = volume radius,  R2 = (v^2 - E rho^2)/q,  J = log E X^4 - (4/3) log E X^3 with X = A/pi (exact identity for ellipsoids: J = -log v^2)."""
import sys
import numpy as np
import p8_urysohn as P
from scipy.spatial import ConvexHull


def surface_position(V, itmax=80):
    for _ in range(itmax):
        H = ConvexHull(V)
        n = H.equations[:, :3]
        a = np.array([np.linalg.norm(np.cross(V[s[1]] - V[s[0]], V[s[2]] - V[s[0]]))/2 for s in H.simplices])
        S = 3*np.einsum('i,ia,ib->ab', a, n, n)/a.sum()
        if np.abs(S - np.eye(3)).max() < 1e-8:
            break
        lam, Q = np.linalg.eigh(S)
        T = Q @ np.diag(lam**.4) @ Q.T
        V = V @ (T/np.linalg.det(T)**(1/3))
    return V/np.sqrt(H.area/(4*np.pi))


def chain(V):
    h, A, vol, ar = P.data(V)
    g = np.max(np.abs(P.U @ (lambda H: (H.equations[:, :3]/-H.equations[:, 3][:, None]))(ConvexHull(V)).T), 1)
    rho = 1/g
    E = lambda f: P.SW @ f
    v2 = (vol/(4*np.pi/3))**(2/3)
    X = A/np.pi
    Er2 = E(X)
    q = 1 - Er2
    J = np.log(E(X**4)) - 4/3*np.log(E(X**3))
    return dict(q=q, v2=v2, R2=(v2 - Er2)/q, iso=-np.log(v2), J=J, Xmin=X.min(), Xmax=X.max(), R=rho.max(), r=rho.min(), Ex2=E((X - 1)**2), check=ar/(4*np.pi))


if __name__ == '__main__':
    f = (1 + 5**.5)/2
    sgn = np.array([(i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)], float)
    octa = np.vstack([np.eye(3), -np.eye(3)])
    ico = np.array([(0, s, t*f) for s in (1, -1) for t in (1, -1)] + [(s, t*f, 0) for s in (1, -1) for t in (1, -1)] + [(t*f, 0, s) for s in (1, -1) for t in (1, -1)])
    cyl = np.array([(np.cos(a), np.sin(a), s) for a in np.arange(48)*2*np.pi/48 for s in (1, -1)])
    cone = np.array([(np.cos(a), np.sin(a), 0) for a in np.arange(48)*2*np.pi/48] + [(0, 0, 1), (0, 0, -1)])
    G = np.random.default_rng(5).normal(size=(400, 3))
    G /= np.linalg.norm(G, axis=1)[:, None]
    ball = np.vstack([G, -G])
    ell = ball @ np.diag([1.6, 1, .8])
    P.V = None
    for nam, V, pos in (('ellipsoid, no position', ell, 0), ('cube', sgn, 1), ('octahedron', octa, 1), ('icosahedron', ico, 1), ('cylinder', cyl, 1), ('double cone', cone, 1)):
        V = surface_position(V) if pos else V/np.sqrt(ConvexHull(V).area/(4*np.pi))
        d = chain(V)
        print('%-24s' % nam, ' '.join('%s %.4f' % (k, d[k]) for k in d))
    rng = np.random.default_rng(0)
    D = []
    for i in range(int(sys.argv[1])):
        m = rng.integers(3, 14)
        X = rng.normal(size=(m, 3))
        if rng.random() < .5:
            X /= np.linalg.norm(X, axis=1)[:, None]
        try:
            D.append(chain(surface_position(np.vstack([X, -X]))))
        except Exception:
            pass
    for k in ('q', 'R2', 'iso', 'J', 'Xmin', 'Xmax', 'R', 'r', 'Ex2'):
        a = np.array([d[k] for d in D])
        print('%4s min %.4f max %.4f' % (k, a.min(), a.max()))
